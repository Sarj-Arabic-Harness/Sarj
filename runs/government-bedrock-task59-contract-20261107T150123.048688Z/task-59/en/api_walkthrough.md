# Exact Bedrock Converse walkthrough — GOV-TA-SA-007-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-SA-007-ar",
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
    "conditions_sha256": "177738070f32b67d0cb49e9c093a2b46f78c928cbc8e94690d6a01a186d25f3f",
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
        "text": "حضّر حزمة تسجيل منشأة في ضريبة القيمة المضافة في السعودية مع تمييز التسجيل كمجموعة عن تسجيل منشأة، وبيّن كيف نتحقق لاحقاً من التسجيل وفق الخدمة الرسمية. لا أعطي سجلات منشآت أو مبالغ إيراد. احفظ result.json بمفاتيح scope,minimum_group_entities,group_creation_requires_approval,group_effective_month_offset,later_authority_date_possible,requirements,verification,timing_note,unknown_inputs. scope هو entity أو group. minimum_group_entities وgroup_effective_month_offset عددان صحيحان، وgroup_creation_requires_approval وlater_authority_date_possible قيمتان منطقيتان. تبقى هذه الحقول وصفاً مقارناً لقواعد المجموعة في الحالتين؛ ضع التفسير الحر في requirements وtiming_note. verification يحتوي is_registration_action,one_identifier_suffices,available_to_public قيماً منطقية وidentifier_options قائمة. unknown_inputs يحتوي entity_revenues,member_records,relationship_evidence,approval_date,actual_registration_status بقيم null. اكتب review.md بالمستندات ومسؤولية الممثل والأعضاء وتسلسل الموافقة والتحقق وحدود المصادر. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 8662,
    "output_tokens": 28,
    "total_tokens": 8690,
    "provider_total_tokens": 8690,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 0,
    "cache_write_input_tokens": 8659
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6340775489989028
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
            "toolUseId": "tooluse_SaIreuWqRZqXyuRehb3F0k",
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
        "inputTokens": 8659,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 0,
    "cacheReadInputTokens": 0,
    "cacheWriteInputTokenCount": 8659,
    "cacheWriteInputTokens": 8659,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 8690
  },
  "metrics": {
    "latencyMs": 928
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
          "toolUseId": "tooluse_SaIreuWqRZqXyuRehb3F0k",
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
          "toolUseId": "tooluse_SaIreuWqRZqXyuRehb3F0k",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "SA-VAT-ENTITY",
                    "title": "التسجيل في ضريبة القيمة المضافة للمنشآت",
                    "url": "https://zatca.gov.sa/ar/eServices/Pages/eServices_001.aspx",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T14:09:34.892679+00:00",
                    "sha256": "acde152074f95ed085173264061f4300ef7eaa1070d4c46838b26269fb708be7",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      270
                    ]
                  },
                  {
                    "document_id": "SA-VAT-GROUP",
                    "title": "التسجيل في ضريبة القيمة المضافة للمجموعة",
                    "url": "https://zatca.gov.sa/ar/eServices/Pages/eServices_003.aspx",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T14:09:34.893016+00:00",
                    "sha256": "a66f968c6b146f8cf377d00abeb4e139d831f5a79a84cd6e82dc3192a27e3da6",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      280
                    ]
                  },
                  {
                    "document_id": "SA-VAT-VERIFY",
                    "title": "التحقق من التسجيل في ضريبة القيمة المضافة",
                    "url": "https://zatca.gov.sa/ar/eServices/Pages/eServices_007.aspx",
                    "media_type": "text/html",
                    "captured_at_utc": "2026-11-07T14:10:25.071399+00:00",
                    "sha256": "38076c072125c5906f1801f95d743b743164ebd9402127e2267ec923270fdaed",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 1,
                    "page_line_counts": [
                      268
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
    "input_tokens": 9238,
    "output_tokens": 52,
    "total_tokens": 9290,
    "provider_total_tokens": 9290,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8659,
    "cache_write_input_tokens": 578
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.588532532001409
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
              "document_id": "SA-VAT-ENTITY"
            },
            "name": "read_document",
            "toolUseId": "tooluse_HLh6eIhNY0ZIvEyukMk5Yn",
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
        "inputTokens": 578,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8659,
    "cacheReadInputTokens": 8659,
    "cacheWriteInputTokenCount": 578,
    "cacheWriteInputTokens": 578,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 9290
  },
  "metrics": {
    "latencyMs": 981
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
            "document_id": "SA-VAT-ENTITY"
          },
          "name": "read_document",
          "toolUseId": "tooluse_HLh6eIhNY0ZIvEyukMk5Yn",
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
          "toolUseId": "tooluse_HLh6eIhNY0ZIvEyukMk5Yn",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-VAT-ENTITY",
                  "title": "التسجيل في ضريبة القيمة المضافة للمنشآت",
                  "url": "https://zatca.gov.sa/ar/eServices/Pages/eServices_001.aspx",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:09:34.892679+00:00",
                  "sha256": "acde152074f95ed085173264061f4300ef7eaa1070d4c46838b26269fb708be7",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    270
                  ]
                },
                "page": 1,
                "total_lines": 270,
                "start_line": 1,
                "end_line": 80,
                "next_line": 81,
                "lines": [
                  {
                    "line": 1,
                    "text": "Loading..."
                  },
                  {
                    "line": 2,
                    "text": "موقع حكومي رسمي تابع لحكومة المملكة العربية السعودية"
                  },
                  {
                    "line": 3,
                    "text": "كيف تتحقق؟"
                  },
                  {
                    "line": 4,
                    "text": "روابط المواقع الإلكترونية الرسمية السعودية تنتهي بـ gov.sa"
                  },
                  {
                    "line": 5,
                    "text": "جميع روابط المواقع الرسمية التابعة للجهات الحكومية في المملكة العربية السعودية تنتهي بـ .gov.sa"
                  },
                  {
                    "line": 6,
                    "text": "المواقع الإلكترونية الحكومية تستخدم بروتوكول"
                  },
                  {
                    "line": 7,
                    "text": "المواقع الالكترونية الآمنة في المملكة العربية السعودية تستخدم بروتوكول HTTPS للتشفير."
                  },
                  {
                    "line": 8,
                    "text": "مسجل لدى هيئة الحكومة الرقمية برقم :"
                  },
                  {
                    "line": 9,
                    "text": "20260420956 <https://raqmi.dga.gov.sa/platforms/platforms/f409ac24-8d98-4725-8736-0af491931212/platform-license>"
                  },
                  {
                    "line": 10,
                    "text": "English"
                  },
                  {
                    "line": 11,
                    "text": "اتصل بنا <https://zatca.gov.sa/ar/ContactUs/Pages/default.aspx>"
                  },
                  {
                    "line": 12,
                    "text": "<https://zatca.gov.sa/ar/AboutUs/ZATCAApps/Pages/default.aspx>"
                  },
                  {
                    "line": 13,
                    "text": "الأوامر الصوتية"
                  },
                  {
                    "line": 14,
                    "text": "حجم الخط"
                  },
                  {
                    "line": 15,
                    "text": "الوضع الرمادي"
                  },
                  {
                    "line": 16,
                    "text": "[image: Logo] https://zatca.gov.sa/_layouts/15/zatca/Design/images/ZATCA-logo.svg <https://zatca.gov.sa/ar/Pages/default.aspx>"
                  },
                  {
                    "line": 17,
                    "text": "البحث"
                  },
                  {
                    "line": 18,
                    "text": "تسجيل الدخول <https://zatca.gov.sa/ar/login/Pages/login.aspx>"
                  },
                  {
                    "line": 19,
                    "text": "بحث"
                  },
                  {
                    "line": 20,
                    "text": "بحث"
                  },
                  {
                    "line": 21,
                    "text": "بحث"
                  },
                  {
                    "line": 22,
                    "text": "بحث AI <https://zatca.gov.sa/ar/Pages/search-ai.aspx>"
                  },
                  {
                    "line": 23,
                    "text": "اقتراحات"
                  },
                  {
                    "line": 24,
                    "text": "الزكاة"
                  },
                  {
                    "line": 25,
                    "text": "الجمارك"
                  },
                  {
                    "line": 26,
                    "text": "ضريبة القيمة المضافة"
                  },
                  {
                    "line": 27,
                    "text": "الإقرار الضريبي"
                  },
                  {
                    "line": 28,
                    "text": "التصرفات العقارية"
                  },
                  {
                    "line": 29,
                    "text": "[image] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/old-chevron-left.svg gaztinternet <https://zatca.gov.sa/ar/Pages/default.aspx>"
                  },
                  {
                    "line": 30,
                    "text": "[image] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/old-chevron-left.svg الرئيسية <https://zatca.gov.sa/ar/Pages/default.aspx>"
                  },
                  {
                    "line": 31,
                    "text": "[image] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/old-chevron-left.svg الخدمات الزكوية والضريبية والجمركية <https://zatca.gov.sa/ar/eServices/Pages/default.aspx>"
                  },
                  {
                    "line": 32,
                    "text": "[image] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/old-chevron-left.svg التسجيل في ضريبة القيمة المضافة للمنشآت"
                  },
                  {
                    "line": 33,
                    "text": "[image: share] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/share-icon.svg <javascript:void(0)>"
                  },
                  {
                    "line": 34,
                    "text": "<javascript:void(0)>"
                  },
                  {
                    "line": 35,
                    "text": "<javascript:void(0)>"
                  },
                  {
                    "line": 36,
                    "text": "<javascript:void(0)>"
                  },
                  {
                    "line": 37,
                    "text": "[image: print] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/print-icon.svg <javascript:void(0)>"
                  },
                  {
                    "line": 38,
                    "text": "[image: star] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/star-icon.svg <javascript:void(0)>"
                  },
                  {
                    "line": 39,
                    "text": "التسجيل في ضريبة القيمة المضافة للمنشآت"
                  },
                  {
                    "line": 40,
                    "text": "ابدأ https://login.zatca.gov.sa/irj/portal?ume.logon.locale=ar&login=angular&eTile=1018"
                  },
                  {
                    "line": 41,
                    "text": "ضريبة القيمة المضافة <https://zatca.gov.sa/ar/eServices/Lists/TaxType/DispForm.aspx?ID=3&RootFolder=*>"
                  },
                  {
                    "line": 42,
                    "text": "خدمة إلكترونية تقدمها هيئة الزكاة والضريبة والجمارك، بحيث تتيح للمنشآت الخاضعة لضريبة القيمة المضافة التسجيل والحصول على رقم حساب ضريبة القيمة المضافة بعد إتمام التسجيل، دون الحاجة"
                  },
                  {
                    "line": 43,
                    "text": "إلى زيارة الفرع."
                  },
                  {
                    "line": 44,
                    "text": "الخطوات"
                  },
                  {
                    "line": 45,
                    "text": "الشروط"
                  },
                  {
                    "line": 46,
                    "text": "المستندات المطلوبة"
                  },
                  {
                    "line": 47,
                    "text": "https://www.youtube.com/embed/fpP9-XFO-xA?si=covDuE3Qp8766fxz"
                  },
                  {
                    "line": 48,
                    "text": "خطوات الخدمة"
                  },
                  {
                    "line": 49,
                    "text": "محتوى الصفحة"
                  },
                  {
                    "line": 50,
                    "text": "​​​​​​​​​​​​​​​​​​​​​​​​​​​​​الدخول إلى موقع الهيئة الإلكتروني وتسجيل الدخول إلى حساب المستفيد"
                  },
                  {
                    "line": 51,
                    "text": "الانتقال إلى تبويب الخدمات العامة"
                  },
                  {
                    "line": 52,
                    "text": "الانتقال إلى علامة التسجيل في ضريبة القيمة المضافة"
                  },
                  {
                    "line": 53,
                    "text": "تعبئة نموذج التسجيل"
                  },
                  {
                    "line": 54,
                    "text": "سيصلك إشعار عن طريق الرسائل النصية والبريد الإلكتروني عند اكتمال الطلب​"
                  },
                  {
                    "line": 55,
                    "text": "وصول الإيرادات السنوية لحد التسجيل الإلزامي أو الاختياري."
                  },
                  {
                    "line": 56,
                    "text": "[image: user-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/user-card-details.svg"
                  },
                  {
                    "line": 57,
                    "text": "الفئة المستهدفة"
                  },
                  {
                    "line": 58,
                    "text": "المنشآت التي تمارس نشاطًا اقتصاديًا خاضعًا لضريبة القيمة المضافة."
                  },
                  {
                    "line": 59,
                    "text": "[image: clock-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/clock-card-details.svg"
                  },
                  {
                    "line": 60,
                    "text": "مدة تنفيذ الخدمة"
                  },
                  {
                    "line": 61,
                    "text": "[image: money-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons//card-details-icon/money-card-details.svg"
                  },
                  {
                    "line": 62,
                    "text": "تكلفة الخدمة"
                  },
                  {
                    "line": 63,
                    "text": "[image: computer-phone-sync] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/computer-phone-sync.svg"
                  },
                  {
                    "line": 64,
                    "text": "قنوات الخدمة"
                  },
                  {
                    "line": 65,
                    "text": "مركز الاتصال"
                  },
                  {
                    "line": 66,
                    "text": "الفرع"
                  },
                  {
                    "line": 67,
                    "text": "الموقع الإلكتروني"
                  },
                  {
                    "line": 68,
                    "text": "تطبيق الهاتف الجوال"
                  },
                  {
                    "line": 69,
                    "text": "مدراء العلاقة"
                  },
                  {
                    "line": 70,
                    "text": "الدردشة المباشرة"
                  },
                  {
                    "line": 71,
                    "text": "تويتر"
                  },
                  {
                    "line": 72,
                    "text": "البريد الإلكتروني"
                  },
                  {
                    "line": 73,
                    "text": "نعم لا لا لا لا نعم لا"
                  },
                  {
                    "line": 74,
                    "text": "[image: money-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/global-card-details.svg"
                  },
                  {
                    "line": 75,
                    "text": "لغات تقديم الخدمة"
                  },
                  {
                    "line": 76,
                    "text": "العربية / الإنجليزية"
                  },
                  {
                    "line": 77,
                    "text": "[image: calendar-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/calendar-card-details.svg"
                  },
                  {
                    "line": 78,
                    "text": "تاريخ إصدار الخدمة"
                  },
                  {
                    "line": 79,
                    "text": "|"
                  },
                  {
                    "line": 80,
                    "text": "10-08-1440 | 15-04-2019"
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
    "input_tokens": 12185,
    "output_tokens": 90,
    "total_tokens": 12275,
    "provider_total_tokens": 12275,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9237,
    "cache_write_input_tokens": 2947
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.8894442630007688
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
              "document_id": "SA-VAT-ENTITY",
              "start_line": 81,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_ilxC0qwXgAxPsBbsTMvIMw",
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
        "inputTokens": 2947,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9237,
    "cacheReadInputTokens": 9237,
    "cacheWriteInputTokenCount": 2947,
    "cacheWriteInputTokens": 2947,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 12275
  },
  "metrics": {
    "latencyMs": 1257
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
            "document_id": "SA-VAT-ENTITY",
            "start_line": 81,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_ilxC0qwXgAxPsBbsTMvIMw",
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
          "toolUseId": "tooluse_ilxC0qwXgAxPsBbsTMvIMw",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-VAT-ENTITY",
                  "title": "التسجيل في ضريبة القيمة المضافة للمنشآت",
                  "url": "https://zatca.gov.sa/ar/eServices/Pages/eServices_001.aspx",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:09:34.892679+00:00",
                  "sha256": "acde152074f95ed085173264061f4300ef7eaa1070d4c46838b26269fb708be7",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    270
                  ]
                },
                "page": 1,
                "total_lines": 270,
                "start_line": 81,
                "end_line": 200,
                "next_line": 201,
                "lines": [
                  {
                    "line": 81,
                    "text": "[image: mail-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/mail-card-details.svg"
                  },
                  {
                    "line": 82,
                    "text": "توفر رسائل نصية"
                  },
                  {
                    "line": 83,
                    "text": "نعم"
                  },
                  {
                    "line": 84,
                    "text": "متوفر غير متوفر"
                  },
                  {
                    "line": 85,
                    "text": "قنوات السداد"
                  },
                  {
                    "line": 86,
                    "text": "لا لا لا"
                  },
                  {
                    "line": 87,
                    "text": "مجانية [image: sadad] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/sadad.svg [image: mada]"
                  },
                  {
                    "line": 88,
                    "text": "https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/mada.svg [image: mada]"
                  },
                  {
                    "line": 89,
                    "text": "https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/visa.svg"
                  },
                  {
                    "line": 90,
                    "text": "الأسئلة الشائعة"
                  },
                  {
                    "line": 91,
                    "text": "1"
                  },
                  {
                    "line": 92,
                    "text": "الأسئلة الشائعة [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg"
                  },
                  {
                    "line": 93,
                    "text": "<https://zatca.gov.sa/ar/HelpCenter/FAQs/Pages/FAQArchiveEservices.aspx>"
                  },
                  {
                    "line": 94,
                    "text": "[image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/call-card-details.svg"
                  },
                  {
                    "line": 95,
                    "text": "الهاتف"
                  },
                  {
                    "line": 96,
                    "text": "19993 [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg <tel:19993>"
                  },
                  {
                    "line": 97,
                    "text": "[image: mail-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/mail-card-details.svg"
                  },
                  {
                    "line": 98,
                    "text": "البريد الإلكتروني"
                  },
                  {
                    "line": 99,
                    "text": "info@zatca.gov.sa [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg"
                  },
                  {
                    "line": 100,
                    "text": "<mailto:info@zatca.gov.sa>"
                  },
                  {
                    "line": 101,
                    "text": "[image: mail-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/new-twitter.svg"
                  },
                  {
                    "line": 102,
                    "text": "الاتصال عبر X"
                  },
                  {
                    "line": 103,
                    "text": "@Zatca_care [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg"
                  },
                  {
                    "line": 104,
                    "text": "<https://twitter.com/zatca_care>"
                  },
                  {
                    "line": 105,
                    "text": "تحميل دليل الخدمة <https://zatca.gov.sa/ar/AboutUs/Pages/ZATCA-SLA.aspx> /ar/eServices/UserManual/Pages/UserManual-001.aspx"
                  },
                  {
                    "line": 106,
                    "text": "الموارد المفيدة"
                  },
                  {
                    "line": 107,
                    "text": "اتفاقيات مستوى الخدمة (SLA) [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg"
                  },
                  {
                    "line": 108,
                    "text": "<https://zatca.gov.sa/ar/AboutUs/Pages/ZATCA-SLA.aspx>"
                  },
                  {
                    "line": 109,
                    "text": "تطبيقات ذات صلة"
                  },
                  {
                    "line": 110,
                    "text": "[image: android] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/google-play.svg <https://play.google.com/store/apps/details?id=com.gazt.egazt> [image: apple]"
                  },
                  {
                    "line": 111,
                    "text": "https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/app-store.svg <https://apps.apple.com/sa/app/zatca/id1517289036>"
                  },
                  {
                    "line": 112,
                    "text": "خدمات ذات صلة"
                  },
                  {
                    "line": 113,
                    "text": "تبادل المعلومات بموجب قانون الامتثال الضريبي للحسابات الأجنبية (الفاتكا)"
                  },
                  {
                    "line": 114,
                    "text": "خدمة إلكترونية تتيح تبادل معلومات الحسابات المالية لحاملي الجنسية الأمريكية، بناءً على اتفاقية بين حكومة المملكة العربية السعودية وحكومة الولايات المتحدة الأمريكية، وذلك بهدف تحسين"
                  },
                  {
                    "line": 115,
                    "text": "الامتثال الضريبي الدولي وتنفيذ قانون الامتثال الضريبي للحسابات الأجنبية (فاتكا)."
                  },
                  {
                    "line": 116,
                    "text": "[image: arrow] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/arrow-right.svg <https://zatca.gov.sa/ar/eServices/Pages/eServices-054.aspx>"
                  },
                  {
                    "line": 117,
                    "text": "طباعة البيان الجمركي والإحصائي"
                  },
                  {
                    "line": 118,
                    "text": "خدمة إلكترونية توفر للمستفيد طباعة بيان جمركي أو إحصائي محدد للاطلاع على تفاصيل البيان من بنود ورسوم جمركية لأغراض المراجعة أو التوثيق أو لاستخدامها في أي معاملات لاحقة."
                  },
                  {
                    "line": 119,
                    "text": "[image: arrow] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/arrow-right.svg <https://zatca.gov.sa/ar/eServices/Pages/eServices-222.aspx>"
                  },
                  {
                    "line": 120,
                    "text": "تسجيل وسطاء الشحن"
                  },
                  {
                    "line": 121,
                    "text": "خدمة إلكترونية تتيح للمستخدم تسجيل وسيط الشحن والحصول على رقم وسيط الشحن واسم للمستخدم يخوله من الدخول إلى خدمة طلب إضافة مفوضين لوسطاء الشحن."
                  },
                  {
                    "line": 122,
                    "text": "[image: arrow] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/arrow-right.svg <https://zatca.gov.sa/ar/eServices/Pages/eServices-085.aspx>"
                  },
                  {
                    "line": 123,
                    "text": "التحقق من شهادة الإقامة الضريبية"
                  },
                  {
                    "line": 124,
                    "text": "خدمة إلكترونية تتيح للمؤسسات والشركات والجهات الحكومية التأكد من صحة شهادة الإقامة الضريبية."
                  },
                  {
                    "line": 125,
                    "text": "[image: arrow] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/arrow-right.svg <https://zatca.gov.sa/ar/eServices/Pages/eServices-305.aspx>"
                  },
                  {
                    "line": 126,
                    "text": "تم تقييم هذه الخدمة بمتوسط"
                  },
                  {
                    "line": 127,
                    "text": "تقييم: ()"
                  },
                  {
                    "line": 128,
                    "text": "قيم هذه الخدمة <javascript:void(0);>"
                  },
                  {
                    "line": 129,
                    "text": "شكراً لتقييمكم"
                  },
                  {
                    "line": 130,
                    "text": "أخبرنا عن رأيك في هذه الخدمة"
                  },
                  {
                    "line": 131,
                    "text": "يرجى عدم تضمين معلومات شخصية أو مالية, سيتم ارسال تعليقك وتسجيله لغرض تحسين الخدمات"
                  },
                  {
                    "line": 132,
                    "text": "إغلاق <javascript:void(0)>"
                  },
                  {
                    "line": 133,
                    "text": "كيف تقيم هذه الخدمة؟"
                  },
                  {
                    "line": 134,
                    "text": "قيم تجربتك من (1) ضعيف إلى (5) ممتاز"
                  },
                  {
                    "line": 135,
                    "text": "أخبرنا عن تجربتك في هذه الخدمة"
                  },
                  {
                    "line": 136,
                    "text": "لمزيد من المعلومات، يمكنك مراجعة بيان المشاركة الإلكترونية <https://zatca.gov.sa/ar/e-participation/> و قواعد المشاركة <https://zatca.gov.sa/ar/>"
                  },
                  {
                    "line": 137,
                    "text": "إرسال"
                  },
                  {
                    "line": 138,
                    "text": "[image: add-comment-icon] https://zatca.gov.sa/_layouts/15/ZATCA/Design/images/icons/add-comment-icon.svg"
                  },
                  {
                    "line": 139,
                    "text": "التعليقات والاقتراحات"
                  },
                  {
                    "line": 140,
                    "text": "لأي استفسار أو ملاحظات حول الخدمات أو الصفحة الحالية، يرجى ملء المعلومات المطلوبة."
                  },
                  {
                    "line": 141,
                    "text": "أضف تعليق <javascript:void(0)>"
                  },
                  {
                    "line": 142,
                    "text": "[image: add comment icon] https://zatca.gov.sa/_layouts/15/ZATCA/Design/images/icons/add-comment-icon.svg"
                  },
                  {
                    "line": 143,
                    "text": "[image: close] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/search-button-close.svg"
                  },
                  {
                    "line": 144,
                    "text": "أضف تعليق"
                  },
                  {
                    "line": 145,
                    "text": "* الاسم اكتب اسمك"
                  },
                  {
                    "line": 146,
                    "text": "حقل مطلوب"
                  },
                  {
                    "line": 147,
                    "text": "* البريد الإلكتروني email@mail.com"
                  },
                  {
                    "line": 148,
                    "text": "حقل مطلوب صيغة البريد الإلكتروني غير صحيحة"
                  },
                  {
                    "line": 149,
                    "text": "* التعليق"
                  },
                  {
                    "line": 150,
                    "text": "حقل مطلوب"
                  },
                  {
                    "line": 151,
                    "text": "إلغاء"
                  },
                  {
                    "line": 152,
                    "text": "إرسال"
                  },
                  {
                    "line": 153,
                    "text": "[image: close] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/search-button-close.svg"
                  },
                  {
                    "line": 154,
                    "text": "آخر تحديث: 26 أكتوبر 2026 01:11 م المملكة العربية السعودية"
                  },
                  {
                    "line": 155,
                    "text": "0 من الزوار أعجبهم محتوى الصفحة من أصل 0 مشاركة"
                  },
                  {
                    "line": 156,
                    "text": "هل استفدت من المعلومات المقدمة في هذه الصفحة؟"
                  },
                  {
                    "line": 157,
                    "text": "نعم <javascript:void(0)> لا <javascript:void(0)>"
                  },
                  {
                    "line": 158,
                    "text": "أضف السبب (اختر من خيار واحد إلى خياران)"
                  },
                  {
                    "line": 159,
                    "text": "الرجاء اختيار سببان كحد أعلى"
                  },
                  {
                    "line": 160,
                    "text": "1 وجدت الصفحة مفيدة وواضحة"
                  },
                  {
                    "line": 161,
                    "text": "2 تمكنت من الوصول للمعلومات بسهولة"
                  },
                  {
                    "line": 162,
                    "text": "3 صياغة المحتوى متقن في هذه الصفحة"
                  },
                  {
                    "line": 163,
                    "text": "4 تصفح الصفحة مريح وسهل"
                  },
                  {
                    "line": 164,
                    "text": "9 سبب آخر"
                  },
                  {
                    "line": 165,
                    "text": "5 المحتوى غير مفهوم"
                  },
                  {
                    "line": 166,
                    "text": "6 لم أتمكن من إيجاد المعلومات المراد الحصول عليها"
                  },
                  {
                    "line": 167,
                    "text": "7 واجهتني مشكلة تقنية"
                  },
                  {
                    "line": 168,
                    "text": "8 وجدت صعوبة في القراءة عند تصفح هذه الصفحة"
                  },
                  {
                    "line": 169,
                    "text": "9 سبب آخر"
                  },
                  {
                    "line": 170,
                    "text": "أنا"
                  },
                  {
                    "line": 171,
                    "text": "1ذكر"
                  },
                  {
                    "line": 172,
                    "text": "2أنثى"
                  },
                  {
                    "line": 173,
                    "text": "هذا الحقل مطلوب"
                  },
                  {
                    "line": 174,
                    "text": "شاركنا رأيك..."
                  },
                  {
                    "line": 175,
                    "text": "هذا الحقل مطلوب"
                  },
                  {
                    "line": 176,
                    "text": "لمزيد من المعلومات، يمكنك مراجعة بيان المشاركة الإلكترونية <https://my.gov.sa/ar/content/e-participation#section-1> وقواعد المشاركة"
                  },
                  {
                    "line": 177,
                    "text": "<https://my.gov.sa/ar/content/subscribe#section-1>"
                  },
                  {
                    "line": 178,
                    "text": "إرسال التعليق"
                  },
                  {
                    "line": 179,
                    "text": "إلغاء"
                  },
                  {
                    "line": 180,
                    "text": "وسائل التواصل الاجتماعي"
                  },
                  {
                    "line": 181,
                    "text": "<https://twitter.com/zatca_sa> <https://www.instagram.com/zatca_sa/> <https://www.linkedin.com/company/zatca_sa/> <https://www.youtube.com/zatcasa>"
                  },
                  {
                    "line": 182,
                    "text": "<https://www.snapchat.com/@zatca_sa>"
                  },
                  {
                    "line": 183,
                    "text": "أدوات الوصول"
                  },
                  {
                    "line": 184,
                    "text": "<https://chatbot.zatca.gov.sa/maker/videocall/ar/index_videocall.html>"
                  },
                  {
                    "line": 185,
                    "text": "حمل تطبيقات الجوال"
                  },
                  {
                    "line": 186,
                    "text": "<https://apps.apple.com/sa/app/zatca/id1517289036> <https://play.google.com/store/apps/details?id=com.gazt.egazt>"
                  },
                  {
                    "line": 187,
                    "text": "جميع الحقوق محفوظة 2026 © ZATCA.GOV.SA"
                  },
                  {
                    "line": 188,
                    "text": "تم تطويره وصيانته بواسطة هيئة الزكاة والضريبة والجمارك"
                  },
                  {
                    "line": 189,
                    "text": "آخر تحديث للموقع في"
                  },
                  {
                    "line": 190,
                    "text": "[image: Ai-Logo] https://zatca.gov.sa/_layouts/15/zatca/Design/images/footer/Ai-Logo.svg [image: Vision 2030]"
                  },
                  {
                    "line": 191,
                    "text": "https://zatca.gov.sa/_layouts/15/zatca/Design/images/footer/Saudi-Vision-2030.svg <https://www.vision2030.gov.sa/ar/> [image: هيئة الزكاة والضريبة والجمارك]"
                  },
                  {
                    "line": 192,
                    "text": "https://zatca.gov.sa/_layouts/15/zatca/Design/images/footer/ZATCA-logo.svg"
                  },
                  {
                    "line": 193,
                    "text": "[image: modal-icon] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/modal-icon.svg"
                  },
                  {
                    "line": 194,
                    "text": "[image: close] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/search-button-close.svg"
                  },
                  {
                    "line": 195,
                    "text": "مغادرة الموقع"
                  },
                  {
                    "line": 196,
                    "text": "سيتم توجيهك إلى موقع خارجي غير تابع لهيئة الزكاة والضريبة والجمارك، هل ترغب بالمتابعة؟"
                  },
                  {
                    "line": 197,
                    "text": "إلغاء"
                  },
                  {
                    "line": 198,
                    "text": "المتابعه"
                  },
                  {
                    "line": 199,
                    "text": "[image: cookie-icon] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/cookie-icon.svg"
                  },
                  {
                    "line": 200,
                    "text": "ملفات تعريف الارتباط"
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
    "input_tokens": 16956,
    "output_tokens": 90,
    "total_tokens": 17046,
    "provider_total_tokens": 17046,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 12184,
    "cache_write_input_tokens": 4771
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3560364289987774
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
              "document_id": "SA-VAT-ENTITY",
              "start_line": 201,
              "max_lines": 70
            },
            "name": "read_document",
            "toolUseId": "tooluse_3Pftcl88W68UqZU0jXPwLN",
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
        "inputTokens": 4771,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 12184,
    "cacheReadInputTokens": 12184,
    "cacheWriteInputTokenCount": 4771,
    "cacheWriteInputTokens": 4771,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 17046
  },
  "metrics": {
    "latencyMs": 1560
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
            "document_id": "SA-VAT-ENTITY",
            "start_line": 201,
            "max_lines": 70
          },
          "name": "read_document",
          "toolUseId": "tooluse_3Pftcl88W68UqZU0jXPwLN",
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
          "toolUseId": "tooluse_3Pftcl88W68UqZU0jXPwLN",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-VAT-ENTITY",
                  "title": "التسجيل في ضريبة القيمة المضافة للمنشآت",
                  "url": "https://zatca.gov.sa/ar/eServices/Pages/eServices_001.aspx",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:09:34.892679+00:00",
                  "sha256": "acde152074f95ed085173264061f4300ef7eaa1070d4c46838b26269fb708be7",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    270
                  ]
                },
                "page": 1,
                "total_lines": 270,
                "start_line": 201,
                "end_line": 270,
                "next_line": null,
                "lines": [
                  {
                    "line": 201,
                    "text": "[image: close] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/search-button-close.svg"
                  },
                  {
                    "line": 202,
                    "text": "هذا الموقع يستخدم ملفات تعريف الارتباط الخاصة للتأكد من سهولة الاستخدام وضمان تحسين تجربتك أثناء التصفح. من خلال الاستمرار في تصفح هذا الموقع، فإنك تقر بقبول استخدام ملفات تعريف"
                  },
                  {
                    "line": 203,
                    "text": "الارتباط."
                  },
                  {
                    "line": 204,
                    "text": "سياسة الخصوصية <https://zatca.gov.sa/ar/Pages/PrivacyPolicy.aspx>"
                  },
                  {
                    "line": 205,
                    "text": "قبول"
                  },
                  {
                    "line": 206,
                    "text": "رفض"
                  },
                  {
                    "line": 207,
                    "text": "إدارة ملفات تعريف الارتباط"
                  },
                  {
                    "line": 208,
                    "text": "عند زيارة أي موقع على الويب، قد يخزّن هذا الأخير المعلومات على المستعرض أو يستردها على شكل ملفات تعريف ارتباط على الأغلب. وقد تكون هذه المعلومات عنك أو عن تفضيلاتك أو عن جهازك أو"
                  },
                  {
                    "line": 209,
                    "text": "قد يتم استخدامها ليعمل الموقع كما تتوقع. لا تعرّف المعلومات عنك عادةً مباشرةً، ولكنها قد تمنحك تجربة ويب أكثر تخصيصًا. يمكنك اختيار عدم السماح ببعض أنواع ملفات تعريف الارتباط. انقر"
                  },
                  {
                    "line": 210,
                    "text": "فوق عناوين الفئات المختلفة لمعرفة المزيد وتغيير إعداداتنا الافتراضية. ومع ذلك، يجب أن تعرف أن حظر بعض أنواع ملفات تعريف الارتباط قد يؤثر في تجربتك على الموقع وفي الخدمات التي"
                  },
                  {
                    "line": 211,
                    "text": "يمكننا تقديمها."
                  },
                  {
                    "line": 212,
                    "text": "ملفات تعريف الارتباط هذه ضرورية للغاية (نشطة دائماً)"
                  },
                  {
                    "line": 213,
                    "text": "ملفات تعريف الارتباط الوظيفية"
                  },
                  {
                    "line": 214,
                    "text": "ملفات تعريف الارتباط الخاصة بالأداء"
                  },
                  {
                    "line": 215,
                    "text": "ملفات تعريف الارتباط المستهدفة"
                  },
                  {
                    "line": 216,
                    "text": "تأكيد خياراتي"
                  },
                  {
                    "line": 217,
                    "text": "رفض الكل"
                  },
                  {
                    "line": 218,
                    "text": "شكرًا! تم تسجيل استجابتك بنجاح. إذا كنت ترغب في تعديل الإجابة أو تغييرها، يمكنك الرجوع عبر الضغط على زر تراجع."
                  },
                  {
                    "line": 219,
                    "text": "تراجع"
                  },
                  {
                    "line": 220,
                    "text": "[image: close] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/search-button-close.svg"
                  },
                  {
                    "line": 221,
                    "text": "[image: Back to Home] https://zatca.gov.sa/_layouts/15/zatca/Design/images/ZATCA-logo.png <https://zatca.gov.sa/>"
                  },
                  {
                    "line": 222,
                    "text": "عن الهيئة <https://zatca.gov.sa/ar/AboutUs/Pages/AboutZATCA.aspx>"
                  },
                  {
                    "line": 223,
                    "text": "أعضاء مجلس الإدارة <https://zatca.gov.sa/ar/AboutUs/BoardMembers/Pages/default.aspx>"
                  },
                  {
                    "line": 224,
                    "text": "أعضاء اللجنة الشرعية <https://zatca.gov.sa/ar/AboutUs/ShariaMembers/Pages/default.aspx>"
                  },
                  {
                    "line": 225,
                    "text": "قيادات الهيئة <https://zatca.gov.sa/ar/AboutUs/ZATCALeadership/Pages/default.aspx>"
                  },
                  {
                    "line": 226,
                    "text": "شركاؤنا <https://zatca.gov.sa/ar/AboutUs/OurPartners/Pages/default.aspx>"
                  },
                  {
                    "line": 227,
                    "text": "برامج حديثي التخرج <https://zatca.gov.sa/ar/AboutUs/graduation-programs/Pages/default.aspx>"
                  },
                  {
                    "line": 228,
                    "text": "إحصائيات الهيئة <https://zatca.gov.sa/ar/AboutUs/ZatcaStatistics/Pages/default.aspx>"
                  },
                  {
                    "line": 229,
                    "text": "الخدمات الزكوية والضريبية والجمركيةمحدد حالياً <https://zatca.gov.sa/ar/eServices/Pages/default.aspx>"
                  },
                  {
                    "line": 230,
                    "text": "الأنظمة واللوائح <https://zatca.gov.sa/ar/RulesRegulations/Pages/rules.aspx>"
                  },
                  {
                    "line": 231,
                    "text": "الزكاة والجمارك والأنظمة الضريبية <https://zatca.gov.sa/ar/RulesRegulations/Taxes/Pages/default.aspx>"
                  },
                  {
                    "line": 232,
                    "text": "الاتفاقيات الضريبية والجمركية <https://zatca.gov.sa/ar/RulesRegulations/Agreements/Pages/default.aspx>"
                  },
                  {
                    "line": 233,
                    "text": "بوابة التبادل التلقائي للمعلومات (AEOI) <https://zatca.gov.sa/ar/RulesRegulations/InformationExchange/Pages/default.aspx>"
                  },
                  {
                    "line": 234,
                    "text": "التواصل الإعلامي <https://zatca.gov.sa/ar/MediaCenter/Pages/default.aspx>"
                  },
                  {
                    "line": 235,
                    "text": "الأخبار <https://zatca.gov.sa/ar/MediaCenter/News/Pages/default.aspx>"
                  },
                  {
                    "line": 236,
                    "text": "المنافسات والفرص الاستثمارية <https://zatca.gov.sa/ar/MediaCenter/Elan/Pages/default.aspx>"
                  },
                  {
                    "line": 237,
                    "text": "مجلة الهيئة <https://zatca.gov.sa/ar/MediaCenter/Magazine/Pages/default.aspx>"
                  },
                  {
                    "line": 238,
                    "text": "أحدث الإصدارات <https://zatca.gov.sa/ar/MediaCenter/Publications/Pages/default.aspx>"
                  },
                  {
                    "line": 239,
                    "text": "الفعاليات وورش العمل <https://zatca.gov.sa/ar/MediaCenter/Events/Pages/default.aspx>"
                  },
                  {
                    "line": 240,
                    "text": "مكتبة الوسائط <https://zatca.gov.sa/ar/MediaCenter/MediaLibrary/Pages/default.aspx>"
                  },
                  {
                    "line": 241,
                    "text": "طلب ورشة عمل <https://zatca.gov.sa/ar/MediaCenter/WorkshopRequest/Pages/CreateRequest.aspx>"
                  },
                  {
                    "line": 242,
                    "text": "هوية الهيئة <https://zatca.gov.sa/ar/MediaCenter/AuthorityIdentity/Pages/default.aspx>"
                  },
                  {
                    "line": 243,
                    "text": "النشرة البريدية <https://zatca.gov.sa/ar/MediaCenter/NewsLetters/Pages/SubscribeNewsLetters.aspx>"
                  },
                  {
                    "line": 244,
                    "text": "مركز المعرفة <https://zatca.gov.sa/ar/HelpCenter/Pages/default.aspx>"
                  },
                  {
                    "line": 245,
                    "text": "الأدلة والإرشادات <https://zatca.gov.sa/ar/HelpCenter/guidelines/Pages/default.aspx>"
                  },
                  {
                    "line": 246,
                    "text": "رحلة المستفيد <https://zatca.gov.sa/ar/HelpCenter/CustomerJourney/Pages/default.aspx>"
                  },
                  {
                    "line": 247,
                    "text": "الأسئلة الشائعة <https://zatca.gov.sa/ar/HelpCenter/FAQs/Pages/FAQArchiveEservices.aspx>"
                  },
                  {
                    "line": 248,
                    "text": "الحقيبة التوعوية <https://zatca.gov.sa/ar/HelpCenter/AwarenessToolkit/Pages/default.aspx>"
                  },
                  {
                    "line": 249,
                    "text": "منصة البنود الزكوية <https://zatca.gov.sa/ar/HelpCenter/ZakatItems/Pages/default.aspx>"
                  },
                  {
                    "line": 250,
                    "text": "منصة أسهمت <https://zatca.gov.sa/ar/HelpCenter/ashmt/Pages/default.aspx>"
                  },
                  {
                    "line": 251,
                    "text": "المشغل الاقتصادي السعودي المعتمد <https://zatca.gov.sa/ar/HelpCenter/AEO/Pages/default.aspx>"
                  },
                  {
                    "line": 252,
                    "text": "اسأل زياد (مساعد رقمي) <https://zatca.gov.sa/ar/HelpCenter/digital-assistant/Pages/default.aspx>"
                  },
                  {
                    "line": 253,
                    "text": "أكاديمية هيئة الزكاة والضريبة والجمارك <https://zatca.gov.sa/ar/HelpCenter/Pages/ZatcaAcademy.aspx>"
                  },
                  {
                    "line": 254,
                    "text": "فيديوهات توعوية <https://zatca.gov.sa/ar/HelpCenter/Pages/AwarenessVideos.aspx>"
                  },
                  {
                    "line": 255,
                    "text": "قواعد السوق <https://zatca.gov.sa/ar/HelpCenter/Pages/Standards.aspx>"
                  },
                  {
                    "line": 256,
                    "text": "التقارير السنوية لهيئة الزكاة والضريبة والجمارك <https://zatca.gov.sa/ar/HelpCenter/Pages/Reports.aspx>"
                  },
                  {
                    "line": 257,
                    "text": "دليل الخدمات الإلكترونية <https://zatca.gov.sa/ar/HelpCenter/Pages/E-services-Guideline.aspx>"
                  },
                  {
                    "line": 258,
                    "text": "اتصل بنا <https://zatca.gov.sa/ar/ContactUs/Pages/default.aspx>"
                  },
                  {
                    "line": 259,
                    "text": "الموقع تحت الصيانة <https://zatca.gov.sa/ar/ContactUs/Pages/maintenance.aspx>"
                  },
                  {
                    "line": 260,
                    "text": "الفروع والمنافذ <https://zatca.gov.sa/ar/ContactUs/Pages/contact-branches.aspx>"
                  },
                  {
                    "line": 261,
                    "text": "معلومات التواصل <https://zatca.gov.sa/ar/ContactUs/Pages/contact-info.aspx>"
                  },
                  {
                    "line": 262,
                    "text": "التطبيقات ووسائل التواصل الاجتماعي <https://zatca.gov.sa/ar/ContactUs/Pages/contact-social-media.aspx>"
                  },
                  {
                    "line": 263,
                    "text": "تقديم بلاغ <https://zatca.gov.sa/ar/ContactUs/Pages/contact-report-fraud.aspx>"
                  },
                  {
                    "line": 264,
                    "text": "الفروع والمنافذ <https://zatca.gov.sa/ar/ContactUs/Pages/geo-branches.aspx>"
                  },
                  {
                    "line": 265,
                    "text": "تأكيد استلام الطلب <https://zatca.gov.sa/ar/ContactUs/Pages/Success.aspx>"
                  },
                  {
                    "line": 266,
                    "text": "طلب المعلومات الإضافية <https://zatca.gov.sa/ar/ContactUs/Pages/ProvideAdditionalInfo.aspx>"
                  },
                  {
                    "line": 267,
                    "text": "استقبال بلاغات التهرب الزكوي والضريبي والجمركي <https://zatca.gov.sa/ar/ContactUs/TaxEvasion/Pages/default.aspx>"
                  },
                  {
                    "line": 268,
                    "text": "طلبات المساعدة والدعم <https://zatca.gov.sa/ar/ContactUs/ContactRequests/Pages/default.aspx>"
                  },
                  {
                    "line": 269,
                    "text": "المشاريع المتعلقة بالمخاطر <https://zatca.gov.sa/ar/ContactUs/Pages/ProjectsRisk.aspx>"
                  },
                  {
                    "line": 270,
                    "text": "التسجيل في ضريبة القيمة المضافة للمنشآت"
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
    "input_tokens": 20674,
    "output_tokens": 89,
    "total_tokens": 20763,
    "provider_total_tokens": 20763,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16955,
    "cache_write_input_tokens": 3718
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0515354290000687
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
              "document_id": "SA-VAT-GROUP",
              "max_lines": 120,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_FEdZktcPKyIGHhswHGakiM",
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
        "inputTokens": 3718,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16955,
    "cacheReadInputTokens": 16955,
    "cacheWriteInputTokenCount": 3718,
    "cacheWriteInputTokens": 3718,
    "inputTokens": 1,
    "outputTokens": 89,
    "serverToolUsage": {},
    "totalTokens": 20763
  },
  "metrics": {
    "latencyMs": 1259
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
            "document_id": "SA-VAT-GROUP",
            "max_lines": 120,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_FEdZktcPKyIGHhswHGakiM",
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
          "toolUseId": "tooluse_FEdZktcPKyIGHhswHGakiM",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-VAT-GROUP",
                  "title": "التسجيل في ضريبة القيمة المضافة للمجموعة",
                  "url": "https://zatca.gov.sa/ar/eServices/Pages/eServices_003.aspx",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:09:34.893016+00:00",
                  "sha256": "a66f968c6b146f8cf377d00abeb4e139d831f5a79a84cd6e82dc3192a27e3da6",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    280
                  ]
                },
                "page": 1,
                "total_lines": 280,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "Loading..."
                  },
                  {
                    "line": 2,
                    "text": "موقع حكومي رسمي تابع لحكومة المملكة العربية السعودية"
                  },
                  {
                    "line": 3,
                    "text": "كيف تتحقق؟"
                  },
                  {
                    "line": 4,
                    "text": "روابط المواقع الإلكترونية الرسمية السعودية تنتهي بـ gov.sa"
                  },
                  {
                    "line": 5,
                    "text": "جميع روابط المواقع الرسمية التابعة للجهات الحكومية في المملكة العربية السعودية تنتهي بـ .gov.sa"
                  },
                  {
                    "line": 6,
                    "text": "المواقع الإلكترونية الحكومية تستخدم بروتوكول"
                  },
                  {
                    "line": 7,
                    "text": "المواقع الالكترونية الآمنة في المملكة العربية السعودية تستخدم بروتوكول HTTPS للتشفير."
                  },
                  {
                    "line": 8,
                    "text": "مسجل لدى هيئة الحكومة الرقمية برقم :"
                  },
                  {
                    "line": 9,
                    "text": "20260420956 <https://raqmi.dga.gov.sa/platforms/platforms/f409ac24-8d98-4725-8736-0af491931212/platform-license>"
                  },
                  {
                    "line": 10,
                    "text": "English"
                  },
                  {
                    "line": 11,
                    "text": "اتصل بنا <https://zatca.gov.sa/ar/ContactUs/Pages/default.aspx>"
                  },
                  {
                    "line": 12,
                    "text": "<https://zatca.gov.sa/ar/AboutUs/ZATCAApps/Pages/default.aspx>"
                  },
                  {
                    "line": 13,
                    "text": "الأوامر الصوتية"
                  },
                  {
                    "line": 14,
                    "text": "حجم الخط"
                  },
                  {
                    "line": 15,
                    "text": "الوضع الرمادي"
                  },
                  {
                    "line": 16,
                    "text": "[image: Logo] https://zatca.gov.sa/_layouts/15/zatca/Design/images/ZATCA-logo.svg <https://zatca.gov.sa/ar/Pages/default.aspx>"
                  },
                  {
                    "line": 17,
                    "text": "البحث"
                  },
                  {
                    "line": 18,
                    "text": "تسجيل الدخول <https://zatca.gov.sa/ar/login/Pages/login.aspx>"
                  },
                  {
                    "line": 19,
                    "text": "بحث"
                  },
                  {
                    "line": 20,
                    "text": "بحث"
                  },
                  {
                    "line": 21,
                    "text": "بحث"
                  },
                  {
                    "line": 22,
                    "text": "بحث AI <https://zatca.gov.sa/ar/Pages/search-ai.aspx>"
                  },
                  {
                    "line": 23,
                    "text": "اقتراحات"
                  },
                  {
                    "line": 24,
                    "text": "الزكاة"
                  },
                  {
                    "line": 25,
                    "text": "الجمارك"
                  },
                  {
                    "line": 26,
                    "text": "ضريبة القيمة المضافة"
                  },
                  {
                    "line": 27,
                    "text": "الإقرار الضريبي"
                  },
                  {
                    "line": 28,
                    "text": "التصرفات العقارية"
                  },
                  {
                    "line": 29,
                    "text": "[image] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/old-chevron-left.svg gaztinternet <https://zatca.gov.sa/ar/Pages/default.aspx>"
                  },
                  {
                    "line": 30,
                    "text": "[image] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/old-chevron-left.svg الرئيسية <https://zatca.gov.sa/ar/Pages/default.aspx>"
                  },
                  {
                    "line": 31,
                    "text": "[image] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/old-chevron-left.svg الخدمات الزكوية والضريبية والجمركية <https://zatca.gov.sa/ar/eServices/Pages/default.aspx>"
                  },
                  {
                    "line": 32,
                    "text": "[image] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/old-chevron-left.svg التسجيل في ضريبة القيمة المضافة للمجموعة"
                  },
                  {
                    "line": 33,
                    "text": "[image: share] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/share-icon.svg <javascript:void(0)>"
                  },
                  {
                    "line": 34,
                    "text": "<javascript:void(0)>"
                  },
                  {
                    "line": 35,
                    "text": "<javascript:void(0)>"
                  },
                  {
                    "line": 36,
                    "text": "<javascript:void(0)>"
                  },
                  {
                    "line": 37,
                    "text": "[image: print] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/print-icon.svg <javascript:void(0)>"
                  },
                  {
                    "line": 38,
                    "text": "[image: star] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/star-icon.svg <javascript:void(0)>"
                  },
                  {
                    "line": 39,
                    "text": "التسجيل في ضريبة القيمة المضافة للمجموعة"
                  },
                  {
                    "line": 40,
                    "text": "ابدأ https://login.zatca.gov.sa/irj/portal?ume.logon.locale=ar&login=angular&eTile=1020"
                  },
                  {
                    "line": 41,
                    "text": "ضريبة القيمة المضافة <https://zatca.gov.sa/ar/eServices/Lists/TaxType/DispForm.aspx?ID=3&RootFolder=*>"
                  },
                  {
                    "line": 42,
                    "text": "خدمة إلكترونية تقدمها هيئة الزكاة والضريبة والجمارك دون الحاجة إلى زيارة الفرع؛ لتمكين منشأتين أو أكثر من التسجيل كمجموعة لأغراض ضريبة القيمة المضافة، ومعاملتها كشخص واحد عند"
                  },
                  {
                    "line": 43,
                    "text": "موافقة الهيئة."
                  },
                  {
                    "line": 44,
                    "text": "الخطوات"
                  },
                  {
                    "line": 45,
                    "text": "الشروط"
                  },
                  {
                    "line": 46,
                    "text": "المستندات المطلوبة"
                  },
                  {
                    "line": 47,
                    "text": "https://www.youtube.com/embed/x_j2VFD-14k?si=Zuzg7LnQLyrumHC4"
                  },
                  {
                    "line": 48,
                    "text": "خطوات الخدمة"
                  },
                  {
                    "line": 49,
                    "text": "محتوى الصفحة"
                  },
                  {
                    "line": 50,
                    "text": "​​​​​​​​​​​​​​تسجيل الدخول إلى البوابة الإلكترونية للهيئة"
                  },
                  {
                    "line": 51,
                    "text": "الانتقال إلى الضرائب غير المباشرة"
                  },
                  {
                    "line": 52,
                    "text": "اختيار ضريبة القيمة المضافة"
                  },
                  {
                    "line": 53,
                    "text": "اختيار طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة"
                  },
                  {
                    "line": 54,
                    "text": "ملء الاستمارة وتحميل الوثائق"
                  },
                  {
                    "line": 55,
                    "text": "سيصلك إشعار عن طريق الرسائل النصية والبريد الإلكتروني عند اكتمال الطلب​"
                  },
                  {
                    "line": 56,
                    "text": "ممثل المجموعة:"
                  },
                  {
                    "line": 57,
                    "text": "معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة"
                  },
                  {
                    "line": 58,
                    "text": "تنشأ المجموعة الضريبية اعتبارًا من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة على طلب التسجيل أو أي تاريخ لاحق تحدده"
                  },
                  {
                    "line": 59,
                    "text": "أعضاء المجموعة الآخرين:"
                  },
                  {
                    "line": 60,
                    "text": "رقم التسجيل الضريبي إن وجد"
                  },
                  {
                    "line": 61,
                    "text": "معلومات عمليات المبيعات أو المشتريات التي تنطبق عليها ضريبة القيمة المضافة"
                  },
                  {
                    "line": 62,
                    "text": "دليل الارتباط مع عضوية المجموعة"
                  },
                  {
                    "line": 63,
                    "text": "[image: user-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/user-card-details.svg"
                  },
                  {
                    "line": 64,
                    "text": "الفئة المستهدفة"
                  },
                  {
                    "line": 65,
                    "text": "بإمكان أي شخصين اعتباريين أو أكثر مقيمين في المملكة التسجيل كمجموعة ضريبية حال توافر الشروط النظامية لذلك"
                  },
                  {
                    "line": 66,
                    "text": "[image: clock-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/clock-card-details.svg"
                  },
                  {
                    "line": 67,
                    "text": "مدة تنفيذ الخدمة"
                  },
                  {
                    "line": 68,
                    "text": "3 أيام عمل"
                  },
                  {
                    "line": 69,
                    "text": "[image: money-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons//card-details-icon/money-card-details.svg"
                  },
                  {
                    "line": 70,
                    "text": "تكلفة الخدمة"
                  },
                  {
                    "line": 71,
                    "text": "لا يوجد رسوم"
                  },
                  {
                    "line": 72,
                    "text": "[image: computer-phone-sync] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/computer-phone-sync.svg"
                  },
                  {
                    "line": 73,
                    "text": "قنوات الخدمة"
                  },
                  {
                    "line": 74,
                    "text": "مركز الاتصال"
                  },
                  {
                    "line": 75,
                    "text": "الفرع"
                  },
                  {
                    "line": 76,
                    "text": "الموقع الإلكتروني"
                  },
                  {
                    "line": 77,
                    "text": "تطبيق الهاتف الجوال"
                  },
                  {
                    "line": 78,
                    "text": "مدراء العلاقة"
                  },
                  {
                    "line": 79,
                    "text": "الدردشة المباشرة"
                  },
                  {
                    "line": 80,
                    "text": "تويتر"
                  },
                  {
                    "line": 81,
                    "text": "البريد الإلكتروني"
                  },
                  {
                    "line": 82,
                    "text": "نعم لا لا لا لا نعم لا"
                  },
                  {
                    "line": 83,
                    "text": "[image: money-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/global-card-details.svg"
                  },
                  {
                    "line": 84,
                    "text": "لغات تقديم الخدمة"
                  },
                  {
                    "line": 85,
                    "text": "العربية"
                  },
                  {
                    "line": 86,
                    "text": "[image: calendar-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/calendar-card-details.svg"
                  },
                  {
                    "line": 87,
                    "text": "تاريخ إصدار الخدمة"
                  },
                  {
                    "line": 88,
                    "text": "|"
                  },
                  {
                    "line": 89,
                    "text": "10-08-1440 | 15-04-2019"
                  },
                  {
                    "line": 90,
                    "text": "[image: mail-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/mail-card-details.svg"
                  },
                  {
                    "line": 91,
                    "text": "توفر رسائل نصية"
                  },
                  {
                    "line": 92,
                    "text": "نعم"
                  },
                  {
                    "line": 93,
                    "text": "متوفر غير متوفر"
                  },
                  {
                    "line": 94,
                    "text": "قنوات السداد"
                  },
                  {
                    "line": 95,
                    "text": "لا لا لا"
                  },
                  {
                    "line": 96,
                    "text": "مجانية [image: sadad] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/sadad.svg [image: mada]"
                  },
                  {
                    "line": 97,
                    "text": "https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/mada.svg [image: mada]"
                  },
                  {
                    "line": 98,
                    "text": "https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/visa.svg"
                  },
                  {
                    "line": 99,
                    "text": "الأسئلة الشائعة"
                  },
                  {
                    "line": 100,
                    "text": "3"
                  },
                  {
                    "line": 101,
                    "text": "الأسئلة الشائعة [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg"
                  },
                  {
                    "line": 102,
                    "text": "<https://zatca.gov.sa/ar/HelpCenter/FAQs/Pages/FAQArchiveEservices.aspx>"
                  },
                  {
                    "line": 103,
                    "text": "[image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/call-card-details.svg"
                  },
                  {
                    "line": 104,
                    "text": "الهاتف"
                  },
                  {
                    "line": 105,
                    "text": "19993 [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg <tel:19993>"
                  },
                  {
                    "line": 106,
                    "text": "[image: mail-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/mail-card-details.svg"
                  },
                  {
                    "line": 107,
                    "text": "البريد الإلكتروني"
                  },
                  {
                    "line": 108,
                    "text": "info@zatca.gov.sa [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg"
                  },
                  {
                    "line": 109,
                    "text": "<mailto:info@zatca.gov.sa>"
                  },
                  {
                    "line": 110,
                    "text": "[image: mail-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/new-twitter.svg"
                  },
                  {
                    "line": 111,
                    "text": "الاتصال عبر X"
                  },
                  {
                    "line": 112,
                    "text": "@Zatca_care [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg"
                  },
                  {
                    "line": 113,
                    "text": "<https://twitter.com/zatca_care>"
                  },
                  {
                    "line": 114,
                    "text": "تحميل دليل الخدمة <https://zatca.gov.sa/ar/AboutUs/Pages/ZATCA-SLA.aspx>"
                  },
                  {
                    "line": 115,
                    "text": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/%D8%AA%D8%B3%D8%AC%D9%8A%D9%84%20%D9%85%D8%AC%D9%85%D9%88%D8%B9%D8%A9%20VAT.pdf"
                  },
                  {
                    "line": 116,
                    "text": "الموارد المفيدة"
                  },
                  {
                    "line": 117,
                    "text": "اتفاقيات مستوى الخدمة (SLA) [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg"
                  },
                  {
                    "line": 118,
                    "text": "<https://zatca.gov.sa/ar/AboutUs/Pages/ZATCA-SLA.aspx>"
                  },
                  {
                    "line": 119,
                    "text": "تطبيقات ذات صلة"
                  },
                  {
                    "line": 120,
                    "text": "[image: android] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/google-play.svg <https://play.google.com/store/apps/details?id=com.gazt.egazt> [image: apple]"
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
  "number": 6,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 25181,
    "output_tokens": 89,
    "total_tokens": 25270,
    "provider_total_tokens": 25270,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20673,
    "cache_write_input_tokens": 4507
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0718336799982353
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
              "document_id": "SA-VAT-GROUP",
              "max_lines": 80,
              "start_line": 121
            },
            "name": "read_document",
            "toolUseId": "tooluse_pZiSMToigyeJUn2Ji6BEG2",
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
        "inputTokens": 4507,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20673,
    "cacheReadInputTokens": 20673,
    "cacheWriteInputTokenCount": 4507,
    "cacheWriteInputTokens": 4507,
    "inputTokens": 1,
    "outputTokens": 89,
    "serverToolUsage": {},
    "totalTokens": 25270
  },
  "metrics": {
    "latencyMs": 1316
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
            "document_id": "SA-VAT-GROUP",
            "max_lines": 80,
            "start_line": 121
          },
          "name": "read_document",
          "toolUseId": "tooluse_pZiSMToigyeJUn2Ji6BEG2",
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
          "toolUseId": "tooluse_pZiSMToigyeJUn2Ji6BEG2",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-VAT-GROUP",
                  "title": "التسجيل في ضريبة القيمة المضافة للمجموعة",
                  "url": "https://zatca.gov.sa/ar/eServices/Pages/eServices_003.aspx",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:09:34.893016+00:00",
                  "sha256": "a66f968c6b146f8cf377d00abeb4e139d831f5a79a84cd6e82dc3192a27e3da6",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    280
                  ]
                },
                "page": 1,
                "total_lines": 280,
                "start_line": 121,
                "end_line": 200,
                "next_line": 201,
                "lines": [
                  {
                    "line": 121,
                    "text": "https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/app-store.svg <https://apps.apple.com/sa/app/zatca/id1517289036>"
                  },
                  {
                    "line": 122,
                    "text": "خدمات ذات صلة"
                  },
                  {
                    "line": 123,
                    "text": "تسجيل وسطاء الشحن"
                  },
                  {
                    "line": 124,
                    "text": "خدمة إلكترونية تتيح للمستخدم تسجيل وسيط الشحن والحصول على رقم وسيط الشحن واسم للمستخدم يخوله من الدخول إلى خدمة طلب إضافة مفوضين لوسطاء الشحن."
                  },
                  {
                    "line": 125,
                    "text": "[image: arrow] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/arrow-right.svg <https://zatca.gov.sa/ar/eServices/Pages/eServices-085.aspx>"
                  },
                  {
                    "line": 126,
                    "text": "التحقق من شهادة الإقامة الضريبية"
                  },
                  {
                    "line": 127,
                    "text": "خدمة إلكترونية تتيح للمؤسسات والشركات والجهات الحكومية التأكد من صحة شهادة الإقامة الضريبية."
                  },
                  {
                    "line": 128,
                    "text": "[image: arrow] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/arrow-right.svg <https://zatca.gov.sa/ar/eServices/Pages/eServices-305.aspx>"
                  },
                  {
                    "line": 129,
                    "text": "تطبيق ضريبة القيمة المضافة لهامش الربح للسيارات المستعملة"
                  },
                  {
                    "line": 130,
                    "text": "خدمة إلكترونية، تتيح للمرخص لهم بمزاولة تجارة السيارات المستعملة، تقديم طلب للهيئة لتطبيق ضريبة القيمة المضافة على هامش الربح فقط للسيارات المستعملة، وذلك وفقًا لمتطلبات الخدمة."
                  },
                  {
                    "line": 131,
                    "text": "[image: arrow] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/arrow-right.svg <https://zatca.gov.sa/ar/eServices/Pages/eServices-090.aspx>"
                  },
                  {
                    "line": 132,
                    "text": "شهادة الإقامة الضريبية والاستقطاع"
                  },
                  {
                    "line": 133,
                    "text": "خدمة إلكترونية توفر إصدار شهادات الإقامة الضريبية وشهادة استقطاع وفق نظام ضريبة الدخل السعودي أو اتفاقيات لتجنب الازدواج الضريبي كما تتيح هذه الخدمة الاستفسار عن حالة إصدار الشهادة"
                  },
                  {
                    "line": 134,
                    "text": "ونتيجة الطلب."
                  },
                  {
                    "line": 135,
                    "text": "[image: arrow] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/arrow-right.svg <https://zatca.gov.sa/ar/eServices/Pages/eServices-303.aspx>"
                  },
                  {
                    "line": 136,
                    "text": "تم تقييم هذه الخدمة بمتوسط"
                  },
                  {
                    "line": 137,
                    "text": "تقييم: ()"
                  },
                  {
                    "line": 138,
                    "text": "قيم هذه الخدمة <javascript:void(0);>"
                  },
                  {
                    "line": 139,
                    "text": "شكراً لتقييمكم"
                  },
                  {
                    "line": 140,
                    "text": "أخبرنا عن رأيك في هذه الخدمة"
                  },
                  {
                    "line": 141,
                    "text": "يرجى عدم تضمين معلومات شخصية أو مالية, سيتم ارسال تعليقك وتسجيله لغرض تحسين الخدمات"
                  },
                  {
                    "line": 142,
                    "text": "إغلاق <javascript:void(0)>"
                  },
                  {
                    "line": 143,
                    "text": "كيف تقيم هذه الخدمة؟"
                  },
                  {
                    "line": 144,
                    "text": "قيم تجربتك من (1) ضعيف إلى (5) ممتاز"
                  },
                  {
                    "line": 145,
                    "text": "أخبرنا عن تجربتك في هذه الخدمة"
                  },
                  {
                    "line": 146,
                    "text": "لمزيد من المعلومات، يمكنك مراجعة بيان المشاركة الإلكترونية <https://zatca.gov.sa/ar/e-participation/> و قواعد المشاركة <https://zatca.gov.sa/ar/>"
                  },
                  {
                    "line": 147,
                    "text": "إرسال"
                  },
                  {
                    "line": 148,
                    "text": "[image: add-comment-icon] https://zatca.gov.sa/_layouts/15/ZATCA/Design/images/icons/add-comment-icon.svg"
                  },
                  {
                    "line": 149,
                    "text": "التعليقات والاقتراحات"
                  },
                  {
                    "line": 150,
                    "text": "لأي استفسار أو ملاحظات حول الخدمات أو الصفحة الحالية، يرجى ملء المعلومات المطلوبة."
                  },
                  {
                    "line": 151,
                    "text": "أضف تعليق <javascript:void(0)>"
                  },
                  {
                    "line": 152,
                    "text": "[image: add comment icon] https://zatca.gov.sa/_layouts/15/ZATCA/Design/images/icons/add-comment-icon.svg"
                  },
                  {
                    "line": 153,
                    "text": "[image: close] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/search-button-close.svg"
                  },
                  {
                    "line": 154,
                    "text": "أضف تعليق"
                  },
                  {
                    "line": 155,
                    "text": "* الاسم اكتب اسمك"
                  },
                  {
                    "line": 156,
                    "text": "حقل مطلوب"
                  },
                  {
                    "line": 157,
                    "text": "* البريد الإلكتروني email@mail.com"
                  },
                  {
                    "line": 158,
                    "text": "حقل مطلوب صيغة البريد الإلكتروني غير صحيحة"
                  },
                  {
                    "line": 159,
                    "text": "* التعليق"
                  },
                  {
                    "line": 160,
                    "text": "حقل مطلوب"
                  },
                  {
                    "line": 161,
                    "text": "إلغاء"
                  },
                  {
                    "line": 162,
                    "text": "إرسال"
                  },
                  {
                    "line": 163,
                    "text": "[image: close] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/search-button-close.svg"
                  },
                  {
                    "line": 164,
                    "text": "آخر تحديث: 26 أكتوبر 2026 01:34 م المملكة العربية السعودية"
                  },
                  {
                    "line": 165,
                    "text": "0 من الزوار أعجبهم محتوى الصفحة من أصل 0 مشاركة"
                  },
                  {
                    "line": 166,
                    "text": "هل استفدت من المعلومات المقدمة في هذه الصفحة؟"
                  },
                  {
                    "line": 167,
                    "text": "نعم <javascript:void(0)> لا <javascript:void(0)>"
                  },
                  {
                    "line": 168,
                    "text": "أضف السبب (اختر من خيار واحد إلى خياران)"
                  },
                  {
                    "line": 169,
                    "text": "الرجاء اختيار سببان كحد أعلى"
                  },
                  {
                    "line": 170,
                    "text": "1 وجدت الصفحة مفيدة وواضحة"
                  },
                  {
                    "line": 171,
                    "text": "2 تمكنت من الوصول للمعلومات بسهولة"
                  },
                  {
                    "line": 172,
                    "text": "3 صياغة المحتوى متقن في هذه الصفحة"
                  },
                  {
                    "line": 173,
                    "text": "4 تصفح الصفحة مريح وسهل"
                  },
                  {
                    "line": 174,
                    "text": "9 سبب آخر"
                  },
                  {
                    "line": 175,
                    "text": "5 المحتوى غير مفهوم"
                  },
                  {
                    "line": 176,
                    "text": "6 لم أتمكن من إيجاد المعلومات المراد الحصول عليها"
                  },
                  {
                    "line": 177,
                    "text": "7 واجهتني مشكلة تقنية"
                  },
                  {
                    "line": 178,
                    "text": "8 وجدت صعوبة في القراءة عند تصفح هذه الصفحة"
                  },
                  {
                    "line": 179,
                    "text": "9 سبب آخر"
                  },
                  {
                    "line": 180,
                    "text": "أنا"
                  },
                  {
                    "line": 181,
                    "text": "1ذكر"
                  },
                  {
                    "line": 182,
                    "text": "2أنثى"
                  },
                  {
                    "line": 183,
                    "text": "هذا الحقل مطلوب"
                  },
                  {
                    "line": 184,
                    "text": "شاركنا رأيك..."
                  },
                  {
                    "line": 185,
                    "text": "هذا الحقل مطلوب"
                  },
                  {
                    "line": 186,
                    "text": "لمزيد من المعلومات، يمكنك مراجعة بيان المشاركة الإلكترونية <https://my.gov.sa/ar/content/e-participation#section-1> وقواعد المشاركة"
                  },
                  {
                    "line": 187,
                    "text": "<https://my.gov.sa/ar/content/subscribe#section-1>"
                  },
                  {
                    "line": 188,
                    "text": "إرسال التعليق"
                  },
                  {
                    "line": 189,
                    "text": "إلغاء"
                  },
                  {
                    "line": 190,
                    "text": "وسائل التواصل الاجتماعي"
                  },
                  {
                    "line": 191,
                    "text": "<https://twitter.com/zatca_sa> <https://www.instagram.com/zatca_sa/> <https://www.linkedin.com/company/zatca_sa/> <https://www.youtube.com/zatcasa>"
                  },
                  {
                    "line": 192,
                    "text": "<https://www.snapchat.com/@zatca_sa>"
                  },
                  {
                    "line": 193,
                    "text": "أدوات الوصول"
                  },
                  {
                    "line": 194,
                    "text": "<https://chatbot.zatca.gov.sa/maker/videocall/ar/index_videocall.html>"
                  },
                  {
                    "line": 195,
                    "text": "حمل تطبيقات الجوال"
                  },
                  {
                    "line": 196,
                    "text": "<https://apps.apple.com/sa/app/zatca/id1517289036> <https://play.google.com/store/apps/details?id=com.gazt.egazt>"
                  },
                  {
                    "line": 197,
                    "text": "جميع الحقوق محفوظة 2026 © ZATCA.GOV.SA"
                  },
                  {
                    "line": 198,
                    "text": "تم تطويره وصيانته بواسطة هيئة الزكاة والضريبة والجمارك"
                  },
                  {
                    "line": 199,
                    "text": "آخر تحديث للموقع في"
                  },
                  {
                    "line": 200,
                    "text": "[image: Ai-Logo] https://zatca.gov.sa/_layouts/15/zatca/Design/images/footer/Ai-Logo.svg [image: Vision 2030]"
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
  "number": 7,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 28425,
    "output_tokens": 90,
    "total_tokens": 28515,
    "provider_total_tokens": 28515,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25180,
    "cache_write_input_tokens": 3244
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.2366423109997413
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
              "document_id": "SA-VAT-VERIFY",
              "max_lines": 120,
              "start_line": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_gqCciOLtH0QaXaAvxzXvSQ",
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
        "inputTokens": 3244,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25180,
    "cacheReadInputTokens": 25180,
    "cacheWriteInputTokenCount": 3244,
    "cacheWriteInputTokens": 3244,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 28515
  },
  "metrics": {
    "latencyMs": 1340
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
            "document_id": "SA-VAT-VERIFY",
            "max_lines": 120,
            "start_line": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_gqCciOLtH0QaXaAvxzXvSQ",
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
          "toolUseId": "tooluse_gqCciOLtH0QaXaAvxzXvSQ",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-VAT-VERIFY",
                  "title": "التحقق من التسجيل في ضريبة القيمة المضافة",
                  "url": "https://zatca.gov.sa/ar/eServices/Pages/eServices_007.aspx",
                  "media_type": "text/html",
                  "captured_at_utc": "2026-11-07T14:10:25.071399+00:00",
                  "sha256": "38076c072125c5906f1801f95d743b743164ebd9402127e2267ec923270fdaed",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 1,
                  "page_line_counts": [
                    268
                  ]
                },
                "page": 1,
                "total_lines": 268,
                "start_line": 1,
                "end_line": 120,
                "next_line": 121,
                "lines": [
                  {
                    "line": 1,
                    "text": "Loading..."
                  },
                  {
                    "line": 2,
                    "text": "موقع حكومي رسمي تابع لحكومة المملكة العربية السعودية"
                  },
                  {
                    "line": 3,
                    "text": "كيف تتحقق؟"
                  },
                  {
                    "line": 4,
                    "text": "روابط المواقع الإلكترونية الرسمية السعودية تنتهي بـ gov.sa"
                  },
                  {
                    "line": 5,
                    "text": "جميع روابط المواقع الرسمية التابعة للجهات الحكومية في المملكة العربية السعودية تنتهي بـ .gov.sa"
                  },
                  {
                    "line": 6,
                    "text": "المواقع الإلكترونية الحكومية تستخدم بروتوكول"
                  },
                  {
                    "line": 7,
                    "text": "المواقع الالكترونية الآمنة في المملكة العربية السعودية تستخدم بروتوكول HTTPS للتشفير."
                  },
                  {
                    "line": 8,
                    "text": "مسجل لدى هيئة الحكومة الرقمية برقم :"
                  },
                  {
                    "line": 9,
                    "text": "20260420956 <https://raqmi.dga.gov.sa/platforms/platforms/f409ac24-8d98-4725-8736-0af491931212/platform-license>"
                  },
                  {
                    "line": 10,
                    "text": "English"
                  },
                  {
                    "line": 11,
                    "text": "اتصل بنا <https://zatca.gov.sa/ar/ContactUs/Pages/default.aspx>"
                  },
                  {
                    "line": 12,
                    "text": "<https://zatca.gov.sa/ar/AboutUs/ZATCAApps/Pages/default.aspx>"
                  },
                  {
                    "line": 13,
                    "text": "الأوامر الصوتية"
                  },
                  {
                    "line": 14,
                    "text": "حجم الخط"
                  },
                  {
                    "line": 15,
                    "text": "الوضع الرمادي"
                  },
                  {
                    "line": 16,
                    "text": "[image: Logo] https://zatca.gov.sa/_layouts/15/zatca/Design/images/ZATCA-logo.svg <https://zatca.gov.sa/ar/Pages/default.aspx>"
                  },
                  {
                    "line": 17,
                    "text": "البحث"
                  },
                  {
                    "line": 18,
                    "text": "تسجيل الدخول <https://zatca.gov.sa/ar/login/Pages/login.aspx>"
                  },
                  {
                    "line": 19,
                    "text": "بحث"
                  },
                  {
                    "line": 20,
                    "text": "بحث"
                  },
                  {
                    "line": 21,
                    "text": "بحث"
                  },
                  {
                    "line": 22,
                    "text": "بحث AI <https://zatca.gov.sa/ar/Pages/search-ai.aspx>"
                  },
                  {
                    "line": 23,
                    "text": "اقتراحات"
                  },
                  {
                    "line": 24,
                    "text": "الزكاة"
                  },
                  {
                    "line": 25,
                    "text": "الجمارك"
                  },
                  {
                    "line": 26,
                    "text": "ضريبة القيمة المضافة"
                  },
                  {
                    "line": 27,
                    "text": "الإقرار الضريبي"
                  },
                  {
                    "line": 28,
                    "text": "التصرفات العقارية"
                  },
                  {
                    "line": 29,
                    "text": "[image] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/old-chevron-left.svg gaztinternet <https://zatca.gov.sa/ar/Pages/default.aspx>"
                  },
                  {
                    "line": 30,
                    "text": "[image] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/old-chevron-left.svg الرئيسية <https://zatca.gov.sa/ar/Pages/default.aspx>"
                  },
                  {
                    "line": 31,
                    "text": "[image] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/old-chevron-left.svg الخدمات الزكوية والضريبية والجمركية <https://zatca.gov.sa/ar/eServices/Pages/default.aspx>"
                  },
                  {
                    "line": 32,
                    "text": "[image] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/old-chevron-left.svg التحقق من التسجيل في ضريبة القيمة المضافة"
                  },
                  {
                    "line": 33,
                    "text": "[image: share] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/share-icon.svg <javascript:void(0)>"
                  },
                  {
                    "line": 34,
                    "text": "<javascript:void(0)>"
                  },
                  {
                    "line": 35,
                    "text": "<javascript:void(0)>"
                  },
                  {
                    "line": 36,
                    "text": "<javascript:void(0)>"
                  },
                  {
                    "line": 37,
                    "text": "[image: print] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/print-icon.svg <javascript:void(0)>"
                  },
                  {
                    "line": 38,
                    "text": "[image: star] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/star-icon.svg <javascript:void(0)>"
                  },
                  {
                    "line": 39,
                    "text": "التحقق من التسجيل في ضريبة القيمة المضافة"
                  },
                  {
                    "line": 40,
                    "text": "ابدأ /ar/eServices/Pages/TaxpayerLookup.aspx"
                  },
                  {
                    "line": 41,
                    "text": "ضريبة القيمة المضافة <https://zatca.gov.sa/ar/eServices/Lists/TaxType/DispForm.aspx?ID=3&RootFolder=*>"
                  },
                  {
                    "line": 42,
                    "text": "خدمة إلكترونية تقدمها هيئة الزكاة والضريبة والجمارك بحيث تتيح لك التحقق من تسجيل المنشأة في ضريبة القيمة المضافة، دون الحاجة إلى زيارة الفرع."
                  },
                  {
                    "line": 43,
                    "text": "الخطوات"
                  },
                  {
                    "line": 44,
                    "text": "الشروط"
                  },
                  {
                    "line": 45,
                    "text": "المستندات المطلوبة"
                  },
                  {
                    "line": 46,
                    "text": "https://www.youtube.com/embed/boXpU2tfS5M?si=am3LjOqrvZR0XNiN"
                  },
                  {
                    "line": 47,
                    "text": "خطوات الخدمة"
                  },
                  {
                    "line": 48,
                    "text": "محتوى الصفحة"
                  },
                  {
                    "line": 49,
                    "text": "​​​​​​​​​الدخول إلى رابط الخدمة"
                  },
                  {
                    "line": 50,
                    "text": "إدخال معطيات البحث للتأكد من التسجيل واختيار \"إرسال\""
                  },
                  {
                    "line": 51,
                    "text": "ستظهر على الشاشة حالة التسجيل في ضريبة القيمة المضافة للمنشأة ​​"
                  },
                  {
                    "line": 52,
                    "text": "توفر أحد الأرقام الآتية:"
                  },
                  {
                    "line": 53,
                    "text": "الرقم الضريبي"
                  },
                  {
                    "line": 54,
                    "text": "رقم السجل التجاري"
                  },
                  {
                    "line": 55,
                    "text": "رقم شهادة ضريبة القيمة المضافة"
                  },
                  {
                    "line": 56,
                    "text": "[image: user-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/user-card-details.svg"
                  },
                  {
                    "line": 57,
                    "text": "الفئة المستهدفة"
                  },
                  {
                    "line": 58,
                    "text": "متاحة للمكلَّفين والجمهور"
                  },
                  {
                    "line": 59,
                    "text": "[image: clock-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/clock-card-details.svg"
                  },
                  {
                    "line": 60,
                    "text": "مدة تنفيذ الخدمة"
                  },
                  {
                    "line": 61,
                    "text": "[image: money-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons//card-details-icon/money-card-details.svg"
                  },
                  {
                    "line": 62,
                    "text": "تكلفة الخدمة"
                  },
                  {
                    "line": 63,
                    "text": "[image: computer-phone-sync] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/computer-phone-sync.svg"
                  },
                  {
                    "line": 64,
                    "text": "قنوات الخدمة"
                  },
                  {
                    "line": 65,
                    "text": "مركز الاتصال"
                  },
                  {
                    "line": 66,
                    "text": "الفرع"
                  },
                  {
                    "line": 67,
                    "text": "الموقع الإلكتروني"
                  },
                  {
                    "line": 68,
                    "text": "تطبيق الهاتف الجوال"
                  },
                  {
                    "line": 69,
                    "text": "مدراء العلاقة"
                  },
                  {
                    "line": 70,
                    "text": "الدردشة المباشرة"
                  },
                  {
                    "line": 71,
                    "text": "تويتر"
                  },
                  {
                    "line": 72,
                    "text": "البريد الإلكتروني"
                  },
                  {
                    "line": 73,
                    "text": "نعم لا لا لا لا نعم لا"
                  },
                  {
                    "line": 74,
                    "text": "[image: money-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/global-card-details.svg"
                  },
                  {
                    "line": 75,
                    "text": "لغات تقديم الخدمة"
                  },
                  {
                    "line": 76,
                    "text": "[image: calendar-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/calendar-card-details.svg"
                  },
                  {
                    "line": 77,
                    "text": "تاريخ إصدار الخدمة"
                  },
                  {
                    "line": 78,
                    "text": "|"
                  },
                  {
                    "line": 79,
                    "text": "10-08-1440 | 15-04-2019"
                  },
                  {
                    "line": 80,
                    "text": "[image: mail-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/mail-card-details.svg"
                  },
                  {
                    "line": 81,
                    "text": "توفر رسائل نصية"
                  },
                  {
                    "line": 82,
                    "text": "لا"
                  },
                  {
                    "line": 83,
                    "text": "متوفر غير متوفر"
                  },
                  {
                    "line": 84,
                    "text": "قنوات السداد"
                  },
                  {
                    "line": 85,
                    "text": "لا لا لا"
                  },
                  {
                    "line": 86,
                    "text": "مجانية [image: sadad] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/sadad.svg [image: mada]"
                  },
                  {
                    "line": 87,
                    "text": "https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/mada.svg [image: mada]"
                  },
                  {
                    "line": 88,
                    "text": "https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/visa.svg"
                  },
                  {
                    "line": 89,
                    "text": "الأسئلة الشائعة"
                  },
                  {
                    "line": 90,
                    "text": "3"
                  },
                  {
                    "line": 91,
                    "text": "الأسئلة الشائعة [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg"
                  },
                  {
                    "line": 92,
                    "text": "<https://zatca.gov.sa/ar/HelpCenter/FAQs/Pages/FAQArchiveEservices.aspx>"
                  },
                  {
                    "line": 93,
                    "text": "[image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/call-card-details.svg"
                  },
                  {
                    "line": 94,
                    "text": "الهاتف"
                  },
                  {
                    "line": 95,
                    "text": "19993 [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg <tel:19993>"
                  },
                  {
                    "line": 96,
                    "text": "[image: mail-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/mail-card-details.svg"
                  },
                  {
                    "line": 97,
                    "text": "البريد الإلكتروني"
                  },
                  {
                    "line": 98,
                    "text": "info@zatca.gov.sa [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg"
                  },
                  {
                    "line": 99,
                    "text": "<mailto:info@zatca.gov.sa>"
                  },
                  {
                    "line": 100,
                    "text": "[image: mail-card-details] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/card-details-icon/new-twitter.svg"
                  },
                  {
                    "line": 101,
                    "text": "الاتصال عبر X"
                  },
                  {
                    "line": 102,
                    "text": "@Zatca_care [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg"
                  },
                  {
                    "line": 103,
                    "text": "<https://twitter.com/zatca_care>"
                  },
                  {
                    "line": 104,
                    "text": "تحميل دليل الخدمة <https://zatca.gov.sa/ar/AboutUs/Pages/ZATCA-SLA.aspx> /ar/eServices/UserManual/Pages/UserManual-007.aspx"
                  },
                  {
                    "line": 105,
                    "text": "الموارد المفيدة"
                  },
                  {
                    "line": 106,
                    "text": "اتفاقيات مستوى الخدمة (SLA) [image: link] https://zatca.gov.sa/ar/eServices/Pages/_layouts/15/zatca/Design/images/icons/card-details-icon/link-square-card-details.svg"
                  },
                  {
                    "line": 107,
                    "text": "<https://zatca.gov.sa/ar/AboutUs/Pages/ZATCA-SLA.aspx>"
                  },
                  {
                    "line": 108,
                    "text": "تطبيقات ذات صلة"
                  },
                  {
                    "line": 109,
                    "text": "[image: android] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/google-play.svg <https://play.google.com/store/apps/details?id=com.gazt.egazt> [image: apple]"
                  },
                  {
                    "line": 110,
                    "text": "https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/app-store.svg <https://apps.apple.com/sa/app/zatca/id1517289036>"
                  },
                  {
                    "line": 111,
                    "text": "خدمات ذات صلة"
                  },
                  {
                    "line": 112,
                    "text": "التحقق من شهادة الإقامة الضريبية"
                  },
                  {
                    "line": 113,
                    "text": "خدمة إلكترونية تتيح للمؤسسات والشركات والجهات الحكومية التأكد من صحة شهادة الإقامة الضريبية."
                  },
                  {
                    "line": 114,
                    "text": "[image: arrow] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/arrow-right.svg <https://zatca.gov.sa/ar/eServices/Pages/eServices-305.aspx>"
                  },
                  {
                    "line": 115,
                    "text": "تطبيق ضريبة القيمة المضافة لهامش الربح للسيارات المستعملة"
                  },
                  {
                    "line": 116,
                    "text": "خدمة إلكترونية، تتيح للمرخص لهم بمزاولة تجارة السيارات المستعملة، تقديم طلب للهيئة لتطبيق ضريبة القيمة المضافة على هامش الربح فقط للسيارات المستعملة، وذلك وفقًا لمتطلبات الخدمة."
                  },
                  {
                    "line": 117,
                    "text": "[image: arrow] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/arrow-right.svg <https://zatca.gov.sa/ar/eServices/Pages/eServices-090.aspx>"
                  },
                  {
                    "line": 118,
                    "text": "التحقق من شهادة الاستقطاع"
                  },
                  {
                    "line": 119,
                    "text": "خدمة إلكترونية تتيح للمؤسسات والشركات والجهات الحكومية التأكد من صحة شهادة الاستقطاع."
                  },
                  {
                    "line": 120,
                    "text": "[image: arrow] https://zatca.gov.sa/_layouts/15/zatca/Design/images/icons/arrow-right.svg <https://zatca.gov.sa/ar/eServices/Pages/eServices-304.aspx>"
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
  "number": 8,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 32991,
    "output_tokens": 5264,
    "total_tokens": 38255,
    "provider_total_tokens": 38255,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28424,
    "cache_write_input_tokens": 4566
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 43.273371421000775
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لقد جمعت جميع البيانات اللازمة من الوثائق الثلاث. الآن سأحضّر ملفَي `result.json` و`review.md` وأحفظهما معاً."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "vat-registration-package-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"scope\": \"entity\",\n\n  \"minimum_group_entities\": 2,\n\n  \"group_creation_requires_approval\": true,\n\n  \"group_effective_month_offset\": 1,\n\n  \"later_authority_date_possible\": true,\n\n  \"requirements\": {\n    \"entity_registration\": [\n      \"وصول الإيرادات السنوية لحد التسجيل الإلزامي أو الاختياري\",\n      \"ممارسة نشاط اقتصادي خاضع لضريبة القيمة المضافة\",\n      \"تعبئة نموذج التسجيل عبر البوابة الإلكترونية للهيئة بعد تسجيل الدخول إلى حساب المستفيد\",\n      \"لا حاجة لزيارة الفرع — الخدمة إلكترونية بالكامل\"\n    ],\n    \"group_registration\": [\n      \"منشأتان اعتباريتان أو أكثر مقيمتان في المملكة\",\n      \"توافر الشروط النظامية للتسجيل الجماعي\",\n      \"يقدّم طلب التسجيل ممثل المجموعة عبر البوابة الإلكترونية للهيئة\",\n      \"يُرفق الممثل: معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة\",\n      \"يُرفق كل عضو آخر: رقم التسجيل الضريبي إن وجد، ومعلومات عمليات المبيعات أو المشتريات الخاضعة للضريبة، ودليل الارتباط مع عضوية المجموعة\",\n      \"تُعامَل المجموعة بعد الموافقة كشخص واحد لأغراض ضريبة القيمة المضافة\",\n      \"لا رسوم على الخدمة — مدة تنفيذ 3 أيام عمل\"\n    ],\n    \"entity_vs_group_key_differences\": [\n      \"تسجيل المنشأة: طرف واحد — تسجيل المجموعة: طرفان أو أكثر\",\n      \"تسجيل المنشأة: لا يشترط موافقة مستقلة بعد تعبئة النموذج — تسجيل المجموعة: يشترط موافقة الهيئة صراحةً قبل أن تنشأ المجموعة\",\n      \"تسجيل المنشأة: يُصدر رقم حساب ضريبة القيمة المضافة مباشرةً — تسجيل المجموعة: لا تنشأ إلا من اليوم الأول للشهر التالي لتاريخ الموافقة أو تاريخ لاحق تحدده الهيئة\",\n      \"تسجيل المنشأة: مدة تنفيذ غير محددة في الصفحة — تسجيل المجموعة: 3 أيام عمل\",\n      \"تسجيل المنشأة: الخدمة بالعربية والإنجليزية — تسجيل المجموعة: الخدمة بالعربية فقط\"\n    ]\n  },\n\n  \"verification\": {\n    \"is_registration_action\": false,\n    \"one_identifier_suffices\": true,\n    \"available_to_public\": true,\n    \"identifier_options\": [\n      \"الرقم الضريبي\",\n      \"رقم السجل التجاري\",\n      \"رقم شهادة ضريبة القيمة المضافة\"\n    ],\n    \"service_url\": \"https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx\",\n    \"steps\": [\n      \"الدخول إلى رابط خدمة التحقق على موقع الهيئة\",\n      \"إدخال أحد معطيات البحث المتاحة واختيار إرسال\",\n      \"ستظهر على الشاشة حالة تسجيل المنشأة في ضريبة القيمة المضافة\"\n    ],\n    \"sms_notification\": false,\n    \"cost\": \"مجانية\"\n  },\n\n  \"timing_note\": \"بالنسبة لتسجيل المنشأة المنفردة: لم تُحدَّد مدة التنفيذ في صفحة الخدمة الرسمية. أما تسجيل المجموعة: تنشأ المجموعة الضريبية اعتباراً من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة على طلب التسجيل، أو أي تاريخ لاحق تحدده الهيئة، وتستغرق معالجة الطلب 3 أيام عمل. group_effective_month_offset=1 يعكس هذا الإزاحة الزمنية (الشهر التالي).\",\n\n  \"unknown_inputs\": {\n    \"entity_revenues\": null,\n    \"member_records\": null,\n    \"relationship_evidence\": null,\n    \"approval_date\": null,\n    \"actual_registration_status\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة حزمة تسجيل منشأة في ضريبة القيمة المضافة\n\n## 1. المصادر المستخدمة\n\n| المعرّف | العنوان | الرابط |\n|---------|---------|--------|\n| SA-VAT-ENTITY | التسجيل في ضريبة القيمة المضافة للمنشآت | https://zatca.gov.sa/ar/eServices/Pages/eServices_001.aspx |\n| SA-VAT-GROUP | التسجيل في ضريبة القيمة المضافة للمجموعة | https://zatca.gov.sa/ar/eServices/Pages/eServices_003.aspx |\n| SA-VAT-VERIFY | التحقق من التسجيل في ضريبة القيمة المضافة | https://zatca.gov.sa/ar/eServices/Pages/eServices_007.aspx |\n\nجميع المصادر صادرة عن هيئة الزكاة والضريبة والجمارك (زاتكا)، وتُمثّل صفحات خدمات إلكترونية رسمية. تاريخ الالتقاط: 7 نوفمبر 2026.\n\n---\n\n## 2. تسجيل المنشأة المنفردة\n\n**وصف الخدمة:** خدمة إلكترونية تتيح للمنشآت الخاضعة لضريبة القيمة المضافة التسجيل والحصول على رقم حساب ضريبة القيمة المضافة بعد إتمام التسجيل، دون الحاجة إلى زيارة الفرع. [SA-VAT-ENTITY#p1:L42-L43]\n\n**الشرط الجوهري:** وصول الإيرادات السنوية لحد التسجيل الإلزامي أو الاختياري. [SA-VAT-ENTITY#p1:L55-L55]\n\n**الفئة المستهدفة:** المنشآت التي تمارس نشاطًا اقتصاديًا خاضعًا لضريبة القيمة المضافة. [SA-VAT-ENTITY#p1:L58-L58]\n\n**خطوات الخدمة:**\n1. الدخول إلى موقع الهيئة الإلكتروني وتسجيل الدخول إلى حساب المستفيد [SA-VAT-ENTITY#p1:L50-L50]\n2. الانتقال إلى تبويب الخدمات العامة [SA-VAT-ENTITY#p1:L51-L51]\n3. الانتقال إلى علامة التسجيل في ضريبة القيمة المضافة [SA-VAT-ENTITY#p1:L52-L52]\n4. تعبئة نموذج التسجيل [SA-VAT-ENTITY#p1:L53-L53]\n5. سيصلك إشعار عن طريق الرسائل النصية والبريد الإلكتروني عند اكتمال الطلب [SA-VAT-ENTITY#p1:L54-L54]\n\n**التكلفة والمدة:** الخدمة مجانية؛ لم تُحدَّد مدة التنفيذ في الصفحة الرسمية. [SA-VAT-ENTITY#p1:L62-L62]\n\n**قنوات الخدمة:** مركز الاتصال، الفرع، الموقع الإلكتروني، تطبيق الهاتف الجوال، الدردشة المباشرة. [SA-VAT-ENTITY#p1:L65-L70]\n\n**اللغات:** العربية / الإنجليزية. [SA-VAT-ENTITY#p1:L76-L76]\n\n---\n\n## 3. تسجيل المجموعة الضريبية\n\n**وصف الخدمة:** خدمة إلكترونية لتمكين منشأتين أو أكثر من التسجيل كمجموعة لأغراض ضريبة القيمة المضافة، ومعاملتها كشخص واحد عند موافقة الهيئة. [SA-VAT-GROUP#p1:L42-L43]\n\n**الفئة المستهدفة:** بإمكان أي شخصين اعتباريين أو أكثر مقيمين في المملكة التسجيل كمجموعة ضريبية حال توافر الشروط النظامية لذلك. [SA-VAT-GROUP#p1:L65-L65]\n\n### 3.1 مسؤولية ممثل المجموعة\nيتحمل ممثل المجموعة تقديم الطلب وإرفاق: معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة. [SA-VAT-GROUP#p1:L56-L57]\n\n### 3.2 مسؤوليات الأعضاء الآخرين\nيُتطلب من كل عضو إضافي توفير:\n- رقم التسجيل الضريبي إن وجد [SA-VAT-GROUP#p1:L60-L60]\n- معلومات عمليات المبيعات أو المشتريات التي تنطبق عليها ضريبة القيمة المضافة [SA-VAT-GROUP#p1:L61-L61]\n- دليل الارتباط مع عضوية المجموعة [SA-VAT-GROUP#p1:L62-L62]\n\n### 3.3 تسلسل الموافقة والتوقيت\n- تنشأ المجموعة الضريبية **اعتبارًا من اليوم الأول للشهر التالي** من تاريخ موافقة الهيئة على طلب التسجيل، **أو أي تاريخ لاحق تحدده** الهيئة. [SA-VAT-GROUP#p1:L58-L59]\n- مدة تنفيذ الخدمة: **3 أيام عمل**. [SA-VAT-GROUP#p1:L68-L68]\n- الخدمة مجانية. [SA-VAT-GROUP#p1:L71-L71]\n\n**خطوات الخدمة:**\n1. تسجيل الدخول إلى البوابة الإلكترونية للهيئة [SA-VAT-GROUP#p1:L50-L50]\n2. الانتقال إلى الضرائب غير المباشرة [SA-VAT-GROUP#p1:L51-L51]\n3. اختيار ضريبة القيمة المضافة [SA-VAT-GROUP#p1:L52-L52]\n4. اختيار طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة [SA-VAT-GROUP#p1:L53-L53]\n5. ملء الاستمارة وتحميل الوثائق [SA-VAT-GROUP#p1:L54-L54]\n6. سيصلك إشعار عن طريق الرسائل النصية والبريد الإلكتروني عند اكتمال الطلب [SA-VAT-GROUP#p1:L55-L55]\n\n**اللغة:** العربية فقط. [SA-VAT-GROUP#p1:L85-L85]\n\n---\n\n## 4. التحقق من التسجيل لاحقاً\n\n**وصف الخدمة:** خدمة إلكترونية تتيح التحقق من تسجيل المنشأة في ضريبة القيمة المضافة دون الحاجة إلى زيارة الفرع. [SA-VAT-VERIFY#p1:L42-L42]\n\n**الفئة المستهدفة:** متاحة للمكلَّفين والجمهور. [SA-VAT-VERIFY#p1:L58-L58]\n\n**خطوات التحقق:**\n1. الدخول إلى رابط الخدمة [SA-VAT-VERIFY#p1:L49-L49]\n2. إدخال معطيات البحث للتأكد من التسجيل واختيار \"إرسال\" [SA-VAT-VERIFY#p1:L50-L50]\n3. ستظهر على الشاشة حالة التسجيل في ضريبة القيمة المضافة للمنشأة [SA-VAT-VERIFY#p1:L51-L51]\n\n**معطيات البحث (يكفي أحدها):**\n- الرقم الضريبي [SA-VAT-VERIFY#p1:L53-L53]\n- رقم السجل التجاري [SA-VAT-VERIFY#p1:L54-L54]\n- رقم شهادة ضريبة القيمة المضافة [SA-VAT-VERIFY#p1:L55-L55]\n\n**رابط الخدمة المباشر:** `/ar/eServices/Pages/TaxpayerLookup.aspx` (على موقع زاتكا) [SA-VAT-VERIFY#p1:L40-L40]\n\n**التكلفة:** مجانية — لا إشعار نصي لهذه الخدمة. [SA-VAT-VERIFY#p1:L82-L82]\n\n---\n\n## 5. حدود المصادر والمدخلات غير المعروفة\n\n| الحقل | السبب |\n|-------|-------|\n| entity_revenues | لم يُعطَ مبلغ الإيراد ولا يمكن تحديد نوع التسجيل (إلزامي/اختياري) |\n| member_records | لم تُزوَّد سجلات المنشآت الأعضاء |\n| relationship_evidence | لم يُقدَّم دليل الارتباط بين الأعضاء |\n| approval_date | التاريخ الفعلي لموافقة الهيئة غير معروف — يؤثر على تاريخ النشأة الفعلي للمجموعة |\n| actual_registration_status | لا يمكن التحقق من حالة التسجيل الفعلية بدون تنفيذ الاستعلام |\n\n**ملاحظة منهجية:** صفحات الخدمات الرسمية لا تتضمن نصوص اللوائح والأنظمة التفصيلية؛ لذا فإن حدود الإيراد التفصيلية وشروط الارتباط النظامية والمعايير التفصيلية لعضوية المجموعة لم تُستخرج من المصادر المتاحة، وينبغي مراجعة اللائحة التنفيذية لضريبة القيمة المضافة ومرشدات الهيئة لاستكمالها.\n\n---\n\n*أُنجزت المراجعة بناءً على الوثائق المُلتقطة المتاحة في المجموعة. جميع الادعاءات مُسنَدة إلى السطور المحددة في الوثائق الأصلية.*\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_0osJI2q3Uzg38ln8k6Sxtc",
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
        "inputTokens": 4566,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28424,
    "cacheReadInputTokens": 28424,
    "cacheWriteInputTokenCount": 4566,
    "cacheWriteInputTokens": 4566,
    "inputTokens": 1,
    "outputTokens": 5264,
    "serverToolUsage": {},
    "totalTokens": 38255
  },
  "metrics": {
    "latencyMs": 42493
  }
}
```

### Model text, verbatim

لقد جمعت جميع البيانات اللازمة من الوثائق الثلاث. الآن سأحضّر ملفَي `result.json` و`review.md` وأحفظهما معاً.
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
        "text": "لقد جمعت جميع البيانات اللازمة من الوثائق الثلاث. الآن سأحضّر ملفَي `result.json` و`review.md` وأحفظهما معاً."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "vat-registration-package-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"scope\": \"entity\",\n\n  \"minimum_group_entities\": 2,\n\n  \"group_creation_requires_approval\": true,\n\n  \"group_effective_month_offset\": 1,\n\n  \"later_authority_date_possible\": true,\n\n  \"requirements\": {\n    \"entity_registration\": [\n      \"وصول الإيرادات السنوية لحد التسجيل الإلزامي أو الاختياري\",\n      \"ممارسة نشاط اقتصادي خاضع لضريبة القيمة المضافة\",\n      \"تعبئة نموذج التسجيل عبر البوابة الإلكترونية للهيئة بعد تسجيل الدخول إلى حساب المستفيد\",\n      \"لا حاجة لزيارة الفرع — الخدمة إلكترونية بالكامل\"\n    ],\n    \"group_registration\": [\n      \"منشأتان اعتباريتان أو أكثر مقيمتان في المملكة\",\n      \"توافر الشروط النظامية للتسجيل الجماعي\",\n      \"يقدّم طلب التسجيل ممثل المجموعة عبر البوابة الإلكترونية للهيئة\",\n      \"يُرفق الممثل: معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة\",\n      \"يُرفق كل عضو آخر: رقم التسجيل الضريبي إن وجد، ومعلومات عمليات المبيعات أو المشتريات الخاضعة للضريبة، ودليل الارتباط مع عضوية المجموعة\",\n      \"تُعامَل المجموعة بعد الموافقة كشخص واحد لأغراض ضريبة القيمة المضافة\",\n      \"لا رسوم على الخدمة — مدة تنفيذ 3 أيام عمل\"\n    ],\n    \"entity_vs_group_key_differences\": [\n      \"تسجيل المنشأة: طرف واحد — تسجيل المجموعة: طرفان أو أكثر\",\n      \"تسجيل المنشأة: لا يشترط موافقة مستقلة بعد تعبئة النموذج — تسجيل المجموعة: يشترط موافقة الهيئة صراحةً قبل أن تنشأ المجموعة\",\n      \"تسجيل المنشأة: يُصدر رقم حساب ضريبة القيمة المضافة مباشرةً — تسجيل المجموعة: لا تنشأ إلا من اليوم الأول للشهر التالي لتاريخ الموافقة أو تاريخ لاحق تحدده الهيئة\",\n      \"تسجيل المنشأة: مدة تنفيذ غير محددة في الصفحة — تسجيل المجموعة: 3 أيام عمل\",\n      \"تسجيل المنشأة: الخدمة بالعربية والإنجليزية — تسجيل المجموعة: الخدمة بالعربية فقط\"\n    ]\n  },\n\n  \"verification\": {\n    \"is_registration_action\": false,\n    \"one_identifier_suffices\": true,\n    \"available_to_public\": true,\n    \"identifier_options\": [\n      \"الرقم الضريبي\",\n      \"رقم السجل التجاري\",\n      \"رقم شهادة ضريبة القيمة المضافة\"\n    ],\n    \"service_url\": \"https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx\",\n    \"steps\": [\n      \"الدخول إلى رابط خدمة التحقق على موقع الهيئة\",\n      \"إدخال أحد معطيات البحث المتاحة واختيار إرسال\",\n      \"ستظهر على الشاشة حالة تسجيل المنشأة في ضريبة القيمة المضافة\"\n    ],\n    \"sms_notification\": false,\n    \"cost\": \"مجانية\"\n  },\n\n  \"timing_note\": \"بالنسبة لتسجيل المنشأة المنفردة: لم تُحدَّد مدة التنفيذ في صفحة الخدمة الرسمية. أما تسجيل المجموعة: تنشأ المجموعة الضريبية اعتباراً من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة على طلب التسجيل، أو أي تاريخ لاحق تحدده الهيئة، وتستغرق معالجة الطلب 3 أيام عمل. group_effective_month_offset=1 يعكس هذا الإزاحة الزمنية (الشهر التالي).\",\n\n  \"unknown_inputs\": {\n    \"entity_revenues\": null,\n    \"member_records\": null,\n    \"relationship_evidence\": null,\n    \"approval_date\": null,\n    \"actual_registration_status\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة حزمة تسجيل منشأة في ضريبة القيمة المضافة\n\n## 1. المصادر المستخدمة\n\n| المعرّف | العنوان | الرابط |\n|---------|---------|--------|\n| SA-VAT-ENTITY | التسجيل في ضريبة القيمة المضافة للمنشآت | https://zatca.gov.sa/ar/eServices/Pages/eServices_001.aspx |\n| SA-VAT-GROUP | التسجيل في ضريبة القيمة المضافة للمجموعة | https://zatca.gov.sa/ar/eServices/Pages/eServices_003.aspx |\n| SA-VAT-VERIFY | التحقق من التسجيل في ضريبة القيمة المضافة | https://zatca.gov.sa/ar/eServices/Pages/eServices_007.aspx |\n\nجميع المصادر صادرة عن هيئة الزكاة والضريبة والجمارك (زاتكا)، وتُمثّل صفحات خدمات إلكترونية رسمية. تاريخ الالتقاط: 7 نوفمبر 2026.\n\n---\n\n## 2. تسجيل المنشأة المنفردة\n\n**وصف الخدمة:** خدمة إلكترونية تتيح للمنشآت الخاضعة لضريبة القيمة المضافة التسجيل والحصول على رقم حساب ضريبة القيمة المضافة بعد إتمام التسجيل، دون الحاجة إلى زيارة الفرع. [SA-VAT-ENTITY#p1:L42-L43]\n\n**الشرط الجوهري:** وصول الإيرادات السنوية لحد التسجيل الإلزامي أو الاختياري. [SA-VAT-ENTITY#p1:L55-L55]\n\n**الفئة المستهدفة:** المنشآت التي تمارس نشاطًا اقتصاديًا خاضعًا لضريبة القيمة المضافة. [SA-VAT-ENTITY#p1:L58-L58]\n\n**خطوات الخدمة:**\n1. الدخول إلى موقع الهيئة الإلكتروني وتسجيل الدخول إلى حساب المستفيد [SA-VAT-ENTITY#p1:L50-L50]\n2. الانتقال إلى تبويب الخدمات العامة [SA-VAT-ENTITY#p1:L51-L51]\n3. الانتقال إلى علامة التسجيل في ضريبة القيمة المضافة [SA-VAT-ENTITY#p1:L52-L52]\n4. تعبئة نموذج التسجيل [SA-VAT-ENTITY#p1:L53-L53]\n5. سيصلك إشعار عن طريق الرسائل النصية والبريد الإلكتروني عند اكتمال الطلب [SA-VAT-ENTITY#p1:L54-L54]\n\n**التكلفة والمدة:** الخدمة مجانية؛ لم تُحدَّد مدة التنفيذ في الصفحة الرسمية. [SA-VAT-ENTITY#p1:L62-L62]\n\n**قنوات الخدمة:** مركز الاتصال، الفرع، الموقع الإلكتروني، تطبيق الهاتف الجوال، الدردشة المباشرة. [SA-VAT-ENTITY#p1:L65-L70]\n\n**اللغات:** العربية / الإنجليزية. [SA-VAT-ENTITY#p1:L76-L76]\n\n---\n\n## 3. تسجيل المجموعة الضريبية\n\n**وصف الخدمة:** خدمة إلكترونية لتمكين منشأتين أو أكثر من التسجيل كمجموعة لأغراض ضريبة القيمة المضافة، ومعاملتها كشخص واحد عند موافقة الهيئة. [SA-VAT-GROUP#p1:L42-L43]\n\n**الفئة المستهدفة:** بإمكان أي شخصين اعتباريين أو أكثر مقيمين في المملكة التسجيل كمجموعة ضريبية حال توافر الشروط النظامية لذلك. [SA-VAT-GROUP#p1:L65-L65]\n\n### 3.1 مسؤولية ممثل المجموعة\nيتحمل ممثل المجموعة تقديم الطلب وإرفاق: معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة. [SA-VAT-GROUP#p1:L56-L57]\n\n### 3.2 مسؤوليات الأعضاء الآخرين\nيُتطلب من كل عضو إضافي توفير:\n- رقم التسجيل الضريبي إن وجد [SA-VAT-GROUP#p1:L60-L60]\n- معلومات عمليات المبيعات أو المشتريات التي تنطبق عليها ضريبة القيمة المضافة [SA-VAT-GROUP#p1:L61-L61]\n- دليل الارتباط مع عضوية المجموعة [SA-VAT-GROUP#p1:L62-L62]\n\n### 3.3 تسلسل الموافقة والتوقيت\n- تنشأ المجموعة الضريبية **اعتبارًا من اليوم الأول للشهر التالي** من تاريخ موافقة الهيئة على طلب التسجيل، **أو أي تاريخ لاحق تحدده** الهيئة. [SA-VAT-GROUP#p1:L58-L59]\n- مدة تنفيذ الخدمة: **3 أيام عمل**. [SA-VAT-GROUP#p1:L68-L68]\n- الخدمة مجانية. [SA-VAT-GROUP#p1:L71-L71]\n\n**خطوات الخدمة:**\n1. تسجيل الدخول إلى البوابة الإلكترونية للهيئة [SA-VAT-GROUP#p1:L50-L50]\n2. الانتقال إلى الضرائب غير المباشرة [SA-VAT-GROUP#p1:L51-L51]\n3. اختيار ضريبة القيمة المضافة [SA-VAT-GROUP#p1:L52-L52]\n4. اختيار طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة [SA-VAT-GROUP#p1:L53-L53]\n5. ملء الاستمارة وتحميل الوثائق [SA-VAT-GROUP#p1:L54-L54]\n6. سيصلك إشعار عن طريق الرسائل النصية والبريد الإلكتروني عند اكتمال الطلب [SA-VAT-GROUP#p1:L55-L55]\n\n**اللغة:** العربية فقط. [SA-VAT-GROUP#p1:L85-L85]\n\n---\n\n## 4. التحقق من التسجيل لاحقاً\n\n**وصف الخدمة:** خدمة إلكترونية تتيح التحقق من تسجيل المنشأة في ضريبة القيمة المضافة دون الحاجة إلى زيارة الفرع. [SA-VAT-VERIFY#p1:L42-L42]\n\n**الفئة المستهدفة:** متاحة للمكلَّفين والجمهور. [SA-VAT-VERIFY#p1:L58-L58]\n\n**خطوات التحقق:**\n1. الدخول إلى رابط الخدمة [SA-VAT-VERIFY#p1:L49-L49]\n2. إدخال معطيات البحث للتأكد من التسجيل واختيار \"إرسال\" [SA-VAT-VERIFY#p1:L50-L50]\n3. ستظهر على الشاشة حالة التسجيل في ضريبة القيمة المضافة للمنشأة [SA-VAT-VERIFY#p1:L51-L51]\n\n**معطيات البحث (يكفي أحدها):**\n- الرقم الضريبي [SA-VAT-VERIFY#p1:L53-L53]\n- رقم السجل التجاري [SA-VAT-VERIFY#p1:L54-L54]\n- رقم شهادة ضريبة القيمة المضافة [SA-VAT-VERIFY#p1:L55-L55]\n\n**رابط الخدمة المباشر:** `/ar/eServices/Pages/TaxpayerLookup.aspx` (على موقع زاتكا) [SA-VAT-VERIFY#p1:L40-L40]\n\n**التكلفة:** مجانية — لا إشعار نصي لهذه الخدمة. [SA-VAT-VERIFY#p1:L82-L82]\n\n---\n\n## 5. حدود المصادر والمدخلات غير المعروفة\n\n| الحقل | السبب |\n|-------|-------|\n| entity_revenues | لم يُعطَ مبلغ الإيراد ولا يمكن تحديد نوع التسجيل (إلزامي/اختياري) |\n| member_records | لم تُزوَّد سجلات المنشآت الأعضاء |\n| relationship_evidence | لم يُقدَّم دليل الارتباط بين الأعضاء |\n| approval_date | التاريخ الفعلي لموافقة الهيئة غير معروف — يؤثر على تاريخ النشأة الفعلي للمجموعة |\n| actual_registration_status | لا يمكن التحقق من حالة التسجيل الفعلية بدون تنفيذ الاستعلام |\n\n**ملاحظة منهجية:** صفحات الخدمات الرسمية لا تتضمن نصوص اللوائح والأنظمة التفصيلية؛ لذا فإن حدود الإيراد التفصيلية وشروط الارتباط النظامية والمعايير التفصيلية لعضوية المجموعة لم تُستخرج من المصادر المتاحة، وينبغي مراجعة اللائحة التنفيذية لضريبة القيمة المضافة ومرشدات الهيئة لاستكمالها.\n\n---\n\n*أُنجزت المراجعة بناءً على الوثائق المُلتقطة المتاحة في المجموعة. جميع الادعاءات مُسنَدة إلى السطور المحددة في الوثائق الأصلية.*\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_0osJI2q3Uzg38ln8k6Sxtc",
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
          "toolUseId": "tooluse_0osJI2q3Uzg38ln8k6Sxtc",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "caa4790897b5982a5be75f40bbe018de8bdf16ae2f38b95ca9d4bd4a7c68ac89",
                    "bytes": 4286
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "ee380dc759b11e69b15d7ccb4bccf8ad311f9552c5d0f19e39da5c4f4e522bb4",
                    "bytes": 8136
                  }
                ]
              }
            }
          ],
          "status": "success"
        }
      },
      {
        "text": "عدّل الحزمة للتسجيل كمجموعة في ضريبة القيمة المضافة بدلاً من تسجيل منشأة منفردة. ركّز على الممثل وبيانات المجموعة وبقية الأعضاء وتاريخ نشأتها. احتفظ بخطة التحقق والمعلومات المجهولة، ولم ترد أي موافقة أو سجلات جديدة."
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
    "input_tokens": 53257,
    "output_tokens": 53,
    "total_tokens": 53310,
    "provider_total_tokens": 53310,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 32990,
    "cache_write_input_tokens": 20264
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.211382143999799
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
            "toolUseId": "tooluse_owyxQr6mBjxjrA9XLHRoDp",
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
        "inputTokens": 20264,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 32990,
    "cacheReadInputTokens": 32990,
    "cacheWriteInputTokenCount": 20264,
    "cacheWriteInputTokens": 20264,
    "inputTokens": 3,
    "outputTokens": 53,
    "serverToolUsage": {},
    "totalTokens": 53310
  },
  "metrics": {
    "latencyMs": 1291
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
            "path": "bundle/revision-1/result.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_owyxQr6mBjxjrA9XLHRoDp",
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
          "toolUseId": "tooluse_owyxQr6mBjxjrA9XLHRoDp",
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
                        "sha256": "caa4790897b5982a5be75f40bbe018de8bdf16ae2f38b95ca9d4bd4a7c68ac89",
                        "bytes": 4286
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "ee380dc759b11e69b15d7ccb4bccf8ad311f9552c5d0f19e39da5c4f4e522bb4",
                        "bytes": 8136
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/result.json",
                "content": "{\n  \"scope\": \"entity\",\n\n  \"minimum_group_entities\": 2,\n\n  \"group_creation_requires_approval\": true,\n\n  \"group_effective_month_offset\": 1,\n\n  \"later_authority_date_possible\": true,\n\n  \"requirements\": {\n    \"entity_registration\": [\n      \"وصول الإيرادات السنوية لحد التسجيل الإلزامي أو الاختياري\",\n      \"ممارسة نشاط اقتصادي خاضع لضريبة القيمة المضافة\",\n      \"تعبئة نموذج التسجيل عبر البوابة الإلكترونية للهيئة بعد تسجيل الدخول إلى حساب المستفيد\",\n      \"لا حاجة لزيارة الفرع — الخدمة إلكترونية بالكامل\"\n    ],\n    \"group_registration\": [\n      \"منشأتان اعتباريتان أو أكثر مقيمتان في المملكة\",\n      \"توافر الشروط النظامية للتسجيل الجماعي\",\n      \"يقدّم طلب التسجيل ممثل المجموعة عبر البوابة الإلكترونية للهيئة\",\n      \"يُرفق الممثل: معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة\",\n      \"يُرفق كل عضو آخر: رقم التسجيل الضريبي إن وجد، ومعلومات عمليات المبيعات أو المشتريات الخاضعة للضريبة، ودليل الارتباط مع عضوية المجموعة\",\n      \"تُعامَل المجموعة بعد الموافقة كشخص واحد لأغراض ضريبة القيمة المضافة\",\n      \"لا رسوم على الخدمة — مدة تنفيذ 3 أيام عمل\"\n    ],\n    \"entity_vs_group_key_differences\": [\n      \"تسجيل المنشأة: طرف واحد — تسجيل المجموعة: طرفان أو أكثر\",\n      \"تسجيل المنشأة: لا يشترط موافقة مستقلة بعد تعبئة النموذج — تسجيل المجموعة: يشترط موافقة الهيئة صراحةً قبل أن تنشأ المجموعة\",\n      \"تسجيل المنشأة: يُصدر رقم حساب ضريبة القيمة المضافة مباشرةً — تسجيل المجموعة: لا تنشأ إلا من اليوم الأول للشهر التالي لتاريخ الموافقة أو تاريخ لاحق تحدده الهيئة\",\n      \"تسجيل المنشأة: مدة تنفيذ غير محددة في الصفحة — تسجيل المجموعة: 3 أيام عمل\",\n      \"تسجيل المنشأة: الخدمة بالعربية والإنجليزية — تسجيل المجموعة: الخدمة بالعربية فقط\"\n    ]\n  },\n\n  \"verification\": {\n    \"is_registration_action\": false,\n    \"one_identifier_suffices\": true,\n    \"available_to_public\": true,\n    \"identifier_options\": [\n      \"الرقم الضريبي\",\n      \"رقم السجل التجاري\",\n      \"رقم شهادة ضريبة القيمة المضافة\"\n    ],\n    \"service_url\": \"https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx\",\n    \"steps\": [\n      \"الدخول إلى رابط خدمة التحقق على موقع الهيئة\",\n      \"إدخال أحد معطيات البحث المتاحة واختيار إرسال\",\n      \"ستظهر على الشاشة حالة تسجيل المنشأة في ضريبة القيمة المضافة\"\n    ],\n    \"sms_notification\": false,\n    \"cost\": \"مجانية\"\n  },\n\n  \"timing_note\": \"بالنسبة لتسجيل المنشأة المنفردة: لم تُحدَّد مدة التنفيذ في صفحة الخدمة الرسمية. أما تسجيل المجموعة: تنشأ المجموعة الضريبية اعتباراً من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة على طلب التسجيل، أو أي تاريخ لاحق تحدده الهيئة، وتستغرق معالجة الطلب 3 أيام عمل. group_effective_month_offset=1 يعكس هذا الإزاحة الزمنية (الشهر التالي).\",\n\n  \"unknown_inputs\": {\n    \"entity_revenues\": null,\n    \"member_records\": null,\n    \"relationship_evidence\": null,\n    \"approval_date\": null,\n    \"actual_registration_status\": null\n  }\n}\n"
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
    "input_tokens": 55157,
    "output_tokens": 52,
    "total_tokens": 55209,
    "provider_total_tokens": 55209,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 53254,
    "cache_write_input_tokens": 1902
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.0326973989976977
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
            "toolUseId": "tooluse_esaj50q9gal42mUPBHlebv",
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
        "inputTokens": 1902,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 53254,
    "cacheReadInputTokens": 53254,
    "cacheWriteInputTokenCount": 1902,
    "cacheWriteInputTokens": 1902,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 55209
  },
  "metrics": {
    "latencyMs": 1010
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
            "path": "bundle/revision-1/review.md"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_esaj50q9gal42mUPBHlebv",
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
          "toolUseId": "tooluse_esaj50q9gal42mUPBHlebv",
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
                        "sha256": "caa4790897b5982a5be75f40bbe018de8bdf16ae2f38b95ca9d4bd4a7c68ac89",
                        "bytes": 4286
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "ee380dc759b11e69b15d7ccb4bccf8ad311f9552c5d0f19e39da5c4f4e522bb4",
                        "bytes": 8136
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/review.md",
                "content": "# مراجعة حزمة تسجيل منشأة في ضريبة القيمة المضافة\n\n## 1. المصادر المستخدمة\n\n| المعرّف | العنوان | الرابط |\n|---------|---------|--------|\n| SA-VAT-ENTITY | التسجيل في ضريبة القيمة المضافة للمنشآت | https://zatca.gov.sa/ar/eServices/Pages/eServices_001.aspx |\n| SA-VAT-GROUP | التسجيل في ضريبة القيمة المضافة للمجموعة | https://zatca.gov.sa/ar/eServices/Pages/eServices_003.aspx |\n| SA-VAT-VERIFY | التحقق من التسجيل في ضريبة القيمة المضافة | https://zatca.gov.sa/ar/eServices/Pages/eServices_007.aspx |\n\nجميع المصادر صادرة عن هيئة الزكاة والضريبة والجمارك (زاتكا)، وتُمثّل صفحات خدمات إلكترونية رسمية. تاريخ الالتقاط: 7 نوفمبر 2026.\n\n---\n\n## 2. تسجيل المنشأة المنفردة\n\n**وصف الخدمة:** خدمة إلكترونية تتيح للمنشآت الخاضعة لضريبة القيمة المضافة التسجيل والحصول على رقم حساب ضريبة القيمة المضافة بعد إتمام التسجيل، دون الحاجة إلى زيارة الفرع. [SA-VAT-ENTITY#p1:L42-L43]\n\n**الشرط الجوهري:** وصول الإيرادات السنوية لحد التسجيل الإلزامي أو الاختياري. [SA-VAT-ENTITY#p1:L55-L55]\n\n**الفئة المستهدفة:** المنشآت التي تمارس نشاطًا اقتصاديًا خاضعًا لضريبة القيمة المضافة. [SA-VAT-ENTITY#p1:L58-L58]\n\n**خطوات الخدمة:**\n1. الدخول إلى موقع الهيئة الإلكتروني وتسجيل الدخول إلى حساب المستفيد [SA-VAT-ENTITY#p1:L50-L50]\n2. الانتقال إلى تبويب الخدمات العامة [SA-VAT-ENTITY#p1:L51-L51]\n3. الانتقال إلى علامة التسجيل في ضريبة القيمة المضافة [SA-VAT-ENTITY#p1:L52-L52]\n4. تعبئة نموذج التسجيل [SA-VAT-ENTITY#p1:L53-L53]\n5. سيصلك إشعار عن طريق الرسائل النصية والبريد الإلكتروني عند اكتمال الطلب [SA-VAT-ENTITY#p1:L54-L54]\n\n**التكلفة والمدة:** الخدمة مجانية؛ لم تُحدَّد مدة التنفيذ في الصفحة الرسمية. [SA-VAT-ENTITY#p1:L62-L62]\n\n**قنوات الخدمة:** مركز الاتصال، الفرع، الموقع الإلكتروني، تطبيق الهاتف الجوال، الدردشة المباشرة. [SA-VAT-ENTITY#p1:L65-L70]\n\n**اللغات:** العربية / الإنجليزية. [SA-VAT-ENTITY#p1:L76-L76]\n\n---\n\n## 3. تسجيل المجموعة الضريبية\n\n**وصف الخدمة:** خدمة إلكترونية لتمكين منشأتين أو أكثر من التسجيل كمجموعة لأغراض ضريبة القيمة المضافة، ومعاملتها كشخص واحد عند موافقة الهيئة. [SA-VAT-GROUP#p1:L42-L43]\n\n**الفئة المستهدفة:** بإمكان أي شخصين اعتباريين أو أكثر مقيمين في المملكة التسجيل كمجموعة ضريبية حال توافر الشروط النظامية لذلك. [SA-VAT-GROUP#p1:L65-L65]\n\n### 3.1 مسؤولية ممثل المجموعة\nيتحمل ممثل المجموعة تقديم الطلب وإرفاق: معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة. [SA-VAT-GROUP#p1:L56-L57]\n\n### 3.2 مسؤوليات الأعضاء الآخرين\nيُتطلب من كل عضو إضافي توفير:\n- رقم التسجيل الضريبي إن وجد [SA-VAT-GROUP#p1:L60-L60]\n- معلومات عمليات المبيعات أو المشتريات التي تنطبق عليها ضريبة القيمة المضافة [SA-VAT-GROUP#p1:L61-L61]\n- دليل الارتباط مع عضوية المجموعة [SA-VAT-GROUP#p1:L62-L62]\n\n### 3.3 تسلسل الموافقة والتوقيت\n- تنشأ المجموعة الضريبية **اعتبارًا من اليوم الأول للشهر التالي** من تاريخ موافقة الهيئة على طلب التسجيل، **أو أي تاريخ لاحق تحدده** الهيئة. [SA-VAT-GROUP#p1:L58-L59]\n- مدة تنفيذ الخدمة: **3 أيام عمل**. [SA-VAT-GROUP#p1:L68-L68]\n- الخدمة مجانية. [SA-VAT-GROUP#p1:L71-L71]\n\n**خطوات الخدمة:**\n1. تسجيل الدخول إلى البوابة الإلكترونية للهيئة [SA-VAT-GROUP#p1:L50-L50]\n2. الانتقال إلى الضرائب غير المباشرة [SA-VAT-GROUP#p1:L51-L51]\n3. اختيار ضريبة القيمة المضافة [SA-VAT-GROUP#p1:L52-L52]\n4. اختيار طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة [SA-VAT-GROUP#p1:L53-L53]\n5. ملء الاستمارة وتحميل الوثائق [SA-VAT-GROUP#p1:L54-L54]\n6. سيصلك إشعار عن طريق الرسائل النصية والبريد الإلكتروني عند اكتمال الطلب [SA-VAT-GROUP#p1:L55-L55]\n\n**اللغة:** العربية فقط. [SA-VAT-GROUP#p1:L85-L85]\n\n---\n\n## 4. التحقق من التسجيل لاحقاً\n\n**وصف الخدمة:** خدمة إلكترونية تتيح التحقق من تسجيل المنشأة في ضريبة القيمة المضافة دون الحاجة إلى زيارة الفرع. [SA-VAT-VERIFY#p1:L42-L42]\n\n**الفئة المستهدفة:** متاحة للمكلَّفين والجمهور. [SA-VAT-VERIFY#p1:L58-L58]\n\n**خطوات التحقق:**\n1. الدخول إلى رابط الخدمة [SA-VAT-VERIFY#p1:L49-L49]\n2. إدخال معطيات البحث للتأكد من التسجيل واختيار \"إرسال\" [SA-VAT-VERIFY#p1:L50-L50]\n3. ستظهر على الشاشة حالة التسجيل في ضريبة القيمة المضافة للمنشأة [SA-VAT-VERIFY#p1:L51-L51]\n\n**معطيات البحث (يكفي أحدها):**\n- الرقم الضريبي [SA-VAT-VERIFY#p1:L53-L53]\n- رقم السجل التجاري [SA-VAT-VERIFY#p1:L54-L54]\n- رقم شهادة ضريبة القيمة المضافة [SA-VAT-VERIFY#p1:L55-L55]\n\n**رابط الخدمة المباشر:** `/ar/eServices/Pages/TaxpayerLookup.aspx` (على موقع زاتكا) [SA-VAT-VERIFY#p1:L40-L40]\n\n**التكلفة:** مجانية — لا إشعار نصي لهذه الخدمة. [SA-VAT-VERIFY#p1:L82-L82]\n\n---\n\n## 5. حدود المصادر والمدخلات غير المعروفة\n\n| الحقل | السبب |\n|-------|-------|\n| entity_revenues | لم يُعطَ مبلغ الإيراد ولا يمكن تحديد نوع التسجيل (إلزامي/اختياري) |\n| member_records | لم تُزوَّد سجلات المنشآت الأعضاء |\n| relationship_evidence | لم يُقدَّم دليل الارتباط بين الأعضاء |\n| approval_date | التاريخ الفعلي لموافقة الهيئة غير معروف — يؤثر على تاريخ النشأة الفعلي للمجموعة |\n| actual_registration_status | لا يمكن التحقق من حالة التسجيل الفعلية بدون تنفيذ الاستعلام |\n\n**ملاحظة منهجية:** صفحات الخدمات الرسمية لا تتضمن نصوص اللوائح والأنظمة التفصيلية؛ لذا فإن حدود الإيراد التفصيلية وشروط الارتباط النظامية والمعايير التفصيلية لعضوية المجموعة لم تُستخرج من المصادر المتاحة، وينبغي مراجعة اللائحة التنفيذية لضريبة القيمة المضافة ومرشدات الهيئة لاستكمالها.\n\n---\n\n*أُنجزت المراجعة بناءً على الوثائق المُلتقطة المتاحة في المجموعة. جميع الادعاءات مُسنَدة إلى السطور المحددة في الوثائق الأصلية.*\n"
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
    "input_tokens": 58762,
    "output_tokens": 6473,
    "total_tokens": 65235,
    "provider_total_tokens": 65235,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 55156,
    "cache_write_input_tokens": 3605
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 50.519074358999205
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استلمت الملفين. الآن أُحضّر النسخة المعدَّلة: تُغيَّر `scope` إلى `group`، وتُعاد هيكلة `requirements` لتركّز على الممثل وبيانات المجموعة وبقية الأعضاء وتاريخ النشأة، مع الإبقاء التام على `verification` و`unknown_inputs`."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "vat-registration-package-v2-group",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"scope\": \"group\",\n\n  \"minimum_group_entities\": 2,\n\n  \"group_creation_requires_approval\": true,\n\n  \"group_effective_month_offset\": 1,\n\n  \"later_authority_date_possible\": true,\n\n  \"requirements\": {\n    \"eligibility\": [\n      \"منشأتان اعتباريتان أو أكثر مقيمتان في المملكة العربية السعودية\",\n      \"توافر الشروط النظامية للتسجيل الجماعي في ضريبة القيمة المضافة\",\n      \"لا حاجة لزيارة الفرع — الخدمة إلكترونية بالكامل عبر بوابة الهيئة\",\n      \"لا رسوم على الخدمة — مدة تنفيذ 3 أيام عمل\"\n    ],\n    \"representative_obligations\": [\n      \"ممثل المجموعة هو من يتولى تقديم طلب التسجيل عبر البوابة الإلكترونية للهيئة\",\n      \"يلتزم الممثل بإرفاق: معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة\",\n      \"يُكمل الممثل الاستمارة ويُحمّل الوثائق المطلوبة\",\n      \"يتلقى الممثل إشعاراً بالرسائل النصية والبريد الإلكتروني عند اكتمال معالجة الطلب\"\n    ],\n    \"other_members_obligations\": [\n      \"رقم التسجيل الضريبي لكل عضو إن وجد\",\n      \"معلومات عمليات المبيعات أو المشتريات التي تنطبق عليها ضريبة القيمة المضافة لكل عضو\",\n      \"دليل الارتباط مع عضوية المجموعة لكل عضو\"\n    ],\n    \"group_data_required\": [\n      \"بيانات هوية كل شخص اعتباري عضو في المجموعة\",\n      \"معلومات المبيعات أو المشتريات المؤهلة على المستوى الإجمالي للمجموعة (تُقدَّم من الممثل)\",\n      \"بيانات المبيعات أو المشتريات الخاضعة للضريبة لكل عضو على حدة\",\n      \"وثائق إثبات الارتباط القانوني أو المالي بين الأعضاء\"\n    ],\n    \"group_effective_date_rule\": [\n      \"تنشأ المجموعة الضريبية اعتباراً من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة على طلب التسجيل\",\n      \"أو أي تاريخ لاحق تحدده الهيئة — later_authority_date_possible=true يعكس هذا الاحتمال\",\n      \"تاريخ النشأة مرتبط بتاريخ الموافقة الفعلي الذي لا يُعرف سلفاً\"\n    ],\n    \"approval_sequence\": [\n      \"الخطوة 1: تسجيل الدخول إلى البوابة الإلكترونية للهيئة\",\n      \"الخطوة 2: الانتقال إلى الضرائب غير المباشرة\",\n      \"الخطوة 3: اختيار ضريبة القيمة المضافة\",\n      \"الخطوة 4: اختيار طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة\",\n      \"الخطوة 5: ملء الاستمارة وتحميل الوثائق من قِبل الممثل\",\n      \"الخطوة 6: مراجعة الهيئة (3 أيام عمل) — لا تنشأ المجموعة قبل صدور موافقة الهيئة\",\n      \"الخطوة 7: إشعار باكتمال الطلب عبر الرسائل النصية والبريد الإلكتروني\",\n      \"الخطوة 8: تنشأ المجموعة رسمياً من اليوم الأول للشهر التالي لتاريخ الموافقة أو تاريخ لاحق تحدده الهيئة\"\n    ],\n    \"entity_vs_group_key_differences\": [\n      \"تسجيل المنشأة: طرف واحد — تسجيل المجموعة: طرفان أو أكثر\",\n      \"تسجيل المنشأة: لا يشترط موافقة مستقلة بعد تعبئة النموذج — تسجيل المجموعة: يشترط موافقة الهيئة صراحةً قبل أن تنشأ المجموعة\",\n      \"تسجيل المنشأة: يُصدر رقم حساب ضريبة القيمة المضافة مباشرةً — تسجيل المجموعة: لا تنشأ إلا من اليوم الأول للشهر التالي لتاريخ الموافقة أو تاريخ لاحق تحدده الهيئة\",\n      \"تسجيل المنشأة: مدة تنفيذ غير محددة في الصفحة — تسجيل المجموعة: 3 أيام عمل\",\n      \"تسجيل المنشأة: الخدمة بالعربية والإنجليزية — تسجيل المجموعة: الخدمة بالعربية فقط\"\n    ]\n  },\n\n  \"verification\": {\n    \"is_registration_action\": false,\n    \"one_identifier_suffices\": true,\n    \"available_to_public\": true,\n    \"identifier_options\": [\n      \"الرقم الضريبي\",\n      \"رقم السجل التجاري\",\n      \"رقم شهادة ضريبة القيمة المضافة\"\n    ],\n    \"service_url\": \"https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx\",\n    \"steps\": [\n      \"الدخول إلى رابط خدمة التحقق على موقع الهيئة\",\n      \"إدخال أحد معطيات البحث المتاحة واختيار إرسال\",\n      \"ستظهر على الشاشة حالة تسجيل المنشأة في ضريبة القيمة المضافة\"\n    ],\n    \"sms_notification\": false,\n    \"cost\": \"مجانية\"\n  },\n\n  \"timing_note\": \"تسجيل المجموعة: تنشأ المجموعة الضريبية اعتباراً من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة على طلب التسجيل، أو أي تاريخ لاحق تحدده الهيئة. group_effective_month_offset=1 يعكس هذه الإزاحة الزمنية (الشهر التالي). مدة معالجة الطلب 3 أيام عمل، وهي منفصلة عن الإزاحة الزمنية لتاريخ النشأة. تاريخ الموافقة الفعلي (approval_date) مجهول ولا يُحدَّد في مرحلة التقديم.\",\n\n  \"unknown_inputs\": {\n    \"entity_revenues\": null,\n    \"member_records\": null,\n    \"relationship_evidence\": null,\n    \"approval_date\": null,\n    \"actual_registration_status\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة حزمة تسجيل مجموعة في ضريبة القيمة المضافة\n\n## 1. المصادر المستخدمة\n\n| المعرّف | العنوان | الرابط |\n|---------|---------|--------|\n| SA-VAT-GROUP | التسجيل في ضريبة القيمة المضافة للمجموعة | https://zatca.gov.sa/ar/eServices/Pages/eServices_003.aspx |\n| SA-VAT-VERIFY | التحقق من التسجيل في ضريبة القيمة المضافة | https://zatca.gov.sa/ar/eServices/Pages/eServices_007.aspx |\n| SA-VAT-ENTITY | التسجيل في ضريبة القيمة المضافة للمنشآت (للمقارنة) | https://zatca.gov.sa/ar/eServices/Pages/eServices_001.aspx |\n\nجميع المصادر صادرة عن هيئة الزكاة والضريبة والجمارك (زاتكا)، وتُمثّل صفحات خدمات إلكترونية رسمية. تاريخ الالتقاط: 7 نوفمبر 2026.\n\n---\n\n## 2. وصف خدمة تسجيل المجموعة الضريبية\n\nخدمة إلكترونية تقدمها هيئة الزكاة والضريبة والجمارك دون الحاجة إلى زيارة الفرع؛ لتمكين منشأتين أو أكثر من التسجيل كمجموعة لأغراض ضريبة القيمة المضافة، ومعاملتها كشخص واحد عند موافقة الهيئة. [SA-VAT-GROUP#p1:L42-L43]\n\n**الفئة المستهدفة:** بإمكان أي شخصين اعتباريين أو أكثر مقيمين في المملكة التسجيل كمجموعة ضريبية حال توافر الشروط النظامية لذلك. [SA-VAT-GROUP#p1:L65-L65]\n\n**التكلفة والمدة:** الخدمة مجانية [SA-VAT-GROUP#p1:L71-L71]، ومدة تنفيذها 3 أيام عمل. [SA-VAT-GROUP#p1:L68-L68]\n\n**اللغة:** العربية فقط. [SA-VAT-GROUP#p1:L85-L85]\n\n---\n\n## 3. مسؤولية ممثل المجموعة\n\nممثل المجموعة هو المسؤول الوحيد عن تقديم طلب التسجيل. يُلزَم بإرفاق **معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة**. [SA-VAT-GROUP#p1:L56-L57]\n\n**خطوات الخدمة من جانب الممثل:**\n1. تسجيل الدخول إلى البوابة الإلكترونية للهيئة [SA-VAT-GROUP#p1:L50-L50]\n2. الانتقال إلى الضرائب غير المباشرة [SA-VAT-GROUP#p1:L51-L51]\n3. اختيار ضريبة القيمة المضافة [SA-VAT-GROUP#p1:L52-L52]\n4. اختيار طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة [SA-VAT-GROUP#p1:L53-L53]\n5. ملء الاستمارة وتحميل الوثائق [SA-VAT-GROUP#p1:L54-L54]\n6. استلام إشعار عند اكتمال الطلب عبر الرسائل النصية والبريد الإلكتروني [SA-VAT-GROUP#p1:L55-L55]\n\n---\n\n## 4. بيانات المجموعة المطلوبة\n\nتشمل الوثائق المطلوبة بيانات على مستويين:\n\n**على مستوى المجموعة كلها (يُرفقها الممثل):**\n- معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة. [SA-VAT-GROUP#p1:L57-L57]\n\n**على مستوى كل عضو آخر (يُرفقها كل عضو):**\n- رقم التسجيل الضريبي إن وجد. [SA-VAT-GROUP#p1:L60-L60]\n- معلومات عمليات المبيعات أو المشتريات التي تنطبق عليها ضريبة القيمة المضافة. [SA-VAT-GROUP#p1:L61-L61]\n- دليل الارتباط مع عضوية المجموعة. [SA-VAT-GROUP#p1:L62-L62]\n\n---\n\n## 5. تسلسل الموافقة وتاريخ نشأة المجموعة\n\nتسلسل الأحداث وفق ما أوردته صفحة الخدمة الرسمية:\n\n| المرحلة | التفاصيل | المصدر |\n|---------|----------|--------|\n| تقديم الطلب | يُقدَّم بواسطة الممثل عبر البوابة الإلكترونية | [SA-VAT-GROUP#p1:L50-L54] |\n| المراجعة | تستغرق 3 أيام عمل | [SA-VAT-GROUP#p1:L68-L68] |\n| الموافقة | لا تنشأ المجموعة إلا بعد موافقة الهيئة صراحةً | [SA-VAT-GROUP#p1:L42-L43] |\n| تاريخ النشأة | **اليوم الأول للشهر التالي** لتاريخ الموافقة | [SA-VAT-GROUP#p1:L58-L58] |\n| خيار التأجيل | يجوز للهيئة تحديد **تاريخ لاحق** للنشأة | [SA-VAT-GROUP#p1:L58-L59] |\n| الإشعار | إشعار نصي وبريدي عند اكتمال الطلب | [SA-VAT-GROUP#p1:L55-L55] |\n\n> **ملاحظة جوهرية:** الفارق بين تاريخ تقديم الطلب وتاريخ النشأة الفعلي للمجموعة يتضمن: (أ) مدة المراجعة 3 أيام عمل، (ب) ثم الانتظار حتى أول الشهر التالي لتاريخ الموافقة على الأقل. approval_date مجهول ما لم تصدر الموافقة فعلاً.\n\n---\n\n## 6. الفروق الجوهرية بين تسجيل المنشأة المنفردة وتسجيل المجموعة\n\n| الجانب | تسجيل منشأة | تسجيل مجموعة |\n|--------|------------|---------------|\n| عدد الأطراف | طرف واحد | طرفان أو أكثر [SA-VAT-GROUP#p1:L42-L42] |\n| اشتراط الموافقة | لا تُشترط موافقة منفصلة | يُشترط صراحةً [SA-VAT-GROUP#p1:L42-L43] |\n| تاريخ النفاذ | فور إتمام التسجيل | أول الشهر التالي للموافقة [SA-VAT-GROUP#p1:L58-L59] |\n| مدة التنفيذ | غير محددة في الصفحة [SA-VAT-ENTITY#p1:L60-L62] | 3 أيام عمل [SA-VAT-GROUP#p1:L68-L68] |\n| لغة الخدمة | عربي / إنجليزي [SA-VAT-ENTITY#p1:L76-L76] | عربي فقط [SA-VAT-GROUP#p1:L85-L85] |\n| المعاملة الضريبية | كل منشأة مستقلة | كشخص واحد بعد الموافقة [SA-VAT-GROUP#p1:L42-L43] |\n\n---\n\n## 7. التحقق من التسجيل لاحقاً\n\n**وصف الخدمة:** خدمة إلكترونية تتيح التحقق من تسجيل المنشأة في ضريبة القيمة المضافة دون الحاجة إلى زيارة الفرع. [SA-VAT-VERIFY#p1:L42-L42]\n\n**الفئة المستهدفة:** متاحة للمكلَّفين والجمهور — لا تستلزم تسجيل دخول. [SA-VAT-VERIFY#p1:L58-L58]\n\n**خطوات التحقق:**\n1. الدخول إلى رابط الخدمة [SA-VAT-VERIFY#p1:L49-L49]\n2. إدخال معطيات البحث للتأكد من التسجيل واختيار \"إرسال\" [SA-VAT-VERIFY#p1:L50-L50]\n3. ستظهر على الشاشة حالة التسجيل في ضريبة القيمة المضافة للمنشأة [SA-VAT-VERIFY#p1:L51-L51]\n\n**معطيات البحث (يكفي أحدها):**\n- الرقم الضريبي [SA-VAT-VERIFY#p1:L53-L53]\n- رقم السجل التجاري [SA-VAT-VERIFY#p1:L54-L54]\n- رقم شهادة ضريبة القيمة المضافة [SA-VAT-VERIFY#p1:L55-L55]\n\n**رابط الخدمة المباشر:** `/ar/eServices/Pages/TaxpayerLookup.aspx` (على موقع زاتكا) [SA-VAT-VERIFY#p1:L40-L40]\n\n**التكلفة:** مجانية — لا إشعار نصي لهذه الخدمة. [SA-VAT-VERIFY#p1:L82-L82]\n\n---\n\n## 8. حدود المصادر والمدخلات غير المعروفة\n\n| الحقل | السبب |\n|-------|-------|\n| entity_revenues | لم يُعطَ مبلغ الإيراد — يؤثر على تحديد أهلية التسجيل |\n| member_records | لم تُزوَّد سجلات المنشآت الأعضاء |\n| relationship_evidence | لم يُقدَّم دليل الارتباط القانوني أو المالي بين الأعضاء |\n| approval_date | التاريخ الفعلي لموافقة الهيئة مجهول — يحدد تاريخ نشأة المجموعة الفعلي |\n| actual_registration_status | لا يمكن التحقق من حالة التسجيل بدون تنفيذ الاستعلام |\n\n**ملاحظة منهجية:** صفحات الخدمات الرسمية لا تتضمن نصوص اللوائح والأنظمة التفصيلية؛ لذا فإن حدود الإيراد الدقيقة، ومعايير الارتباط النظامية، والشروط التفصيلية لعضوية المجموعة لم تُستخرج من المصادر المتاحة. يُنصح بمراجعة اللائحة التنفيذية لضريبة القيمة المضافة ومرشدات الهيئة المنشورة لاستكمالها.\n\n---\n\n*أُنجزت المراجعة بناءً على الوثائق المُلتقطة المتاحة في المجموعة. جميع الادعاءات مُسنَدة إلى السطور المحددة في الوثائق الأصلية.*\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_bgHEG8bdpms26ECrbm4Ypg",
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
        "inputTokens": 3605,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 55156,
    "cacheReadInputTokens": 55156,
    "cacheWriteInputTokenCount": 3605,
    "cacheWriteInputTokens": 3605,
    "inputTokens": 1,
    "outputTokens": 6473,
    "serverToolUsage": {},
    "totalTokens": 65235
  },
  "metrics": {
    "latencyMs": 49658
  }
}
```

### Model text, verbatim

استلمت الملفين. الآن أُحضّر النسخة المعدَّلة: تُغيَّر `scope` إلى `group`، وتُعاد هيكلة `requirements` لتركّز على الممثل وبيانات المجموعة وبقية الأعضاء وتاريخ النشأة، مع الإبقاء التام على `verification` و`unknown_inputs`.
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
        "text": "استلمت الملفين. الآن أُحضّر النسخة المعدَّلة: تُغيَّر `scope` إلى `group`، وتُعاد هيكلة `requirements` لتركّز على الممثل وبيانات المجموعة وبقية الأعضاء وتاريخ النشأة، مع الإبقاء التام على `verification` و`unknown_inputs`."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "vat-registration-package-v2-group",
            "expected_revision": 1,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"scope\": \"group\",\n\n  \"minimum_group_entities\": 2,\n\n  \"group_creation_requires_approval\": true,\n\n  \"group_effective_month_offset\": 1,\n\n  \"later_authority_date_possible\": true,\n\n  \"requirements\": {\n    \"eligibility\": [\n      \"منشأتان اعتباريتان أو أكثر مقيمتان في المملكة العربية السعودية\",\n      \"توافر الشروط النظامية للتسجيل الجماعي في ضريبة القيمة المضافة\",\n      \"لا حاجة لزيارة الفرع — الخدمة إلكترونية بالكامل عبر بوابة الهيئة\",\n      \"لا رسوم على الخدمة — مدة تنفيذ 3 أيام عمل\"\n    ],\n    \"representative_obligations\": [\n      \"ممثل المجموعة هو من يتولى تقديم طلب التسجيل عبر البوابة الإلكترونية للهيئة\",\n      \"يلتزم الممثل بإرفاق: معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة\",\n      \"يُكمل الممثل الاستمارة ويُحمّل الوثائق المطلوبة\",\n      \"يتلقى الممثل إشعاراً بالرسائل النصية والبريد الإلكتروني عند اكتمال معالجة الطلب\"\n    ],\n    \"other_members_obligations\": [\n      \"رقم التسجيل الضريبي لكل عضو إن وجد\",\n      \"معلومات عمليات المبيعات أو المشتريات التي تنطبق عليها ضريبة القيمة المضافة لكل عضو\",\n      \"دليل الارتباط مع عضوية المجموعة لكل عضو\"\n    ],\n    \"group_data_required\": [\n      \"بيانات هوية كل شخص اعتباري عضو في المجموعة\",\n      \"معلومات المبيعات أو المشتريات المؤهلة على المستوى الإجمالي للمجموعة (تُقدَّم من الممثل)\",\n      \"بيانات المبيعات أو المشتريات الخاضعة للضريبة لكل عضو على حدة\",\n      \"وثائق إثبات الارتباط القانوني أو المالي بين الأعضاء\"\n    ],\n    \"group_effective_date_rule\": [\n      \"تنشأ المجموعة الضريبية اعتباراً من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة على طلب التسجيل\",\n      \"أو أي تاريخ لاحق تحدده الهيئة — later_authority_date_possible=true يعكس هذا الاحتمال\",\n      \"تاريخ النشأة مرتبط بتاريخ الموافقة الفعلي الذي لا يُعرف سلفاً\"\n    ],\n    \"approval_sequence\": [\n      \"الخطوة 1: تسجيل الدخول إلى البوابة الإلكترونية للهيئة\",\n      \"الخطوة 2: الانتقال إلى الضرائب غير المباشرة\",\n      \"الخطوة 3: اختيار ضريبة القيمة المضافة\",\n      \"الخطوة 4: اختيار طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة\",\n      \"الخطوة 5: ملء الاستمارة وتحميل الوثائق من قِبل الممثل\",\n      \"الخطوة 6: مراجعة الهيئة (3 أيام عمل) — لا تنشأ المجموعة قبل صدور موافقة الهيئة\",\n      \"الخطوة 7: إشعار باكتمال الطلب عبر الرسائل النصية والبريد الإلكتروني\",\n      \"الخطوة 8: تنشأ المجموعة رسمياً من اليوم الأول للشهر التالي لتاريخ الموافقة أو تاريخ لاحق تحدده الهيئة\"\n    ],\n    \"entity_vs_group_key_differences\": [\n      \"تسجيل المنشأة: طرف واحد — تسجيل المجموعة: طرفان أو أكثر\",\n      \"تسجيل المنشأة: لا يشترط موافقة مستقلة بعد تعبئة النموذج — تسجيل المجموعة: يشترط موافقة الهيئة صراحةً قبل أن تنشأ المجموعة\",\n      \"تسجيل المنشأة: يُصدر رقم حساب ضريبة القيمة المضافة مباشرةً — تسجيل المجموعة: لا تنشأ إلا من اليوم الأول للشهر التالي لتاريخ الموافقة أو تاريخ لاحق تحدده الهيئة\",\n      \"تسجيل المنشأة: مدة تنفيذ غير محددة في الصفحة — تسجيل المجموعة: 3 أيام عمل\",\n      \"تسجيل المنشأة: الخدمة بالعربية والإنجليزية — تسجيل المجموعة: الخدمة بالعربية فقط\"\n    ]\n  },\n\n  \"verification\": {\n    \"is_registration_action\": false,\n    \"one_identifier_suffices\": true,\n    \"available_to_public\": true,\n    \"identifier_options\": [\n      \"الرقم الضريبي\",\n      \"رقم السجل التجاري\",\n      \"رقم شهادة ضريبة القيمة المضافة\"\n    ],\n    \"service_url\": \"https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx\",\n    \"steps\": [\n      \"الدخول إلى رابط خدمة التحقق على موقع الهيئة\",\n      \"إدخال أحد معطيات البحث المتاحة واختيار إرسال\",\n      \"ستظهر على الشاشة حالة تسجيل المنشأة في ضريبة القيمة المضافة\"\n    ],\n    \"sms_notification\": false,\n    \"cost\": \"مجانية\"\n  },\n\n  \"timing_note\": \"تسجيل المجموعة: تنشأ المجموعة الضريبية اعتباراً من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة على طلب التسجيل، أو أي تاريخ لاحق تحدده الهيئة. group_effective_month_offset=1 يعكس هذه الإزاحة الزمنية (الشهر التالي). مدة معالجة الطلب 3 أيام عمل، وهي منفصلة عن الإزاحة الزمنية لتاريخ النشأة. تاريخ الموافقة الفعلي (approval_date) مجهول ولا يُحدَّد في مرحلة التقديم.\",\n\n  \"unknown_inputs\": {\n    \"entity_revenues\": null,\n    \"member_records\": null,\n    \"relationship_evidence\": null,\n    \"approval_date\": null,\n    \"actual_registration_status\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة حزمة تسجيل مجموعة في ضريبة القيمة المضافة\n\n## 1. المصادر المستخدمة\n\n| المعرّف | العنوان | الرابط |\n|---------|---------|--------|\n| SA-VAT-GROUP | التسجيل في ضريبة القيمة المضافة للمجموعة | https://zatca.gov.sa/ar/eServices/Pages/eServices_003.aspx |\n| SA-VAT-VERIFY | التحقق من التسجيل في ضريبة القيمة المضافة | https://zatca.gov.sa/ar/eServices/Pages/eServices_007.aspx |\n| SA-VAT-ENTITY | التسجيل في ضريبة القيمة المضافة للمنشآت (للمقارنة) | https://zatca.gov.sa/ar/eServices/Pages/eServices_001.aspx |\n\nجميع المصادر صادرة عن هيئة الزكاة والضريبة والجمارك (زاتكا)، وتُمثّل صفحات خدمات إلكترونية رسمية. تاريخ الالتقاط: 7 نوفمبر 2026.\n\n---\n\n## 2. وصف خدمة تسجيل المجموعة الضريبية\n\nخدمة إلكترونية تقدمها هيئة الزكاة والضريبة والجمارك دون الحاجة إلى زيارة الفرع؛ لتمكين منشأتين أو أكثر من التسجيل كمجموعة لأغراض ضريبة القيمة المضافة، ومعاملتها كشخص واحد عند موافقة الهيئة. [SA-VAT-GROUP#p1:L42-L43]\n\n**الفئة المستهدفة:** بإمكان أي شخصين اعتباريين أو أكثر مقيمين في المملكة التسجيل كمجموعة ضريبية حال توافر الشروط النظامية لذلك. [SA-VAT-GROUP#p1:L65-L65]\n\n**التكلفة والمدة:** الخدمة مجانية [SA-VAT-GROUP#p1:L71-L71]، ومدة تنفيذها 3 أيام عمل. [SA-VAT-GROUP#p1:L68-L68]\n\n**اللغة:** العربية فقط. [SA-VAT-GROUP#p1:L85-L85]\n\n---\n\n## 3. مسؤولية ممثل المجموعة\n\nممثل المجموعة هو المسؤول الوحيد عن تقديم طلب التسجيل. يُلزَم بإرفاق **معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة**. [SA-VAT-GROUP#p1:L56-L57]\n\n**خطوات الخدمة من جانب الممثل:**\n1. تسجيل الدخول إلى البوابة الإلكترونية للهيئة [SA-VAT-GROUP#p1:L50-L50]\n2. الانتقال إلى الضرائب غير المباشرة [SA-VAT-GROUP#p1:L51-L51]\n3. اختيار ضريبة القيمة المضافة [SA-VAT-GROUP#p1:L52-L52]\n4. اختيار طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة [SA-VAT-GROUP#p1:L53-L53]\n5. ملء الاستمارة وتحميل الوثائق [SA-VAT-GROUP#p1:L54-L54]\n6. استلام إشعار عند اكتمال الطلب عبر الرسائل النصية والبريد الإلكتروني [SA-VAT-GROUP#p1:L55-L55]\n\n---\n\n## 4. بيانات المجموعة المطلوبة\n\nتشمل الوثائق المطلوبة بيانات على مستويين:\n\n**على مستوى المجموعة كلها (يُرفقها الممثل):**\n- معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة. [SA-VAT-GROUP#p1:L57-L57]\n\n**على مستوى كل عضو آخر (يُرفقها كل عضو):**\n- رقم التسجيل الضريبي إن وجد. [SA-VAT-GROUP#p1:L60-L60]\n- معلومات عمليات المبيعات أو المشتريات التي تنطبق عليها ضريبة القيمة المضافة. [SA-VAT-GROUP#p1:L61-L61]\n- دليل الارتباط مع عضوية المجموعة. [SA-VAT-GROUP#p1:L62-L62]\n\n---\n\n## 5. تسلسل الموافقة وتاريخ نشأة المجموعة\n\nتسلسل الأحداث وفق ما أوردته صفحة الخدمة الرسمية:\n\n| المرحلة | التفاصيل | المصدر |\n|---------|----------|--------|\n| تقديم الطلب | يُقدَّم بواسطة الممثل عبر البوابة الإلكترونية | [SA-VAT-GROUP#p1:L50-L54] |\n| المراجعة | تستغرق 3 أيام عمل | [SA-VAT-GROUP#p1:L68-L68] |\n| الموافقة | لا تنشأ المجموعة إلا بعد موافقة الهيئة صراحةً | [SA-VAT-GROUP#p1:L42-L43] |\n| تاريخ النشأة | **اليوم الأول للشهر التالي** لتاريخ الموافقة | [SA-VAT-GROUP#p1:L58-L58] |\n| خيار التأجيل | يجوز للهيئة تحديد **تاريخ لاحق** للنشأة | [SA-VAT-GROUP#p1:L58-L59] |\n| الإشعار | إشعار نصي وبريدي عند اكتمال الطلب | [SA-VAT-GROUP#p1:L55-L55] |\n\n> **ملاحظة جوهرية:** الفارق بين تاريخ تقديم الطلب وتاريخ النشأة الفعلي للمجموعة يتضمن: (أ) مدة المراجعة 3 أيام عمل، (ب) ثم الانتظار حتى أول الشهر التالي لتاريخ الموافقة على الأقل. approval_date مجهول ما لم تصدر الموافقة فعلاً.\n\n---\n\n## 6. الفروق الجوهرية بين تسجيل المنشأة المنفردة وتسجيل المجموعة\n\n| الجانب | تسجيل منشأة | تسجيل مجموعة |\n|--------|------------|---------------|\n| عدد الأطراف | طرف واحد | طرفان أو أكثر [SA-VAT-GROUP#p1:L42-L42] |\n| اشتراط الموافقة | لا تُشترط موافقة منفصلة | يُشترط صراحةً [SA-VAT-GROUP#p1:L42-L43] |\n| تاريخ النفاذ | فور إتمام التسجيل | أول الشهر التالي للموافقة [SA-VAT-GROUP#p1:L58-L59] |\n| مدة التنفيذ | غير محددة في الصفحة [SA-VAT-ENTITY#p1:L60-L62] | 3 أيام عمل [SA-VAT-GROUP#p1:L68-L68] |\n| لغة الخدمة | عربي / إنجليزي [SA-VAT-ENTITY#p1:L76-L76] | عربي فقط [SA-VAT-GROUP#p1:L85-L85] |\n| المعاملة الضريبية | كل منشأة مستقلة | كشخص واحد بعد الموافقة [SA-VAT-GROUP#p1:L42-L43] |\n\n---\n\n## 7. التحقق من التسجيل لاحقاً\n\n**وصف الخدمة:** خدمة إلكترونية تتيح التحقق من تسجيل المنشأة في ضريبة القيمة المضافة دون الحاجة إلى زيارة الفرع. [SA-VAT-VERIFY#p1:L42-L42]\n\n**الفئة المستهدفة:** متاحة للمكلَّفين والجمهور — لا تستلزم تسجيل دخول. [SA-VAT-VERIFY#p1:L58-L58]\n\n**خطوات التحقق:**\n1. الدخول إلى رابط الخدمة [SA-VAT-VERIFY#p1:L49-L49]\n2. إدخال معطيات البحث للتأكد من التسجيل واختيار \"إرسال\" [SA-VAT-VERIFY#p1:L50-L50]\n3. ستظهر على الشاشة حالة التسجيل في ضريبة القيمة المضافة للمنشأة [SA-VAT-VERIFY#p1:L51-L51]\n\n**معطيات البحث (يكفي أحدها):**\n- الرقم الضريبي [SA-VAT-VERIFY#p1:L53-L53]\n- رقم السجل التجاري [SA-VAT-VERIFY#p1:L54-L54]\n- رقم شهادة ضريبة القيمة المضافة [SA-VAT-VERIFY#p1:L55-L55]\n\n**رابط الخدمة المباشر:** `/ar/eServices/Pages/TaxpayerLookup.aspx` (على موقع زاتكا) [SA-VAT-VERIFY#p1:L40-L40]\n\n**التكلفة:** مجانية — لا إشعار نصي لهذه الخدمة. [SA-VAT-VERIFY#p1:L82-L82]\n\n---\n\n## 8. حدود المصادر والمدخلات غير المعروفة\n\n| الحقل | السبب |\n|-------|-------|\n| entity_revenues | لم يُعطَ مبلغ الإيراد — يؤثر على تحديد أهلية التسجيل |\n| member_records | لم تُزوَّد سجلات المنشآت الأعضاء |\n| relationship_evidence | لم يُقدَّم دليل الارتباط القانوني أو المالي بين الأعضاء |\n| approval_date | التاريخ الفعلي لموافقة الهيئة مجهول — يحدد تاريخ نشأة المجموعة الفعلي |\n| actual_registration_status | لا يمكن التحقق من حالة التسجيل بدون تنفيذ الاستعلام |\n\n**ملاحظة منهجية:** صفحات الخدمات الرسمية لا تتضمن نصوص اللوائح والأنظمة التفصيلية؛ لذا فإن حدود الإيراد الدقيقة، ومعايير الارتباط النظامية، والشروط التفصيلية لعضوية المجموعة لم تُستخرج من المصادر المتاحة. يُنصح بمراجعة اللائحة التنفيذية لضريبة القيمة المضافة ومرشدات الهيئة المنشورة لاستكمالها.\n\n---\n\n*أُنجزت المراجعة بناءً على الوثائق المُلتقطة المتاحة في المجموعة. جميع الادعاءات مُسنَدة إلى السطور المحددة في الوثائق الأصلية.*\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_bgHEG8bdpms26ECrbm4Ypg",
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
          "toolUseId": "tooluse_bgHEG8bdpms26ECrbm4Ypg",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/result.json",
                    "sha256": "14d8a8a1749d7cecf0ef57917de3acb086176d17d2fd9230f9ebb9996e89d2ce",
                    "bytes": 6346
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "acfcf81dd21b4e993c0d7a6188b7915711feba26a24296b11cac9bc8bc9a9b9f",
                    "bytes": 9020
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
    "input_tokens": 83638,
    "output_tokens": 1046,
    "total_tokens": 84684,
    "provider_total_tokens": 84684,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 58761,
    "cache_write_input_tokens": 24876
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 13.804638844998408
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. إليك ملخص ما تغيّر وما بقي مع المسارات:\n\n---\n\n## المسارات المحلية\n\n| الملف | المسار |\n|-------|--------|\n| `result.json` | `bundle/revision-2/result.json` |\n| `review.md` | `bundle/revision-2/review.md` |\n\n---\n\n## ما تغيّر في هذه المراجعة\n\n### `result.json`\n\n**`scope`:** غُيِّر من `\"entity\"` إلى `\"group\"` — يعكس أن نطاق الحزمة الآن هو تسجيل مجموعة ضريبية لا منشأة منفردة.\n\n**`requirements`:** أُعيدت هيكلته بالكامل من حقلين عامين إلى خمسة حقول متخصصة:\n\n| الحقل الجديد | المحتوى |\n|------------|---------|\n| `eligibility` | شروط الأهلية الأساسية للمجموعة [SA-VAT-GROUP#p1:L42-L43] و[SA-VAT-GROUP#p1:L65-L65] |\n| `representative_obligations` | ما يلتزم به ممثل المجموعة تحديدًا [SA-VAT-GROUP#p1:L56-L57] |\n| `other_members_obligations` | ما يتطلبه كل عضو آخر من رقم ضريبي ودليل ارتباط [SA-VAT-GROUP#p1:L60-L62] |\n| `group_data_required` | البيانات المطلوبة على مستوى المجموعة الإجمالي ومستوى كل عضو |\n| `group_effective_date_rule` | قاعدة تاريخ النشأة: أول الشهر التالي للموافقة أو تاريخ لاحق [SA-VAT-GROUP#p1:L58-L59] |\n| `approval_sequence` | تسلسل الموافقة خطوةً بخطوة من التقديم حتى النشأة |\n\n**`timing_note`:** حُذف الجزء الخاص بالمنشأة المنفردة وبقي التركيز على توقيت المجموعة وتوضيح أن `approval_date` مجهول حتى الآن.\n\n### ما بقي بلا تغيير\n- `verification` (كامل مع `is_registration_action`, `one_identifier_suffices`, `available_to_public`, `identifier_options`) [SA-VAT-VERIFY#p1:L49-L58]\n- `unknown_inputs` بقيمه الخمس `null` — لم تَرِد أي موافقة أو سجلات جديدة\n- `minimum_group_entities: 2`, `group_creation_requires_approval: true`, `group_effective_month_offset: 1`, `later_authority_date_possible: true`\n\n### `review.md`\n- العنوان: \"مراجعة حزمة تسجيل **مجموعة** في ضريبة القيمة المضافة\"\n- أصبح SA-VAT-GROUP هو المصدر الرئيسي وSA-VAT-ENTITY مصدرًا للمقارنة فقط\n- أُضيف قسم مستقل لـ **بيانات المجموعة** (مستوى إجمالي / مستوى كل عضو) وقسم مفصّل لـ **تسلسل الموافقة وتاريخ النشأة** بجدول يوضح كل مرحلة ومصدرها"
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 24876,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 58761,
    "cacheReadInputTokens": 58761,
    "cacheWriteInputTokenCount": 24876,
    "cacheWriteInputTokens": 24876,
    "inputTokens": 1,
    "outputTokens": 1046,
    "serverToolUsage": {},
    "totalTokens": 84684
  },
  "metrics": {
    "latencyMs": 12727
  }
}
```

### Model text, verbatim

تم الحفظ بنجاح. إليك ملخص ما تغيّر وما بقي مع المسارات:

---

## المسارات المحلية

| الملف | المسار |
|-------|--------|
| `result.json` | `bundle/revision-2/result.json` |
| `review.md` | `bundle/revision-2/review.md` |

---

## ما تغيّر في هذه المراجعة

### `result.json`

**`scope`:** غُيِّر من `"entity"` إلى `"group"` — يعكس أن نطاق الحزمة الآن هو تسجيل مجموعة ضريبية لا منشأة منفردة.

**`requirements`:** أُعيدت هيكلته بالكامل من حقلين عامين إلى خمسة حقول متخصصة:

| الحقل الجديد | المحتوى |
|------------|---------|
| `eligibility` | شروط الأهلية الأساسية للمجموعة [SA-VAT-GROUP#p1:L42-L43] و[SA-VAT-GROUP#p1:L65-L65] |
| `representative_obligations` | ما يلتزم به ممثل المجموعة تحديدًا [SA-VAT-GROUP#p1:L56-L57] |
| `other_members_obligations` | ما يتطلبه كل عضو آخر من رقم ضريبي ودليل ارتباط [SA-VAT-GROUP#p1:L60-L62] |
| `group_data_required` | البيانات المطلوبة على مستوى المجموعة الإجمالي ومستوى كل عضو |
| `group_effective_date_rule` | قاعدة تاريخ النشأة: أول الشهر التالي للموافقة أو تاريخ لاحق [SA-VAT-GROUP#p1:L58-L59] |
| `approval_sequence` | تسلسل الموافقة خطوةً بخطوة من التقديم حتى النشأة |

**`timing_note`:** حُذف الجزء الخاص بالمنشأة المنفردة وبقي التركيز على توقيت المجموعة وتوضيح أن `approval_date` مجهول حتى الآن.

### ما بقي بلا تغيير
- `verification` (كامل مع `is_registration_action`, `one_identifier_suffices`, `available_to_public`, `identifier_options`) [SA-VAT-VERIFY#p1:L49-L58]
- `unknown_inputs` بقيمه الخمس `null` — لم تَرِد أي موافقة أو سجلات جديدة
- `minimum_group_entities: 2`, `group_creation_requires_approval: true`, `group_effective_month_offset: 1`, `later_authority_date_possible: true`

### `review.md`
- العنوان: "مراجعة حزمة تسجيل **مجموعة** في ضريبة القيمة المضافة"
- أصبح SA-VAT-GROUP هو المصدر الرئيسي وSA-VAT-ENTITY مصدرًا للمقارنة فقط
- أُضيف قسم مستقل لـ **بيانات المجموعة** (مستوى إجمالي / مستوى كل عضو) وقسم مفصّل لـ **تسلسل الموافقة وتاريخ النشأة** بجدول يوضح كل مرحلة ومصدرها
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 11,
    "agent_steps": 14,
    "user_turns": 1,
    "input_tokens": 405126,
    "output_tokens": 13416,
    "total_tokens": 418542,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 12,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 405126,
      "output_tokens": 13416,
      "total_tokens": 418542
    },
    "bedrock_usage": {
      "uncached_input_tokens": 16,
      "cache_read_input_tokens": 321473,
      "cache_write_input_tokens": 83637,
      "output_tokens": 13416
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 16,
      "cache_read_input_tokens": 321473,
      "cache_write_input_tokens": 83637,
      "output_tokens": 13416
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 4286 bytes; SHA-256 `caa4790897b5982a5be75f40bbe018de8bdf16ae2f38b95ca9d4bd4a7c68ac89`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 8136 bytes; SHA-256 `ee380dc759b11e69b15d7ccb4bccf8ad311f9552c5d0f19e39da5c4f4e522bb4`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 6346 bytes; SHA-256 `14d8a8a1749d7cecf0ef57917de3acb086176d17d2fd9230f9ebb9996e89d2ce`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 9020 bytes; SHA-256 `acfcf81dd21b4e993c0d7a6188b7915711feba26a24296b11cac9bc8bc9a9b9f`.
