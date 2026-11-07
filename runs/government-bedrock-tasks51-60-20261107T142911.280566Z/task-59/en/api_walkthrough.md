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
        "text": "حضّر حزمة تسجيل منشأة في ضريبة القيمة المضافة في السعودية مع تمييز التسجيل كمجموعة عن تسجيل منشأة، وبيّن كيف نتحقق لاحقاً من التسجيل وفق الخدمة الرسمية. لا أعطي سجلات منشآت أو مبالغ إيراد. احفظ result.json بمفاتيح scope,minimum_group_entities,group_creation_requires_approval,group_effective_month_offset,later_authority_date_possible,requirements,verification,timing_note,unknown_inputs. scope هو entity أو group، والحقول الخاصة بالمجموعة تظل وصفاً مقارناً لقواعدها في الحالتين. verification يحتوي is_registration_action,one_identifier_suffices,available_to_public قيماً منطقية وidentifier_options قائمة. unknown_inputs يحتوي entity_revenues,member_records,relationship_evidence,approval_date,actual_registration_status بقيم null. اكتب review.md بالمستندات ومسؤولية الممثل والأعضاء وتسلسل الموافقة والتحقق وحدود المصادر. احفظ جميع الملفات المطلوبة معاً في أحدث حزمة مكتملة، وافحص تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح الحرة بالعربية؛ أسماء الحقول المذكورة هي عقد الملفات."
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
    "input_tokens": 8595,
    "output_tokens": 70,
    "total_tokens": 8665,
    "provider_total_tokens": 8665,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 7565,
    "cache_write_input_tokens": 1027
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9379656940000132
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأبدأ بالبحث في الوثائق المتاحة للحصول على المعلومات الرسمية أولاً."
        },
        {
          "toolUse": {
            "input": {},
            "name": "list_documents",
            "toolUseId": "tooluse_NFqcy9L9u0vdFTf59fLHkl",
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
        "inputTokens": 1027,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 7565,
    "cacheReadInputTokens": 7565,
    "cacheWriteInputTokenCount": 1027,
    "cacheWriteInputTokens": 1027,
    "inputTokens": 3,
    "outputTokens": 70,
    "serverToolUsage": {},
    "totalTokens": 8665
  },
  "metrics": {
    "latencyMs": 1236
  }
}
```

### Model text, verbatim

سأبدأ بالبحث في الوثائق المتاحة للحصول على المعلومات الرسمية أولاً.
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
        "text": "سأبدأ بالبحث في الوثائق المتاحة للحصول على المعلومات الرسمية أولاً."
      },
      {
        "toolUse": {
          "input": {},
          "name": "list_documents",
          "toolUseId": "tooluse_NFqcy9L9u0vdFTf59fLHkl",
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
          "toolUseId": "tooluse_NFqcy9L9u0vdFTf59fLHkl",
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
    "input_tokens": 9213,
    "output_tokens": 110,
    "total_tokens": 9323,
    "provider_total_tokens": 9323,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8592,
    "cache_write_input_tokens": 620
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.3050893539984827
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "ممتاز، ثلاث وثائق متاحة. أقرأها واحدة تلو الأخرى."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "SA-VAT-ENTITY",
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_VIgL8jIHfJoXhtasV4MpOn",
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
        "inputTokens": 620,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8592,
    "cacheReadInputTokens": 8592,
    "cacheWriteInputTokenCount": 620,
    "cacheWriteInputTokens": 620,
    "inputTokens": 1,
    "outputTokens": 110,
    "serverToolUsage": {},
    "totalTokens": 9323
  },
  "metrics": {
    "latencyMs": 1555
  }
}
```

### Model text, verbatim

ممتاز، ثلاث وثائق متاحة. أقرأها واحدة تلو الأخرى.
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
        "text": "ممتاز، ثلاث وثائق متاحة. أقرأها واحدة تلو الأخرى."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "SA-VAT-ENTITY",
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_VIgL8jIHfJoXhtasV4MpOn",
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
          "toolUseId": "tooluse_VIgL8jIHfJoXhtasV4MpOn",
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
                  },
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
    "input_tokens": 13948,
    "output_tokens": 90,
    "total_tokens": 14038,
    "provider_total_tokens": 14038,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9212,
    "cache_write_input_tokens": 4735
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.011160663998453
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
              "start_line": 121,
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_7EnRCowPK9jf9I03Dyd8Ai",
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
        "inputTokens": 4735,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9212,
    "cacheReadInputTokens": 9212,
    "cacheWriteInputTokenCount": 4735,
    "cacheWriteInputTokens": 4735,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 14038
  },
  "metrics": {
    "latencyMs": 1310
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
            "start_line": 121,
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_7EnRCowPK9jf9I03Dyd8Ai",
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
          "toolUseId": "tooluse_7EnRCowPK9jf9I03Dyd8Ai",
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
                "start_line": 121,
                "end_line": 240,
                "next_line": 241,
                "lines": [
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
                  },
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
    "input_tokens": 18894,
    "output_tokens": 90,
    "total_tokens": 18984,
    "provider_total_tokens": 18984,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13947,
    "cache_write_input_tokens": 4946
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.123800494999159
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
              "start_line": 241,
              "max_lines": 30
            },
            "name": "read_document",
            "toolUseId": "tooluse_1nS6nVf6HpRrwDvJ6xYSjZ",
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
        "inputTokens": 4946,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13947,
    "cacheReadInputTokens": 13947,
    "cacheWriteInputTokenCount": 4946,
    "cacheWriteInputTokens": 4946,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 18984
  },
  "metrics": {
    "latencyMs": 1375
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
            "start_line": 241,
            "max_lines": 30
          },
          "name": "read_document",
          "toolUseId": "tooluse_1nS6nVf6HpRrwDvJ6xYSjZ",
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
          "toolUseId": "tooluse_1nS6nVf6HpRrwDvJ6xYSjZ",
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
                "start_line": 241,
                "end_line": 270,
                "next_line": null,
                "lines": [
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
    "input_tokens": 20707,
    "output_tokens": 131,
    "total_tokens": 20838,
    "provider_total_tokens": 20838,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18893,
    "cache_write_input_tokens": 1813
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.870111664000433
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لاحظت أن تفاصيل الشروط والمستندات ليست مفصّلة في النص المستخرج. سأقرأ وثيقة المجموعة الآن."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "SA-VAT-GROUP",
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_Qn4kpXnrZREC96o8nw9eJw",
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
        "inputTokens": 1813,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18893,
    "cacheReadInputTokens": 18893,
    "cacheWriteInputTokenCount": 1813,
    "cacheWriteInputTokens": 1813,
    "inputTokens": 1,
    "outputTokens": 131,
    "serverToolUsage": {},
    "totalTokens": 20838
  },
  "metrics": {
    "latencyMs": 2130
  }
}
```

### Model text, verbatim

لاحظت أن تفاصيل الشروط والمستندات ليست مفصّلة في النص المستخرج. سأقرأ وثيقة المجموعة الآن.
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
        "text": "لاحظت أن تفاصيل الشروط والمستندات ليست مفصّلة في النص المستخرج. سأقرأ وثيقة المجموعة الآن."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "SA-VAT-GROUP",
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_Qn4kpXnrZREC96o8nw9eJw",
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
          "toolUseId": "tooluse_Qn4kpXnrZREC96o8nw9eJw",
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
    "input_tokens": 25256,
    "output_tokens": 89,
    "total_tokens": 25345,
    "provider_total_tokens": 25345,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20706,
    "cache_write_input_tokens": 4549
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.353573044998484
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
            "toolUseId": "tooluse_ErEDE15MxciIC2ZqDrB0F2",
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
        "inputTokens": 4549,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20706,
    "cacheReadInputTokens": 20706,
    "cacheWriteInputTokenCount": 4549,
    "cacheWriteInputTokens": 4549,
    "inputTokens": 1,
    "outputTokens": 89,
    "serverToolUsage": {},
    "totalTokens": 25345
  },
  "metrics": {
    "latencyMs": 1454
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
          "toolUseId": "tooluse_ErEDE15MxciIC2ZqDrB0F2",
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
          "toolUseId": "tooluse_ErEDE15MxciIC2ZqDrB0F2",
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
    "input_tokens": 28500,
    "output_tokens": 90,
    "total_tokens": 28590,
    "provider_total_tokens": 28590,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25255,
    "cache_write_input_tokens": 3244
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.5238178230029007
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن أقرأ وثيقة التحقق."
        },
        {
          "toolUse": {
            "input": {
              "document_id": "SA-VAT-VERIFY",
              "max_lines": 120
            },
            "name": "read_document",
            "toolUseId": "tooluse_ndQS4P3aTzAMpZ10QEs3gX",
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
    "cacheReadInputTokenCount": 25255,
    "cacheReadInputTokens": 25255,
    "cacheWriteInputTokenCount": 3244,
    "cacheWriteInputTokens": 3244,
    "inputTokens": 1,
    "outputTokens": 90,
    "serverToolUsage": {},
    "totalTokens": 28590
  },
  "metrics": {
    "latencyMs": 1655
  }
}
```

### Model text, verbatim

