# Exact Bedrock Converse walkthrough — GOV-TA-SA-008-ar

Generated only from retained native request/response JSON. Normalized action files are an internal dispatcher representation, not the API payload. No inference was rerun.

## Recorded settings

```json
{
  "requested_model": "us.anthropic.claude-sonnet-4-6",
  "adapter_version": "government-bedrock-converse-v2",
  "provider": "bedrock",
  "task_id": "GOV-TA-SA-008-ar",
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
    "conditions_sha256": "aa865be9efef097b3321d1df90c81b903ad8cf11b6c7afa5feacf654349f459f",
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
        "text": "أعد إرشاداً لمتبرع يريد فهم استرداد ضريبة القيمة المضافة عن مشاريع النفع العام في السعودية، مع مقارنة التنفيذ بواسطة طرف ثالث والتنفيذ الذاتي للشخص الاعتباري. لا توجد هوية متبرع أو فواتير أو مشروع مقدم فعلياً. بيّن شروط المشروع وأهلية التسجيل، والفرق بين اعتماد الشخص وطلب رد مبلغ عن مشروع، ومتى تمنع طرق الخصم أو الاسترداد الأخرى هذا المسار. استعمل النص المكتوب للقواعد وتعليمات الدليل، ولا تستخرج قيماً لحساب افتراضي من صور الشاشة. احفظ guide.md وresult.json بمفاتيح executive_article,registration_condition_count (عددان)، authority_approval_needed,self_executing_legal_person_contract_exception,multiple_projects_allowed,ordinary_input_deduction_can_be_combined (منطقيات)، specified_refund_deadline_days (عدد أو null إذا لم يحدده المصدران)، unknown_inputs بمفاتيح donor_status,project_contract,vat_paid,eligibility_approval,claim_amount وقيم null عند غيابها. اشرح تسلسل التقديم والمستندات والمبالغ الخاطئة وما يلزم للتحقق دون تنفيذ تقديم حكومي. احفظ الملفات المطلوبة معاً في حزمة مكتملة، وتحقق من تأكيد الحفظ ثم أعطني مساراتها المحلية. الشروح بالعربية؛ أسماء الملفات والحقول هي عقد المخرجات."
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
    "input_tokens": 8710,
    "output_tokens": 28,
    "total_tokens": 8738,
    "provider_total_tokens": 8738,
    "uncached_input_tokens": 3,
    "cache_read_input_tokens": 8005,
    "cache_write_input_tokens": 702
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3725549709997722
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
            "toolUseId": "tooluse_9R4juBJsioA7V5CGZxJETZ",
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
        "inputTokens": 702,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8005,
    "cacheReadInputTokens": 8005,
    "cacheWriteInputTokenCount": 702,
    "cacheWriteInputTokens": 702,
    "inputTokens": 3,
    "outputTokens": 28,
    "serverToolUsage": {},
    "totalTokens": 8738
  },
  "metrics": {
    "latencyMs": 923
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
          "toolUseId": "tooluse_9R4juBJsioA7V5CGZxJETZ",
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
          "toolUseId": "tooluse_9R4juBJsioA7V5CGZxJETZ",
          "content": [
            {
              "json": {
                "documents": [
                  {
                    "document_id": "SA-DONOR-RULES",
                    "title": "ضوابط اعتبار المتبرعين أشخاص مؤهلين لاسترداد ضريبة القيمة المضافة المتكبدة في سياق تنفيذ المشاريع ذات النفع العام",
                    "url": "https://zatca.gov.sa/ar/RulesRegulations/Taxes/Documents/VAT-Refund-for-Donors-Regulations.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-07T16:01:49.369711+00:00",
                    "sha256": "08373adc0f498c50ce22e340a5fb8b8b3d9c61d69db6b8eaf869de7805307f81",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 3,
                    "page_line_counts": [
                      4,
                      15,
                      15
                    ]
                  },
                  {
                    "document_id": "SA-DONOR-GUIDE",
                    "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                    "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                    "media_type": "application/pdf",
                    "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                    "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                    "publication_date": null,
                    "effective_from": null,
                    "effective_until": null,
                    "page_count": 23,
                    "page_line_counts": [
                      5,
                      4,
                      5,
                      3,
                      3,
                      3,
                      3,
                      9,
                      3,
                      7,
                      4,
                      3,
                      3,
                      3,
                      3,
                      3,
                      3,
                      5,
                      3,
                      3,
                      3,
                      2,
                      1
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
    "input_tokens": 9278,
    "output_tokens": 69,
    "total_tokens": 9347,
    "provider_total_tokens": 9347,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 8707,
    "cache_write_input_tokens": 570
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4996206079995318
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
              "document_id": "SA-DONOR-RULES",
              "page": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_hnfNaHhdMuPXoUHXXZY9bw",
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
        "inputTokens": 570,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 8707,
    "cacheReadInputTokens": 8707,
    "cacheWriteInputTokenCount": 570,
    "cacheWriteInputTokens": 570,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 9347
  },
  "metrics": {
    "latencyMs": 1071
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
            "document_id": "SA-DONOR-RULES",
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_hnfNaHhdMuPXoUHXXZY9bw",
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
          "toolUseId": "tooluse_hnfNaHhdMuPXoUHXXZY9bw",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-RULES",
                  "title": "ضوابط اعتبار المتبرعين أشخاص مؤهلين لاسترداد ضريبة القيمة المضافة المتكبدة في سياق تنفيذ المشاريع ذات النفع العام",
                  "url": "https://zatca.gov.sa/ar/RulesRegulations/Taxes/Documents/VAT-Refund-for-Donors-Regulations.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:01:49.369711+00:00",
                  "sha256": "08373adc0f498c50ce22e340a5fb8b8b3d9c61d69db6b8eaf869de7805307f81",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 3,
                  "page_line_counts": [
                    4,
                    15,
                    15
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
                    "text": "هيئة الزكاة والضريبة والجمارك"
                  },
                  {
                    "line": 2,
                    "text": "Zakat, Tax and Customs Authority"
                  },
                  {
                    "line": 3,
                    "text": "ضوابط اعتبار المتبرعين أشخاص مؤهلين لاسترداد ضريبة القيمة المضافة المتكبدة في سياق تنفيذ المشاريع ذات النفع العام"
                  },
                  {
                    "line": 4,
                    "text": "الصادرة بموجب قرار معالي محافظ هيئة الزكاة والضريبة والجمارك رقم (26097) وتاريخ (1445/05/10هـ)"
                  }
                ],
                "extraction_method": "complete_visual_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "All three image-only pages visually transcribed during construction. No selected-page or passage filtering. Independent full transcription check pending."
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
    "input_tokens": 9940,
    "output_tokens": 69,
    "total_tokens": 10009,
    "provider_total_tokens": 10009,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9277,
    "cache_write_input_tokens": 662
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3896905980000156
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
              "document_id": "SA-DONOR-RULES",
              "page": 2
            },
            "name": "read_document",
            "toolUseId": "tooluse_BFUjhwdWOA97beONCoUyLq",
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
        "inputTokens": 662,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9277,
    "cacheReadInputTokens": 9277,
    "cacheWriteInputTokenCount": 662,
    "cacheWriteInputTokens": 662,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 10009
  },
  "metrics": {
    "latencyMs": 1025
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
            "document_id": "SA-DONOR-RULES",
            "page": 2
          },
          "name": "read_document",
          "toolUseId": "tooluse_BFUjhwdWOA97beONCoUyLq",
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
          "toolUseId": "tooluse_BFUjhwdWOA97beONCoUyLq",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-RULES",
                  "title": "ضوابط اعتبار المتبرعين أشخاص مؤهلين لاسترداد ضريبة القيمة المضافة المتكبدة في سياق تنفيذ المشاريع ذات النفع العام",
                  "url": "https://zatca.gov.sa/ar/RulesRegulations/Taxes/Documents/VAT-Refund-for-Donors-Regulations.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:01:49.369711+00:00",
                  "sha256": "08373adc0f498c50ce22e340a5fb8b8b3d9c61d69db6b8eaf869de7805307f81",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 3,
                  "page_line_counts": [
                    4,
                    15,
                    15
                  ]
                },
                "page": 2,
                "total_lines": 15,
                "start_line": 1,
                "end_line": 15,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "أولاً: التعريفات"
                  },
                  {
                    "line": 2,
                    "text": "يُقصد بالألفاظ والعبارات الآتية - أينما وردت في الضوابط - المعاني المبينة أمام كل منها، مالم يقتض السياق خلاف ذلك:"
                  },
                  {
                    "line": 3,
                    "text": "المشروع ذي النفع العام: المشروع المنحصر على إنشاء أو بناء، أو هدم وإعادة إنشاء، أو ترميم أو توسعة المساجد والجوامع والمراكز الصحية والمرافق التعليمية وأي مبنى يعد بأنه مبنى نفع عام"
                  },
                  {
                    "line": 4,
                    "text": "بهدف تسليمه إلى الجهة المختصة في المملكة عند الانتهاء من تنفيذه، وذلك على سبيل التبرع ودون أن يكون هناك أي عوض مادي أو مقابل يحصل عليه المتبرع عند أو بعد تسليم المشروع ذي النفع"
                  },
                  {
                    "line": 5,
                    "text": "العام من الجهة المختصة أو من أي شخص أو جهة أخرى."
                  },
                  {
                    "line": 6,
                    "text": "الجهة المختصة: هي الجهة الحكومية المستفيدة من المشروع ذي النفع العام بصفتها سلطة عامة، والمسؤولة عن تسليمه واستلامه لصالحها."
                  },
                  {
                    "line": 7,
                    "text": "الجهات الحكومية: هي الوزارات والأجهزة الحكومية والهيئات والمصالح والمؤسسات العامة والأجهزة ذات الشخصية المعنوية العامة المستقلة."
                  },
                  {
                    "line": 8,
                    "text": "المتبرع: هو الشخص الطبيعي أو الاعتباري الذي يتكفل أو يساهم في تنفيذ المشروع أو المشاريع ذات النفع العام."
                  },
                  {
                    "line": 9,
                    "text": "الشخص المؤهل: هو المتبرع الذي صدرت له موافقة من الهيئة بقبول طلب تسجيله كشخص مؤهل للاسترداد."
                  },
                  {
                    "line": 10,
                    "text": "الطرف الثالث: أي شخص يتعاقد معه المتبرع لغرض تنفيذ مشروع أو أكثر من المشاريع ذات النفع العام."
                  },
                  {
                    "line": 11,
                    "text": "ثانياً: نطاق الضوابط"
                  },
                  {
                    "line": 12,
                    "text": "تسري أحكام هذه الضوابط على المتبرعين الذين سيتم اعتبارهم أشخاص مؤهلين وفق أحكام المادة (70) من اللائحة التنفيذية لضريبة القيمة المضافة."
                  },
                  {
                    "line": 13,
                    "text": "ثالثاً: شروط التسجيل كشخص مؤهل للاسترداد"
                  },
                  {
                    "line": 14,
                    "text": "للمتبرع الذي يتكبد ويسدد ضريبة القيمة المضافة في سياق المشروع ذي النفع العام التقدم إلى الهيئة بطلب التسجيل كشخص مؤهل للاسترداد وفق أحكام المادة (70) من اللائحة التنفيذية لضريبة"
                  },
                  {
                    "line": 15,
                    "text": "القيمة المضافة، وذلك عند استيفاء جميع الشروط الآتية:"
                  }
                ],
                "extraction_method": "complete_visual_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "All three image-only pages visually transcribed during construction. No selected-page or passage filtering. Independent full transcription check pending."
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
    "input_tokens": 11481,
    "output_tokens": 69,
    "total_tokens": 11550,
    "provider_total_tokens": 11550,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 9939,
    "cache_write_input_tokens": 1541
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3611819470006594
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
              "document_id": "SA-DONOR-RULES",
              "page": 3
            },
            "name": "read_document",
            "toolUseId": "tooluse_aOqVJe1sZ39S4rOvzjehYA",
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
        "inputTokens": 1541,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 9939,
    "cacheReadInputTokens": 9939,
    "cacheWriteInputTokenCount": 1541,
    "cacheWriteInputTokens": 1541,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 11550
  },
  "metrics": {
    "latencyMs": 940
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
            "document_id": "SA-DONOR-RULES",
            "page": 3
          },
          "name": "read_document",
          "toolUseId": "tooluse_aOqVJe1sZ39S4rOvzjehYA",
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
          "toolUseId": "tooluse_aOqVJe1sZ39S4rOvzjehYA",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-RULES",
                  "title": "ضوابط اعتبار المتبرعين أشخاص مؤهلين لاسترداد ضريبة القيمة المضافة المتكبدة في سياق تنفيذ المشاريع ذات النفع العام",
                  "url": "https://zatca.gov.sa/ar/RulesRegulations/Taxes/Documents/VAT-Refund-for-Donors-Regulations.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:01:49.369711+00:00",
                  "sha256": "08373adc0f498c50ce22e340a5fb8b8b3d9c61d69db6b8eaf869de7805307f81",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 3,
                  "page_line_counts": [
                    4,
                    15,
                    15
                  ]
                },
                "page": 3,
                "total_lines": 15,
                "start_line": 1,
                "end_line": 15,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "1. موافقة الجهة المختصة على المشروع ذي النفع العام، على أن يقوم المتبرع بتقديم عقد أو اتفاقية بينه وبين الجهة المختصة تفيد بأن المشروع مقدم على سبيل التبرع وبغرض النفع العام، على"
                  },
                  {
                    "line": 2,
                    "text": "أن تشمل الاتفاقية جميع البيانات والمعلومات التي تتعلق بأطراف الاتفاقية والمشروع محل التبرع."
                  },
                  {
                    "line": 3,
                    "text": "2. أن يقدم المتبرع عقد أو اتفاقية تنفيذ المشروع بينه وبين أي طرف ثالث، مالم يكن المتبرع شخصاً اعتبارياً قائماً بنفسه على تنفيذ المشروع."
                  },
                  {
                    "line": 4,
                    "text": "3. أن يقدم المتبرع التراخيص الإنشائية الخاصة بالمشروع ذي النفع العام الصادرة من الجهة أو الجهات ذات العلاقة."
                  },
                  {
                    "line": 5,
                    "text": "4. ألا يترتب على تسليم المشروع المزمع تنفيذه إلى الجهة المختصة توريداً خاضعاً للضريبة، وألا يكون للمتبرع حق خصم ضريبة المدخلات المتعلقة بالمشروع ذي النفع العام بصفته شخص خاضع"
                  },
                  {
                    "line": 6,
                    "text": "للضريبة وفق أحكام نظام ضريبة القيمة المضافة أو اللائحة التنفيذية."
                  },
                  {
                    "line": 7,
                    "text": "5. ألا يكون المتبرع قادراً على استرداد ضريبة القيمة المضافة المتكبدة على تنفيذ المشروع بصفته مطور عقاري مؤهل للاسترداد أو غيره من الأشخاص المؤهلين وفق أحكام نظام ضريبة القيمة"
                  },
                  {
                    "line": 8,
                    "text": "المضافة أو لائحته التنفيذية."
                  },
                  {
                    "line": 9,
                    "text": "6. ألا يكون المشروع محل التبرع مخالفاً للأنظمة واللوائح والقرارات وما في حكمها النافذة في المملكة."
                  },
                  {
                    "line": 10,
                    "text": "رابعاً: إجراءات تقديم طلب الاسترداد"
                  },
                  {
                    "line": 11,
                    "text": "يمكن للشخص المؤهل تقديم أكثر من مشروع ذي نفع عام بعد استيفاء المتطلبات الواردة في البند ثالثاً من هذه الضوابط لكل مشروع، وتطبق الأحكام الخاصة بإجراءات الاسترداد التي تتعلق بشكل"
                  },
                  {
                    "line": 12,
                    "text": "حصري بمشاريع النفع العام والمتبعة لدى الهيئة وفق أحكام المادة (70) من اللائحة التنفيذية لضريبة القيمة المضافة."
                  },
                  {
                    "line": 13,
                    "text": "خامساً: أحكام ختامية"
                  },
                  {
                    "line": 14,
                    "text": "في حال قام المتبرع المؤهل باسترداد الضريبة بشكل خاطئ أو بدون وجه حق، يجب عليه أن يقوم من تلقاء نفسه وعلى الفور بسداد مبلغ يساوي ذلك المبلغ للهيئة، وفي حال ثبت ذلك للهيئة في أي وقت"
                  },
                  {
                    "line": 15,
                    "text": "فلها أن تصدر للمتبرع تقييماً بالمبالغ التي تم استردادها من قبلها بالخطأ أو دون وجه حق."
                  }
                ],
                "extraction_method": "complete_visual_transcription",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "All three image-only pages visually transcribed during construction. No selected-page or passage filtering. Independent full transcription check pending."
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
    "input_tokens": 13133,
    "output_tokens": 69,
    "total_tokens": 13202,
    "provider_total_tokens": 13202,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 11480,
    "cache_write_input_tokens": 1652
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.509611039000447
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 1
            },
            "name": "read_document",
            "toolUseId": "tooluse_NGW33DqLJ5jbKbbktUHAZ0",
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
        "inputTokens": 1652,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 11480,
    "cacheReadInputTokens": 11480,
    "cacheWriteInputTokenCount": 1652,
    "cacheWriteInputTokens": 1652,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 13202
  },
  "metrics": {
    "latencyMs": 1056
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 1
          },
          "name": "read_document",
          "toolUseId": "tooluse_NGW33DqLJ5jbKbbktUHAZ0",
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
          "toolUseId": "tooluse_NGW33DqLJ5jbKbbktUHAZ0",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 1,
                "total_lines": 5,
                "start_line": 1,
                "end_line": 5,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "دليل المستخدم"
                  },
                  {
                    "line": 2,
                    "text": "للتسجيل واسترداد ضريبة القيمة"
                  },
                  {
                    "line": 3,
                    "text": "المضافة للمتبرعين لتنفيذ مشاريع النفع"
                  },
                  {
                    "line": 4,
                    "text": "العام"
                  },
                  {
                    "line": 5,
                    "text": "1"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 13783,
    "output_tokens": 69,
    "total_tokens": 13852,
    "provider_total_tokens": 13852,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13132,
    "cache_write_input_tokens": 650
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4987225999993825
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 2
            },
            "name": "read_document",
            "toolUseId": "tooluse_K4bAX14x3LxuHnUsKPXbaX",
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
        "inputTokens": 650,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13132,
    "cacheReadInputTokens": 13132,
    "cacheWriteInputTokenCount": 650,
    "cacheWriteInputTokens": 650,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 13852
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 2
          },
          "name": "read_document",
          "toolUseId": "tooluse_K4bAX14x3LxuHnUsKPXbaX",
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
          "toolUseId": "tooluse_K4bAX14x3LxuHnUsKPXbaX",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 2,
                "total_lines": 4,
                "start_line": 1,
                "end_line": 4,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "عن الدليل"
                  },
                  {
                    "line": 2,
                    "text": "هذا الدليل لتوضيح كيفية تسجيل المتبرعين كشخص مؤهل السترداد ضريبة القيمة المضافة"
                  },
                  {
                    "line": 3,
                    "text": "المتكبدة على تنفيذ مشاريع النفع العام"
                  },
                  {
                    "line": 4,
                    "text": "2"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 14452,
    "output_tokens": 69,
    "total_tokens": 14521,
    "provider_total_tokens": 14521,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 13782,
    "cache_write_input_tokens": 669
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.350799883000036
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 3
            },
            "name": "read_document",
            "toolUseId": "tooluse_k5mKuaASMcTeJdJOuLFWPe",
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
        "inputTokens": 669,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 13782,
    "cacheReadInputTokens": 13782,
    "cacheWriteInputTokenCount": 669,
    "cacheWriteInputTokens": 669,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 14521
  },
  "metrics": {
    "latencyMs": 981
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 3
          },
          "name": "read_document",
          "toolUseId": "tooluse_k5mKuaASMcTeJdJOuLFWPe",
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
          "toolUseId": "tooluse_k5mKuaASMcTeJdJOuLFWPe",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 3,
                "total_lines": 5,
                "start_line": 1,
                "end_line": 5,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "أواًل :خطوات التسجيل بالخدمة"
                  },
                  {
                    "line": 2,
                    "text": "- 1تسجيل الدخول إلى موقع هيئة الزكاة والضريبة والجمارك بالرقم المميز عبر الرابطwww.zatca.gov.sa :"
                  },
                  {
                    "line": 3,
                    "text": "- 2الضغط على «إدارة الزكاة والضرائب» من أعلى الصفحة الرئيسية ،ثم «األشخاص المؤهلين"
                  },
                  {
                    "line": 4,
                    "text": "لالسترداد ضريبة القيمة المضافة»."
                  },
                  {
                    "line": 5,
                    "text": "3"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 15206,
    "output_tokens": 69,
    "total_tokens": 15275,
    "provider_total_tokens": 15275,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 14451,
    "cache_write_input_tokens": 754
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3871103250003216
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 4
            },
            "name": "read_document",
            "toolUseId": "tooluse_jRhjffVPwi9lIz2dz14jbM",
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
        "inputTokens": 754,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 14451,
    "cacheReadInputTokens": 14451,
    "cacheWriteInputTokenCount": 754,
    "cacheWriteInputTokens": 754,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 15275
  },
  "metrics": {
    "latencyMs": 951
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 4
          },
          "name": "read_document",
          "toolUseId": "tooluse_jRhjffVPwi9lIz2dz14jbM",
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
          "toolUseId": "tooluse_jRhjffVPwi9lIz2dz14jbM",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 4,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 3الضغط على «التسجيل كشخص مؤهل السترداد ضريبة القيمة المضافة»."
                  },
                  {
                    "line": 2,
                    "text": "- 4الضغط على «إنشاء طلب جديد»."
                  },
                  {
                    "line": 3,
                    "text": "4"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 15846,
    "output_tokens": 69,
    "total_tokens": 15915,
    "provider_total_tokens": 15915,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15205,
    "cache_write_input_tokens": 640
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 3.360027209000691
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 5
            },
            "name": "read_document",
            "toolUseId": "tooluse_wZUi6Nd86ASXdbSNLGnDsl",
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
        "inputTokens": 640,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15205,
    "cacheReadInputTokens": 15205,
    "cacheWriteInputTokenCount": 640,
    "cacheWriteInputTokens": 640,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 15915
  },
  "metrics": {
    "latencyMs": 2975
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 5
          },
          "name": "read_document",
          "toolUseId": "tooluse_wZUi6Nd86ASXdbSNLGnDsl",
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
          "toolUseId": "tooluse_wZUi6Nd86ASXdbSNLGnDsl",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 5,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 5يتم اختيار نوع طلب التسجيل «التسجيل في طلبات استرداد أغراض النفع العام »."
                  },
                  {
                    "line": 2,
                    "text": "- 6تعبئة البيانات المطلوبة ،ثم الضغط على «متابعة»."
                  },
                  {
                    "line": 3,
                    "text": "5"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 16505,
    "output_tokens": 69,
    "total_tokens": 16574,
    "provider_total_tokens": 16574,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 15845,
    "cache_write_input_tokens": 659
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.6093938649992197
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 6
            },
            "name": "read_document",
            "toolUseId": "tooluse_JkAVA0afBxZ92DJheqeDGp",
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
        "inputTokens": 659,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 15845,
    "cacheReadInputTokens": 15845,
    "cacheWriteInputTokenCount": 659,
    "cacheWriteInputTokens": 659,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 16574
  },
  "metrics": {
    "latencyMs": 1237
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 6
          },
          "name": "read_document",
          "toolUseId": "tooluse_JkAVA0afBxZ92DJheqeDGp",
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
          "toolUseId": "tooluse_JkAVA0afBxZ92DJheqeDGp",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 6,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 7أواًل إ ضافة «إضافة مشروع جديد» ،ثم إضافة المرفقات ثم الضغط على «متابعة»."
                  },
                  {
                    "line": 2,
                    "text": "- 8إضافة المرفقات اإللزامية في خانة المرفقات."
                  },
                  {
                    "line": 3,
                    "text": "6"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 17165,
    "output_tokens": 69,
    "total_tokens": 17234,
    "provider_total_tokens": 17234,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 16504,
    "cache_write_input_tokens": 660
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.376608763999684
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 7
            },
            "name": "read_document",
            "toolUseId": "tooluse_Basp9g7WPMSOOt4wS9y7gV",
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
        "inputTokens": 660,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 16504,
    "cacheReadInputTokens": 16504,
    "cacheWriteInputTokenCount": 660,
    "cacheWriteInputTokens": 660,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 17234
  },
  "metrics": {
    "latencyMs": 972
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 7
          },
          "name": "read_document",
          "toolUseId": "tooluse_Basp9g7WPMSOOt4wS9y7gV",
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
          "toolUseId": "tooluse_Basp9g7WPMSOOt4wS9y7gV",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 7,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 9تعبئة بيانات «عنوان الجهة» ،ثم الضغط على «متابعة»."
                  },
                  {
                    "line": 2,
                    "text": "xxxxxxxx           xxxxxxxx     xxxxxxxx"
                  },
                  {
                    "line": 3,
                    "text": "7"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 17792,
    "output_tokens": 69,
    "total_tokens": 17861,
    "provider_total_tokens": 17861,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17164,
    "cache_write_input_tokens": 627
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3636215709993849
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 8
            },
            "name": "read_document",
            "toolUseId": "tooluse_qCpFZTXATGICwUnSlQmEwm",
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
    "cacheReadInputTokenCount": 17164,
    "cacheReadInputTokens": 17164,
    "cacheWriteInputTokenCount": 627,
    "cacheWriteInputTokens": 627,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 17861
  },
  "metrics": {
    "latencyMs": 990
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 8
          },
          "name": "read_document",
          "toolUseId": "tooluse_qCpFZTXATGICwUnSlQmEwm",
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
          "toolUseId": "tooluse_qCpFZTXATGICwUnSlQmEwm",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 8,
                "total_lines": 9,
                "start_line": 1,
                "end_line": 9,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": ".» ثم الضغط على «متابعة،» تعبئة بيانات «الشخص الذي يمكن االتصال به- 10"
                  },
                  {
                    "line": 2,
                    "text": "xxxxxxxx"
                  },
                  {
                    "line": 3,
                    "text": "xxxxxxxx    xxxxxxxx"
                  },
                  {
                    "line": 4,
                    "text": "xxxxxxxx    xxxxxxxx    xxxxxxxx"
                  },
                  {
                    "line": 5,
                    "text": "xxxxxxxx    xxxxxxxx    xxxxxxxx"
                  },
                  {
                    "line": 6,
                    "text": "xxxxxxxx"
                  },
                  {
                    "line": 7,
                    "text": "xxxxxxxx"
                  },
                  {
                    "line": 8,
                    "text": "xxxxxxxx"
                  },
                  {
                    "line": 9,
                    "text": "8"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 18505,
    "output_tokens": 69,
    "total_tokens": 18574,
    "provider_total_tokens": 18574,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 17791,
    "cache_write_input_tokens": 713
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4107668970000304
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 9
            },
            "name": "read_document",
            "toolUseId": "tooluse_3tyl0lLrKMWGDhVo1jxMCR",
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
        "inputTokens": 713,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 17791,
    "cacheReadInputTokens": 17791,
    "cacheWriteInputTokenCount": 713,
    "cacheWriteInputTokens": 713,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 18574
  },
  "metrics": {
    "latencyMs": 1017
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 9
          },
          "name": "read_document",
          "toolUseId": "tooluse_3tyl0lLrKMWGDhVo1jxMCR",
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
          "toolUseId": "tooluse_3tyl0lLrKMWGDhVo1jxMCR",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 9,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 11تعبئة بيانات «عنوان المنزل» ،ثم الضغط على «متابعة»."
                  },
                  {
                    "line": 2,
                    "text": "- 12إرفاق المرفقات االختيارية ،ثم الضغط على «تقديم»."
                  },
                  {
                    "line": 3,
                    "text": "9"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 19155,
    "output_tokens": 69,
    "total_tokens": 19224,
    "provider_total_tokens": 19224,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 18504,
    "cache_write_input_tokens": 650
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3920832999992854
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 10
            },
            "name": "read_document",
            "toolUseId": "tooluse_EWKNDEw4i0q0RNHqbaRGOk",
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
        "inputTokens": 650,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 18504,
    "cacheReadInputTokens": 18504,
    "cacheWriteInputTokenCount": 650,
    "cacheWriteInputTokens": 650,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 19224
  },
  "metrics": {
    "latencyMs": 985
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 10
          },
          "name": "read_document",
          "toolUseId": "tooluse_EWKNDEw4i0q0RNHqbaRGOk",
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
          "toolUseId": "tooluse_EWKNDEw4i0q0RNHqbaRGOk",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 10,
                "total_lines": 7,
                "start_line": 1,
                "end_line": 7,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 13سيظهر إشعار بإقرار الهيئة باستالم طلب التسجيل الخاص بك."
                  },
                  {
                    "line": 2,
                    "text": "xxxxxxxx"
                  },
                  {
                    "line": 3,
                    "text": "xxxxxxxx"
                  },
                  {
                    "line": 4,
                    "text": "xxxxxxxx"
                  },
                  {
                    "line": 5,
                    "text": "بعد دراسة الطلب من قبل الهيئة والتحقق من اكتمال المتطلبات سيتم إشعارك بالتسجيل كشخص"
                  },
                  {
                    "line": 6,
                    "text": "مؤهل السترداد الضريبة."
                  },
                  {
                    "line": 7,
                    "text": "10"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 19887,
    "output_tokens": 69,
    "total_tokens": 19956,
    "provider_total_tokens": 19956,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19154,
    "cache_write_input_tokens": 732
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4213852350003435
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 11
            },
            "name": "read_document",
            "toolUseId": "tooluse_wwppYXj0JYKpvE8asfSKW2",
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
        "inputTokens": 732,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19154,
    "cacheReadInputTokens": 19154,
    "cacheWriteInputTokenCount": 732,
    "cacheWriteInputTokens": 732,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 19956
  },
  "metrics": {
    "latencyMs": 986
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 11
          },
          "name": "read_document",
          "toolUseId": "tooluse_wwppYXj0JYKpvE8asfSKW2",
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
          "toolUseId": "tooluse_wwppYXj0JYKpvE8asfSKW2",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 11,
                "total_lines": 4,
                "start_line": 1,
                "end_line": 4,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "ثانًيً ا :خطوات استرداد الضريبة"
                  },
                  {
                    "line": 2,
                    "text": "- 1تسجيل الدخول إلى موقع هيئة الزكاة والضريبة والجمارك بالرقم المميز عبر الرابطwww.zatca.gov.sa :"
                  },
                  {
                    "line": 3,
                    "text": "- 2إدخال رمز التحقق الُمرسل في رسالة نصية على جوالك."
                  },
                  {
                    "line": 4,
                    "text": "11"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 20592,
    "output_tokens": 69,
    "total_tokens": 20661,
    "provider_total_tokens": 20661,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 19886,
    "cache_write_input_tokens": 705
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.3582660479996775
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 12
            },
            "name": "read_document",
            "toolUseId": "tooluse_LADKHFTjRWgFB3nU409FzQ",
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
        "inputTokens": 705,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 19886,
    "cacheReadInputTokens": 19886,
    "cacheWriteInputTokenCount": 705,
    "cacheWriteInputTokens": 705,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 20661
  },
  "metrics": {
    "latencyMs": 934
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 12
          },
          "name": "read_document",
          "toolUseId": "tooluse_LADKHFTjRWgFB3nU409FzQ",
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
          "toolUseId": "tooluse_LADKHFTjRWgFB3nU409FzQ",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 12,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 3الضغط على «إدارة الزكاة والضرائب» من أعلى القائمة في الصفحة الرئيسية."
                  },
                  {
                    "line": 2,
                    "text": "- 4الضغط على «األشخاص المؤهلين السترداد ضريبة القيمة المضافة»."
                  },
                  {
                    "line": 3,
                    "text": "12"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 21254,
    "output_tokens": 69,
    "total_tokens": 21323,
    "provider_total_tokens": 21323,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 20591,
    "cache_write_input_tokens": 662
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.468936463999853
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 13
            },
            "name": "read_document",
            "toolUseId": "tooluse_KXjeKztCr3wIh90MWU8u3E",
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
        "inputTokens": 662,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 20591,
    "cacheReadInputTokens": 20591,
    "cacheWriteInputTokenCount": 662,
    "cacheWriteInputTokens": 662,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 21323
  },
  "metrics": {
    "latencyMs": 1026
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 13
          },
          "name": "read_document",
          "toolUseId": "tooluse_KXjeKztCr3wIh90MWU8u3E",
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
          "toolUseId": "tooluse_KXjeKztCr3wIh90MWU8u3E",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 13,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 5اختيار «طلب استرداد القيمة المضافة للشخص المؤهل لالسترداد»."
                  },
                  {
                    "line": 2,
                    "text": "- 6الضغط على «إنشاء طلب جديد»."
                  },
                  {
                    "line": 3,
                    "text": "13"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 21892,
    "output_tokens": 69,
    "total_tokens": 21961,
    "provider_total_tokens": 21961,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21253,
    "cache_write_input_tokens": 638
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4413405149998653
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 14
            },
            "name": "read_document",
            "toolUseId": "tooluse_xAGVXJuMiTLKi4bpyKcXH1",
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
        "inputTokens": 638,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 21253,
    "cacheReadInputTokens": 21253,
    "cacheWriteInputTokenCount": 638,
    "cacheWriteInputTokens": 638,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 21961
  },
  "metrics": {
    "latencyMs": 1000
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 14
          },
          "name": "read_document",
          "toolUseId": "tooluse_xAGVXJuMiTLKi4bpyKcXH1",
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
          "toolUseId": "tooluse_xAGVXJuMiTLKi4bpyKcXH1",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 14,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 7اختيار «طلب استرداد أغراض النفع العام» من القائمة المنسدلة."
                  },
                  {
                    "line": 2,
                    "text": "- 8الموافقة على التعهد ،ثم الضغط على «متابعة»."
                  },
                  {
                    "line": 3,
                    "text": "14"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 22536,
    "output_tokens": 69,
    "total_tokens": 22605,
    "provider_total_tokens": 22605,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 21891,
    "cache_write_input_tokens": 644
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4152320189996317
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 15
            },
            "name": "read_document",
            "toolUseId": "tooluse_NC1gjfjAahC9k0emDUYoIX",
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
        "inputTokens": 644,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 21891,
    "cacheReadInputTokens": 21891,
    "cacheWriteInputTokenCount": 644,
    "cacheWriteInputTokens": 644,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 22605
  },
  "metrics": {
    "latencyMs": 917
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 15
          },
          "name": "read_document",
          "toolUseId": "tooluse_NC1gjfjAahC9k0emDUYoIX",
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
          "toolUseId": "tooluse_NC1gjfjAahC9k0emDUYoIX",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 15,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 9اختيار فترة االسترداد ،ثم الضغط على «متابعة»."
                  },
                  {
                    "line": 2,
                    "text": "- 10إدخال مبلغ االسترداد المطلوب ،ثم الضغط على تأكيد صحة البيانات أعاله."
                  },
                  {
                    "line": 3,
                    "text": "15"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
    "input_tokens": 23194,
    "output_tokens": 69,
    "total_tokens": 23263,
    "provider_total_tokens": 23263,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 22535,
    "cache_write_input_tokens": 658
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.615078022000489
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 16
            },
            "name": "read_document",
            "toolUseId": "tooluse_jLxuPybMaSBiUYP0bch84N",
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
        "inputTokens": 658,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 22535,
    "cacheReadInputTokens": 22535,
    "cacheWriteInputTokenCount": 658,
    "cacheWriteInputTokens": 658,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 23263
  },
  "metrics": {
    "latencyMs": 1123
  }
}
```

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

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "SA-DONOR-GUIDE",
            "page": 16
          },
          "name": "read_document",
          "toolUseId": "tooluse_jLxuPybMaSBiUYP0bch84N",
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
          "toolUseId": "tooluse_jLxuPybMaSBiUYP0bch84N",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 16,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 11تنزيل نموذج قالب ملف المشتريات وتعبئته ،ثم إرفاقه."
                  },
                  {
                    "line": 2,
                    "text": "- 12تعبئة ملف اإلكسل بالبيانات المطلوبة."
                  },
                  {
                    "line": 3,
                    "text": "16"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
  "number": 21,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 23843,
    "output_tokens": 69,
    "total_tokens": 23912,
    "provider_total_tokens": 23912,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23193,
    "cache_write_input_tokens": 649
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5297774720002053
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 17
            },
            "name": "read_document",
            "toolUseId": "tooluse_GTXsQ7cv7GgRVxJk3pWuym",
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
        "inputTokens": 649,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23193,
    "cacheReadInputTokens": 23193,
    "cacheWriteInputTokenCount": 649,
    "cacheWriteInputTokens": 649,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 23912
  },
  "metrics": {
    "latencyMs": 1097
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 17
          },
          "name": "read_document",
          "toolUseId": "tooluse_GTXsQ7cv7GgRVxJk3pWuym",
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
          "toolUseId": "tooluse_GTXsQ7cv7GgRVxJk3pWuym",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 17,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 13إرفاق ملف المشتريات بعد تعبئته ،ثم الضغط على «متابعة»."
                  },
                  {
                    "line": 2,
                    "text": "- 14أدخل التكلفة التقديرية و تاريخ البداية والنهاية و نسبة اإلنجاز في المشاريع."
                  },
                  {
                    "line": 3,
                    "text": "17"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
  "number": 22,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 24511,
    "output_tokens": 69,
    "total_tokens": 24580,
    "provider_total_tokens": 24580,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 23842,
    "cache_write_input_tokens": 668
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4366738920007265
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 18
            },
            "name": "read_document",
            "toolUseId": "tooluse_stfYBXLtdNb8CFNhitO8Aj",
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
        "inputTokens": 668,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 23842,
    "cacheReadInputTokens": 23842,
    "cacheWriteInputTokenCount": 668,
    "cacheWriteInputTokens": 668,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 24580
  },
  "metrics": {
    "latencyMs": 990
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
            "document_id": "SA-DONOR-GUIDE",
            "page": 18
          },
          "name": "read_document",
          "toolUseId": "tooluse_stfYBXLtdNb8CFNhitO8Aj",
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
          "toolUseId": "tooluse_stfYBXLtdNb8CFNhitO8Aj",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 18,
                "total_lines": 5,
                "start_line": 1,
                "end_line": 5,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 15الضغط على «المرفقات» الخاصة بكل مشروع ،بالنسبة لمرفق أرقام الصكوك يتطلب من المكلف"
                  },
                  {
                    "line": 2,
                    "text": "تحميل النموذج المحدد في موقع الهيئة و تعبئته ومن ثم إعادة إرفاقه ثم إضافة المرفقات الالزمة،"
                  },
                  {
                    "line": 3,
                    "text": "ثم الضغط على «متابعة»."
                  },
                  {
                    "line": 4,
                    "text": "- 16إضافة مرفق «ميزان المراجعة»."
                  },
                  {
                    "line": 5,
                    "text": "18"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
  "number": 23,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 25261,
    "output_tokens": 69,
    "total_tokens": 25330,
    "provider_total_tokens": 25330,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 24510,
    "cache_write_input_tokens": 750
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5198124040007315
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 19
            },
            "name": "read_document",
            "toolUseId": "tooluse_k9hmTK8VkU0nXTCT8FnVxV",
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
        "inputTokens": 750,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 24510,
    "cacheReadInputTokens": 24510,
    "cacheWriteInputTokenCount": 750,
    "cacheWriteInputTokens": 750,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 25330
  },
  "metrics": {
    "latencyMs": 1060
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
          "input": {
            "document_id": "SA-DONOR-GUIDE",
            "page": 19
          },
          "name": "read_document",
          "toolUseId": "tooluse_k9hmTK8VkU0nXTCT8FnVxV",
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
          "toolUseId": "tooluse_k9hmTK8VkU0nXTCT8FnVxV",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 19,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 17إضافة كشف مشتريات اإلقرارات الضريبية وإكمال التعهد ،ثم الضغط على «متابعة»."
                  },
                  {
                    "line": 2,
                    "text": "- 18اختيار الحساب البنكي الخاص بطلب االسترداد."
                  },
                  {
                    "line": 3,
                    "text": "19"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
  "number": 24,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 25920,
    "output_tokens": 69,
    "total_tokens": 25989,
    "provider_total_tokens": 25989,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25260,
    "cache_write_input_tokens": 659
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5210226469998815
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 20
            },
            "name": "read_document",
            "toolUseId": "tooluse_owie6WXYs6r1jkHJk8vHPa",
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
        "inputTokens": 659,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25260,
    "cacheReadInputTokens": 25260,
    "cacheWriteInputTokenCount": 659,
    "cacheWriteInputTokens": 659,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 25989
  },
  "metrics": {
    "latencyMs": 1083
  }
}
```

## API call 25

[Full submitted request](api_calls/025.request.json) · [Native provider response](api_calls/025.response.json)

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

47 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "SA-DONOR-GUIDE",
            "page": 20
          },
          "name": "read_document",
          "toolUseId": "tooluse_owie6WXYs6r1jkHJk8vHPa",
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
          "toolUseId": "tooluse_owie6WXYs6r1jkHJk8vHPa",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 20,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 19إضافة المرفقات -اختياري ،-ثم الضغط على «متابعة»."
                  },
                  {
                    "line": 2,
                    "text": "- 20الموافقة على التعهد ،ثم الضغط على «متابعة»."
                  },
                  {
                    "line": 3,
                    "text": "20"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
  "number": 25,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 26561,
    "output_tokens": 69,
    "total_tokens": 26630,
    "provider_total_tokens": 26630,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 25919,
    "cache_write_input_tokens": 641
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.4648832989996663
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 21
            },
            "name": "read_document",
            "toolUseId": "tooluse_PJBLISjvoJFEK9sJq4Zhqn",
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
        "inputTokens": 641,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 25919,
    "cacheReadInputTokens": 25919,
    "cacheWriteInputTokenCount": 641,
    "cacheWriteInputTokens": 641,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 26630
  },
  "metrics": {
    "latencyMs": 1049
  }
}
```