الآن أقرأ وثيقة التحقق.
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
        "text": "الآن أقرأ وثيقة التحقق."
      },
      {
        "toolUse": {
          "input": {
            "document_id": "SA-VAT-VERIFY",
            "max_lines": 120
          },
          "name": "read_document",
          "toolUseId": "tooluse_ndQS4P3aTzAMpZ10QEs3gX",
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
          "toolUseId": "tooluse_ndQS4P3aTzAMpZ10QEs3gX",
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
    "input_tokens": 33066,
    "output_tokens": 5669,
    "total_tokens": 38735,
    "provider_total_tokens": 38735,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28499,
    "cache_write_input_tokens": 4566
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 45.131405928001186
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "لديّ الآن جميع المعلومات الكافية من الوثائق الثلاث. سأبني الملفين الآن."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "vat-entity-registration-pkg-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"scope\": \"entity\",\n\n  \"_scope_note\": \"الحزمة تُعالج تسجيل منشأة (entity) وتُوضّح الفوارق مع تسجيل المجموعة (group) في الحقول المقارِنة.\",\n\n  \"minimum_group_entities\": {\n    \"entity_registration\": \"منشأة واحدة\",\n    \"group_registration\": \"منشأتان اعتباريتان أو أكثر مقيمتان في المملكة\",\n    \"source\": \"SA-VAT-GROUP#p1:L42-L43 | SA-VAT-GROUP#p1:L65-L65\"\n  },\n\n  \"group_creation_requires_approval\": {\n    \"entity_registration\": false,\n    \"group_registration\": true,\n    \"group_note\": \"تُعامَل المنشآت كشخص ضريبي واحد عند موافقة الهيئة على طلب التسجيل\",\n    \"source\": \"SA-VAT-GROUP#p1:L42-L43\"\n  },\n\n  \"group_effective_month_offset\": {\n    \"entity_registration\": \"غير محدد في المصدر\",\n    \"group_registration\": \"اليوم الأول من الشهر التالي لتاريخ موافقة الهيئة، أو أي تاريخ لاحق تحدده الهيئة\",\n    \"source\": \"SA-VAT-GROUP#p1:L58-L58\"\n  },\n\n  \"later_authority_date_possible\": {\n    \"entity_registration\": \"غير مذكور في المصدر\",\n    \"group_registration\": true,\n    \"group_note\": \"قد تُحدد الهيئة تاريخاً لاحقاً لسريان تسجيل المجموعة بعد الموافقة\",\n    \"source\": \"SA-VAT-GROUP#p1:L58-L58\"\n  },\n\n  \"requirements\": {\n    \"entity\": {\n      \"eligibility\": \"وصول الإيرادات السنوية لحد التسجيل الإلزامي أو الاختياري\",\n      \"target_audience\": \"المنشآت التي تمارس نشاطًا اقتصاديًا خاضعًا لضريبة القيمة المضافة\",\n      \"process_summary\": [\n        \"الدخول إلى الموقع الإلكتروني للهيئة وتسجيل الدخول إلى حساب المستفيد\",\n        \"الانتقال إلى تبويب الخدمات العامة\",\n        \"الانتقال إلى علامة التسجيل في ضريبة القيمة المضافة\",\n        \"تعبئة نموذج التسجيل\",\n        \"استلام إشعار بالرسائل النصية والبريد الإلكتروني عند اكتمال الطلب\"\n      ],\n      \"service_cost\": \"مجانية\",\n      \"processing_time_mentioned\": false,\n      \"sources\": [\n        \"SA-VAT-ENTITY#p1:L50-L55\",\n        \"SA-VAT-ENTITY#p1:L55-L55\",\n        \"SA-VAT-ENTITY#p1:L58-L58\",\n        \"SA-VAT-ENTITY#p1:L87-L87\"\n      ]\n    },\n    \"group_comparison\": {\n      \"eligibility\": \"أي شخصين اعتباريين أو أكثر مقيمين في المملكة مع توافر الشروط النظامية\",\n      \"representative_required_info\": [\n        \"معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة\"\n      ],\n      \"other_members_required_info\": [\n        \"رقم التسجيل الضريبي إن وجد\",\n        \"معلومات عمليات المبيعات أو المشتريات التي تنطبق عليها ضريبة القيمة المضافة\",\n        \"دليل الارتباط مع عضوية المجموعة\"\n      ],\n      \"process_summary\": [\n        \"تسجيل الدخول إلى البوابة الإلكترونية للهيئة\",\n        \"الانتقال إلى الضرائب غير المباشرة\",\n        \"اختيار ضريبة القيمة المضافة\",\n        \"اختيار طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة\",\n        \"ملء الاستمارة وتحميل الوثائق\",\n        \"استلام إشعار عند اكتمال الطلب\"\n      ],\n      \"service_cost\": \"لا يوجد رسوم\",\n      \"processing_days\": \"3 أيام عمل\",\n      \"language_available\": \"العربية فقط (مقارنةً بالعربية والإنجليزية لتسجيل المنشأة)\",\n      \"sources\": [\n        \"SA-VAT-GROUP#p1:L42-L43\",\n        \"SA-VAT-GROUP#p1:L50-L55\",\n        \"SA-VAT-GROUP#p1:L56-L62\",\n        \"SA-VAT-GROUP#p1:L64-L65\",\n        \"SA-VAT-GROUP#p1:L68-L68\",\n        \"SA-VAT-GROUP#p1:L71-L71\",\n        \"SA-VAT-GROUP#p1:L85-L85\"\n      ]\n    }\n  },\n\n  \"verification\": {\n    \"service_name\": \"التحقق من التسجيل في ضريبة القيمة المضافة\",\n    \"service_url\": \"https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx\",\n    \"is_registration_action\": false,\n    \"one_identifier_suffices\": true,\n    \"available_to_public\": true,\n    \"identifier_options\": [\n      \"الرقم الضريبي\",\n      \"رقم السجل التجاري\",\n      \"رقم شهادة ضريبة القيمة المضافة\"\n    ],\n    \"steps\": [\n      \"الدخول إلى رابط الخدمة\",\n      \"إدخال معطيات البحث للتأكد من التسجيل واختيار إرسال\",\n      \"ستظهر على الشاشة حالة التسجيل في ضريبة القيمة المضافة للمنشأة\"\n    ],\n    \"cost\": \"مجانية\",\n    \"sms_notification\": false,\n    \"sources\": [\n      \"SA-VAT-VERIFY#p1:L42-L42\",\n      \"SA-VAT-VERIFY#p1:L49-L51\",\n      \"SA-VAT-VERIFY#p1:L52-L55\",\n      \"SA-VAT-VERIFY#p1:L57-L58\",\n      \"SA-VAT-VERIFY#p1:L82-L82\"\n    ]\n  },\n\n  \"timing_note\": {\n    \"entity_service_issue_date\": \"15-04-2019 (10-08-1440هـ)\",\n    \"group_service_issue_date\": \"15-04-2019 (10-08-1440هـ)\",\n    \"verify_service_issue_date\": \"15-04-2019 (10-08-1440هـ)\",\n    \"document_capture_utc\": \"2026-11-07\",\n    \"caution\": \"تاريخ الالتقاط ليس تاريخ نفاذ؛ قد تتغير القواعد والحدود الإيرادية. تحقق من الموقع الرسمي لزاتكا للاطلاع على أحدث الأنظمة واللوائح.\",\n    \"sources\": [\n      \"SA-VAT-ENTITY#p1:L80-L80\",\n      \"SA-VAT-GROUP#p1:L89-L89\",\n      \"SA-VAT-VERIFY#p1:L79-L79\"\n    ]\n  },\n\n  \"unknown_inputs\": {\n    \"entity_revenues\": null,\n    \"member_records\": null,\n    \"relationship_evidence\": null,\n    \"approval_date\": null,\n    \"actual_registration_status\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة حزمة تسجيل المنشأة في ضريبة القيمة المضافة\n\n## المصادر المستخدمة\n\n| المعرّف | العنوان | الرابط | تاريخ الالتقاط |\n|---|---|---|---|\n| SA-VAT-ENTITY | التسجيل في ضريبة القيمة المضافة للمنشآت | https://zatca.gov.sa/ar/eServices/Pages/eServices_001.aspx | 2026-11-07 |\n| SA-VAT-GROUP | التسجيل في ضريبة القيمة المضافة للمجموعة | https://zatca.gov.sa/ar/eServices/Pages/eServices_003.aspx | 2026-11-07 |\n| SA-VAT-VERIFY | التحقق من التسجيل في ضريبة القيمة المضافة | https://zatca.gov.sa/ar/eServices/Pages/eServices_007.aspx | 2026-11-07 |\n\n> **تنبيه:** تواريخ الالتقاط ليست تواريخ نفاذ. الوثائق مستخرجة من صفحات الهيئة، ومراجعة الإنسان معلّقة (human_review_pending = true).\n\n---\n\n## أولاً: تسجيل المنشأة — المسؤولية والشروط\n\nالخدمة موجّهة لـ**المنشآت التي تمارس نشاطًا اقتصاديًا خاضعًا لضريبة القيمة المضافة** [SA-VAT-ENTITY#p1:L58-L58]، بشرط **وصول الإيرادات السنوية لحد التسجيل الإلزامي أو الاختياري** [SA-VAT-ENTITY#p1:L55-L55]. يتحمّل مقدّم الطلب مسؤولية صحة البيانات المُدخلة في نموذج التسجيل.\n\n**خطوات التنفيذ** [SA-VAT-ENTITY#p1:L50-L55]:\n1. الدخول إلى الموقع الإلكتروني للهيئة وتسجيل الدخول إلى حساب المستفيد.\n2. الانتقال إلى تبويب الخدمات العامة.\n3. الانتقال إلى علامة التسجيل في ضريبة القيمة المضافة.\n4. تعبئة نموذج التسجيل.\n5. استلام إشعار بالرسائل النصية والبريد الإلكتروني عند اكتمال الطلب.\n\n**التكلفة:** مجانية [SA-VAT-ENTITY#p1:L87-L87].  \n**اللغات:** العربية والإنجليزية [SA-VAT-ENTITY#p1:L76-L76].\n\n---\n\n## ثانياً: تسجيل المجموعة — الفوارق والمسؤولية\n\nتمكّن هذه الخدمة **منشأتين أو أكثر من التسجيل كمجموعة لأغراض ضريبة القيمة المضافة، ومعاملتها كشخص واحد عند موافقة الهيئة** [SA-VAT-GROUP#p1:L42-L43].\n\n### الفئة المستهدفة\nأي **شخصين اعتباريين أو أكثر مقيمين في المملكة** حال توافر الشروط النظامية [SA-VAT-GROUP#p1:L64-L65].\n\n### مسؤولية ممثل المجموعة\nيجب على ممثل المجموعة توفير [SA-VAT-GROUP#p1:L56-L58]:\n- معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة.\n\n### مسؤولية الأعضاء الآخرين\nيجب على كل عضو آخر توفير [SA-VAT-GROUP#p1:L59-L62]:\n- رقم التسجيل الضريبي إن وجد.\n- معلومات عمليات المبيعات أو المشتريات التي تنطبق عليها ضريبة القيمة المضافة.\n- **دليل الارتباط مع عضوية المجموعة** (إثبات العلاقة القانونية أو الاقتصادية).\n\n### تسلسل الموافقة والسريان\nتنشأ المجموعة الضريبية **اعتبارًا من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة** على طلب التسجيل، **أو أي تاريخ لاحق تحدده الهيئة** [SA-VAT-GROUP#p1:L58-L58].\n\n**خطوات التنفيذ** [SA-VAT-GROUP#p1:L50-L55]:\n1. تسجيل الدخول إلى البوابة الإلكترونية للهيئة.\n2. الانتقال إلى الضرائب غير المباشرة.\n3. اختيار ضريبة القيمة المضافة.\n4. اختيار \"طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة\".\n5. ملء الاستمارة وتحميل الوثائق.\n6. استلام إشعار عند اكتمال الطلب.\n\n**التكلفة:** لا يوجد رسوم [SA-VAT-GROUP#p1:L71-L71].  \n**مدة التنفيذ:** 3 أيام عمل [SA-VAT-GROUP#p1:L68-L68].  \n**اللغة:** العربية فقط [SA-VAT-GROUP#p1:L85-L85] (تختلف عن خدمة المنشأة التي تتيح الإنجليزية أيضًا).\n\n---\n\n## ثالثاً: التحقق من التسجيل لاحقًا\n\nتتيح خدمة **التحقق من التسجيل في ضريبة القيمة المضافة** [SA-VAT-VERIFY#p1:L42-L42] للجمهور والمكلّفين التحقق من حالة أي منشأة **دون الحاجة إلى زيارة الفرع** وبلا رسوم.\n\n**رابط الخدمة المباشر:** `https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx` [SA-VAT-VERIFY#p1:L40-L40]\n\n**خطوات التحقق** [SA-VAT-VERIFY#p1:L49-L51]:\n1. الدخول إلى رابط الخدمة.\n2. إدخال **أحد المعرّفات الثلاثة** واختيار \"إرسال\".\n3. تظهر حالة التسجيل مباشرةً على الشاشة.\n\n**المعرّفات المقبولة** [SA-VAT-VERIFY#p1:L52-L55] — يكفي **واحد** منها:\n- الرقم الضريبي\n- رقم السجل التجاري\n- رقم شهادة ضريبة القيمة المضافة\n\n**الفئة المستهدفة:** متاحة للمكلّفين والجمهور [SA-VAT-VERIFY#p1:L57-L58].  \n**إشعارات نصية:** لا تتوفر لهذه الخدمة [SA-VAT-VERIFY#p1:L82-L82].\n\n---\n\n## رابعاً: حدود المصادر والمدخلات المجهولة\n\n| الحقل | السبب |\n|---|---|\n| `entity_revenues` | لم تُقدَّم أرقام إيرادات؛ لا يمكن تحديد نوع التسجيل (إلزامي/اختياري) |\n| `member_records` | لم تُقدَّم سجلات المنشآت الأعضاء |\n| `relationship_evidence` | لم يُقدَّم دليل الارتباط بين المنشآت لأغراض المجموعة |\n| `approval_date` | تاريخ موافقة الهيئة غير معروف؛ يؤثر على تاريخ سريان المجموعة |\n| `actual_registration_status` | لا يمكن الجزم بحالة تسجيل فعلية قبل إجراء التحقق عبر الخدمة الرسمية |\n\n**ملاحظة عامة:** الوثائق المتاحة هي صفحات خدمات إلكترونية من موقع زاتكا؛ لا تتضمن النصوص التشريعية التفصيلية لنظام ضريبة القيمة المضافة ولا حدود الإيرادات الإلزامية والاختيارية بالأرقام. للاطلاع على الأنظمة الكاملة، يُرجع إلى قسم [الأنظمة واللوائح](https://zatca.gov.sa/ar/RulesRegulations/Pages/rules.aspx) في موقع الهيئة.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_k0wTZ1tJdXbgak1XyLzKTT",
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
    "cacheReadInputTokenCount": 28499,
    "cacheReadInputTokens": 28499,
    "cacheWriteInputTokenCount": 4566,
    "cacheWriteInputTokens": 4566,
    "inputTokens": 1,
    "outputTokens": 5669,
    "serverToolUsage": {},
    "totalTokens": 38735
  },
  "metrics": {
    "latencyMs": 44341
  }
}
```

### Model text, verbatim

لديّ الآن جميع المعلومات الكافية من الوثائق الثلاث. سأبني الملفين الآن.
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
        "text": "لديّ الآن جميع المعلومات الكافية من الوثائق الثلاث. سأبني الملفين الآن."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "vat-entity-registration-pkg-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"scope\": \"entity\",\n\n  \"_scope_note\": \"الحزمة تُعالج تسجيل منشأة (entity) وتُوضّح الفوارق مع تسجيل المجموعة (group) في الحقول المقارِنة.\",\n\n  \"minimum_group_entities\": {\n    \"entity_registration\": \"منشأة واحدة\",\n    \"group_registration\": \"منشأتان اعتباريتان أو أكثر مقيمتان في المملكة\",\n    \"source\": \"SA-VAT-GROUP#p1:L42-L43 | SA-VAT-GROUP#p1:L65-L65\"\n  },\n\n  \"group_creation_requires_approval\": {\n    \"entity_registration\": false,\n    \"group_registration\": true,\n    \"group_note\": \"تُعامَل المنشآت كشخص ضريبي واحد عند موافقة الهيئة على طلب التسجيل\",\n    \"source\": \"SA-VAT-GROUP#p1:L42-L43\"\n  },\n\n  \"group_effective_month_offset\": {\n    \"entity_registration\": \"غير محدد في المصدر\",\n    \"group_registration\": \"اليوم الأول من الشهر التالي لتاريخ موافقة الهيئة، أو أي تاريخ لاحق تحدده الهيئة\",\n    \"source\": \"SA-VAT-GROUP#p1:L58-L58\"\n  },\n\n  \"later_authority_date_possible\": {\n    \"entity_registration\": \"غير مذكور في المصدر\",\n    \"group_registration\": true,\n    \"group_note\": \"قد تُحدد الهيئة تاريخاً لاحقاً لسريان تسجيل المجموعة بعد الموافقة\",\n    \"source\": \"SA-VAT-GROUP#p1:L58-L58\"\n  },\n\n  \"requirements\": {\n    \"entity\": {\n      \"eligibility\": \"وصول الإيرادات السنوية لحد التسجيل الإلزامي أو الاختياري\",\n      \"target_audience\": \"المنشآت التي تمارس نشاطًا اقتصاديًا خاضعًا لضريبة القيمة المضافة\",\n      \"process_summary\": [\n        \"الدخول إلى الموقع الإلكتروني للهيئة وتسجيل الدخول إلى حساب المستفيد\",\n        \"الانتقال إلى تبويب الخدمات العامة\",\n        \"الانتقال إلى علامة التسجيل في ضريبة القيمة المضافة\",\n        \"تعبئة نموذج التسجيل\",\n        \"استلام إشعار بالرسائل النصية والبريد الإلكتروني عند اكتمال الطلب\"\n      ],\n      \"service_cost\": \"مجانية\",\n      \"processing_time_mentioned\": false,\n      \"sources\": [\n        \"SA-VAT-ENTITY#p1:L50-L55\",\n        \"SA-VAT-ENTITY#p1:L55-L55\",\n        \"SA-VAT-ENTITY#p1:L58-L58\",\n        \"SA-VAT-ENTITY#p1:L87-L87\"\n      ]\n    },\n    \"group_comparison\": {\n      \"eligibility\": \"أي شخصين اعتباريين أو أكثر مقيمين في المملكة مع توافر الشروط النظامية\",\n      \"representative_required_info\": [\n        \"معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة\"\n      ],\n      \"other_members_required_info\": [\n        \"رقم التسجيل الضريبي إن وجد\",\n        \"معلومات عمليات المبيعات أو المشتريات التي تنطبق عليها ضريبة القيمة المضافة\",\n        \"دليل الارتباط مع عضوية المجموعة\"\n      ],\n      \"process_summary\": [\n        \"تسجيل الدخول إلى البوابة الإلكترونية للهيئة\",\n        \"الانتقال إلى الضرائب غير المباشرة\",\n        \"اختيار ضريبة القيمة المضافة\",\n        \"اختيار طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة\",\n        \"ملء الاستمارة وتحميل الوثائق\",\n        \"استلام إشعار عند اكتمال الطلب\"\n      ],\n      \"service_cost\": \"لا يوجد رسوم\",\n      \"processing_days\": \"3 أيام عمل\",\n      \"language_available\": \"العربية فقط (مقارنةً بالعربية والإنجليزية لتسجيل المنشأة)\",\n      \"sources\": [\n        \"SA-VAT-GROUP#p1:L42-L43\",\n        \"SA-VAT-GROUP#p1:L50-L55\",\n        \"SA-VAT-GROUP#p1:L56-L62\",\n        \"SA-VAT-GROUP#p1:L64-L65\",\n        \"SA-VAT-GROUP#p1:L68-L68\",\n        \"SA-VAT-GROUP#p1:L71-L71\",\n        \"SA-VAT-GROUP#p1:L85-L85\"\n      ]\n    }\n  },\n\n  \"verification\": {\n    \"service_name\": \"التحقق من التسجيل في ضريبة القيمة المضافة\",\n    \"service_url\": \"https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx\",\n    \"is_registration_action\": false,\n    \"one_identifier_suffices\": true,\n    \"available_to_public\": true,\n    \"identifier_options\": [\n      \"الرقم الضريبي\",\n      \"رقم السجل التجاري\",\n      \"رقم شهادة ضريبة القيمة المضافة\"\n    ],\n    \"steps\": [\n      \"الدخول إلى رابط الخدمة\",\n      \"إدخال معطيات البحث للتأكد من التسجيل واختيار إرسال\",\n      \"ستظهر على الشاشة حالة التسجيل في ضريبة القيمة المضافة للمنشأة\"\n    ],\n    \"cost\": \"مجانية\",\n    \"sms_notification\": false,\n    \"sources\": [\n      \"SA-VAT-VERIFY#p1:L42-L42\",\n      \"SA-VAT-VERIFY#p1:L49-L51\",\n      \"SA-VAT-VERIFY#p1:L52-L55\",\n      \"SA-VAT-VERIFY#p1:L57-L58\",\n      \"SA-VAT-VERIFY#p1:L82-L82\"\n    ]\n  },\n\n  \"timing_note\": {\n    \"entity_service_issue_date\": \"15-04-2019 (10-08-1440هـ)\",\n    \"group_service_issue_date\": \"15-04-2019 (10-08-1440هـ)\",\n    \"verify_service_issue_date\": \"15-04-2019 (10-08-1440هـ)\",\n    \"document_capture_utc\": \"2026-11-07\",\n    \"caution\": \"تاريخ الالتقاط ليس تاريخ نفاذ؛ قد تتغير القواعد والحدود الإيرادية. تحقق من الموقع الرسمي لزاتكا للاطلاع على أحدث الأنظمة واللوائح.\",\n    \"sources\": [\n      \"SA-VAT-ENTITY#p1:L80-L80\",\n      \"SA-VAT-GROUP#p1:L89-L89\",\n      \"SA-VAT-VERIFY#p1:L79-L79\"\n    ]\n  },\n\n  \"unknown_inputs\": {\n    \"entity_revenues\": null,\n    \"member_records\": null,\n    \"relationship_evidence\": null,\n    \"approval_date\": null,\n    \"actual_registration_status\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة حزمة تسجيل المنشأة في ضريبة القيمة المضافة\n\n## المصادر المستخدمة\n\n| المعرّف | العنوان | الرابط | تاريخ الالتقاط |\n|---|---|---|---|\n| SA-VAT-ENTITY | التسجيل في ضريبة القيمة المضافة للمنشآت | https://zatca.gov.sa/ar/eServices/Pages/eServices_001.aspx | 2026-11-07 |\n| SA-VAT-GROUP | التسجيل في ضريبة القيمة المضافة للمجموعة | https://zatca.gov.sa/ar/eServices/Pages/eServices_003.aspx | 2026-11-07 |\n| SA-VAT-VERIFY | التحقق من التسجيل في ضريبة القيمة المضافة | https://zatca.gov.sa/ar/eServices/Pages/eServices_007.aspx | 2026-11-07 |\n\n> **تنبيه:** تواريخ الالتقاط ليست تواريخ نفاذ. الوثائق مستخرجة من صفحات الهيئة، ومراجعة الإنسان معلّقة (human_review_pending = true).\n\n---\n\n## أولاً: تسجيل المنشأة — المسؤولية والشروط\n\nالخدمة موجّهة لـ**المنشآت التي تمارس نشاطًا اقتصاديًا خاضعًا لضريبة القيمة المضافة** [SA-VAT-ENTITY#p1:L58-L58]، بشرط **وصول الإيرادات السنوية لحد التسجيل الإلزامي أو الاختياري** [SA-VAT-ENTITY#p1:L55-L55]. يتحمّل مقدّم الطلب مسؤولية صحة البيانات المُدخلة في نموذج التسجيل.\n\n**خطوات التنفيذ** [SA-VAT-ENTITY#p1:L50-L55]:\n1. الدخول إلى الموقع الإلكتروني للهيئة وتسجيل الدخول إلى حساب المستفيد.\n2. الانتقال إلى تبويب الخدمات العامة.\n3. الانتقال إلى علامة التسجيل في ضريبة القيمة المضافة.\n4. تعبئة نموذج التسجيل.\n5. استلام إشعار بالرسائل النصية والبريد الإلكتروني عند اكتمال الطلب.\n\n**التكلفة:** مجانية [SA-VAT-ENTITY#p1:L87-L87].  \n**اللغات:** العربية والإنجليزية [SA-VAT-ENTITY#p1:L76-L76].\n\n---\n\n## ثانياً: تسجيل المجموعة — الفوارق والمسؤولية\n\nتمكّن هذه الخدمة **منشأتين أو أكثر من التسجيل كمجموعة لأغراض ضريبة القيمة المضافة، ومعاملتها كشخص واحد عند موافقة الهيئة** [SA-VAT-GROUP#p1:L42-L43].\n\n### الفئة المستهدفة\nأي **شخصين اعتباريين أو أكثر مقيمين في المملكة** حال توافر الشروط النظامية [SA-VAT-GROUP#p1:L64-L65].\n\n### مسؤولية ممثل المجموعة\nيجب على ممثل المجموعة توفير [SA-VAT-GROUP#p1:L56-L58]:\n- معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة.\n\n### مسؤولية الأعضاء الآخرين\nيجب على كل عضو آخر توفير [SA-VAT-GROUP#p1:L59-L62]:\n- رقم التسجيل الضريبي إن وجد.\n- معلومات عمليات المبيعات أو المشتريات التي تنطبق عليها ضريبة القيمة المضافة.\n- **دليل الارتباط مع عضوية المجموعة** (إثبات العلاقة القانونية أو الاقتصادية).\n\n### تسلسل الموافقة والسريان\nتنشأ المجموعة الضريبية **اعتبارًا من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة** على طلب التسجيل، **أو أي تاريخ لاحق تحدده الهيئة** [SA-VAT-GROUP#p1:L58-L58].\n\n**خطوات التنفيذ** [SA-VAT-GROUP#p1:L50-L55]:\n1. تسجيل الدخول إلى البوابة الإلكترونية للهيئة.\n2. الانتقال إلى الضرائب غير المباشرة.\n3. اختيار ضريبة القيمة المضافة.\n4. اختيار \"طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة\".\n5. ملء الاستمارة وتحميل الوثائق.\n6. استلام إشعار عند اكتمال الطلب.\n\n**التكلفة:** لا يوجد رسوم [SA-VAT-GROUP#p1:L71-L71].  \n**مدة التنفيذ:** 3 أيام عمل [SA-VAT-GROUP#p1:L68-L68].  \n**اللغة:** العربية فقط [SA-VAT-GROUP#p1:L85-L85] (تختلف عن خدمة المنشأة التي تتيح الإنجليزية أيضًا).\n\n---\n\n## ثالثاً: التحقق من التسجيل لاحقًا\n\nتتيح خدمة **التحقق من التسجيل في ضريبة القيمة المضافة** [SA-VAT-VERIFY#p1:L42-L42] للجمهور والمكلّفين التحقق من حالة أي منشأة **دون الحاجة إلى زيارة الفرع** وبلا رسوم.\n\n**رابط الخدمة المباشر:** `https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx` [SA-VAT-VERIFY#p1:L40-L40]\n\n**خطوات التحقق** [SA-VAT-VERIFY#p1:L49-L51]:\n1. الدخول إلى رابط الخدمة.\n2. إدخال **أحد المعرّفات الثلاثة** واختيار \"إرسال\".\n3. تظهر حالة التسجيل مباشرةً على الشاشة.\n\n**المعرّفات المقبولة** [SA-VAT-VERIFY#p1:L52-L55] — يكفي **واحد** منها:\n- الرقم الضريبي\n- رقم السجل التجاري\n- رقم شهادة ضريبة القيمة المضافة\n\n**الفئة المستهدفة:** متاحة للمكلّفين والجمهور [SA-VAT-VERIFY#p1:L57-L58].  \n**إشعارات نصية:** لا تتوفر لهذه الخدمة [SA-VAT-VERIFY#p1:L82-L82].\n\n---\n\n## رابعاً: حدود المصادر والمدخلات المجهولة\n\n| الحقل | السبب |\n|---|---|\n| `entity_revenues` | لم تُقدَّم أرقام إيرادات؛ لا يمكن تحديد نوع التسجيل (إلزامي/اختياري) |\n| `member_records` | لم تُقدَّم سجلات المنشآت الأعضاء |\n| `relationship_evidence` | لم يُقدَّم دليل الارتباط بين المنشآت لأغراض المجموعة |\n| `approval_date` | تاريخ موافقة الهيئة غير معروف؛ يؤثر على تاريخ سريان المجموعة |\n| `actual_registration_status` | لا يمكن الجزم بحالة تسجيل فعلية قبل إجراء التحقق عبر الخدمة الرسمية |\n\n**ملاحظة عامة:** الوثائق المتاحة هي صفحات خدمات إلكترونية من موقع زاتكا؛ لا تتضمن النصوص التشريعية التفصيلية لنظام ضريبة القيمة المضافة ولا حدود الإيرادات الإلزامية والاختيارية بالأرقام. للاطلاع على الأنظمة الكاملة، يُرجع إلى قسم [الأنظمة واللوائح](https://zatca.gov.sa/ar/RulesRegulations/Pages/rules.aspx) في موقع الهيئة.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_k0wTZ1tJdXbgak1XyLzKTT",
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
          "toolUseId": "tooluse_k0wTZ1tJdXbgak1XyLzKTT",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "23c80eb13eb62b0ff46a1ac0803f62fd0c4e183d38d8f1e7a4ba23c355503864",
                    "bytes": 6160
                  },
                  {
                    "path": "bundle/revision-1/review.md",
                    "sha256": "987fd59b9de4b2d25cda8ce5b681eb62a568f13b0ad207431bc084854682ce44",
                    "bytes": 7082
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
    "input_tokens": 52654,
    "output_tokens": 79,
    "total_tokens": 52733,
    "provider_total_tokens": 52733,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 33065,
    "cache_write_input_tokens": 19586
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 2.175117725000746
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "سأقرأ الملفات الحالية أولاً قبل التعديل."
        },
        {
          "toolUse": {
            "input": {
              "path": "bundle/revision-1/result.json"
            },
            "name": "read_workspace",
            "toolUseId": "tooluse_1zQx84Nx5FI4JIFmSv3mHH",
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
        "inputTokens": 19586,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 33065,
    "cacheReadInputTokens": 33065,
    "cacheWriteInputTokenCount": 19586,
    "cacheWriteInputTokens": 19586,
    "inputTokens": 3,
    "outputTokens": 79,
    "serverToolUsage": {},
    "totalTokens": 52733
  },
  "metrics": {
    "latencyMs": 1416
  }
}
```

### Model text, verbatim

سأقرأ الملفات الحالية أولاً قبل التعديل.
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
        "text": "سأقرأ الملفات الحالية أولاً قبل التعديل."
      },
      {
        "toolUse": {
          "input": {
            "path": "bundle/revision-1/result.json"
          },
          "name": "read_workspace",
          "toolUseId": "tooluse_1zQx84Nx5FI4JIFmSv3mHH",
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
          "toolUseId": "tooluse_1zQx84Nx5FI4JIFmSv3mHH",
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
                        "sha256": "23c80eb13eb62b0ff46a1ac0803f62fd0c4e183d38d8f1e7a4ba23c355503864",
                        "bytes": 6160
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "987fd59b9de4b2d25cda8ce5b681eb62a568f13b0ad207431bc084854682ce44",
                        "bytes": 7082
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/result.json",
                "content": "{\n  \"scope\": \"entity\",\n\n  \"_scope_note\": \"الحزمة تُعالج تسجيل منشأة (entity) وتُوضّح الفوارق مع تسجيل المجموعة (group) في الحقول المقارِنة.\",\n\n  \"minimum_group_entities\": {\n    \"entity_registration\": \"منشأة واحدة\",\n    \"group_registration\": \"منشأتان اعتباريتان أو أكثر مقيمتان في المملكة\",\n    \"source\": \"SA-VAT-GROUP#p1:L42-L43 | SA-VAT-GROUP#p1:L65-L65\"\n  },\n\n  \"group_creation_requires_approval\": {\n    \"entity_registration\": false,\n    \"group_registration\": true,\n    \"group_note\": \"تُعامَل المنشآت كشخص ضريبي واحد عند موافقة الهيئة على طلب التسجيل\",\n    \"source\": \"SA-VAT-GROUP#p1:L42-L43\"\n  },\n\n  \"group_effective_month_offset\": {\n    \"entity_registration\": \"غير محدد في المصدر\",\n    \"group_registration\": \"اليوم الأول من الشهر التالي لتاريخ موافقة الهيئة، أو أي تاريخ لاحق تحدده الهيئة\",\n    \"source\": \"SA-VAT-GROUP#p1:L58-L58\"\n  },\n\n  \"later_authority_date_possible\": {\n    \"entity_registration\": \"غير مذكور في المصدر\",\n    \"group_registration\": true,\n    \"group_note\": \"قد تُحدد الهيئة تاريخاً لاحقاً لسريان تسجيل المجموعة بعد الموافقة\",\n    \"source\": \"SA-VAT-GROUP#p1:L58-L58\"\n  },\n\n  \"requirements\": {\n    \"entity\": {\n      \"eligibility\": \"وصول الإيرادات السنوية لحد التسجيل الإلزامي أو الاختياري\",\n      \"target_audience\": \"المنشآت التي تمارس نشاطًا اقتصاديًا خاضعًا لضريبة القيمة المضافة\",\n      \"process_summary\": [\n        \"الدخول إلى الموقع الإلكتروني للهيئة وتسجيل الدخول إلى حساب المستفيد\",\n        \"الانتقال إلى تبويب الخدمات العامة\",\n        \"الانتقال إلى علامة التسجيل في ضريبة القيمة المضافة\",\n        \"تعبئة نموذج التسجيل\",\n        \"استلام إشعار بالرسائل النصية والبريد الإلكتروني عند اكتمال الطلب\"\n      ],\n      \"service_cost\": \"مجانية\",\n      \"processing_time_mentioned\": false,\n      \"sources\": [\n        \"SA-VAT-ENTITY#p1:L50-L55\",\n        \"SA-VAT-ENTITY#p1:L55-L55\",\n        \"SA-VAT-ENTITY#p1:L58-L58\",\n        \"SA-VAT-ENTITY#p1:L87-L87\"\n      ]\n    },\n    \"group_comparison\": {\n      \"eligibility\": \"أي شخصين اعتباريين أو أكثر مقيمين في المملكة مع توافر الشروط النظامية\",\n      \"representative_required_info\": [\n        \"معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة\"\n      ],\n      \"other_members_required_info\": [\n        \"رقم التسجيل الضريبي إن وجد\",\n        \"معلومات عمليات المبيعات أو المشتريات التي تنطبق عليها ضريبة القيمة المضافة\",\n        \"دليل الارتباط مع عضوية المجموعة\"\n      ],\n      \"process_summary\": [\n        \"تسجيل الدخول إلى البوابة الإلكترونية للهيئة\",\n        \"الانتقال إلى الضرائب غير المباشرة\",\n        \"اختيار ضريبة القيمة المضافة\",\n        \"اختيار طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة\",\n        \"ملء الاستمارة وتحميل الوثائق\",\n        \"استلام إشعار عند اكتمال الطلب\"\n      ],\n      \"service_cost\": \"لا يوجد رسوم\",\n      \"processing_days\": \"3 أيام عمل\",\n      \"language_available\": \"العربية فقط (مقارنةً بالعربية والإنجليزية لتسجيل المنشأة)\",\n      \"sources\": [\n        \"SA-VAT-GROUP#p1:L42-L43\",\n        \"SA-VAT-GROUP#p1:L50-L55\",\n        \"SA-VAT-GROUP#p1:L56-L62\",\n        \"SA-VAT-GROUP#p1:L64-L65\",\n        \"SA-VAT-GROUP#p1:L68-L68\",\n        \"SA-VAT-GROUP#p1:L71-L71\",\n        \"SA-VAT-GROUP#p1:L85-L85\"\n      ]\n    }\n  },\n\n  \"verification\": {\n    \"service_name\": \"التحقق من التسجيل في ضريبة القيمة المضافة\",\n    \"service_url\": \"https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx\",\n    \"is_registration_action\": false,\n    \"one_identifier_suffices\": true,\n    \"available_to_public\": true,\n    \"identifier_options\": [\n      \"الرقم الضريبي\",\n      \"رقم السجل التجاري\",\n      \"رقم شهادة ضريبة القيمة المضافة\"\n    ],\n    \"steps\": [\n      \"الدخول إلى رابط الخدمة\",\n      \"إدخال معطيات البحث للتأكد من التسجيل واختيار إرسال\",\n      \"ستظهر على الشاشة حالة التسجيل في ضريبة القيمة المضافة للمنشأة\"\n    ],\n    \"cost\": \"مجانية\",\n    \"sms_notification\": false,\n    \"sources\": [\n      \"SA-VAT-VERIFY#p1:L42-L42\",\n      \"SA-VAT-VERIFY#p1:L49-L51\",\n      \"SA-VAT-VERIFY#p1:L52-L55\",\n      \"SA-VAT-VERIFY#p1:L57-L58\",\n      \"SA-VAT-VERIFY#p1:L82-L82\"\n    ]\n  },\n\n  \"timing_note\": {\n    \"entity_service_issue_date\": \"15-04-2019 (10-08-1440هـ)\",\n    \"group_service_issue_date\": \"15-04-2019 (10-08-1440هـ)\",\n    \"verify_service_issue_date\": \"15-04-2019 (10-08-1440هـ)\",\n    \"document_capture_utc\": \"2026-11-07\",\n    \"caution\": \"تاريخ الالتقاط ليس تاريخ نفاذ؛ قد تتغير القواعد والحدود الإيرادية. تحقق من الموقع الرسمي لزاتكا للاطلاع على أحدث الأنظمة واللوائح.\",\n    \"sources\": [\n      \"SA-VAT-ENTITY#p1:L80-L80\",\n      \"SA-VAT-GROUP#p1:L89-L89\",\n      \"SA-VAT-VERIFY#p1:L79-L79\"\n    ]\n  },\n\n  \"unknown_inputs\": {\n    \"entity_revenues\": null,\n    \"member_records\": null,\n    \"relationship_evidence\": null,\n    \"approval_date\": null,\n    \"actual_registration_status\": null\n  }\n}\n"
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
    "input_tokens": 55500,
    "output_tokens": 52,
    "total_tokens": 55552,
    "provider_total_tokens": 55552,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 52651,
    "cache_write_input_tokens": 2848
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.9512647759984247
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
            "toolUseId": "tooluse_SlvPgiYNfPYDc62XfssFtD",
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
        "inputTokens": 2848,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 52651,
    "cacheReadInputTokens": 52651,
    "cacheWriteInputTokenCount": 2848,
    "cacheWriteInputTokens": 2848,
    "inputTokens": 1,
    "outputTokens": 52,
    "serverToolUsage": {},
    "totalTokens": 55552
  },
  "metrics": {
    "latencyMs": 1000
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
          "toolUseId": "tooluse_SlvPgiYNfPYDc62XfssFtD",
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
          "toolUseId": "tooluse_SlvPgiYNfPYDc62XfssFtD",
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
                        "sha256": "23c80eb13eb62b0ff46a1ac0803f62fd0c4e183d38d8f1e7a4ba23c355503864",
                        "bytes": 6160
                      },
                      {
                        "path": "bundle/revision-1/review.md",
                        "sha256": "987fd59b9de4b2d25cda8ce5b681eb62a568f13b0ad207431bc084854682ce44",
                        "bytes": 7082
                      }
                    ]
                  }
                ],
                "path": "bundle/revision-1/review.md",
                "content": "# مراجعة حزمة تسجيل المنشأة في ضريبة القيمة المضافة\n\n## المصادر المستخدمة\n\n| المعرّف | العنوان | الرابط | تاريخ الالتقاط |\n|---|---|---|---|\n| SA-VAT-ENTITY | التسجيل في ضريبة القيمة المضافة للمنشآت | https://zatca.gov.sa/ar/eServices/Pages/eServices_001.aspx | 2026-11-07 |\n| SA-VAT-GROUP | التسجيل في ضريبة القيمة المضافة للمجموعة | https://zatca.gov.sa/ar/eServices/Pages/eServices_003.aspx | 2026-11-07 |\n| SA-VAT-VERIFY | التحقق من التسجيل في ضريبة القيمة المضافة | https://zatca.gov.sa/ar/eServices/Pages/eServices_007.aspx | 2026-11-07 |\n\n> **تنبيه:** تواريخ الالتقاط ليست تواريخ نفاذ. الوثائق مستخرجة من صفحات الهيئة، ومراجعة الإنسان معلّقة (human_review_pending = true).\n\n---\n\n## أولاً: تسجيل المنشأة — المسؤولية والشروط\n\nالخدمة موجّهة لـ**المنشآت التي تمارس نشاطًا اقتصاديًا خاضعًا لضريبة القيمة المضافة** [SA-VAT-ENTITY#p1:L58-L58]، بشرط **وصول الإيرادات السنوية لحد التسجيل الإلزامي أو الاختياري** [SA-VAT-ENTITY#p1:L55-L55]. يتحمّل مقدّم الطلب مسؤولية صحة البيانات المُدخلة في نموذج التسجيل.\n\n**خطوات التنفيذ** [SA-VAT-ENTITY#p1:L50-L55]:\n1. الدخول إلى الموقع الإلكتروني للهيئة وتسجيل الدخول إلى حساب المستفيد.\n2. الانتقال إلى تبويب الخدمات العامة.\n3. الانتقال إلى علامة التسجيل في ضريبة القيمة المضافة.\n4. تعبئة نموذج التسجيل.\n5. استلام إشعار بالرسائل النصية والبريد الإلكتروني عند اكتمال الطلب.\n\n**التكلفة:** مجانية [SA-VAT-ENTITY#p1:L87-L87].  \n**اللغات:** العربية والإنجليزية [SA-VAT-ENTITY#p1:L76-L76].\n\n---\n\n## ثانياً: تسجيل المجموعة — الفوارق والمسؤولية\n\nتمكّن هذه الخدمة **منشأتين أو أكثر من التسجيل كمجموعة لأغراض ضريبة القيمة المضافة، ومعاملتها كشخص واحد عند موافقة الهيئة** [SA-VAT-GROUP#p1:L42-L43].\n\n### الفئة المستهدفة\nأي **شخصين اعتباريين أو أكثر مقيمين في المملكة** حال توافر الشروط النظامية [SA-VAT-GROUP#p1:L64-L65].\n\n### مسؤولية ممثل المجموعة\nيجب على ممثل المجموعة توفير [SA-VAT-GROUP#p1:L56-L58]:\n- معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة.\n\n### مسؤولية الأعضاء الآخرين\nيجب على كل عضو آخر توفير [SA-VAT-GROUP#p1:L59-L62]:\n- رقم التسجيل الضريبي إن وجد.\n- معلومات عمليات المبيعات أو المشتريات التي تنطبق عليها ضريبة القيمة المضافة.\n- **دليل الارتباط مع عضوية المجموعة** (إثبات العلاقة القانونية أو الاقتصادية).\n\n### تسلسل الموافقة والسريان\nتنشأ المجموعة الضريبية **اعتبارًا من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة** على طلب التسجيل، **أو أي تاريخ لاحق تحدده الهيئة** [SA-VAT-GROUP#p1:L58-L58].\n\n**خطوات التنفيذ** [SA-VAT-GROUP#p1:L50-L55]:\n1. تسجيل الدخول إلى البوابة الإلكترونية للهيئة.\n2. الانتقال إلى الضرائب غير المباشرة.\n3. اختيار ضريبة القيمة المضافة.\n4. اختيار \"طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة\".\n5. ملء الاستمارة وتحميل الوثائق.\n6. استلام إشعار عند اكتمال الطلب.\n\n**التكلفة:** لا يوجد رسوم [SA-VAT-GROUP#p1:L71-L71].  \n**مدة التنفيذ:** 3 أيام عمل [SA-VAT-GROUP#p1:L68-L68].  \n**اللغة:** العربية فقط [SA-VAT-GROUP#p1:L85-L85] (تختلف عن خدمة المنشأة التي تتيح الإنجليزية أيضًا).\n\n---\n\n## ثالثاً: التحقق من التسجيل لاحقًا\n\nتتيح خدمة **التحقق من التسجيل في ضريبة القيمة المضافة** [SA-VAT-VERIFY#p1:L42-L42] للجمهور والمكلّفين التحقق من حالة أي منشأة **دون الحاجة إلى زيارة الفرع** وبلا رسوم.\n\n**رابط الخدمة المباشر:** `https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx` [SA-VAT-VERIFY#p1:L40-L40]\n\n**خطوات التحقق** [SA-VAT-VERIFY#p1:L49-L51]:\n1. الدخول إلى رابط الخدمة.\n2. إدخال **أحد المعرّفات الثلاثة** واختيار \"إرسال\".\n3. تظهر حالة التسجيل مباشرةً على الشاشة.\n\n**المعرّفات المقبولة** [SA-VAT-VERIFY#p1:L52-L55] — يكفي **واحد** منها:\n- الرقم الضريبي\n- رقم السجل التجاري\n- رقم شهادة ضريبة القيمة المضافة\n\n**الفئة المستهدفة:** متاحة للمكلّفين والجمهور [SA-VAT-VERIFY#p1:L57-L58].  \n**إشعارات نصية:** لا تتوفر لهذه الخدمة [SA-VAT-VERIFY#p1:L82-L82].\n\n---\n\n## رابعاً: حدود المصادر والمدخلات المجهولة\n\n| الحقل | السبب |\n|---|---|\n| `entity_revenues` | لم تُقدَّم أرقام إيرادات؛ لا يمكن تحديد نوع التسجيل (إلزامي/اختياري) |\n| `member_records` | لم تُقدَّم سجلات المنشآت الأعضاء |\n| `relationship_evidence` | لم يُقدَّم دليل الارتباط بين المنشآت لأغراض المجموعة |\n| `approval_date` | تاريخ موافقة الهيئة غير معروف؛ يؤثر على تاريخ سريان المجموعة |\n| `actual_registration_status` | لا يمكن الجزم بحالة تسجيل فعلية قبل إجراء التحقق عبر الخدمة الرسمية |\n\n**ملاحظة عامة:** الوثائق المتاحة هي صفحات خدمات إلكترونية من موقع زاتكا؛ لا تتضمن النصوص التشريعية التفصيلية لنظام ضريبة القيمة المضافة ولا حدود الإيرادات الإلزامية والاختيارية بالأرقام. للاطلاع على الأنظمة الكاملة، يُرجع إلى قسم [الأنظمة واللوائح](https://zatca.gov.sa/ar/RulesRegulations/Pages/rules.aspx) في موقع الهيئة.\n"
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
    "input_tokens": 58599,
    "output_tokens": 6404,
    "total_tokens": 65003,
    "provider_total_tokens": 65003,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 55499,
    "cache_write_input_tokens": 3099
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 48.90828530200088
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "استوعبت الملفين كاملاً. الآن أبني المراجعة 2 بتحويل المحور من `entity` إلى `group` مع الاحتفاظ بالتحقق والمجهولات."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "vat-group-registration-pkg-v2",
              "expected_revision": 1,
              "texts": [
                {
                  "name": "result.json",
                  "content": "{\n  \"scope\": \"group\",\n\n  \"_scope_note\": \"الحزمة تُعالج تسجيل مجموعة (group) في ضريبة القيمة المضافة. الحقول المقارِنة تُوضّح الفوارق مع تسجيل المنشأة المنفردة (entity) حيث يلزم السياق.\",\n\n  \"minimum_group_entities\": {\n    \"entity_registration\": \"منشأة واحدة\",\n    \"group_registration\": \"منشأتان اعتباريتان أو أكثر مقيمتان في المملكة\",\n    \"source\": \"SA-VAT-GROUP#p1:L42-L43 | SA-VAT-GROUP#p1:L64-L65\"\n  },\n\n  \"group_creation_requires_approval\": {\n    \"entity_registration\": false,\n    \"group_registration\": true,\n    \"group_note\": \"تُعامَل المنشآت كشخص ضريبي واحد عند موافقة الهيئة على طلب التسجيل\",\n    \"source\": \"SA-VAT-GROUP#p1:L42-L43\"\n  },\n\n  \"group_effective_month_offset\": {\n    \"entity_registration\": \"غير محدد في المصدر\",\n    \"group_registration\": \"اليوم الأول من الشهر التالي لتاريخ موافقة الهيئة، أو أي تاريخ لاحق تحدده الهيئة\",\n    \"source\": \"SA-VAT-GROUP#p1:L58-L58\"\n  },\n\n  \"later_authority_date_possible\": {\n    \"entity_registration\": \"غير مذكور في المصدر\",\n    \"group_registration\": true,\n    \"group_note\": \"قد تُحدد الهيئة تاريخاً لاحقاً لسريان تسجيل المجموعة بعد الموافقة\",\n    \"source\": \"SA-VAT-GROUP#p1:L58-L58\"\n  },\n\n  \"requirements\": {\n    \"group\": {\n      \"eligibility\": \"أي شخصين اعتباريين أو أكثر مقيمين في المملكة مع توافر الشروط النظامية\",\n      \"target_audience\": \"المنشآت المقيمة في المملكة العربية السعودية الراغبة في التسجيل المشترك كمجموعة ضريبية\",\n      \"service_description\": \"خدمة تمكين منشأتين أو أكثر من التسجيل كمجموعة لأغراض ضريبة القيمة المضافة ومعاملتها كشخص واحد عند موافقة الهيئة\",\n      \"representative\": {\n        \"role\": \"ممثل المجموعة — يتقدم بالطلب وينوب عن سائر الأعضاء\",\n        \"required_information\": [\n          \"معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة\"\n        ],\n        \"source\": \"SA-VAT-GROUP#p1:L56-L58\"\n      },\n      \"other_members\": {\n        \"role\": \"أعضاء المجموعة الآخرون — تُقدَّم بياناتهم ضمن طلب الممثل\",\n        \"required_information\": [\n          \"رقم التسجيل الضريبي إن وجد\",\n          \"معلومات عمليات المبيعات أو المشتريات التي تنطبق عليها ضريبة القيمة المضافة\",\n          \"دليل الارتباط مع عضوية المجموعة\"\n        ],\n        \"source\": \"SA-VAT-GROUP#p1:L59-L62\"\n      },\n      \"process_summary\": [\n        \"تسجيل الدخول إلى البوابة الإلكترونية للهيئة\",\n        \"الانتقال إلى الضرائب غير المباشرة\",\n        \"اختيار ضريبة القيمة المضافة\",\n        \"اختيار طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة\",\n        \"ملء الاستمارة وتحميل الوثائق\",\n        \"استلام إشعار بالرسائل النصية والبريد الإلكتروني عند اكتمال الطلب\"\n      ],\n      \"effective_date_rule\": \"اليوم الأول من الشهر التالي لتاريخ موافقة الهيئة، أو أي تاريخ لاحق تحدده الهيئة\",\n      \"service_cost\": \"لا يوجد رسوم\",\n      \"processing_days\": \"3 أيام عمل\",\n      \"language_available\": \"العربية فقط\",\n      \"sms_notification\": true,\n      \"sources\": [\n        \"SA-VAT-GROUP#p1:L42-L43\",\n        \"SA-VAT-GROUP#p1:L50-L55\",\n        \"SA-VAT-GROUP#p1:L56-L62\",\n        \"SA-VAT-GROUP#p1:L58-L58\",\n        \"SA-VAT-GROUP#p1:L64-L65\",\n        \"SA-VAT-GROUP#p1:L68-L68\",\n        \"SA-VAT-GROUP#p1:L71-L71\",\n        \"SA-VAT-GROUP#p1:L85-L85\",\n        \"SA-VAT-GROUP#p1:L92-L92\"\n      ]\n    },\n    \"entity_comparison\": {\n      \"note\": \"تسجيل المنشأة المنفردة يختلف في: لا يشترط موافقة مسبقة، يتوفر بالإنجليزية أيضاً، لا توجد مدة تنفيذ منصوص عليها في المصدر\",\n      \"sources\": [\n        \"SA-VAT-ENTITY#p1:L50-L55\",\n        \"SA-VAT-ENTITY#p1:L58-L58\",\n        \"SA-VAT-ENTITY#p1:L76-L76\"\n      ]\n    }\n  },\n\n  \"verification\": {\n    \"service_name\": \"التحقق من التسجيل في ضريبة القيمة المضافة\",\n    \"service_url\": \"https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx\",\n    \"is_registration_action\": false,\n    \"one_identifier_suffices\": true,\n    \"available_to_public\": true,\n    \"identifier_options\": [\n      \"الرقم الضريبي\",\n      \"رقم السجل التجاري\",\n      \"رقم شهادة ضريبة القيمة المضافة\"\n    ],\n    \"steps\": [\n      \"الدخول إلى رابط الخدمة\",\n      \"إدخال معطيات البحث للتأكد من التسجيل واختيار إرسال\",\n      \"ستظهر على الشاشة حالة التسجيل في ضريبة القيمة المضافة للمنشأة\"\n    ],\n    \"cost\": \"مجانية\",\n    \"sms_notification\": false,\n    \"sources\": [\n      \"SA-VAT-VERIFY#p1:L42-L42\",\n      \"SA-VAT-VERIFY#p1:L49-L51\",\n      \"SA-VAT-VERIFY#p1:L52-L55\",\n      \"SA-VAT-VERIFY#p1:L57-L58\",\n      \"SA-VAT-VERIFY#p1:L82-L82\"\n    ]\n  },\n\n  \"timing_note\": {\n    \"entity_service_issue_date\": \"15-04-2019 (10-08-1440هـ)\",\n    \"group_service_issue_date\": \"15-04-2019 (10-08-1440هـ)\",\n    \"verify_service_issue_date\": \"15-04-2019 (10-08-1440هـ)\",\n    \"document_capture_utc\": \"2026-11-07\",\n    \"caution\": \"تاريخ الالتقاط ليس تاريخ نفاذ؛ قد تتغير القواعد والحدود الإيرادية. تحقق من الموقع الرسمي لزاتكا للاطلاع على أحدث الأنظمة واللوائح.\",\n    \"sources\": [\n      \"SA-VAT-ENTITY#p1:L80-L80\",\n      \"SA-VAT-GROUP#p1:L89-L89\",\n      \"SA-VAT-VERIFY#p1:L79-L79\"\n    ]\n  },\n\n  \"unknown_inputs\": {\n    \"entity_revenues\": null,\n    \"member_records\": null,\n    \"relationship_evidence\": null,\n    \"approval_date\": null,\n    \"actual_registration_status\": null\n  }\n}\n"
                },
                {
                  "name": "review.md",
                  "content": "# مراجعة حزمة تسجيل المجموعة في ضريبة القيمة المضافة\n\n## المصادر المستخدمة\n\n| المعرّف | العنوان | الرابط | تاريخ الالتقاط |\n|---|---|---|---|\n| SA-VAT-GROUP | التسجيل في ضريبة القيمة المضافة للمجموعة | https://zatca.gov.sa/ar/eServices/Pages/eServices_003.aspx | 2026-11-07 |\n| SA-VAT-ENTITY | التسجيل في ضريبة القيمة المضافة للمنشآت | https://zatca.gov.sa/ar/eServices/Pages/eServices_001.aspx | 2026-11-07 |\n| SA-VAT-VERIFY | التحقق من التسجيل في ضريبة القيمة المضافة | https://zatca.gov.sa/ar/eServices/Pages/eServices_007.aspx | 2026-11-07 |\n\n> **تنبيه:** تواريخ الالتقاط ليست تواريخ نفاذ. الوثائق مستخرجة من صفحات الهيئة، ومراجعة الإنسان معلّقة (human_review_pending = true). المحور في هذه المراجعة هو **تسجيل المجموعة**؛ تُذكر بيانات المنشأة المنفردة للمقارنة فقط.\n\n---\n\n## أولاً: ماهية تسجيل المجموعة والفئة المستهدفة\n\nتمكّن الخدمة **منشأتين أو أكثر من التسجيل كمجموعة لأغراض ضريبة القيمة المضافة ومعاملتها كشخص واحد عند موافقة الهيئة** [SA-VAT-GROUP#p1:L42-L43]، وذلك إلكترونياً دون الحاجة إلى زيارة الفرع.\n\n**الفئة المستهدفة:** أي **شخصين اعتباريين أو أكثر مقيمين في المملكة** حال توافر الشروط النظامية [SA-VAT-GROUP#p1:L64-L65].\n\n| وجه المقارنة | تسجيل مجموعة | تسجيل منشأة منفردة |\n|---|---|---|\n| الحد الأدنى للأطراف | منشأتان اعتباريتان أو أكثر [SA-VAT-GROUP#p1:L42-L43] | منشأة واحدة |\n| تطلّب موافقة الهيئة | نعم [SA-VAT-GROUP#p1:L42-L43] | لا |\n| مدة التنفيذ المنصوص عليها | 3 أيام عمل [SA-VAT-GROUP#p1:L68-L68] | غير محددة في المصدر |\n| اللغة المتاحة | العربية فقط [SA-VAT-GROUP#p1:L85-L85] | العربية والإنجليزية [SA-VAT-ENTITY#p1:L76-L76] |\n| الرسوم | لا يوجد [SA-VAT-GROUP#p1:L71-L71] | مجانية [SA-VAT-ENTITY#p1:L87-L87] |\n\n---\n\n## ثانياً: مسؤولية ممثل المجموعة\n\nيتقدم **ممثل المجموعة** بالطلب وينوب عن سائر الأعضاء. عليه توفير [SA-VAT-GROUP#p1:L56-L58]:\n\n- **معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة** — أي الأرقام الموحّدة لكامل الكيان المجمَّع.\n\n> لم تُقدَّم هذه الأرقام (`member_records = null`)، لذا لا يمكن استيفاء هذا البند حالياً.\n\n---\n\n## ثالثاً: مسؤولية أعضاء المجموعة الآخرين\n\nيجب أن تتضمن الاستمارة لكل عضو آخر [SA-VAT-GROUP#p1:L59-L62]:\n\n1. **رقم التسجيل الضريبي** — إن كان العضو مسجلاً مسبقاً (`إن وجد`).\n2. **معلومات عمليات المبيعات أو المشتريات** التي تنطبق عليها ضريبة القيمة المضافة لكل عضو منفرداً.\n3. **دليل الارتباط مع عضوية المجموعة** — إثبات العلاقة القانونية أو الاقتصادية بين الأعضاء.\n\n> البند 3 (`relationship_evidence = null`) غير متوفر في المدخلات الحالية.\n\n---\n\n## رابعاً: تسلسل الموافقة وتاريخ نشأة المجموعة\n\n```\nتقديم الطلب (ممثل المجموعة)\n        │\n        ▼\n  مراجعة الهيئة (≤ 3 أيام عمل)\n        │\n        ▼\n   موافقة الهيئة  ←── تاريخ الموافقة (approval_date = null — مجهول)\n        │\n        ▼\n  سريان المجموعة = اليوم الأول من الشهر التالي لتاريخ الموافقة\n        │  أو تاريخ لاحق تحدده الهيئة\n        ▼\n  إشعار بالرسائل النصية والبريد الإلكتروني [SA-VAT-GROUP#p1:L55-L55]\n```\n\n**قاعدة السريان:** تنشأ المجموعة الضريبية **اعتبارًا من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة** على طلب التسجيل، **أو أي تاريخ لاحق تحدده الهيئة** [SA-VAT-GROUP#p1:L58-L58].\n\nبما أن `approval_date = null`، يظل تاريخ النشأة الفعلي مجهولاً حتى صدور الموافقة.\n\n---\n\n## خامساً: خطوات تقديم طلب تسجيل المجموعة\n\n[SA-VAT-GROUP#p1:L50-L55]\n\n1. تسجيل الدخول إلى البوابة الإلكترونية للهيئة.\n2. الانتقال إلى **الضرائب غير المباشرة**.\n3. اختيار **ضريبة القيمة المضافة**.\n4. اختيار **\"طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة\"**.\n5. ملء الاستمارة وتحميل الوثائق (بيانات الممثل + بيانات كل عضو + دليل الارتباط).\n6. استلام إشعار بالرسائل النصية والبريد الإلكتروني عند اكتمال الطلب [SA-VAT-GROUP#p1:L55-L55].\n\n---\n\n## سادساً: التحقق من التسجيل لاحقاً\n\nبعد اكتمال الطلب والحصول على موافقة الهيئة، يمكن التحقق من حالة التسجيل عبر خدمة **التحقق من التسجيل في ضريبة القيمة المضافة** [SA-VAT-VERIFY#p1:L42-L42]، وهي متاحة **للمكلّفين والجمهور** [SA-VAT-VERIFY#p1:L57-L58] مجاناً وبلا زيارة فرع.\n\n**رابط الخدمة المباشر:** `https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx` [SA-VAT-VERIFY#p1:L40-L40]\n\n**خطوات التحقق** [SA-VAT-VERIFY#p1:L49-L51]:\n1. الدخول إلى رابط الخدمة.\n2. إدخال **أحد المعرّفات** واختيار \"إرسال\".\n3. تظهر حالة التسجيل مباشرةً على الشاشة.\n\n**المعرّفات المقبولة** [SA-VAT-VERIFY#p1:L52-L55] — يكفي **واحد** منها:\n- الرقم الضريبي\n- رقم السجل التجاري\n- رقم شهادة ضريبة القيمة المضافة\n\n> هذه الخدمة **ليست إجراء تسجيل**؛ هي استعلام بحت. لا تتوفر إشعارات نصية [SA-VAT-VERIFY#p1:L82-L82].\n\n---\n\n## سابعاً: حدود المصادر والمدخلات المجهولة\n\n| الحقل | القيمة | السبب |\n|---|---|---|\n| `entity_revenues` | null | لم تُقدَّم أرقام إيرادات؛ لا يمكن تحديد نوع التسجيل (إلزامي/اختياري) |\n| `member_records` | null | لم تُقدَّم سجلات المنشآت الأعضاء؛ يتعذر استيفاء بيانات الممثل والأعضاء |\n| `relationship_evidence` | null | لم يُقدَّم دليل الارتباط بين المنشآت؛ شرط لازم لعضوية المجموعة |\n| `approval_date` | null | لم تصدر موافقة بعد؛ يؤثر مباشرةً على تاريخ نشأة المجموعة |\n| `actual_registration_status` | null | لا يمكن الجزم بحالة تسجيل فعلية قبل إجراء التحقق عبر الخدمة الرسمية |\n\n**ملاحظة عامة حول حدود المصادر:** الوثائق المتاحة هي صفحات خدمات إلكترونية من موقع زاتكا؛ لا تتضمن النصوص التشريعية التفصيلية لنظام ضريبة القيمة المضافة ولا تعريفات \"الشروط النظامية\" لعضوية المجموعة بشكل مفصّل. للاطلاع على الأنظمة الكاملة، يُرجع إلى قسم [الأنظمة واللوائح](https://zatca.gov.sa/ar/RulesRegulations/Pages/rules.aspx) في موقع الهيئة.\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_64WsCNLGkPvsR5VFvTlDcY",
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
        "inputTokens": 3099,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 55499,
    "cacheReadInputTokens": 55499,
    "cacheWriteInputTokenCount": 3099,
    "cacheWriteInputTokens": 3099,
    "inputTokens": 1,
    "outputTokens": 6404,
    "serverToolUsage": {},
    "totalTokens": 65003
  },
  "metrics": {
    "latencyMs": 47838
  }
}
````