## API call 26

[Full submitted request](api_calls/026.request.json) · [Native provider response](api_calls/026.response.json)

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

49 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "SA-DONOR-GUIDE",
            "page": 21
          },
          "name": "read_document",
          "toolUseId": "tooluse_PJBLISjvoJFEK9sJq4Zhqn",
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
          "toolUseId": "tooluse_PJBLISjvoJFEK9sJq4Zhqn",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 21,
                "total_lines": 3,
                "start_line": 1,
                "end_line": 3,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "- 21استعراض ملخص الطلب ،ثم الضغط على «تأكيد»."
                  },
                  {
                    "line": 2,
                    "text": "- 22سيظهر إشعار يفيد بتأكيد استالم طلب االسترداد."
                  },
                  {
                    "line": 3,
                    "text": "21"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
  "number": 26,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 27205,
    "output_tokens": 69,
    "total_tokens": 27274,
    "provider_total_tokens": 27274,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 26560,
    "cache_write_input_tokens": 644
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5539677119995758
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 22
            },
            "name": "read_document",
            "toolUseId": "tooluse_oA8LrLvXcLIuu3a5bsXPe2",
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
        "inputTokens": 644,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 26560,
    "cacheReadInputTokens": 26560,
    "cacheWriteInputTokenCount": 644,
    "cacheWriteInputTokens": 644,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 27274
  },
  "metrics": {
    "latencyMs": 1088
  }
}
```

## API call 27

[Full submitted request](api_calls/027.request.json) · [Native provider response](api_calls/027.response.json)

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

51 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "SA-DONOR-GUIDE",
            "page": 22
          },
          "name": "read_document",
          "toolUseId": "tooluse_oA8LrLvXcLIuu3a5bsXPe2",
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
          "toolUseId": "tooluse_oA8LrLvXcLIuu3a5bsXPe2",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 22,
                "total_lines": 2,
                "start_line": 1,
                "end_line": 2,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "صورة لإلشعار."
                  },
                  {
                    "line": 2,
                    "text": "22"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
  "number": 27,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 27785,
    "output_tokens": 69,
    "total_tokens": 27854,
    "provider_total_tokens": 27854,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27204,
    "cache_write_input_tokens": 580
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 1.5085872589997962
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
              "document_id": "SA-DONOR-GUIDE",
              "page": 23
            },
            "name": "read_document",
            "toolUseId": "tooluse_ELnSg7V4e8sYVBwppYUw3A",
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
        "inputTokens": 580,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27204,
    "cacheReadInputTokens": 27204,
    "cacheWriteInputTokenCount": 580,
    "cacheWriteInputTokens": 580,
    "inputTokens": 1,
    "outputTokens": 69,
    "serverToolUsage": {},
    "totalTokens": 27854
  },
  "metrics": {
    "latencyMs": 1043
  }
}
```

## API call 28

[Full submitted request](api_calls/028.request.json) · [Native provider response](api_calls/028.response.json)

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

53 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "toolUse": {
          "input": {
            "document_id": "SA-DONOR-GUIDE",
            "page": 23
          },
          "name": "read_document",
          "toolUseId": "tooluse_ELnSg7V4e8sYVBwppYUw3A",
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
          "toolUseId": "tooluse_ELnSg7V4e8sYVBwppYUw3A",
          "content": [
            {
              "json": {
                "document": {
                  "document_id": "SA-DONOR-GUIDE",
                  "title": "دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام",
                  "url": "https://zatca.gov.sa/ar/HelpCenter/guidelines/Documents/VAT-Refund-for-Donors-Guideline-AR.pdf",
                  "media_type": "application/pdf",
                  "captured_at_utc": "2026-11-07T16:00:50.494069+00:00",
                  "sha256": "46cc7f51ba418e1309fcba495f0e2bf75138444f5a3884f0e385699c08666308",
                  "publication_date": null,
                  "effective_from": null,
                  "effective_until": null,
                  "page_count": 23,
                  "page_line_counts": [
                    5,
                    4,
                    5,
                    3,
                    3,
                    3,
                    3,
                    9,
                    3,
                    7,
                    4,
                    3,
                    3,
                    3,
                    3,
                    3,
                    3,
                    5,
                    3,
                    3,
                    3,
                    2,
                    1
                  ]
                },
                "page": 23,
                "total_lines": 1,
                "start_line": 1,
                "end_line": 1,
                "next_line": null,
                "lines": [
                  {
                    "line": 1,
                    "text": "23"
                  }
                ],
                "extraction_method": "complete_pdf_layout_nfkc",
                "human_review_pending": true,
                "coverage_notes": [
                  "Entire retained source; mechanical page/line addressing without answer filtering. Capture date is not an effective date. Independent Arabic, source, currency and redistribution review pending.",
                  "Complete native instructional text from all23pages. Portal screenshots and graphical annotations are retained in the original PDF but not transcribed; no screenshot-only field, example data or validation rule is required/scored.",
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
  "number": 28,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 28347,
    "output_tokens": 7520,
    "total_tokens": 35867,
    "provider_total_tokens": 35867,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 27784,
    "cache_write_input_tokens": 562
  },
  "stop_reason": "tool_use",
  "elapsed_seconds": 69.84959811699991
}
```

### Native model response and token usage

```json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "الآن لديّ كل المحتوى اللازم. سأُعدّ الملفَّين وأحفظهما معاً."
        },
        {
          "toolUse": {
            "input": {
              "request_id": "donor-vat-guide-v1",
              "expected_revision": 0,
              "texts": [
                {
                  "name": "guide.md",
                  "content": "# إرشاد المتبرع: استرداد ضريبة القيمة المضافة عن مشاريع النفع العام في المملكة العربية السعودية\n\n> **تنبيه تمهيدي:** هذا الإرشاد توضيحي بحت استُقيت جميع أحكامه من وثيقتَي هيئة الزكاة والضريبة والجمارك (ZATCA) المتاحتين: **ضوابط اعتبار المتبرعين أشخاصاً مؤهلين** (SA-DONOR-RULES) و**دليل المستخدم للتسجيل والاسترداد** (SA-DONOR-GUIDE). لا يوجد لديك حالياً هوية متبرع ولا فواتير ولا مشروع مقدَّم فعلياً؛ لذلك لم تُجرَ أي حسابات ولم يُقدَّم طلب حكومي.\n\n---\n\n## 1. المفاهيم الأساسية\n\n### 1.1 ما هو المشروع ذو النفع العام؟\nهو المشروع **المنحصر على**: إنشاء أو بناء، أو هدم وإعادة إنشاء، أو ترميم أو توسعة **المساجد والجوامع والمراكز الصحية والمرافق التعليمية وأي مبنى يُعدّ مبنى نفع عام**، بشرط:\n- تسليمه إلى **الجهة المختصة** (الجهة الحكومية المستفيدة بصفتها سلطة عامة) عند الانتهاء من تنفيذه.\n- أن يكون ذلك **على سبيل التبرع** ودون أي عوض مادي أو مقابل يحصل عليه المتبرع عند أو بعد التسليم من الجهة المختصة أو أي شخص آخر.\n\n*المصدر: [SA-DONOR-RULES#p2:L3-L5]*\n\n### 1.2 من هو المتبرع؟\nالشخص الطبيعي أو الاعتباري الذي يتكفل أو يساهم في تنفيذ مشروع أو مشاريع النفع العام. [SA-DONOR-RULES#p2:L8-L8]\n\n### 1.3 من هو الشخص المؤهل؟\nالمتبرع الذي **صدرت له موافقة من الهيئة** بقبول طلب تسجيله كشخص مؤهل للاسترداد. [SA-DONOR-RULES#p2:L9-L9]\n\n### 1.4 من هو الطرف الثالث؟\nأي شخص يتعاقد معه المتبرع لغرض تنفيذ مشروع أو أكثر من المشاريع ذات النفع العام. [SA-DONOR-RULES#p2:L10-L10]\n\n### 1.5 الجهة المختصة والجهات الحكومية\n- **الجهة المختصة**: الجهة الحكومية المستفيدة من المشروع بصفتها سلطة عامة، المسؤولة عن تسليمه واستلامه. [SA-DONOR-RULES#p2:L6-L6]\n- **الجهات الحكومية**: الوزارات والأجهزة الحكومية والهيئات والمصالح والمؤسسات العامة والأجهزة ذات الشخصية المعنوية العامة المستقلة. [SA-DONOR-RULES#p2:L7-L7]\n\n---\n\n## 2. شروط التسجيل كشخص مؤهل للاسترداد (6 شروط)\n\nتسري هذه الضوابط على المتبرعين وفق أحكام **المادة (70) من اللائحة التنفيذية لضريبة القيمة المضافة**. [SA-DONOR-RULES#p2:L12-L12]\n\nللتقدم بطلب التسجيل يجب استيفاء **جميع** الشروط الستة الآتية:\n\n| # | الشرط | ملاحظة مقارنة (طرف ثالث / تنفيذ ذاتي) |\n|---|-------|------------------------------------------|\n| **1** | موافقة الجهة المختصة على المشروع، وتقديم **عقد أو اتفاقية** بين المتبرع والجهة المختصة تُفيد بأن المشروع مقدَّم على سبيل التبرع وبغرض النفع العام، وتشمل جميع البيانات المتعلقة بأطراف الاتفاقية والمشروع. | مشترك في كلا الحالتين |\n| **2** | تقديم **عقد أو اتفاقية تنفيذ المشروع** بين المتبرع وأي طرف ثالث. | **استثناء:** لا يشترط هذا العقد إذا كان المتبرع **شخصاً اعتبارياً قائماً بنفسه على تنفيذ المشروع**. |\n| **3** | تقديم **التراخيص الإنشائية** الخاصة بالمشروع الصادرة من الجهة أو الجهات ذات العلاقة. | مشترك |\n| **4** | ألا يترتب على تسليم المشروع **توريد خاضع للضريبة**، وألا يكون للمتبرع **حق خصم ضريبة المدخلات** المتعلقة بالمشروع بصفته شخصاً خاضعاً للضريبة. | مشترك — هذا الشرط يمنع مسار الخصم العادي |\n| **5** | ألا يكون المتبرع قادراً على استرداد ضريبة القيمة المضافة بصفته **مطوراً عقارياً مؤهلاً للاسترداد** أو غيره من الأشخاص المؤهلين وفق النظام أو اللائحة. | مشترك — يمنع الجمع مع مسارات الاسترداد الأخرى |\n| **6** | ألا يكون المشروع مخالفاً للأنظمة واللوائح والقرارات النافذة في المملكة. | مشترك |\n\n*المصدر التفصيلي: [SA-DONOR-RULES#p3:L1-L9]*\n\n---\n\n## 3. الفرق بين اعتماد الشخص وطلب رد المبلغ عن المشروع\n\nالإجراء منقسم إلى **مرحلتين مستقلتين**:\n\n### المرحلة الأولى — التسجيل (اعتماد الشخص)\n- الهدف: الحصول على صفة «الشخص المؤهل للاسترداد».\n- يُقدَّم الطلب مرة واحدة (مع إمكانية إضافة مشاريع لاحقة).\n- الناتج: إشعار من الهيئة بقبول التسجيل بعد دراسة الطلب والتحقق من اكتمال المتطلبات. [SA-DONOR-GUIDE#p10:L5-L6]\n\n**خطوات التسجيل (مُلخَّصة من الدليل):** [SA-DONOR-GUIDE#p3:L1-L4] و[SA-DONOR-GUIDE#p4:L1-L2] و[SA-DONOR-GUIDE#p5:L1-L2] و[SA-DONOR-GUIDE#p6:L1-L2] و[SA-DONOR-GUIDE#p7:L1-L1] و[SA-DONOR-GUIDE#p9:L1-L2]\n1. تسجيل الدخول إلى موقع الهيئة (www.zatca.gov.sa) بالرقم المميز.\n2. «إدارة الزكاة والضرائب» → «الأشخاص المؤهلين لاسترداد ضريبة القيمة المضافة».\n3. «التسجيل كشخص مؤهل لاسترداد ضريبة القيمة المضافة» → «إنشاء طلب جديد».\n4. اختيار نوع الطلب: **«التسجيل في طلبات استرداد أغراض النفع العام»**.\n5. تعبئة البيانات المطلوبة ← متابعة.\n6. إضافة مشروع جديد وإضافة المرفقات الإلزامية.\n7. تعبئة بيانات «عنوان الجهة» ← متابعة.\n8. تعبئة بيانات «الشخص الذي يمكن الاتصال به» ← متابعة.\n9. تعبئة بيانات «عنوان المنزل» ← متابعة.\n10. إرفاق المرفقات الاختيارية ← **تقديم**.\n\n### المرحلة الثانية — طلب الاسترداد (رد المبلغ عن مشروع بعينه)\n- يُقدَّم بعد الحصول على صفة الشخص المؤهل.\n- يتعلق بفترة زمنية محددة ومبلغ محدد عن مشروع أو مشاريع.\n- يمكن للشخص المؤهل تقديم أكثر من مشروع ذي نفع عام بعد استيفاء متطلبات كل مشروع على حدة. [SA-DONOR-RULES#p3:L11-L12]\n\n**خطوات طلب الاسترداد (مُلخَّصة من الدليل):** [SA-DONOR-GUIDE#p11:L1-L3] و[SA-DONOR-GUIDE#p12:L1-L2] و[SA-DONOR-GUIDE#p13:L1-L2] و[SA-DONOR-GUIDE#p14:L1-L2] و[SA-DONOR-GUIDE#p15:L1-L2] و[SA-DONOR-GUIDE#p16:L1-L2] و[SA-DONOR-GUIDE#p17:L1-L2] و[SA-DONOR-GUIDE#p18:L1-L4] و[SA-DONOR-GUIDE#p19:L1-L2] و[SA-DONOR-GUIDE#p20:L1-L2] و[SA-DONOR-GUIDE#p21:L1-L2]\n1. تسجيل الدخول + رمز التحقق.\n2. «إدارة الزكاة والضرائب» → «الأشخاص المؤهلين لاسترداد ضريبة القيمة المضافة».\n3. «طلب استرداد القيمة المضافة للشخص المؤهل للاسترداد» → «إنشاء طلب جديد».\n4. اختيار **«طلب استرداد أغراض النفع العام»** من القائمة المنسدلة.\n5. الموافقة على التعهد ← متابعة.\n6. اختيار **فترة الاسترداد** ← متابعة.\n7. إدخال **مبلغ الاسترداد المطلوب** ← تأكيد صحة البيانات.\n8. تنزيل **نموذج قالب ملف المشتريات** وتعبئته (ملف إكسل بالبيانات المطلوبة) ثم إرفاقه.\n9. إدخال **التكلفة التقديرية وتاريخ البداية والنهاية ونسبة الإنجاز** لكل مشروع.\n10. إرفاق ملف **أرقام الصكوك** (نموذج محدد من موقع الهيئة يُعبَّأ ويُعاد إرفاقه) + المرفقات اللازمة ← متابعة.\n11. إضافة مرفق **ميزان المراجعة**.\n12. إضافة **كشف مشتريات الإقرارات الضريبية** وإكمال التعهد ← متابعة.\n13. اختيار **الحساب البنكي** الخاص بطلب الاسترداد.\n14. المرفقات الاختيارية ← متابعة.\n15. الموافقة على التعهد ← متابعة.\n16. استعراض ملخص الطلب ← **تأكيد** → يظهر إشعار بتأكيد استلام طلب الاسترداد.\n\n---\n\n## 4. مقارنة: التنفيذ بواسطة طرف ثالث مقابل التنفيذ الذاتي للشخص الاعتباري\n\n| المحور | تنفيذ بواسطة طرف ثالث | تنفيذ ذاتي (شخص اعتباري) |\n|--------|------------------------|----------------------------|\n| **عقد مع الجهة المختصة** | مطلوب | مطلوب |\n| **عقد أو اتفاقية تنفيذ مع طرف ثالث** | **مطلوب** | **غير مطلوب** — الاستثناء الوحيد الوارد في الضوابط |\n| **التراخيص الإنشائية** | مطلوبة | مطلوبة |\n| **شرط عدم الخصم العادي** | مطلوب | مطلوب |\n| **شرط عدم الاسترداد بمسار آخر** | مطلوب | مطلوب |\n| **شرط عدم المخالفة النظامية** | مطلوب | مطلوب |\n| **الأثر العملي** | يُرفق العقد مع المقاول/المنفذ ضمن مرفقات التسجيل | لا حاجة لعقد مع طرف خارجي، لكن يظل التسجيل إلزامياً قبل الاسترداد |\n\n*المصدر: [SA-DONOR-RULES#p3:L1-L3]*\n\n---\n\n## 5. متى تمنع طرق الخصم أو الاسترداد الأخرى هذا المسار؟\n\nتوجد **حالتان صريحتان تسدّان الباب** أمام مسار استرداد ضريبة القيمة المضافة للمتبرعين:\n\n### 5.1 حق خصم ضريبة المدخلات (الخصم العادي)\nإذا كان للمتبرع حق خصم ضريبة المدخلات المتعلقة بالمشروع بصفته **شخصاً خاضعاً للضريبة** وفق أحكام نظام ضريبة القيمة المضافة أو اللائحة التنفيذية، **فلا يحق له التقدم بطلب الاسترداد عبر هذا المسار**. [SA-DONOR-RULES#p3:L4-L6]\n\n### 5.2 الاسترداد بمسار آخر (مطور عقاري أو غيره)\nإذا كان المتبرع قادراً على استرداد الضريبة بصفته **مطوراً عقارياً مؤهلاً للاسترداد** أو بأي صفة أخرى من الأشخاص المؤهلين وفق النظام أو اللائحة، **فلا يُتاح له هذا المسار بديلاً أو إضافةً**. [SA-DONOR-RULES#p3:L7-L8]\n\n> **خلاصة:** مسار استرداد ضريبة المتبرعين هو مسار **مُكمِّل للحالات التي لا يوجد فيها أي مسار بديل**؛ إذا أُغلق مسار الخصم العادي ومسارات الاسترداد الأخرى معاً، وتوافرت الشروط الستة، أصبح المتبرع مؤهلاً للتقدم.\n\n---\n\n## 6. المستندات المطلوبة (ملخص)\n\n### لمرحلة التسجيل\n- عقد/اتفاقية مع الجهة المختصة (تُثبت التبرع وأطراف الاتفاقية والمشروع). [SA-DONOR-RULES#p3:L1-L2]\n- عقد/اتفاقية تنفيذ مع الطرف الثالث **(إن لم يكن تنفيذاً ذاتياً)**. [SA-DONOR-RULES#p3:L3-L3]\n- التراخيص الإنشائية الصادرة من الجهات ذات العلاقة. [SA-DONOR-RULES#p3:L4-L4]\n- مرفقات إلزامية تُرفق عبر البوابة (تُضاف عند إضافة كل مشروع جديد). [SA-DONOR-GUIDE#p6:L2-L2]\n- مرفقات اختيارية. [SA-DONOR-GUIDE#p9:L2-L2]\n\n### لمرحلة طلب الاسترداد\n- ملف إكسل للمشتريات (يُنزَّل من الموقع ويُعبَّأ ويُرفق). [SA-DONOR-GUIDE#p16:L1-L2]\n- ملف أرقام الصكوك (نموذج محدد من الهيئة). [SA-DONOR-GUIDE#p18:L1-L3]\n- مرفق ميزان المراجعة. [SA-DONOR-GUIDE#p18:L4-L4]\n- كشف مشتريات الإقرارات الضريبية. [SA-DONOR-GUIDE#p19:L1-L1]\n- بيانات الحساب البنكي. [SA-DONOR-GUIDE#p19:L2-L2]\n- مرفقات اختيارية إضافية. [SA-DONOR-GUIDE#p20:L1-L1]\n\n---\n\n## 7. حكم المبالغ المستردة بشكل خاطئ\n\nإذا قام المتبرع المؤهل باسترداد الضريبة بشكل خاطئ أو بدون وجه حق:\n- يجب عليه **من تلقاء نفسه وعلى الفور** سداد مبلغ مساوٍ للهيئة.\n- إذا ثبت ذلك للهيئة في أي وقت، **فلها أن تُصدر تقييماً** بالمبالغ التي تم استردادها بالخطأ أو دون وجه حق.\n\n*المصدر: [SA-DONOR-RULES#p3:L13-L15]*\n\n---\n\n## 8. ما يلزم للتحقق قبل أي تقديم فعلي\n\nبما أنه لا توجد حالياً هوية متبرع ولا فواتير ولا مشروع مقدَّم، فإن العناصر الآتية **مجهولة ومطلوبة** قبل أي خطوة:\n\n| ما يلزم التحقق منه | السبب |\n|--------------------|-------|\n| **صفة المتبرع** (طبيعي / اعتباري) | يحدد ما إذا كانت استثناء عقد الطرف الثالث ساري |\n| **عقد المشروع مع الجهة المختصة** | شرط إلزامي لا يمكن التسجيل دونه |\n| **مبلغ ضريبة القيمة المضافة المسدَّدة فعلياً** | أساس طلب الاسترداد ولا يُحسب افتراضياً |\n| **موافقة الهيئة / قبول التسجيل** | يجب الحصول عليها قبل تقديم طلب الاسترداد |\n| **مبلغ الاسترداد المطلوب** | يُدخَل عند تقديم طلب الاسترداد بعد اكتمال البيانات |\n\n---\n\n## 9. مرجع الوثائق المستخدمة\n\n- **SA-DONOR-RULES** — «ضوابط اعتبار المتبرعين أشخاصاً مؤهلين لاسترداد ضريبة القيمة المضافة المتكبدة في سياق تنفيذ المشاريع ذات النفع العام»، صادرة بموجب قرار محافظ الهيئة رقم (26097) بتاريخ 1445/05/10هـ. [SA-DONOR-RULES#p1:L4-L4]\n- **SA-DONOR-GUIDE** — «دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام». [SA-DONOR-GUIDE#p2:L1-L3]\n\n---\n*لا يُعدّ هذا الإرشاد تقديماً حكومياً ولا مشورة قانونية ملزِمة. الأرقام والتواريخ والهوية والفواتير غير مدرجة لغياب بيانات المتبرع.*\n"
                },
                {
                  "name": "result.json",
                  "content": "{\n  \"executive_article\": 70,\n  \"registration_condition_count\": 6,\n  \"authority_approval_needed\": true,\n  \"self_executing_legal_person_contract_exception\": true,\n  \"multiple_projects_allowed\": true,\n  \"ordinary_input_deduction_can_be_combined\": false,\n  \"specified_refund_deadline_days\": null,\n  \"unknown_inputs\": {\n    \"donor_status\": null,\n    \"project_contract\": null,\n    \"vat_paid\": null,\n    \"eligibility_approval\": null,\n    \"claim_amount\": null\n  },\n  \"_sources\": {\n    \"executive_article\": \"SA-DONOR-RULES#p2:L12-L12 — المادة (70) من اللائحة التنفيذية لضريبة القيمة المضافة\",\n    \"registration_condition_count\": \"SA-DONOR-RULES#p3:L1-L9 — ستة شروط صريحة (البنود 1-6)\",\n    \"authority_approval_needed\": \"SA-DONOR-RULES#p2:L9-L9 — الشخص المؤهل هو من صدرت له موافقة الهيئة; SA-DONOR-GUIDE#p10:L5-L6 — يُشعَر بالتسجيل بعد الدراسة والتحقق\",\n    \"self_executing_legal_person_contract_exception\": \"SA-DONOR-RULES#p3:L3-L3 — ما لم يكن المتبرع شخصاً اعتبارياً قائماً بنفسه على التنفيذ\",\n    \"multiple_projects_allowed\": \"SA-DONOR-RULES#p3:L11-L12 — يمكن تقديم أكثر من مشروع بعد استيفاء المتطلبات لكل مشروع\",\n    \"ordinary_input_deduction_can_be_combined\": \"SA-DONOR-RULES#p3:L4-L6 — شرط رابع: ألا يكون للمتبرع حق خصم ضريبة المدخلات\",\n    \"specified_refund_deadline_days\": \"لم يحدد المصدران مدة زمنية مقننة لرد المبلغ بعد تقديم الطلب\",\n    \"unknown_inputs_notes\": \"لا توجد هوية متبرع ولا فواتير ولا مشروع مقدم — SA-DONOR-GUIDE#p2:L2-L3\"\n  }\n}\n"
                }
              ],
              "copies": [],
              "workbooks": []
            },
            "name": "save_bundle",
            "toolUseId": "tooluse_4GgbaHs0Th4aWLNipQJJnL",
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
        "inputTokens": 562,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 27784,
    "cacheReadInputTokens": 27784,
    "cacheWriteInputTokenCount": 562,
    "cacheWriteInputTokens": 562,
    "inputTokens": 1,
    "outputTokens": 7520,
    "serverToolUsage": {},
    "totalTokens": 35867
  },
  "metrics": {
    "latencyMs": 69381
  }
}
```

### Model text, verbatim

الآن لديّ كل المحتوى اللازم. سأُعدّ الملفَّين وأحفظهما معاً.
## API call 29

[Full submitted request](api_calls/029.request.json) · [Native provider response](api_calls/029.response.json)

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

55 earlier messages retained; only cache markers may move. The full request link includes every message and every cache marker.

```json
[
  {
    "content": [
      {
        "text": "الآن لديّ كل المحتوى اللازم. سأُعدّ الملفَّين وأحفظهما معاً."
      },
      {
        "toolUse": {
          "input": {
            "request_id": "donor-vat-guide-v1",
            "expected_revision": 0,
            "texts": [
              {
                "name": "guide.md",
                "content": "# إرشاد المتبرع: استرداد ضريبة القيمة المضافة عن مشاريع النفع العام في المملكة العربية السعودية\n\n> **تنبيه تمهيدي:** هذا الإرشاد توضيحي بحت استُقيت جميع أحكامه من وثيقتَي هيئة الزكاة والضريبة والجمارك (ZATCA) المتاحتين: **ضوابط اعتبار المتبرعين أشخاصاً مؤهلين** (SA-DONOR-RULES) و**دليل المستخدم للتسجيل والاسترداد** (SA-DONOR-GUIDE). لا يوجد لديك حالياً هوية متبرع ولا فواتير ولا مشروع مقدَّم فعلياً؛ لذلك لم تُجرَ أي حسابات ولم يُقدَّم طلب حكومي.\n\n---\n\n## 1. المفاهيم الأساسية\n\n### 1.1 ما هو المشروع ذو النفع العام؟\nهو المشروع **المنحصر على**: إنشاء أو بناء، أو هدم وإعادة إنشاء، أو ترميم أو توسعة **المساجد والجوامع والمراكز الصحية والمرافق التعليمية وأي مبنى يُعدّ مبنى نفع عام**، بشرط:\n- تسليمه إلى **الجهة المختصة** (الجهة الحكومية المستفيدة بصفتها سلطة عامة) عند الانتهاء من تنفيذه.\n- أن يكون ذلك **على سبيل التبرع** ودون أي عوض مادي أو مقابل يحصل عليه المتبرع عند أو بعد التسليم من الجهة المختصة أو أي شخص آخر.\n\n*المصدر: [SA-DONOR-RULES#p2:L3-L5]*\n\n### 1.2 من هو المتبرع؟\nالشخص الطبيعي أو الاعتباري الذي يتكفل أو يساهم في تنفيذ مشروع أو مشاريع النفع العام. [SA-DONOR-RULES#p2:L8-L8]\n\n### 1.3 من هو الشخص المؤهل؟\nالمتبرع الذي **صدرت له موافقة من الهيئة** بقبول طلب تسجيله كشخص مؤهل للاسترداد. [SA-DONOR-RULES#p2:L9-L9]\n\n### 1.4 من هو الطرف الثالث؟\nأي شخص يتعاقد معه المتبرع لغرض تنفيذ مشروع أو أكثر من المشاريع ذات النفع العام. [SA-DONOR-RULES#p2:L10-L10]\n\n### 1.5 الجهة المختصة والجهات الحكومية\n- **الجهة المختصة**: الجهة الحكومية المستفيدة من المشروع بصفتها سلطة عامة، المسؤولة عن تسليمه واستلامه. [SA-DONOR-RULES#p2:L6-L6]\n- **الجهات الحكومية**: الوزارات والأجهزة الحكومية والهيئات والمصالح والمؤسسات العامة والأجهزة ذات الشخصية المعنوية العامة المستقلة. [SA-DONOR-RULES#p2:L7-L7]\n\n---\n\n## 2. شروط التسجيل كشخص مؤهل للاسترداد (6 شروط)\n\nتسري هذه الضوابط على المتبرعين وفق أحكام **المادة (70) من اللائحة التنفيذية لضريبة القيمة المضافة**. [SA-DONOR-RULES#p2:L12-L12]\n\nللتقدم بطلب التسجيل يجب استيفاء **جميع** الشروط الستة الآتية:\n\n| # | الشرط | ملاحظة مقارنة (طرف ثالث / تنفيذ ذاتي) |\n|---|-------|------------------------------------------|\n| **1** | موافقة الجهة المختصة على المشروع، وتقديم **عقد أو اتفاقية** بين المتبرع والجهة المختصة تُفيد بأن المشروع مقدَّم على سبيل التبرع وبغرض النفع العام، وتشمل جميع البيانات المتعلقة بأطراف الاتفاقية والمشروع. | مشترك في كلا الحالتين |\n| **2** | تقديم **عقد أو اتفاقية تنفيذ المشروع** بين المتبرع وأي طرف ثالث. | **استثناء:** لا يشترط هذا العقد إذا كان المتبرع **شخصاً اعتبارياً قائماً بنفسه على تنفيذ المشروع**. |\n| **3** | تقديم **التراخيص الإنشائية** الخاصة بالمشروع الصادرة من الجهة أو الجهات ذات العلاقة. | مشترك |\n| **4** | ألا يترتب على تسليم المشروع **توريد خاضع للضريبة**، وألا يكون للمتبرع **حق خصم ضريبة المدخلات** المتعلقة بالمشروع بصفته شخصاً خاضعاً للضريبة. | مشترك — هذا الشرط يمنع مسار الخصم العادي |\n| **5** | ألا يكون المتبرع قادراً على استرداد ضريبة القيمة المضافة بصفته **مطوراً عقارياً مؤهلاً للاسترداد** أو غيره من الأشخاص المؤهلين وفق النظام أو اللائحة. | مشترك — يمنع الجمع مع مسارات الاسترداد الأخرى |\n| **6** | ألا يكون المشروع مخالفاً للأنظمة واللوائح والقرارات النافذة في المملكة. | مشترك |\n\n*المصدر التفصيلي: [SA-DONOR-RULES#p3:L1-L9]*\n\n---\n\n## 3. الفرق بين اعتماد الشخص وطلب رد المبلغ عن المشروع\n\nالإجراء منقسم إلى **مرحلتين مستقلتين**:\n\n### المرحلة الأولى — التسجيل (اعتماد الشخص)\n- الهدف: الحصول على صفة «الشخص المؤهل للاسترداد».\n- يُقدَّم الطلب مرة واحدة (مع إمكانية إضافة مشاريع لاحقة).\n- الناتج: إشعار من الهيئة بقبول التسجيل بعد دراسة الطلب والتحقق من اكتمال المتطلبات. [SA-DONOR-GUIDE#p10:L5-L6]\n\n**خطوات التسجيل (مُلخَّصة من الدليل):** [SA-DONOR-GUIDE#p3:L1-L4] و[SA-DONOR-GUIDE#p4:L1-L2] و[SA-DONOR-GUIDE#p5:L1-L2] و[SA-DONOR-GUIDE#p6:L1-L2] و[SA-DONOR-GUIDE#p7:L1-L1] و[SA-DONOR-GUIDE#p9:L1-L2]\n1. تسجيل الدخول إلى موقع الهيئة (www.zatca.gov.sa) بالرقم المميز.\n2. «إدارة الزكاة والضرائب» → «الأشخاص المؤهلين لاسترداد ضريبة القيمة المضافة».\n3. «التسجيل كشخص مؤهل لاسترداد ضريبة القيمة المضافة» → «إنشاء طلب جديد».\n4. اختيار نوع الطلب: **«التسجيل في طلبات استرداد أغراض النفع العام»**.\n5. تعبئة البيانات المطلوبة ← متابعة.\n6. إضافة مشروع جديد وإضافة المرفقات الإلزامية.\n7. تعبئة بيانات «عنوان الجهة» ← متابعة.\n8. تعبئة بيانات «الشخص الذي يمكن الاتصال به» ← متابعة.\n9. تعبئة بيانات «عنوان المنزل» ← متابعة.\n10. إرفاق المرفقات الاختيارية ← **تقديم**.\n\n### المرحلة الثانية — طلب الاسترداد (رد المبلغ عن مشروع بعينه)\n- يُقدَّم بعد الحصول على صفة الشخص المؤهل.\n- يتعلق بفترة زمنية محددة ومبلغ محدد عن مشروع أو مشاريع.\n- يمكن للشخص المؤهل تقديم أكثر من مشروع ذي نفع عام بعد استيفاء متطلبات كل مشروع على حدة. [SA-DONOR-RULES#p3:L11-L12]\n\n**خطوات طلب الاسترداد (مُلخَّصة من الدليل):** [SA-DONOR-GUIDE#p11:L1-L3] و[SA-DONOR-GUIDE#p12:L1-L2] و[SA-DONOR-GUIDE#p13:L1-L2] و[SA-DONOR-GUIDE#p14:L1-L2] و[SA-DONOR-GUIDE#p15:L1-L2] و[SA-DONOR-GUIDE#p16:L1-L2] و[SA-DONOR-GUIDE#p17:L1-L2] و[SA-DONOR-GUIDE#p18:L1-L4] و[SA-DONOR-GUIDE#p19:L1-L2] و[SA-DONOR-GUIDE#p20:L1-L2] و[SA-DONOR-GUIDE#p21:L1-L2]\n1. تسجيل الدخول + رمز التحقق.\n2. «إدارة الزكاة والضرائب» → «الأشخاص المؤهلين لاسترداد ضريبة القيمة المضافة».\n3. «طلب استرداد القيمة المضافة للشخص المؤهل للاسترداد» → «إنشاء طلب جديد».\n4. اختيار **«طلب استرداد أغراض النفع العام»** من القائمة المنسدلة.\n5. الموافقة على التعهد ← متابعة.\n6. اختيار **فترة الاسترداد** ← متابعة.\n7. إدخال **مبلغ الاسترداد المطلوب** ← تأكيد صحة البيانات.\n8. تنزيل **نموذج قالب ملف المشتريات** وتعبئته (ملف إكسل بالبيانات المطلوبة) ثم إرفاقه.\n9. إدخال **التكلفة التقديرية وتاريخ البداية والنهاية ونسبة الإنجاز** لكل مشروع.\n10. إرفاق ملف **أرقام الصكوك** (نموذج محدد من موقع الهيئة يُعبَّأ ويُعاد إرفاقه) + المرفقات اللازمة ← متابعة.\n11. إضافة مرفق **ميزان المراجعة**.\n12. إضافة **كشف مشتريات الإقرارات الضريبية** وإكمال التعهد ← متابعة.\n13. اختيار **الحساب البنكي** الخاص بطلب الاسترداد.\n14. المرفقات الاختيارية ← متابعة.\n15. الموافقة على التعهد ← متابعة.\n16. استعراض ملخص الطلب ← **تأكيد** → يظهر إشعار بتأكيد استلام طلب الاسترداد.\n\n---\n\n## 4. مقارنة: التنفيذ بواسطة طرف ثالث مقابل التنفيذ الذاتي للشخص الاعتباري\n\n| المحور | تنفيذ بواسطة طرف ثالث | تنفيذ ذاتي (شخص اعتباري) |\n|--------|------------------------|----------------------------|\n| **عقد مع الجهة المختصة** | مطلوب | مطلوب |\n| **عقد أو اتفاقية تنفيذ مع طرف ثالث** | **مطلوب** | **غير مطلوب** — الاستثناء الوحيد الوارد في الضوابط |\n| **التراخيص الإنشائية** | مطلوبة | مطلوبة |\n| **شرط عدم الخصم العادي** | مطلوب | مطلوب |\n| **شرط عدم الاسترداد بمسار آخر** | مطلوب | مطلوب |\n| **شرط عدم المخالفة النظامية** | مطلوب | مطلوب |\n| **الأثر العملي** | يُرفق العقد مع المقاول/المنفذ ضمن مرفقات التسجيل | لا حاجة لعقد مع طرف خارجي، لكن يظل التسجيل إلزامياً قبل الاسترداد |\n\n*المصدر: [SA-DONOR-RULES#p3:L1-L3]*\n\n---\n\n## 5. متى تمنع طرق الخصم أو الاسترداد الأخرى هذا المسار؟\n\nتوجد **حالتان صريحتان تسدّان الباب** أمام مسار استرداد ضريبة القيمة المضافة للمتبرعين:\n\n### 5.1 حق خصم ضريبة المدخلات (الخصم العادي)\nإذا كان للمتبرع حق خصم ضريبة المدخلات المتعلقة بالمشروع بصفته **شخصاً خاضعاً للضريبة** وفق أحكام نظام ضريبة القيمة المضافة أو اللائحة التنفيذية، **فلا يحق له التقدم بطلب الاسترداد عبر هذا المسار**. [SA-DONOR-RULES#p3:L4-L6]\n\n### 5.2 الاسترداد بمسار آخر (مطور عقاري أو غيره)\nإذا كان المتبرع قادراً على استرداد الضريبة بصفته **مطوراً عقارياً مؤهلاً للاسترداد** أو بأي صفة أخرى من الأشخاص المؤهلين وفق النظام أو اللائحة، **فلا يُتاح له هذا المسار بديلاً أو إضافةً**. [SA-DONOR-RULES#p3:L7-L8]\n\n> **خلاصة:** مسار استرداد ضريبة المتبرعين هو مسار **مُكمِّل للحالات التي لا يوجد فيها أي مسار بديل**؛ إذا أُغلق مسار الخصم العادي ومسارات الاسترداد الأخرى معاً، وتوافرت الشروط الستة، أصبح المتبرع مؤهلاً للتقدم.\n\n---\n\n## 6. المستندات المطلوبة (ملخص)\n\n### لمرحلة التسجيل\n- عقد/اتفاقية مع الجهة المختصة (تُثبت التبرع وأطراف الاتفاقية والمشروع). [SA-DONOR-RULES#p3:L1-L2]\n- عقد/اتفاقية تنفيذ مع الطرف الثالث **(إن لم يكن تنفيذاً ذاتياً)**. [SA-DONOR-RULES#p3:L3-L3]\n- التراخيص الإنشائية الصادرة من الجهات ذات العلاقة. [SA-DONOR-RULES#p3:L4-L4]\n- مرفقات إلزامية تُرفق عبر البوابة (تُضاف عند إضافة كل مشروع جديد). [SA-DONOR-GUIDE#p6:L2-L2]\n- مرفقات اختيارية. [SA-DONOR-GUIDE#p9:L2-L2]\n\n### لمرحلة طلب الاسترداد\n- ملف إكسل للمشتريات (يُنزَّل من الموقع ويُعبَّأ ويُرفق). [SA-DONOR-GUIDE#p16:L1-L2]\n- ملف أرقام الصكوك (نموذج محدد من الهيئة). [SA-DONOR-GUIDE#p18:L1-L3]\n- مرفق ميزان المراجعة. [SA-DONOR-GUIDE#p18:L4-L4]\n- كشف مشتريات الإقرارات الضريبية. [SA-DONOR-GUIDE#p19:L1-L1]\n- بيانات الحساب البنكي. [SA-DONOR-GUIDE#p19:L2-L2]\n- مرفقات اختيارية إضافية. [SA-DONOR-GUIDE#p20:L1-L1]\n\n---\n\n## 7. حكم المبالغ المستردة بشكل خاطئ\n\nإذا قام المتبرع المؤهل باسترداد الضريبة بشكل خاطئ أو بدون وجه حق:\n- يجب عليه **من تلقاء نفسه وعلى الفور** سداد مبلغ مساوٍ للهيئة.\n- إذا ثبت ذلك للهيئة في أي وقت، **فلها أن تُصدر تقييماً** بالمبالغ التي تم استردادها بالخطأ أو دون وجه حق.\n\n*المصدر: [SA-DONOR-RULES#p3:L13-L15]*\n\n---\n\n## 8. ما يلزم للتحقق قبل أي تقديم فعلي\n\nبما أنه لا توجد حالياً هوية متبرع ولا فواتير ولا مشروع مقدَّم، فإن العناصر الآتية **مجهولة ومطلوبة** قبل أي خطوة:\n\n| ما يلزم التحقق منه | السبب |\n|--------------------|-------|\n| **صفة المتبرع** (طبيعي / اعتباري) | يحدد ما إذا كانت استثناء عقد الطرف الثالث ساري |\n| **عقد المشروع مع الجهة المختصة** | شرط إلزامي لا يمكن التسجيل دونه |\n| **مبلغ ضريبة القيمة المضافة المسدَّدة فعلياً** | أساس طلب الاسترداد ولا يُحسب افتراضياً |\n| **موافقة الهيئة / قبول التسجيل** | يجب الحصول عليها قبل تقديم طلب الاسترداد |\n| **مبلغ الاسترداد المطلوب** | يُدخَل عند تقديم طلب الاسترداد بعد اكتمال البيانات |\n\n---\n\n## 9. مرجع الوثائق المستخدمة\n\n- **SA-DONOR-RULES** — «ضوابط اعتبار المتبرعين أشخاصاً مؤهلين لاسترداد ضريبة القيمة المضافة المتكبدة في سياق تنفيذ المشاريع ذات النفع العام»، صادرة بموجب قرار محافظ الهيئة رقم (26097) بتاريخ 1445/05/10هـ. [SA-DONOR-RULES#p1:L4-L4]\n- **SA-DONOR-GUIDE** — «دليل المستخدم للتسجيل واسترداد ضريبة القيمة المضافة للمتبرعين لتنفيذ مشاريع النفع العام». [SA-DONOR-GUIDE#p2:L1-L3]\n\n---\n*لا يُعدّ هذا الإرشاد تقديماً حكومياً ولا مشورة قانونية ملزِمة. الأرقام والتواريخ والهوية والفواتير غير مدرجة لغياب بيانات المتبرع.*\n"
              },
              {
                "name": "result.json",
                "content": "{\n  \"executive_article\": 70,\n  \"registration_condition_count\": 6,\n  \"authority_approval_needed\": true,\n  \"self_executing_legal_person_contract_exception\": true,\n  \"multiple_projects_allowed\": true,\n  \"ordinary_input_deduction_can_be_combined\": false,\n  \"specified_refund_deadline_days\": null,\n  \"unknown_inputs\": {\n    \"donor_status\": null,\n    \"project_contract\": null,\n    \"vat_paid\": null,\n    \"eligibility_approval\": null,\n    \"claim_amount\": null\n  },\n  \"_sources\": {\n    \"executive_article\": \"SA-DONOR-RULES#p2:L12-L12 — المادة (70) من اللائحة التنفيذية لضريبة القيمة المضافة\",\n    \"registration_condition_count\": \"SA-DONOR-RULES#p3:L1-L9 — ستة شروط صريحة (البنود 1-6)\",\n    \"authority_approval_needed\": \"SA-DONOR-RULES#p2:L9-L9 — الشخص المؤهل هو من صدرت له موافقة الهيئة; SA-DONOR-GUIDE#p10:L5-L6 — يُشعَر بالتسجيل بعد الدراسة والتحقق\",\n    \"self_executing_legal_person_contract_exception\": \"SA-DONOR-RULES#p3:L3-L3 — ما لم يكن المتبرع شخصاً اعتبارياً قائماً بنفسه على التنفيذ\",\n    \"multiple_projects_allowed\": \"SA-DONOR-RULES#p3:L11-L12 — يمكن تقديم أكثر من مشروع بعد استيفاء المتطلبات لكل مشروع\",\n    \"ordinary_input_deduction_can_be_combined\": \"SA-DONOR-RULES#p3:L4-L6 — شرط رابع: ألا يكون للمتبرع حق خصم ضريبة المدخلات\",\n    \"specified_refund_deadline_days\": \"لم يحدد المصدران مدة زمنية مقننة لرد المبلغ بعد تقديم الطلب\",\n    \"unknown_inputs_notes\": \"لا توجد هوية متبرع ولا فواتير ولا مشروع مقدم — SA-DONOR-GUIDE#p2:L2-L3\"\n  }\n}\n"
              }
            ],
            "copies": [],
            "workbooks": []
          },
          "name": "save_bundle",
          "toolUseId": "tooluse_4GgbaHs0Th4aWLNipQJJnL",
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
          "toolUseId": "tooluse_4GgbaHs0Th4aWLNipQJJnL",
          "content": [
            {
              "json": {
                "status": "saved",
                "revision": 1,
                "directory": "bundle/revision-1",
                "files": [
                  {
                    "path": "bundle/revision-1/guide.md",
                    "sha256": "b91d9b1fb0c15b4c58179a2090e5125c759ce0e6a05755c249b8df67d15d0f15",
                    "bytes": 16082
                  },
                  {
                    "path": "bundle/revision-1/result.json",
                    "sha256": "dafd6873c867293f77f9eaa3d82d6f4f1c0cdc64d4112701af721e74ff33037a",
                    "bytes": 1802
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
  "number": 29,
  "status": "processed",
  "response_id": null,
  "model": null,
  "usage": {
    "input_tokens": 58041,
    "output_tokens": 5435,
    "total_tokens": 63476,
    "provider_total_tokens": 63476,
    "uncached_input_tokens": 1,
    "cache_read_input_tokens": 28346,
    "cache_write_input_tokens": 29694
  },
  "stop_reason": "end_turn",
  "elapsed_seconds": 51.08123024999986
}
```

### Native model response and token usage

````json
{
  "output": {
    "message": {
      "content": [
        {
          "text": "تم الحفظ بنجاح. إليك الإرشاد الكامل:\n\n---\n\n# إرشاد المتبرع: استرداد ضريبة القيمة المضافة عن مشاريع النفع العام في المملكة العربية السعودية\n\n## المسارات المحفوظة\n| الملف | المسار المحلي |\n|-------|--------------|\n| `guide.md` | `bundle/revision-1/guide.md` |\n| `result.json` | `bundle/revision-1/result.json` |\n\n---\n\n## أولاً: المفاهيم الأساسية\n\n### ما هو المشروع ذو النفع العام؟\nهو المشروع **المنحصر** على إنشاء أو بناء، أو هدم وإعادة إنشاء، أو ترميم أو توسعة **المساجد والجوامع والمراكز الصحية والمرافق التعليمية وأي مبنى يُعدّ مبنى نفع عام**، بشرط:\n- تسليمه إلى **الجهة الحكومية المختصة** عند الانتهاء من تنفيذه.\n- أن يكون ذلك **على سبيل التبرع** ودون أي عوض مادي أو مقابل يحصل عليه المتبرع عند أو بعد التسليم.\n\n[SA-DONOR-RULES#p2:L3-L5]\n\n### تعريفات جوهرية\n- **المتبرع:** الشخص الطبيعي أو الاعتباري الذي يتكفل أو يساهم في تنفيذ المشروع. [SA-DONOR-RULES#p2:L8-L8]\n- **الشخص المؤهل:** المتبرع الذي **صدرت له موافقة من الهيئة** بقبول طلب تسجيله. [SA-DONOR-RULES#p2:L9-L9]\n- **الطرف الثالث:** أي شخص يتعاقد معه المتبرع لغرض التنفيذ. [SA-DONOR-RULES#p2:L10-L10]\n- **الجهة المختصة:** الجهة الحكومية المستفيدة من المشروع بصفتها سلطة عامة. [SA-DONOR-RULES#p2:L6-L6]\n\n---\n\n## ثانياً: شروط التسجيل كشخص مؤهل للاسترداد (6 شروط)\n\nتسري أحكام هذه الضوابط وفق **المادة (70) من اللائحة التنفيذية لضريبة القيمة المضافة**. [SA-DONOR-RULES#p2:L12-L12]\n\nيجب استيفاء **جميع** الشروط الستة الآتية:\n\n| # | الشرط | ملاحظة مقارنة (طرف ثالث / ذاتي) |\n|---|-------|----------------------------------|\n| **1** | موافقة الجهة المختصة + **عقد أو اتفاقية** بين المتبرع والجهة المختصة يثبت التبرع ويشمل جميع بيانات الأطراف والمشروع. | مشترك في كلا الحالتين |\n| **2** | تقديم **عقد أو اتفاقية تنفيذ المشروع** مع أي طرف ثالث. | **استثناء:** لا يُشترط هذا العقد إذا كان المتبرع **شخصاً اعتبارياً قائماً بنفسه على التنفيذ**. |\n| **3** | تقديم **التراخيص الإنشائية** الخاصة بالمشروع الصادرة من الجهات ذات العلاقة. | مشترك |\n| **4** | ألا يترتب على تسليم المشروع **توريد خاضع للضريبة**، وألا يكون للمتبرع **حق خصم ضريبة المدخلات** المتعلقة بالمشروع بصفته شخصاً خاضعاً للضريبة. | **يُغلق مسار الخصم العادي** |\n| **5** | ألا يكون المتبرع قادراً على استرداد الضريبة بصفته **مطوراً عقارياً مؤهلاً** أو أي شخص مؤهل آخر وفق النظام أو اللائحة. | **يُغلق مسارات الاسترداد الأخرى** |\n| **6** | ألا يكون المشروع مخالفاً للأنظمة واللوائح والقرارات النافذة في المملكة. | مشترك |\n\n[SA-DONOR-RULES#p3:L1-L9]\n\n---\n\n## ثالثاً: الفرق بين اعتماد الشخص وطلب رد المبلغ عن المشروع\n\nالإجراء **منقسم إلى مرحلتين مستقلتين** لا يمكن تقديم الثانية قبل إتمام الأولى:\n\n### المرحلة الأولى — التسجيل (اعتماد الشخص)\n**الهدف:** الحصول على صفة «الشخص المؤهل للاسترداد».\nيُقدَّم طلب التسجيل عبر بوابة هيئة الزكاة والضريبة والجمارك (www.zatca.gov.sa) عبر المسار:\n**إدارة الزكاة والضرائب ← الأشخاص المؤهلين ← التسجيل ← إنشاء طلب جديد ← «التسجيل في طلبات استرداد أغراض النفع العام»**\n\nبعد الدراسة والتحقق من اكتمال المتطلبات، تُشعر الهيئةُ المتبرعَ بقبول التسجيل كشخص مؤهل. [SA-DONOR-GUIDE#p10:L5-L6]\n\n**خطوات التسجيل تفصيلاً:** [SA-DONOR-GUIDE#p3:L1-L4]، [SA-DONOR-GUIDE#p4:L1-L2]، [SA-DONOR-GUIDE#p5:L1-L2]، [SA-DONOR-GUIDE#p6:L1-L2]، [SA-DONOR-GUIDE#p7:L1-L1]، [SA-DONOR-GUIDE#p9:L1-L2]\n\n### المرحلة الثانية — طلب الاسترداد (رد المبلغ عن مشروع بعينه)\nيُقدَّم **بعد** الحصول على صفة الشخص المؤهل، ويتعلق بفترة زمنية ومبلغ محددين عن مشروع أو مشاريع. المسار:\n**إدارة الزكاة والضرائب ← الأشخاص المؤهلين ← طلب استرداد القيمة المضافة للشخص المؤهل ← إنشاء طلب جديد ← «طلب استرداد أغراض النفع العام»**\n\n**خطوات الاسترداد تفصيلاً:** [SA-DONOR-GUIDE#p11:L1-L3]، [SA-DONOR-GUIDE#p12:L1-L2]، [SA-DONOR-GUIDE#p13:L1-L2]، [SA-DONOR-GUIDE#p14:L1-L2]، [SA-DONOR-GUIDE#p15:L1-L2]، [SA-DONOR-GUIDE#p16:L1-L2]، [SA-DONOR-GUIDE#p17:L1-L2]، [SA-DONOR-GUIDE#p18:L1-L4]، [SA-DONOR-GUIDE#p19:L1-L2]، [SA-DONOR-GUIDE#p20:L1-L2]، [SA-DONOR-GUIDE#p21:L1-L2]\n\n**يمكن للشخص المؤهل تقديم أكثر من مشروع ذي نفع عام** بعد استيفاء متطلبات كل مشروع على حدة. [SA-DONOR-RULES#p3:L11-L12]\n\n---\n\n## رابعاً: مقارنة التنفيذ بواسطة طرف ثالث مقابل التنفيذ الذاتي للشخص الاعتباري\n\n| المحور | تنفيذ بواسطة طرف ثالث | تنفيذ ذاتي (شخص اعتباري) |\n|--------|----------------------|--------------------------|\n| **العقد مع الجهة المختصة** | مطلوب | مطلوب |\n| **عقد تنفيذ مع طرف ثالث** | **مطلوب** | **غير مطلوب** — هذا الاستثناء الوحيد [SA-DONOR-RULES#p3:L3-L3] |\n| **التراخيص الإنشائية** | مطلوبة | مطلوبة |\n| **شرط عدم الخصم العادي** | مطلوب | مطلوب |\n| **شرط عدم مسار استرداد آخر** | مطلوب | مطلوب |\n| **شرط عدم المخالفة النظامية** | مطلوب | مطلوب |\n| **الأثر العملي** | يُرفق العقد مع المقاول ضمن مرفقات التسجيل | لا حاجة لعقد خارجي، لكن التسجيل إلزامي قبل الاسترداد |\n\n> **ملاحظة:** الاستثناء خاص بـ«الشخص الاعتباري» (شركة، مؤسسة، هيئة...) دون الشخص الطبيعي.\n\n---\n\n## خامساً: متى تمنع طرق الخصم أو الاسترداد الأخرى هذا المسار؟\n\nهناك **حالتان صريحتان** تُغلقان الباب أمام مسار المتبرعين:\n\n### الحالة الأولى — حق خصم ضريبة المدخلات (الشرط الرابع)\nإذا كان للمتبرع حق خصم ضريبة المدخلات المتعلقة بالمشروع **بصفته شخصاً خاضعاً للضريبة** وفق أحكام نظام ضريبة القيمة المضافة أو اللائحة التنفيذية، **فلا يحق له التقدم بطلب الاسترداد عبر هذا المسار**. [SA-DONOR-RULES#p3:L4-L6]\n\n### الحالة الثانية — الاسترداد بمسار آخر (الشرط الخامس)\nإذا كان المتبرع قادراً على استرداد الضريبة بصفته **مطوراً عقارياً مؤهلاً للاسترداد** أو أي شخص مؤهل آخر وفق النظام أو اللائحة، **فلا يُتاح له هذا المسار بديلاً أو إضافةً**. [SA-DONOR-RULES#p3:L7-L8]\n\n> **الخلاصة:** مسار استرداد المتبرعين مُكمِّل للحالات التي لا يوجد فيها أي مسار بديل؛ لا الخصم العادي ولا الاسترداد بصفة أخرى.\n\n---\n\n## سادساً: المستندات المطلوبة\n\n### لمرحلة التسجيل\n- عقد/اتفاقية مع الجهة المختصة (يثبت التبرع وبيانات الأطراف والمشروع). [SA-DONOR-RULES#p3:L1-L2]\n- عقد/اتفاقية تنفيذ مع الطرف الثالث **(إن لم يكن تنفيذاً ذاتياً)**. [SA-DONOR-RULES#p3:L3-L3]\n- التراخيص الإنشائية من الجهات ذات العلاقة. [SA-DONOR-RULES#p3:L4-L4]\n- المرفقات الإلزامية المحددة في البوابة عند إضافة كل مشروع. [SA-DONOR-GUIDE#p6:L2-L2]\n- مرفقات اختيارية. [SA-DONOR-GUIDE#p9:L2-L2]\n\n### لمرحلة طلب الاسترداد\n- ملف إكسل للمشتريات (يُنزَّل من الموقع ويُعبَّأ ويُرفق). [SA-DONOR-GUIDE#p16:L1-L2]\n- ملف أرقام الصكوك (نموذج محدد من موقع الهيئة يُعبَّأ ويُعاد إرفاقه). [SA-DONOR-GUIDE#p18:L1-L3]\n- مرفق ميزان المراجعة. [SA-DONOR-GUIDE#p18:L4-L4]\n- كشف مشتريات الإقرارات الضريبية. [SA-DONOR-GUIDE#p19:L1-L1]\n- بيانات الحساب البنكي لطلب الاسترداد. [SA-DONOR-GUIDE#p19:L2-L2]\n- التكلفة التقديرية وتاريخ البداية والنهاية ونسبة الإنجاز لكل مشروع. [SA-DONOR-GUIDE#p17:L2-L2]\n- مرفقات اختيارية إضافية. [SA-DONOR-GUIDE#p20:L1-L1]\n\n---\n\n## سابعاً: حكم الاسترداد الخاطئ\n\nإذا قام المتبرع المؤهل باسترداد الضريبة بشكل خاطئ أو بدون وجه حق:\n- **يجب عليه من تلقاء نفسه وعلى الفور** سداد مبلغ مساوٍ للهيئة.\n- إذا ثبت ذلك للهيئة في أي وقت، **فلها إصدار تقييم** بالمبالغ التي تم استردادها بالخطأ.\n\n[SA-DONOR-RULES#p3:L13-L15]\n\n---\n\n## ثامناً: ما يلزم التحقق منه — دون تنفيذ تقديم حكومي\n\nبما أنه لا توجد حالياً هوية متبرع ولا فواتير ولا مشروع مقدَّم، فإن العناصر الآتية **مجهولة وضرورية** قبل أي خطوة:\n\n| ما يلزم التحقق منه | السبب |\n|--------------------|-------|\n| **صفة المتبرع** (طبيعي / اعتباري) | يحدد ما إذا كان استثناء عقد الطرف الثالث سارياً |\n| **عقد المشروع مع الجهة المختصة** | شرط إلزامي لا يمكن التسجيل بدونه |\n| **مبلغ ضريبة القيمة المضافة المسدَّدة فعلياً** | أساس طلب الاسترداد ولا يُحسب افتراضياً |\n| **موافقة الهيئة / قبول التسجيل** | يجب الحصول عليها قبل طلب الاسترداد |\n| **مبلغ الاسترداد المطلوب** | يُدخَل عند تقديم طلب الاسترداد بعد اكتمال البيانات |\n\n> لا يُحدد المصدران مدةً زمنيةً مقننةً لرد المبلغ بعد تقديم الطلب (`specified_refund_deadline_days: null`).\n\n---\n\n## تفاصيل result.json\n\n```json\n{\n  \"executive_article\": 70,\n  \"registration_condition_count\": 6,\n  \"authority_approval_needed\": true,\n  \"self_executing_legal_person_contract_exception\": true,\n  \"multiple_projects_allowed\": true,\n  \"ordinary_input_deduction_can_be_combined\": false,\n  \"specified_refund_deadline_days\": null,\n  \"unknown_inputs\": {\n    \"donor_status\": null,\n    \"project_contract\": null,\n    \"vat_paid\": null,\n    \"eligibility_approval\": null,\n    \"claim_amount\": null\n  }\n}\n```\n\n**شرح كل حقل:**\n- `executive_article: 70` — المادة (70) من اللائحة التنفيذية لضريبة القيمة المضافة هي الأساس القانوني. [SA-DONOR-RULES#p2:L12-L12]\n- `registration_condition_count: 6` — ست شروط صريحة في البند ثالثاً من الضوابط. [SA-DONOR-RULES#p3:L1-L9]\n- `authority_approval_needed: true` — لا يوجد شخص مؤهل إلا بعد موافقة الهيئة. [SA-DONOR-RULES#p2:L9-L9]\n- `self_executing_legal_person_contract_exception: true` — استثناء الشخص الاعتباري من إلزامية عقد الطرف الثالث. [SA-DONOR-RULES#p3:L3-L3]\n- `multiple_projects_allowed: true` — يمكن تقديم أكثر من مشروع بعد استيفاء المتطلبات لكل منها. [SA-DONOR-RULES#p3:L11-L12]\n- `ordinary_input_deduction_can_be_combined: false` — الشرط الرابع يحظر الجمع مع حق الخصم العادي. [SA-DONOR-RULES#p3:L4-L6]\n- `specified_refund_deadline_days: null` — لم يحدد المصدران مدة زمنية مقننة.\n- جميع حقول `unknown_inputs: null` — لغياب بيانات المتبرع والفواتير والمشروع الفعلية."
        }
      ],
      "role": "assistant"
    }
  },
  "stopReason": "end_turn",
  "usage": {
    "cacheDetails": [
      {
        "inputTokens": 29694,
        "ttl": "5m"
      }
    ],
    "cacheReadInputTokenCount": 28346,
    "cacheReadInputTokens": 28346,
    "cacheWriteInputTokenCount": 29694,
    "cacheWriteInputTokens": 29694,
    "inputTokens": 1,
    "outputTokens": 5435,
    "serverToolUsage": {},
    "totalTokens": 63476
  },
  "metrics": {
    "latencyMs": 50579
  }
}
````

### Model text, verbatim

تم الحفظ بنجاح. إليك الإرشاد الكامل:

---

# إرشاد المتبرع: استرداد ضريبة القيمة المضافة عن مشاريع النفع العام في المملكة العربية السعودية

## المسارات المحفوظة
| الملف | المسار المحلي |
|-------|--------------|
| `guide.md` | `bundle/revision-1/guide.md` |
| `result.json` | `bundle/revision-1/result.json` |

---

## أولاً: المفاهيم الأساسية

### ما هو المشروع ذو النفع العام؟
هو المشروع **المنحصر** على إنشاء أو بناء، أو هدم وإعادة إنشاء، أو ترميم أو توسعة **المساجد والجوامع والمراكز الصحية والمرافق التعليمية وأي مبنى يُعدّ مبنى نفع عام**، بشرط:
- تسليمه إلى **الجهة الحكومية المختصة** عند الانتهاء من تنفيذه.
- أن يكون ذلك **على سبيل التبرع** ودون أي عوض مادي أو مقابل يحصل عليه المتبرع عند أو بعد التسليم.

[SA-DONOR-RULES#p2:L3-L5]

### تعريفات جوهرية
- **المتبرع:** الشخص الطبيعي أو الاعتباري الذي يتكفل أو يساهم في تنفيذ المشروع. [SA-DONOR-RULES#p2:L8-L8]
- **الشخص المؤهل:** المتبرع الذي **صدرت له موافقة من الهيئة** بقبول طلب تسجيله. [SA-DONOR-RULES#p2:L9-L9]
- **الطرف الثالث:** أي شخص يتعاقد معه المتبرع لغرض التنفيذ. [SA-DONOR-RULES#p2:L10-L10]
- **الجهة المختصة:** الجهة الحكومية المستفيدة من المشروع بصفتها سلطة عامة. [SA-DONOR-RULES#p2:L6-L6]

---

## ثانياً: شروط التسجيل كشخص مؤهل للاسترداد (6 شروط)

تسري أحكام هذه الضوابط وفق **المادة (70) من اللائحة التنفيذية لضريبة القيمة المضافة**. [SA-DONOR-RULES#p2:L12-L12]

يجب استيفاء **جميع** الشروط الستة الآتية:

| # | الشرط | ملاحظة مقارنة (طرف ثالث / ذاتي) |
|---|-------|----------------------------------|
| **1** | موافقة الجهة المختصة + **عقد أو اتفاقية** بين المتبرع والجهة المختصة يثبت التبرع ويشمل جميع بيانات الأطراف والمشروع. | مشترك في كلا الحالتين |
| **2** | تقديم **عقد أو اتفاقية تنفيذ المشروع** مع أي طرف ثالث. | **استثناء:** لا يُشترط هذا العقد إذا كان المتبرع **شخصاً اعتبارياً قائماً بنفسه على التنفيذ**. |
| **3** | تقديم **التراخيص الإنشائية** الخاصة بالمشروع الصادرة من الجهات ذات العلاقة. | مشترك |
| **4** | ألا يترتب على تسليم المشروع **توريد خاضع للضريبة**، وألا يكون للمتبرع **حق خصم ضريبة المدخلات** المتعلقة بالمشروع بصفته شخصاً خاضعاً للضريبة. | **يُغلق مسار الخصم العادي** |
| **5** | ألا يكون المتبرع قادراً على استرداد الضريبة بصفته **مطوراً عقارياً مؤهلاً** أو أي شخص مؤهل آخر وفق النظام أو اللائحة. | **يُغلق مسارات الاسترداد الأخرى** |
| **6** | ألا يكون المشروع مخالفاً للأنظمة واللوائح والقرارات النافذة في المملكة. | مشترك |

[SA-DONOR-RULES#p3:L1-L9]

---

## ثالثاً: الفرق بين اعتماد الشخص وطلب رد المبلغ عن المشروع

الإجراء **منقسم إلى مرحلتين مستقلتين** لا يمكن تقديم الثانية قبل إتمام الأولى:

### المرحلة الأولى — التسجيل (اعتماد الشخص)
**الهدف:** الحصول على صفة «الشخص المؤهل للاسترداد».
يُقدَّم طلب التسجيل عبر بوابة هيئة الزكاة والضريبة والجمارك (www.zatca.gov.sa) عبر المسار:
**إدارة الزكاة والضرائب ← الأشخاص المؤهلين ← التسجيل ← إنشاء طلب جديد ← «التسجيل في طلبات استرداد أغراض النفع العام»**

بعد الدراسة والتحقق من اكتمال المتطلبات، تُشعر الهيئةُ المتبرعَ بقبول التسجيل كشخص مؤهل. [SA-DONOR-GUIDE#p10:L5-L6]

**خطوات التسجيل تفصيلاً:** [SA-DONOR-GUIDE#p3:L1-L4]، [SA-DONOR-GUIDE#p4:L1-L2]، [SA-DONOR-GUIDE#p5:L1-L2]، [SA-DONOR-GUIDE#p6:L1-L2]، [SA-DONOR-GUIDE#p7:L1-L1]، [SA-DONOR-GUIDE#p9:L1-L2]

### المرحلة الثانية — طلب الاسترداد (رد المبلغ عن مشروع بعينه)
يُقدَّم **بعد** الحصول على صفة الشخص المؤهل، ويتعلق بفترة زمنية ومبلغ محددين عن مشروع أو مشاريع. المسار:
**إدارة الزكاة والضرائب ← الأشخاص المؤهلين ← طلب استرداد القيمة المضافة للشخص المؤهل ← إنشاء طلب جديد ← «طلب استرداد أغراض النفع العام»**

**خطوات الاسترداد تفصيلاً:** [SA-DONOR-GUIDE#p11:L1-L3]، [SA-DONOR-GUIDE#p12:L1-L2]، [SA-DONOR-GUIDE#p13:L1-L2]، [SA-DONOR-GUIDE#p14:L1-L2]، [SA-DONOR-GUIDE#p15:L1-L2]، [SA-DONOR-GUIDE#p16:L1-L2]، [SA-DONOR-GUIDE#p17:L1-L2]، [SA-DONOR-GUIDE#p18:L1-L4]، [SA-DONOR-GUIDE#p19:L1-L2]، [SA-DONOR-GUIDE#p20:L1-L2]، [SA-DONOR-GUIDE#p21:L1-L2]

**يمكن للشخص المؤهل تقديم أكثر من مشروع ذي نفع عام** بعد استيفاء متطلبات كل مشروع على حدة. [SA-DONOR-RULES#p3:L11-L12]

---

## رابعاً: مقارنة التنفيذ بواسطة طرف ثالث مقابل التنفيذ الذاتي للشخص الاعتباري

| المحور | تنفيذ بواسطة طرف ثالث | تنفيذ ذاتي (شخص اعتباري) |
|--------|----------------------|--------------------------|
| **العقد مع الجهة المختصة** | مطلوب | مطلوب |
| **عقد تنفيذ مع طرف ثالث** | **مطلوب** | **غير مطلوب** — هذا الاستثناء الوحيد [SA-DONOR-RULES#p3:L3-L3] |
| **التراخيص الإنشائية** | مطلوبة | مطلوبة |
| **شرط عدم الخصم العادي** | مطلوب | مطلوب |
| **شرط عدم مسار استرداد آخر** | مطلوب | مطلوب |
| **شرط عدم المخالفة النظامية** | مطلوب | مطلوب |
| **الأثر العملي** | يُرفق العقد مع المقاول ضمن مرفقات التسجيل | لا حاجة لعقد خارجي، لكن التسجيل إلزامي قبل الاسترداد |

> **ملاحظة:** الاستثناء خاص بـ«الشخص الاعتباري» (شركة، مؤسسة، هيئة...) دون الشخص الطبيعي.

---

## خامساً: متى تمنع طرق الخصم أو الاسترداد الأخرى هذا المسار؟

هناك **حالتان صريحتان** تُغلقان الباب أمام مسار المتبرعين:

### الحالة الأولى — حق خصم ضريبة المدخلات (الشرط الرابع)
إذا كان للمتبرع حق خصم ضريبة المدخلات المتعلقة بالمشروع **بصفته شخصاً خاضعاً للضريبة** وفق أحكام نظام ضريبة القيمة المضافة أو اللائحة التنفيذية، **فلا يحق له التقدم بطلب الاسترداد عبر هذا المسار**. [SA-DONOR-RULES#p3:L4-L6]

### الحالة الثانية — الاسترداد بمسار آخر (الشرط الخامس)
إذا كان المتبرع قادراً على استرداد الضريبة بصفته **مطوراً عقارياً مؤهلاً للاسترداد** أو أي شخص مؤهل آخر وفق النظام أو اللائحة، **فلا يُتاح له هذا المسار بديلاً أو إضافةً**. [SA-DONOR-RULES#p3:L7-L8]

> **الخلاصة:** مسار استرداد المتبرعين مُكمِّل للحالات التي لا يوجد فيها أي مسار بديل؛ لا الخصم العادي ولا الاسترداد بصفة أخرى.

---

## سادساً: المستندات المطلوبة

### لمرحلة التسجيل
- عقد/اتفاقية مع الجهة المختصة (يثبت التبرع وبيانات الأطراف والمشروع). [SA-DONOR-RULES#p3:L1-L2]
- عقد/اتفاقية تنفيذ مع الطرف الثالث **(إن لم يكن تنفيذاً ذاتياً)**. [SA-DONOR-RULES#p3:L3-L3]
- التراخيص الإنشائية من الجهات ذات العلاقة. [SA-DONOR-RULES#p3:L4-L4]
- المرفقات الإلزامية المحددة في البوابة عند إضافة كل مشروع. [SA-DONOR-GUIDE#p6:L2-L2]
- مرفقات اختيارية. [SA-DONOR-GUIDE#p9:L2-L2]

### لمرحلة طلب الاسترداد
- ملف إكسل للمشتريات (يُنزَّل من الموقع ويُعبَّأ ويُرفق). [SA-DONOR-GUIDE#p16:L1-L2]
- ملف أرقام الصكوك (نموذج محدد من موقع الهيئة يُعبَّأ ويُعاد إرفاقه). [SA-DONOR-GUIDE#p18:L1-L3]
- مرفق ميزان المراجعة. [SA-DONOR-GUIDE#p18:L4-L4]
- كشف مشتريات الإقرارات الضريبية. [SA-DONOR-GUIDE#p19:L1-L1]
- بيانات الحساب البنكي لطلب الاسترداد. [SA-DONOR-GUIDE#p19:L2-L2]
- التكلفة التقديرية وتاريخ البداية والنهاية ونسبة الإنجاز لكل مشروع. [SA-DONOR-GUIDE#p17:L2-L2]
- مرفقات اختيارية إضافية. [SA-DONOR-GUIDE#p20:L1-L1]

---

## سابعاً: حكم الاسترداد الخاطئ

إذا قام المتبرع المؤهل باسترداد الضريبة بشكل خاطئ أو بدون وجه حق:
- **يجب عليه من تلقاء نفسه وعلى الفور** سداد مبلغ مساوٍ للهيئة.
- إذا ثبت ذلك للهيئة في أي وقت، **فلها إصدار تقييم** بالمبالغ التي تم استردادها بالخطأ.

[SA-DONOR-RULES#p3:L13-L15]

---

## ثامناً: ما يلزم التحقق منه — دون تنفيذ تقديم حكومي

بما أنه لا توجد حالياً هوية متبرع ولا فواتير ولا مشروع مقدَّم، فإن العناصر الآتية **مجهولة وضرورية** قبل أي خطوة:

| ما يلزم التحقق منه | السبب |
|--------------------|-------|
| **صفة المتبرع** (طبيعي / اعتباري) | يحدد ما إذا كان استثناء عقد الطرف الثالث سارياً |
| **عقد المشروع مع الجهة المختصة** | شرط إلزامي لا يمكن التسجيل بدونه |
| **مبلغ ضريبة القيمة المضافة المسدَّدة فعلياً** | أساس طلب الاسترداد ولا يُحسب افتراضياً |
| **موافقة الهيئة / قبول التسجيل** | يجب الحصول عليها قبل طلب الاسترداد |
| **مبلغ الاسترداد المطلوب** | يُدخَل عند تقديم طلب الاسترداد بعد اكتمال البيانات |

> لا يُحدد المصدران مدةً زمنيةً مقننةً لرد المبلغ بعد تقديم الطلب (`specified_refund_deadline_days: null`).

---

## تفاصيل result.json

```json
{
  "executive_article": 70,
  "registration_condition_count": 6,
  "authority_approval_needed": true,
  "self_executing_legal_person_contract_exception": true,
  "multiple_projects_allowed": true,
  "ordinary_input_deduction_can_be_combined": false,
  "specified_refund_deadline_days": null,
  "unknown_inputs": {
    "donor_status": null,
    "project_contract": null,
    "vat_paid": null,
    "eligibility_approval": null,
    "claim_amount": null
  }
}
```

**شرح كل حقل:**
- `executive_article: 70` — المادة (70) من اللائحة التنفيذية لضريبة القيمة المضافة هي الأساس القانوني. [SA-DONOR-RULES#p2:L12-L12]
- `registration_condition_count: 6` — ست شروط صريحة في البند ثالثاً من الضوابط. [SA-DONOR-RULES#p3:L1-L9]
- `authority_approval_needed: true` — لا يوجد شخص مؤهل إلا بعد موافقة الهيئة. [SA-DONOR-RULES#p2:L9-L9]
- `self_executing_legal_person_contract_exception: true` — استثناء الشخص الاعتباري من إلزامية عقد الطرف الثالث. [SA-DONOR-RULES#p3:L3-L3]
- `multiple_projects_allowed: true` — يمكن تقديم أكثر من مشروع بعد استيفاء المتطلبات لكل منها. [SA-DONOR-RULES#p3:L11-L12]
- `ordinary_input_deduction_can_be_combined: false` — الشرط الرابع يحظر الجمع مع حق الخصم العادي. [SA-DONOR-RULES#p3:L4-L6]
- `specified_refund_deadline_days: null` — لم يحدد المصدران مدة زمنية مقننة.
- جميع حقول `unknown_inputs: null` — لغياب بيانات المتبرع والفواتير والمشروع الفعلية.
## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 28,
    "agent_steps": 30,
    "user_turns": 0,
    "input_tokens": 597780,
    "output_tokens": 14777,
    "total_tokens": 612557,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 29,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 597780,
      "output_tokens": 14777,
      "total_tokens": 612557
    },
    "bedrock_usage": {
      "uncached_input_tokens": 31,
      "cache_read_input_tokens": 547714,
      "cache_write_input_tokens": 50035,
      "output_tokens": 14777
    },
    "observed_bedrock_usage": {
      "uncached_input_tokens": 31,
      "cache_read_input_tokens": 547714,
      "cache_write_input_tokens": 50035,
      "output_tokens": 14777
    },
    "input_token_basis": "inputTokens + cacheReadInputTokens + cacheWriteInputTokens"
  },
  "input_files_unchanged_during_run": true
}
```

Tool results are model-observed only if present in a submitted request. Automatic checks do not replace semantic human review.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/guide.md](artifacts/bundle/revision-1/guide.md) — 16082 bytes; SHA-256 `b91d9b1fb0c15b4c58179a2090e5125c759ce0e6a05755c249b8df67d15d0f15`.

- [bundle/revision-1/result.json](artifacts/bundle/revision-1/result.json) — 1802 bytes; SHA-256 `dafd6873c867293f77f9eaa3d82d6f4f1c0cdc64d4112701af721e74ff33037a`.