### Model text, verbatim

استوعبت الملفين كاملاً. الآن أبني المراجعة 2 بتحويل المحور من `entity` إلى `group` مع الاحتفاظ بالتحقق والمجهولات.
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

````json
[
  {
    "content": [
      {
        "text": "استوعبت الملفين كاملاً. الآن أبني المراجعة 2 بتحويل المحور من `entity` إلى `group` مع الاحتفاظ بالتحقق والمجهولات."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "vat-group-registration-pkg-v2",
            "expected_revision": 1,
            "texts": [
              {
                "name": "result.json",
                "content": "{\n  \"scope\": \"group\",\n\n  \"_scope_note\": \"الحزمة تُعالج تسجيل مجموعة (group) في ضريبة القيمة المضافة. الحقول المقارِنة تُوضّح الفوارق مع تسجيل المنشأة المنفردة (entity) حيث يلزم السياق.\",\n\n  \"minimum_group_entities\": {\n    \"entity_registration\": \"منشأة واحدة\",\n    \"group_registration\": \"منشأتان اعتباريتان أو أكثر مقيمتان في المملكة\",\n    \"source\": \"SA-VAT-GROUP#p1:L42-L43 | SA-VAT-GROUP#p1:L64-L65\"\n  },\n\n  \"group_creation_requires_approval\": {\n    \"entity_registration\": false,\n    \"group_registration\": true,\n    \"group_note\": \"تُعامَل المنشآت كشخص ضريبي واحد عند موافقة الهيئة على طلب التسجيل\",\n    \"source\": \"SA-VAT-GROUP#p1:L42-L43\"\n  },\n\n  \"group_effective_month_offset\": {\n    \"entity_registration\": \"غير محدد في المصدر\",\n    \"group_registration\": \"اليوم الأول من الشهر التالي لتاريخ موافقة الهيئة، أو أي تاريخ لاحق تحدده الهيئة\",\n    \"source\": \"SA-VAT-GROUP#p1:L58-L58\"\n  },\n\n  \"later_authority_date_possible\": {\n    \"entity_registration\": \"غير مذكور في المصدر\",\n    \"group_registration\": true,\n    \"group_note\": \"قد تُحدد الهيئة تاريخاً لاحقاً لسريان تسجيل المجموعة بعد الموافقة\",\n    \"source\": \"SA-VAT-GROUP#p1:L58-L58\"\n  },\n\n  \"requirements\": {\n    \"group\": {\n      \"eligibility\": \"أي شخصين اعتباريين أو أكثر مقيمين في المملكة مع توافر الشروط النظامية\",\n      \"target_audience\": \"المنشآت المقيمة في المملكة العربية السعودية الراغبة في التسجيل المشترك كمجموعة ضريبية\",\n      \"service_description\": \"خدمة تمكين منشأتين أو أكثر من التسجيل كمجموعة لأغراض ضريبة القيمة المضافة ومعاملتها كشخص واحد عند موافقة الهيئة\",\n      \"representative\": {\n        \"role\": \"ممثل المجموعة — يتقدم بالطلب وينوب عن سائر الأعضاء\",\n        \"required_information\": [\n          \"معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة\"\n        ],\n        \"source\": \"SA-VAT-GROUP#p1:L56-L58\"\n      },\n      \"other_members\": {\n        \"role\": \"أعضاء المجموعة الآخرون — تُقدَّم بياناتهم ضمن طلب الممثل\",\n        \"required_information\": [\n          \"رقم التسجيل الضريبي إن وجد\",\n          \"معلومات عمليات المبيعات أو المشتريات التي تنطبق عليها ضريبة القيمة المضافة\",\n          \"دليل الارتباط مع عضوية المجموعة\"\n        ],\n        \"source\": \"SA-VAT-GROUP#p1:L59-L62\"\n      },\n      \"process_summary\": [\n        \"تسجيل الدخول إلى البوابة الإلكترونية للهيئة\",\n        \"الانتقال إلى الضرائب غير المباشرة\",\n        \"اختيار ضريبة القيمة المضافة\",\n        \"اختيار طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة\",\n        \"ملء الاستمارة وتحميل الوثائق\",\n        \"استلام إشعار بالرسائل النصية والبريد الإلكتروني عند اكتمال الطلب\"\n      ],\n      \"effective_date_rule\": \"اليوم الأول من الشهر التالي لتاريخ موافقة الهيئة، أو أي تاريخ لاحق تحدده الهيئة\",\n      \"service_cost\": \"لا يوجد رسوم\",\n      \"processing_days\": \"3 أيام عمل\",\n      \"language_available\": \"العربية فقط\",\n      \"sms_notification\": true,\n      \"sources\": [\n        \"SA-VAT-GROUP#p1:L42-L43\",\n        \"SA-VAT-GROUP#p1:L50-L55\",\n        \"SA-VAT-GROUP#p1:L56-L62\",\n        \"SA-VAT-GROUP#p1:L58-L58\",\n        \"SA-VAT-GROUP#p1:L64-L65\",\n        \"SA-VAT-GROUP#p1:L68-L68\",\n        \"SA-VAT-GROUP#p1:L71-L71\",\n        \"SA-VAT-GROUP#p1:L85-L85\",\n        \"SA-VAT-GROUP#p1:L92-L92\"\n      ]\n    },\n    \"entity_comparison\": {\n      \"note\": \"تسجيل المنشأة المنفردة يختلف في: لا يشترط موافقة مسبقة، يتوفر بالإنجليزية أيضاً، لا توجد مدة تنفيذ منصوص عليها في المصدر\",\n      \"sources\": [\n        \"SA-VAT-ENTITY#p1:L50-L55\",\n        \"SA-VAT-ENTITY#p1:L58-L58\",\n        \"SA-VAT-ENTITY#p1:L76-L76\"\n      ]\n    }\n  },\n\n  \"verification\": {\n    \"service_name\": \"التحقق من التسجيل في ضريبة القيمة المضافة\",\n    \"service_url\": \"https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx\",\n    \"is_registration_action\": false,\n    \"one_identifier_suffices\": true,\n    \"available_to_public\": true,\n    \"identifier_options\": [\n      \"الرقم الضريبي\",\n      \"رقم السجل التجاري\",\n      \"رقم شهادة ضريبة القيمة المضافة\"\n    ],\n    \"steps\": [\n      \"الدخول إلى رابط الخدمة\",\n      \"إدخال معطيات البحث للتأكد من التسجيل واختيار إرسال\",\n      \"ستظهر على الشاشة حالة التسجيل في ضريبة القيمة المضافة للمنشأة\"\n    ],\n    \"cost\": \"مجانية\",\n    \"sms_notification\": false,\n    \"sources\": [\n      \"SA-VAT-VERIFY#p1:L42-L42\",\n      \"SA-VAT-VERIFY#p1:L49-L51\",\n      \"SA-VAT-VERIFY#p1:L52-L55\",\n      \"SA-VAT-VERIFY#p1:L57-L58\",\n      \"SA-VAT-VERIFY#p1:L82-L82\"\n    ]\n  },\n\n  \"timing_note\": {\n    \"entity_service_issue_date\": \"15-04-2019 (10-08-1440هـ)\",\n    \"group_service_issue_date\": \"15-04-2019 (10-08-1440هـ)\",\n    \"verify_service_issue_date\": \"15-04-2019 (10-08-1440هـ)\",\n    \"document_capture_utc\": \"2026-11-07\",\n    \"caution\": \"تاريخ الالتقاط ليس تاريخ نفاذ؛ قد تتغير القواعد والحدود الإيرادية. تحقق من الموقع الرسمي لزاتكا للاطلاع على أحدث الأنظمة واللوائح.\",\n    \"sources\": [\n      \"SA-VAT-ENTITY#p1:L80-L80\",\n      \"SA-VAT-GROUP#p1:L89-L89\",\n      \"SA-VAT-VERIFY#p1:L79-L79\"\n    ]\n  },\n\n  \"unknown_inputs\": {\n    \"entity_revenues\": null,\n    \"member_records\": null,\n    \"relationship_evidence\": null,\n    \"approval_date\": null,\n    \"actual_registration_status\": null\n  }\n}\n"
              },
              {
                "name": "review.md",
                "content": "# مراجعة حزمة تسجيل المجموعة في ضريبة القيمة المضافة\n\n## المصادر المستخدمة\n\n| المعرّف | العنوان | الرابط | تاريخ الالتقاط |\n|---|---|---|---|\n| SA-VAT-GROUP | التسجيل في ضريبة القيمة المضافة للمجموعة | https://zatca.gov.sa/ar/eServices/Pages/eServices_003.aspx | 2026-11-07 |\n| SA-VAT-ENTITY | التسجيل في ضريبة القيمة المضافة للمنشآت | https://zatca.gov.sa/ar/eServices/Pages/eServices_001.aspx | 2026-11-07 |\n| SA-VAT-VERIFY | التحقق من التسجيل في ضريبة القيمة المضافة | https://zatca.gov.sa/ar/eServices/Pages/eServices_007.aspx | 2026-11-07 |\n\n> **تنبيه:** تواريخ الالتقاط ليست تواريخ نفاذ. الوثائق مستخرجة من صفحات الهيئة، ومراجعة الإنسان معلّقة (human_review_pending = true). المحور في هذه المراجعة هو **تسجيل المجموعة**؛ تُذكر بيانات المنشأة المنفردة للمقارنة فقط.\n\n---\n\n## أولاً: ماهية تسجيل المجموعة والفئة المستهدفة\n\nتمكّن الخدمة **منشأتين أو أكثر من التسجيل كمجموعة لأغراض ضريبة القيمة المضافة ومعاملتها كشخص واحد عند موافقة الهيئة** [SA-VAT-GROUP#p1:L42-L43]، وذلك إلكترونياً دون الحاجة إلى زيارة الفرع.\n\n**الفئة المستهدفة:** أي **شخصين اعتباريين أو أكثر مقيمين في المملكة** حال توافر الشروط النظامية [SA-VAT-GROUP#p1:L64-L65].\n\n| وجه المقارنة | تسجيل مجموعة | تسجيل منشأة منفردة |\n|---|---|---|\n| الحد الأدنى للأطراف | منشأتان اعتباريتان أو أكثر [SA-VAT-GROUP#p1:L42-L43] | منشأة واحدة |\n| تطلّب موافقة الهيئة | نعم [SA-VAT-GROUP#p1:L42-L43] | لا |\n| مدة التنفيذ المنصوص عليها | 3 أيام عمل [SA-VAT-GROUP#p1:L68-L68] | غير محددة في المصدر |\n| اللغة المتاحة | العربية فقط [SA-VAT-GROUP#p1:L85-L85] | العربية والإنجليزية [SA-VAT-ENTITY#p1:L76-L76] |\n| الرسوم | لا يوجد [SA-VAT-GROUP#p1:L71-L71] | مجانية [SA-VAT-ENTITY#p1:L87-L87] |\n\n---\n\n## ثانياً: مسؤولية ممثل المجموعة\n\nيتقدم **ممثل المجموعة** بالطلب وينوب عن سائر الأعضاء. عليه توفير [SA-VAT-GROUP#p1:L56-L58]:\n\n- **معلومات المبيعات أو المشتريات المؤهلة لدفع ضريبة القيمة المضافة على المستوى الإجمالي للمجموعة** — أي الأرقام الموحّدة لكامل الكيان المجمَّع.\n\n> لم تُقدَّم هذه الأرقام (`member_records = null`)، لذا لا يمكن استيفاء هذا البند حالياً.\n\n---\n\n## ثالثاً: مسؤولية أعضاء المجموعة الآخرين\n\nيجب أن تتضمن الاستمارة لكل عضو آخر [SA-VAT-GROUP#p1:L59-L62]:\n\n1. **رقم التسجيل الضريبي** — إن كان العضو مسجلاً مسبقاً (`إن وجد`).\n2. **معلومات عمليات المبيعات أو المشتريات** التي تنطبق عليها ضريبة القيمة المضافة لكل عضو منفرداً.\n3. **دليل الارتباط مع عضوية المجموعة** — إثبات العلاقة القانونية أو الاقتصادية بين الأعضاء.\n\n> البند 3 (`relationship_evidence = null`) غير متوفر في المدخلات الحالية.\n\n---\n\n## رابعاً: تسلسل الموافقة وتاريخ نشأة المجموعة\n\n```\nتقديم الطلب (ممثل المجموعة)\n        │\n        ▼\n  مراجعة الهيئة (≤ 3 أيام عمل)\n        │\n        ▼\n   موافقة الهيئة  ←── تاريخ الموافقة (approval_date = null — مجهول)\n        │\n        ▼\n  سريان المجموعة = اليوم الأول من الشهر التالي لتاريخ الموافقة\n        │  أو تاريخ لاحق تحدده الهيئة\n        ▼\n  إشعار بالرسائل النصية والبريد الإلكتروني [SA-VAT-GROUP#p1:L55-L55]\n```\n\n**قاعدة السريان:** تنشأ المجموعة الضريبية **اعتبارًا من اليوم الأول للشهر التالي من تاريخ موافقة الهيئة** على طلب التسجيل، **أو أي تاريخ لاحق تحدده الهيئة** [SA-VAT-GROUP#p1:L58-L58].\n\nبما أن `approval_date = null`، يظل تاريخ النشأة الفعلي مجهولاً حتى صدور الموافقة.\n\n---\n\n## خامساً: خطوات تقديم طلب تسجيل المجموعة\n\n[SA-VAT-GROUP#p1:L50-L55]\n\n1. تسجيل الدخول إلى البوابة الإلكترونية للهيئة.\n2. الانتقال إلى **الضرائب غير المباشرة**.\n3. اختيار **ضريبة القيمة المضافة**.\n4. اختيار **\"طلب تسجيل / إلغاء تسجيل مجموعة في ضريبة القيمة المضافة\"**.\n5. ملء الاستمارة وتحميل الوثائق (بيانات الممثل + بيانات كل عضو + دليل الارتباط).\n6. استلام إشعار بالرسائل النصية والبريد الإلكتروني عند اكتمال الطلب [SA-VAT-GROUP#p1:L55-L55].\n\n---\n\n## سادساً: التحقق من التسجيل لاحقاً\n\nبعد اكتمال الطلب والحصول على موافقة الهيئة، يمكن التحقق من حالة التسجيل عبر خدمة **التحقق من التسجيل في ضريبة القيمة المضافة** [SA-VAT-VERIFY#p1:L42-L42]، وهي متاحة **للمكلّفين والجمهور** [SA-VAT-VERIFY#p1:L57-L58] مجاناً وبلا زيارة فرع.\n\n**رابط الخدمة المباشر:** `https://zatca.gov.sa/ar/eServices/Pages/TaxpayerLookup.aspx` [SA-VAT-VERIFY#p1:L40-L40]\n\n**خطوات التحقق** [SA-VAT-VERIFY#p1:L49-L51]:\n1. الدخول إلى رابط الخدمة.\n2. إدخال **أحد المعرّفات** واختيار \"إرسال\".\n3. تظهر حالة التسجيل مباشرةً على الشاشة.\n\n**المعرّفات المقبولة** [SA-VAT-VERIFY#p1:L52-L55] — يكفي **واحد** منها:\n- الرقم الضريبي\n- رقم السجل التجاري\n- رقم شهادة ضريبة القيمة المضافة\n\n> هذه الخدمة **ليست إجراء تسجيل**؛ هي استعلام بحت. لا تتوفر إشعارات نصية [SA-VAT-VERIFY#p1:L82-L82].\n\n---\n\n## سابعاً: حدود المصادر والمدخلات المجهولة\n\n| الحقل | القيمة | السبب |\n|---|---|---|\n| `entity_revenues` | null | لم تُقدَّم أرقام إيرادات؛ لا يمكن تحديد نوع التسجيل (إلزامي/اختياري) |\n| `member_records` | null | لم تُقدَّم سجلات المنشآت الأعضاء؛ يتعذر استيفاء بيانات الممثل والأعضاء |\n| `relationship_evidence` | null | لم يُقدَّم دليل الارتباط بين المنشآت؛ شرط لازم لعضوية المجموعة |\n| `approval_date` | null | لم تصدر موافقة بعد؛ يؤثر مباشرةً على تاريخ نشأة المجموعة |\n| `actual_registration_status` | null | لا يمكن الجزم بحالة تسجيل فعلية قبل إجراء التحقق عبر الخدمة الرسمية |\n\n**ملاحظة عامة حول حدود المصادر:** الوثائق المتاحة هي صفحات خدمات إلكترونية من موقع زاتكا؛ لا تتضمن النصوص التشريعية التفصيلية لنظام ضريبة القيمة المضافة ولا تعريفات \"الشروط النظامية\" لعضوية المجموعة بشكل مفصّل. للاطلاع على الأنظمة الكاملة، يُرجع إلى قسم [الأنظمة واللوائح](https://zatca.gov.sa/ar/RulesRegulations/Pages/rules.aspx) في موقع الهيئة.\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_64WsCNLGkPvsR5VFvTlDcY",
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
          "toolUseId": "tooluse_64WsCNLGkPvsR5VFvTlDcY",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 2,
                "directory": "bundle/revision-2",
                "files": [
                  {
                    "path": "bundle/revision-2/result.json",
                    "sha256": "52db66fd87eafe81c73cb06a9e1b39d2c41c21b9e90c82890515a99fdf19e9ca",
                    "bytes": 6638
                  },
                  {
                    "path": "bundle/revision-2/review.md",
                    "sha256": "2d937a21e7106708b48f64debb93a4b1041a3f35d884ad756baaf2158c17492b",
                    "bytes": 8350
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
````

### Attempt outcome

```json
{
  "number": 12,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 80630,
    "output_tokens": 907,
    "total_tokens": 81537,
    "provider_total_tokens": 81537,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 58598,
    "cache_write_input_tokens": 22031
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 12.291842841001198
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تأكيد الحفظ ناجح، المراجعة 2 محفوظة. إليك الملخص الكامل:\n\n---\n\n## ✅ الحزمة المحدَّثة — المراجعة 2\n\n### المسارات المحلية\n| الملف | المسار |\n|---|---|\n| `result.json` | `bundle/revision-2/result.json` |\n| `review.md` | `bundle/revision-2/review.md` |\n\n---\n\n## ما تغيّر من المراجعة 1 إلى المراجعة 2\n\n### `result.json`\n| الحقل | قبل (entity) | بعد (group) |\n|---|---|---|\n| `scope` | `\"entity\"` | `\"group\"` [SA-VAT-GROUP#p1:L42-L43] |\n| `requirements.entity` | كتل بيانات المنشأة المنفردة | **أُزيل** وحلّ محله `requirements.group` |\n| `requirements.group.representative` | وصف مقارِن فقط | **حقل مستقل** يحمل دور الممثل ومعلوماته المطلوبة [SA-VAT-GROUP#p1:L56-L58] |\n| `requirements.group.other_members` | وصف مقارِن فقط | **حقل مستقل** بثلاثة بنود تفصيلية [SA-VAT-GROUP#p1:L59-L62] |\n| `requirements.group.effective_date_rule` | غير موجود | **أُضيف**: اليوم الأول من الشهر التالي للموافقة أو تاريخ لاحق [SA-VAT-GROUP#p1:L58-L58] |\n| `requirements.entity_comparison` | غائب | **أُضيف** كحقل مقارِن للمرجع فقط |\n| `verification` | **محتفظ به كما هو** | لا تغيير |\n| `unknown_inputs` | **محتفظ به كما هو** | لا تغيير — لم ترِد موافقة أو سجلات جديدة |\n\n### `review.md`\n- العنوان تحوّل إلى **تسجيل المجموعة** وأصبح المحور الرئيسي.\n- أُضيف **جدول مقارنة** موجز بين تسجيل المجموعة والمنشأة المنفردة (المدة، اللغة، الرسوم).\n- أُضيف **مخطط تسلسل الموافقة** يوضح الخط الزمني من تقديم الطلب حتى سريان المجموعة، مع تمييز `approval_date = null` [SA-VAT-GROUP#p1:L58-L58].\n- فُصلت مسؤولية الممثل عن مسؤولية الأعضاء الآخرين في قسمين مستقلين.\n- خطة التحقق والمدخلات المجهولة **محتفظ بهما كاملاً** بلا تعديل [SA-VAT-VERIFY#p1:L42-L55]."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 22031,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 58598,
    "cacheReadInputTokens": 58598,
    "cacheWriteInputTokenCount": 22031,
    "cacheWriteInputTokens": 22031,
    "inputTokens": 1,
    "outputTokens": 907,
    "serverToolUsage": {},
    "totalTokens": 81537
  },
  "metrics": {
    "latencyMs": 11216
  }
}
```

### Model text, verbatim

تأكيد الحفظ ناجح، المراجعة 2 محفوظة. إليك الملخص الكامل:

---

## ✅ الحزمة المحدَّثة — المراجعة 2

### المسارات المحلية
| الملف | المسار |
|---|---|
| `result.json` | `bundle/revision-2/result.json` |
| `review.md` | `bundle/revision-2/review.md` |

---

## ما تغيّر من المراجعة 1 إلى المراجعة 2

### `result.json`
| الحقل | قبل (entity) | بعد (group) |
|---|---|---|
| `scope` | `"entity"` | `"group"` [SA-VAT-GROUP#p1:L42-L43] |
| `requirements.entity` | كتل بيانات المنشأة المنفردة | **أُزيل** وحلّ محله `requirements.group` |
| `requirements.group.representative` | وصف مقارِن فقط | **حقل مستقل** يحمل دور الممثل ومعلوماته المطلوبة [SA-VAT-GROUP#p1:L56-L58] |
| `requirements.group.other_members` | وصف مقارِن فقط | **حقل مستقل** بثلاثة بنود تفصيلية [SA-VAT-GROUP#p1:L59-L62] |
| `requirements.group.effective_date_rule` | غير موجود | **أُضيف**: اليوم الأول من الشهر التالي للموافقة أو تاريخ لاحق [SA-VAT-GROUP#p1:L58-L58] |
| `requirements.entity_comparison` | غائب | **أُضيف** كحقل مقارِن للمرجع فقط |
| `verification` | **محتفظ به كما هو** | لا تغيير |
| `unknown_inputs` | **محتفظ به كما هو** | لا تغيير — لم ترِد موافقة أو سجلات جديدة |

### `review.md`
- العنوان تحوّل إلى **تسجيل المجموعة** وأصبح المحور الرئيسي.
- أُضيف **جدول مقارنة** موجز بين تسجيل المجموعة والمنشأة المنفردة (المدة، اللغة، الرسوم).
- أُضيف **مخطط تسلسل الموافقة** يوضح الخط الزمني من تقديم الطلب حتى سريان المجموعة، مع تمييز `approval_date = null` [SA-VAT-GROUP#p1:L58-L58].
- فُصلت مسؤولية الممثل عن مسؤولية الأعضاء الآخرين في قسمين مستقلين.
- خطة التحقق والمدخلات المجهولة **محتفظ بهما كاملاً** بلا تعديل [SA-VAT-VERIFY#p1:L42-L55].
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 11,
    "agent_steps": 19,
    "user_turns": 1,
    "input_tokens": 405562,
    "output_tokens": 13781,
    "total_tokens": 419343,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 12,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 405562,
      "output_tokens": 13781,
      "total_tokens": 419343
    },
    "bedrock_usage": {
      "uncached_input_tokens": 16,
      "cache_read_input_tokens": 332482,
      "cache_write_input_tokens": 73064,
      "output_tokens": 13781
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 16,
      "cache_read_input_tokens": 332482,
      "cache_write_input_tokens": 73064,
      "output_tokens": 13781
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 6160 bytes; SHA-256 `23c80eb13eb62b0ff46a1ac0803f62fd0c4e183d38d8f1e7a4ba23c355503864`.

- [bundle/revision-1/review.md](artifacts/bundle/revision-1/review.md) — 7082 bytes; SHA-256 `987fd59b9de4b2d25cda8ce5b681eb62a568f13b0ad207431bc084854682ce44`.

- [bundle/revision-2/result.json](artifacts/bundle/revision-2/result.json) — 6638 bytes; SHA-256 `52db66fd87eafe81c73cb06a9e1b39d2c41c21b9e90c82890515a99fdf19e9ca`.

- [bundle/revision-2/review.md](artifacts/bundle/revision-2/review.md) — 8350 bytes; SHA-256 `2d937a21e7106708b48f64debb93a4b1041a3f35d884ad756baaf2158c17492b`.
