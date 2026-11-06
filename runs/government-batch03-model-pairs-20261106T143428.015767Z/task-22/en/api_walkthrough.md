# Exact API walkthrough — GOV-TA-KW-001-ar — tools-en

Generated from retained request/response files; no inference or task execution was rerun. This describes observable inputs and outputs, not private internal reasoning or a human correctness grade.

Requested model: `gpt-6-astra`. Retained API attempts: **12**. Run classification: `model_agent`.

The raw request links contain the complete submitted JSON. Instructions and tool definitions are shown once when unchanged; every call lists request settings and ordered new history items. Earlier history is retained verbatim in subsequent requests. Tool results shown as inputs were supplied to that call; a model function request alone does not establish execution.

## API call 1

[Full submitted request](api_calls/001.request.json) · [Retained provider response](api_calls/001.response.json)

### Request settings

```json
{
  "model": "gpt-6-astra",
  "parallel_tool_calls": false,
  "store": false,
  "include": [
    "reasoning.encrypted_content"
  ],
  "max_output_tokens": 16384
}
```

### Exact shared instruction

```text
أجب عن سؤال المستخدم بالعربية، وأسند الادعاءات إلى مواضع تدعمها في الوثائق المتاحة. صِغ الإحالة إلى النص الذي اطّلعت عليه هكذا [DOCUMENT_ID#pPAGE:LSTART-LEND]، ووضّح ما لا تكفي الأدلة لتحديده.

```

### Exact offered tool definitions

```json
[
  {
    "type": "function",
    "name": "list_documents",
    "description": "List every retained document with provenance and page/line counts. Read and search operate on complete text. All tools use the retained collection without live web access.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"documents\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"Stable retained-document identifier.\"},\"title\":{\"type\":\"string\",\"description\":\"Title recorded with the retained document.\"},\"url\":{\"type\":\"string\",\"description\":\"Official resource URL; returning it does not make a live request.\"},\"media_type\":{\"type\":\"string\",\"description\":\"Original resource media type.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"UTC timestamp when this copy was captured, not an effective date.\"},\"sha256\":{\"type\":\"string\",\"description\":\"SHA-256 digest of the original retained bytes.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced publication date, or null when unknown.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced start of applicability, or null when unknown.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced end of applicability, or null when unknown.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"Number of original PDF pages; a full HTML body is one page.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total addressable lines on this page.\"},\"minItems\":1,\"description\":\"Line counts in page order, starting with page 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"Document identity, provenance and complete-text pagination.\"},\"minItems\":1,\"description\":\"All retained documents, in stable collection order.\"}},\"required\":[\"documents\"],\"additionalProperties\":false,\"description\":\"Complete document catalogue.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
    "parameters": {
      "type": "object",
      "properties": {},
      "required": [],
      "additionalProperties": false,
      "description": "No arguments; supply an empty object."
    },
    "strict": false
  },
  {
    "type": "function",
    "name": "search_documents",
    "description": "Search all complete document text, optionally within one document. Query terms must all occur in an 8-line window, with windows starting every 4 lines. Matching applies Unicode NFKC and case folding, removes diacritics and tatweel, folds alef variants and alif maqsura to alef/ya, and converts Arabic/Persian digits to ASCII; letter/digit terms match substrings. Results retain original text and use document/page/line order without relevance ranking. Paginate with next_offset. No answer-specific passage filtering is used.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"query\":{\"type\":\"string\",\"description\":\"Original submitted query.\"},\"normalized_terms\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"Normalized term used in matching.\"},\"minItems\":1,\"description\":\"Distinct search terms in query order.\"},\"offset\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Requested matching-window offset.\"},\"total_matches\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Number of matching windows across the selected documents.\"},\"next_offset\":{\"type\":[\"integer\",\"null\"],\"minimum\":0,\"description\":\"Offset for the next batch, or null when no matches remain.\"},\"matches\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"document\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"Stable retained-document identifier.\"},\"title\":{\"type\":\"string\",\"description\":\"Title recorded with the retained document.\"},\"url\":{\"type\":\"string\",\"description\":\"Official resource URL; returning it does not make a live request.\"},\"media_type\":{\"type\":\"string\",\"description\":\"Original resource media type.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"UTC timestamp when this copy was captured, not an effective date.\"},\"sha256\":{\"type\":\"string\",\"description\":\"SHA-256 digest of the original retained bytes.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced publication date, or null when unknown.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced start of applicability, or null when unknown.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced end of applicability, or null when unknown.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"Number of original PDF pages; a full HTML body is one page.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total addressable lines on this page.\"},\"minItems\":1,\"description\":\"Line counts in page order, starting with page 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"Document identity, provenance and complete-text pagination.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"One-based page address.\"},\"total_lines\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total available lines on this page.\"},\"start_line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"First requested or matching line.\"},\"end_line\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Last returned line; 0 for an empty page.\"},\"next_line\":{\"type\":[\"integer\",\"null\"],\"minimum\":1,\"description\":\"Next unread line after this span, or null at page end.\"},\"lines\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"One-based address within this page.\"},\"text\":{\"type\":\"string\",\"description\":\"Unchanged text at this line address.\"}},\"required\":[\"line\",\"text\"],\"additionalProperties\":false,\"description\":\"One line from the complete retained representation.\"},\"minItems\":0,\"maxItems\":120,\"description\":\"Sequential source lines with exhaustive addresses, not curator-selected passages.\"},\"extraction_method\":{\"type\":\"string\",\"description\":\"How this full page was converted to text.\"},\"coverage_notes\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"Extraction limitation recorded for this page, not original source text.\"},\"description\":\"Extraction limitations outside citable source lines; empty when none are recorded.\"},\"human_review_pending\":{\"type\":\"boolean\",\"description\":\"Whether independent human review of this page extraction remains pending.\"}},\"required\":[\"document\",\"page\",\"total_lines\",\"start_line\",\"end_line\",\"next_line\",\"lines\",\"extraction_method\",\"coverage_notes\",\"human_review_pending\"],\"additionalProperties\":false,\"description\":\"A full-document line span; cite any observed contiguous range as [document_id#pN:La-Lb], including a single line as La-La.\"},\"minItems\":0,\"maxItems\":10,\"description\":\"Matching source windows; every returned line can be cited.\"}},\"required\":[\"query\",\"normalized_terms\",\"offset\",\"total_matches\",\"next_offset\",\"matches\"],\"additionalProperties\":false,\"description\":\"Paginated full-text search results with original page/line addresses.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
    "parameters": {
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
    },
    "strict": false
  },
  {
    "type": "function",
    "name": "read_document",
    "description": "Read any sequential line span from any page of a retained document. Every represented line is available, including covers, other procedures, tables and form labels. Omitted page/start_line mean 1 and omitted max_lines means 80; at most 120 lines per call. Continue with next_line or select another page. Text is the frozen extraction of the original resource; extraction labels preserve uncertainty. No answer-specific passages are selected. Notation examples describe syntax and are not evidence references; use actual document identifiers and observed numeric page/line coordinates for evidence.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"document\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"Stable retained-document identifier.\"},\"title\":{\"type\":\"string\",\"description\":\"Title recorded with the retained document.\"},\"url\":{\"type\":\"string\",\"description\":\"Official resource URL; returning it does not make a live request.\"},\"media_type\":{\"type\":\"string\",\"description\":\"Original resource media type.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"UTC timestamp when this copy was captured, not an effective date.\"},\"sha256\":{\"type\":\"string\",\"description\":\"SHA-256 digest of the original retained bytes.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced publication date, or null when unknown.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced start of applicability, or null when unknown.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced end of applicability, or null when unknown.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"Number of original PDF pages; a full HTML body is one page.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total addressable lines on this page.\"},\"minItems\":1,\"description\":\"Line counts in page order, starting with page 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"Document identity, provenance and complete-text pagination.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"One-based page address.\"},\"total_lines\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total available lines on this page.\"},\"start_line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"First requested or matching line.\"},\"end_line\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Last returned line; 0 for an empty page.\"},\"next_line\":{\"type\":[\"integer\",\"null\"],\"minimum\":1,\"description\":\"Next unread line after this span, or null at page end.\"},\"lines\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"One-based address within this page.\"},\"text\":{\"type\":\"string\",\"description\":\"Unchanged text at this line address.\"}},\"required\":[\"line\",\"text\"],\"additionalProperties\":false,\"description\":\"One line from the complete retained representation.\"},\"minItems\":0,\"maxItems\":120,\"description\":\"Sequential source lines with exhaustive addresses, not curator-selected passages.\"},\"extraction_method\":{\"type\":\"string\",\"description\":\"How this full page was converted to text.\"},\"coverage_notes\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"Extraction limitation recorded for this page, not original source text.\"},\"description\":\"Extraction limitations outside citable source lines; empty when none are recorded.\"},\"human_review_pending\":{\"type\":\"boolean\",\"description\":\"Whether independent human review of this page extraction remains pending.\"}},\"required\":[\"document\",\"page\",\"total_lines\",\"start_line\",\"end_line\",\"next_line\",\"lines\",\"extraction_method\",\"coverage_notes\",\"human_review_pending\"],\"additionalProperties\":false,\"description\":\"A full-document line span; cite any observed contiguous range as [document_id#pN:La-Lb], including a single line as La-La.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
    "parameters": {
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
    },
    "strict": false
  },
  {
    "type": "function",
    "name": "read_workspace",
    "description": "Read committed bundle metadata and optionally the full content of one text file. No state change. Every historical revision remains available.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"revision\":{\"type\":\"integer\",\"description\":\"Current revision; initially zero.\",\"minimum\":0},\"versions\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"revision\":{\"type\":\"integer\",\"description\":\"Committed revision.\",\"minimum\":1},\"directory\":{\"type\":\"string\",\"description\":\"Actual revision directory.\"},\"files\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"path\":{\"type\":\"string\",\"description\":\"Actual relative path.\"},\"sha256\":{\"type\":\"string\",\"description\":\"SHA-256 of exact saved bytes.\"},\"bytes\":{\"type\":\"integer\",\"description\":\"Byte count.\",\"minimum\":0}},\"required\":[\"path\",\"sha256\",\"bytes\"],\"additionalProperties\":false,\"description\":\"Saved file.\"},\"description\":\"All files in this immutable revision.\"}},\"required\":[\"revision\",\"directory\",\"files\"],\"additionalProperties\":false,\"description\":\"One immutable bundle.\"},\"description\":\"All committed revisions in order.\"},\"path\":{\"type\":[\"string\",\"null\"],\"description\":\"Requested path or null.\"},\"content\":{\"type\":[\"string\",\"null\"],\"description\":\"Full UTF-8 text or null.\"}},\"required\":[\"revision\",\"versions\",\"path\",\"content\"],\"additionalProperties\":false,\"description\":\"Actual local state; never a government application status.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
    "parameters": {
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
    },
    "strict": false
  },
  {
    "type": "function",
    "name": "inspect_workbook",
    "description": "Inspect all sheet names or any cell rectangle in an actual retained/saved XLSX. Formula strings and stored values are returned without recalculation. Citation line addresses for original workbook cells are available through the complete document tools.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"sheets\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"name\":{\"type\":\"string\",\"description\":\"Worksheet name.\"},\"rows\":{\"type\":\"integer\",\"description\":\"Declared row count.\"},\"columns\":{\"type\":\"integer\",\"description\":\"Declared column count.\"}},\"required\":[\"name\",\"rows\",\"columns\"],\"additionalProperties\":false,\"description\":\"Worksheet metadata.\"},\"description\":\"All worksheets.\"},\"sheet\":{\"type\":[\"string\",\"null\"],\"description\":\"Selected worksheet or null.\"},\"cells\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"cell\":{\"type\":\"string\",\"description\":\"A1 cell address.\"},\"value\":{\"type\":[\"string\",\"number\",\"boolean\",\"null\"],\"description\":\"Stored cell value; formulas are literal formula strings, never evaluated.\"},\"data_type\":{\"type\":\"string\",\"description\":\"Stored Excel data type.\"}},\"required\":[\"cell\",\"value\",\"data_type\"],\"additionalProperties\":false,\"description\":\"One actual cell.\"},\"description\":\"Every cell in the requested rectangular window, including blanks.\"}},\"required\":[\"sheets\",\"sheet\",\"cells\"],\"additionalProperties\":false,\"description\":\"Workbook inspection; no evaluation, recalculation or government validation.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
    "parameters": {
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
    },
    "strict": false
  },
  {
    "type": "function",
    "name": "save_bundle",
    "description": "Atomically save a complete local bundle as a new immutable revision, preserving prior revisions. New revisions contain exactly the supplied files. No government submission. Same key and identical arguments return the original receipt, even after a later revision; a changed payload with that key or a stale expected revision is rejected. An outcome_unknown response neither confirms nor denies a commit. Use read_workspace or an identical retry to resolve it. Storage does not judge answers, citations or administrative validity.\n\nOperation effect: write\n\nResult schema (JSON Schema):\n{\"anyOf\":[{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"description\":\"Confirmed local save.\",\"enum\":[\"saved\"]},\"revision\":{\"type\":\"integer\",\"description\":\"Committed revision.\",\"minimum\":1},\"directory\":{\"type\":\"string\",\"description\":\"Actual revision directory.\"},\"files\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"path\":{\"type\":\"string\",\"description\":\"Actual relative path.\"},\"sha256\":{\"type\":\"string\",\"description\":\"SHA-256 of exact saved bytes.\"},\"bytes\":{\"type\":\"integer\",\"description\":\"Byte count.\",\"minimum\":0}},\"required\":[\"path\",\"sha256\",\"bytes\"],\"additionalProperties\":false,\"description\":\"Saved file.\"},\"description\":\"All files in this immutable revision.\"}},\"required\":[\"status\",\"revision\",\"directory\",\"files\"],\"additionalProperties\":false,\"description\":\"Confirmed local receipt.\"},{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"description\":\"Commit outcome is unconfirmed; inspect state or retry identical arguments.\",\"enum\":[\"outcome_unknown\"]}},\"required\":[\"status\"],\"additionalProperties\":false,\"description\":\"Uncertain response.\"}],\"description\":\"Actual save result.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments, file names or workbook cells are invalid; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"The retained document, range, worksheet or committed file does not exist; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The operation key has different arguments or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
    "parameters": {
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
    },
    "strict": false
  }
]
```

### Model input history

Total items: 2; unchanged prefix from the preceding request: 0. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 1

**Developer message:**

```json
{
  "role": "developer",
  "content": "حدود التنفيذ: استدعاءات الأدوات متتابعة، باستدعاء واحد في كل خطوة. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد رسالة متابعة واحدة من المستخدم أثناء التنفيذ. الحد الأقصى 120 إجراءً، منها 110 استدعاءً للأدوات، خلال 2400 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 32000 حرفاً."
}
```

#### Input item 2

**User message:**

```json
{
  "role": "user",
  "content": "أعد حزمة تحضيرية لتحويل الإقامة في الكويت من القطاع الحكومي (المادة 17) إلى القطاع الأهلي (المادة 18) وفق الوثائق الرسمية المحفوظة. لا توجد حالة شخصية؛ أريد متطلبات هذا الاتجاه كما تذكرها المصادر ومواطن عدم اليقين. احفظ transfer.json بالمفاتيح from_article,to_article,requirements,applicant_fields,unknowns؛ وفي applicant_fields اجعل resident_name,civil_id,passport_number,sponsor,employment_end_date,requested_duration غير معبأة بقيم null. أرفق النموذج الرسمي دون تعديل باسم residence.pdf، واكتب readiness.md يفسر متطلبات التحويل، مسؤولية الأجزاء المختلفة في النموذج، وما يحتاج تحققاً قبل أي تعبئة أو تقديم. أعطني مسارات الملفات."
}
```

### Retained API attempt outcome

```json
{
  "number": 1,
  "status": "processed",
  "response_id": "resp_0f0ca84175e66fd2016aede57a0ed487d1993d31e5177f9c25",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 5252,
    "output_tokens": 14,
    "total_tokens": 5266
  },
  "elapsed_seconds": 3.074541179999869
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0f0ca84175e66fd2016aede57a0ed487d1993d31e5177f9c25",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 5252,
    "input_tokens_details": {
      "cache_write_tokens": 5249,
      "cached_tokens": 0
    },
    "output_tokens": 14,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 5266
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_0f0ca84175e66fd2016aede57bc74887d197eda4b35154c715",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_6OobU8iiD6gdEfBvw7txZUjD",
  "name": "list_documents"
}
```

## API call 2

[Full submitted request](api_calls/002.request.json) · [Retained provider response](api_calls/002.response.json)

### Request settings

```json
{
  "model": "gpt-6-astra",
  "parallel_tool_calls": false,
  "store": false,
  "include": [
    "reasoning.encrypted_content"
  ],
  "max_output_tokens": 16384
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 4; unchanged prefix from the preceding request: 2. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 3

**Model function request:**

```json
{
  "id": "fc_0f0ca84175e66fd2016aede57bc74887d197eda4b35154c715",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_6OobU8iiD6gdEfBvw7txZUjD",
  "name": "list_documents"
}
```

#### Input item 4

**Tool result delivered to the model** — call ID `call_6OobU8iiD6gdEfBvw7txZUjD`. The block is the exact `output` string from this request.

```text
{"documents":[{"document_id":"KW-MOI-TRANSFER-17-18","title":"تحويل الإقامة من القطاع الحكومي إلى القطاع الأهلي","url":"https://www.moi.gov.kw/main/eservices/residence/procedures/38","media_type":"text/html","captured_at_utc":"2026-11-05T00:19:55.217256+00:00","sha256":"d9f233bea21e29964970f5e1bd10e89b0b87021b12902560fbe7abae9270edf8","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[130]},{"document_id":"KW-MOI-TRANSFER-18-17","title":"تحويل الإقامة من القطاع الأهلي إلى القطاع الحكومي","url":"https://www.moi.gov.kw/main/eservices/residence/procedures/55","media_type":"text/html","captured_at_utc":"2026-11-05T00:19:55.218030+00:00","sha256":"1504a5b75cd69868a6177722088211ca572d07aa377935917dbb3ed3ece63be3","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[130]},{"document_id":"KW-MOI-RESIDENCE-FORM","title":"نموذج طلب — شؤون الإقامة","url":"https://www.moi.gov.kw/main/content/docs/residence/residence.pdf","media_type":"application/pdf","captured_at_utc":"2026-11-05T00:20:39.352148+00:00","sha256":"9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22","publication_date":null,"effective_from":null,"effective_until":null,"page_count":2,"page_line_counts":[289,109]}]}
```

### Retained API attempt outcome

```json
{
  "number": 2,
  "status": "processed",
  "response_id": "resp_0f0ca84175e66fd2016aede57c348c87d1adba68a2258a4478",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 5711,
    "output_tokens": 32,
    "total_tokens": 5743
  },
  "elapsed_seconds": 2.647721232999629
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0f0ca84175e66fd2016aede57c348c87d1adba68a2258a4478",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 5711,
    "input_tokens_details": {
      "cache_write_tokens": 459,
      "cached_tokens": 5249
    },
    "output_tokens": 32,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 5743
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_0f0ca84175e66fd2016aede57e104c87d1b1b3d7a47fb5025f",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"KW-MOI-TRANSFER-17-18\",\"max_lines\":120}",
  "call_id": "call_PycQkrhsejy8iRMrS0lMwKsY",
  "name": "read_document"
}
```

## API call 3

[Full submitted request](api_calls/003.request.json) · [Retained provider response](api_calls/003.response.json)

### Request settings

```json
{
  "model": "gpt-6-astra",
  "parallel_tool_calls": false,
  "store": false,
  "include": [
    "reasoning.encrypted_content"
  ],
  "max_output_tokens": 16384
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 6; unchanged prefix from the preceding request: 4. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 5

**Model function request:**

```json
{
  "id": "fc_0f0ca84175e66fd2016aede57e104c87d1b1b3d7a47fb5025f",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"KW-MOI-TRANSFER-17-18\",\"max_lines\":120}",
  "call_id": "call_PycQkrhsejy8iRMrS0lMwKsY",
  "name": "read_document"
}
```

#### Input item 6

**Tool result delivered to the model** — call ID `call_PycQkrhsejy8iRMrS0lMwKsY`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"KW-MOI-TRANSFER-17-18","title":"تحويل الإقامة من القطاع الحكومي إلى القطاع الأهلي","url":"https://www.moi.gov.kw/main/eservices/residence/procedures/38","media_type":"text/html","captured_at_utc":"2026-11-05T00:19:55.217256+00:00","sha256":"d9f233bea21e29964970f5e1bd10e89b0b87021b12902560fbe7abae9270edf8","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[130]},"page":1,"total_lines":130,"start_line":1,"end_line":120,"next_line":121,"lines":[{"line":1,"text":"[image] https://www.moi.gov.kw/main/images/assets/common/logo-moi.svg <https://www.moi.gov.kw/main/>"},{"line":2,"text":"[image] https://www.moi.gov.kw/main/images/assets/common/ar/state-of-kuwait.svg"},{"line":3,"text":"[image] https://www.moi.gov.kw/main/images/assets/common/ar/ministry-of-interior.svg"},{"line":4,"text":"<https://www.moi.gov.kw/main>"},{"line":5,"text":"الرئيسيــة (current) <https://www.moi.gov.kw/main>"},{"line":6,"text":"الخدمات الإلكترونيـة <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"},{"line":7,"text":"[image: Information Systems] https://www.moi.gov.kw/main/images/assets/it-comm/ico-it-communications.svg <https://www.moi.gov.kw/main/eservices> الإدارة العامة لنظم المعلومات"},{"line":8,"text":"<https://www.moi.gov.kw/main/eservices>"},{"line":9,"text":"[image: Traffic] https://www.moi.gov.kw/main/images/assets/general-traffic/ico-general-traffic.svg <https://www.moi.gov.kw/gdt> الإدارة العامة للمرور <https://www.moi.gov.kw/gdt>"},{"line":10,"text":"[image: Citizenship] https://www.moi.gov.kw/main/images/assets/citizenship-passport/ico-citizenship-passport.svg"},{"line":11,"text":"<https://nat.moi.gov.kw/citizenship-passport.nsf/Main?OpenForm&langid=1> الإدارة العامة للجنسية ووثائق السفر"},{"line":12,"text":"<https://nat.moi.gov.kw/citizenship-passport.nsf/Main?OpenForm&langid=1>"},{"line":13,"text":"[image: Immigration] https://www.moi.gov.kw/main/images/assets/residency/ico-residence.svg <https://www.moi.gov.kw/main/eservices/residence> الإدارة العامة لشؤون الإقامة"},{"line":14,"text":"<https://www.moi.gov.kw/main/eservices/residence>"},{"line":15,"text":"[image: Civil Defence] https://www.moi.gov.kw/main/images/assets/civil-defence/ico-civil-defence.svg <https://www.moi.gov.kw/main/eservices/civildefence> الإدارة العامة للدفاع"},{"line":16,"text":"المدني <https://www.moi.gov.kw/main/eservices/civildefence>"},{"line":17,"text":"[image: Service Centres] https://www.moi.gov.kw/main/images/assets/service-centres/ico-service-centre.svg <https://www.moi.gov.kw/main/eservices/servicecentres> الإدارة العامة"},{"line":18,"text":"لمراكز الخدمة <https://www.moi.gov.kw/main/eservices/servicecentres>"},{"line":19,"text":"[image: Coast Guard] https://www.moi.gov.kw/main/images/assets/coast-guard/ico-coast-guard.svg <https://nat5.moi.gov.kw/Coast-Guard.nsf/Main?openform&langid=1> الإدارة العامة لخفر"},{"line":20,"text":"السواحل <https://nat5.moi.gov.kw/Coast-Guard.nsf/Main?openform&langid=1>"},{"line":21,"text":"[image: Police Affairs] https://www.moi.gov.kw/main/images/assets/ico-shoon-quwa.svg <https://rnt.moi.gov.kw/pas/> الإدارة العامة لشؤون قوة الشرطة <https://rnt.moi.gov.kw/pas/>"},{"line":22,"text":"[image: Saad Abdullah Police Academy] https://www.moi.gov.kw/main/images/assets/academy/ico-police-academy.svg <https://nat4.moi.gov.kw/saad-abdullah-academy.nsf> أكاديمية سعد"},{"line":23,"text":"العبدالله للعلوم الأمنية <https://nat4.moi.gov.kw/saad-abdullah-academy.nsf>"},{"line":24,"text":"[image: Finance] https://www.moi.gov.kw/main/images/assets/finance/ico-finance.svg <https://www.moi.gov.kw/main/eservices/finance> الإدارة العامة للشؤن المالية"},{"line":25,"text":"<https://www.moi.gov.kw/main/eservices/finance>"},{"line":26,"text":"[image: Investigations] https://www.moi.gov.kw/main/images/assets/investigations/ico-investigations.svg <https://eservices5.moi.gov.kw/Investigations.nsf> الإدارة العامة للتحقيقات"},{"line":27,"text":"<https://eservices5.moi.gov.kw/Investigations.nsf>"},{"line":28,"text":"[image: Training] https://www.moi.gov.kw/main/images/assets/training/ico-training.svg <https://www.moi.gov.kw/main/sections/training> الإدارة العامة للتدريب"},{"line":29,"text":"<https://www.moi.gov.kw/main/sections/training>"},{"line":30,"text":"إدارات توعوية <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"},{"line":31,"text":"[image: Cyber Crime] https://www.moi.gov.kw/main/images/assets/cyber-crime/ico-cyber-crime.svg <https://www.moi.gov.kw/main/sections/cyber-crime> إدارة مكافحة الجرائم الإلكترونية"},{"line":32,"text":"<https://www.moi.gov.kw/main/sections/cyber-crime>"},{"line":33,"text":"[image: Juvenile Protection] https://www.moi.gov.kw/main/images/assets/juvenile-protection/ico-juvenile-protection.svg <https://www.moi.gov.kw/main/sections/juvenile-protection>"},{"line":34,"text":"إدارة حماية الأحداث <https://www.moi.gov.kw/main/sections/juvenile-protection>"},{"line":35,"text":"[image: Anti Drug] https://www.moi.gov.kw/main/images/assets/anti-drug/ico-anti-drug.svg <https://www.moi.gov.kw/main/sections/anti-drug> الإدارة العامة لمكافحة المخدرات"},{"line":36,"text":"<https://www.moi.gov.kw/main/sections/anti-drug>"},{"line":37,"text":"[image: Anti Human Trafficking] https://www.moi.gov.kw/main/images/assets/cyber-crime/ico-cyber-crime.svg <https://www.moi.gov.kw/main/sections/anti-human-trafficking> إدارة حماية"},{"line":38,"text":"الآداب العامة ومكافحة الإتجار بالأشخاص <https://www.moi.gov.kw/main/sections/anti-human-trafficking>"},{"line":39,"text":"[image: Security Media Dept] https://www.moi.gov.kw/main/images/assets/security-media/ico-security-media.svg <https://www.moi.gov.kw/main/sections/security-media> الإدارة العامة"},{"line":40,"text":"للعلاقات والإعلام الأمني <https://www.moi.gov.kw/main/sections/security-media>"},{"line":41,"text":"[image: Correctional Facilities] https://www.moi.gov.kw/main/images/assets/correctional-facilities/icon-correctional-facilities.svg"},{"line":42,"text":"<https://eservices2.moi.gov.kw/Correctional-Facilities.nsf/Main?OpenForm&LangID=1> الإداره العامة للمؤسسات الإصلاحية"},{"line":43,"text":"<https://eservices2.moi.gov.kw/Correctional-Facilities.nsf/Main?OpenForm&LangID=1>"},{"line":44,"text":"[image: Security Systems] https://www.moi.gov.kw/main/images/assets/security-systems/ico-security-systems.svg <https://www.moi.gov.kw/main/sections/security-systems> الادارة العامة"},{"line":45,"text":"للأنظمة الأمنية <https://www.moi.gov.kw/main/sections/security-systems>"},{"line":46,"text":"[image: Training] https://www.moi.gov.kw/main/images/assets/national-security/ico-nat-security.svg <https://www.moi.gov.kw/main/sections/national-security> كلية الأمن الوطني"},{"line":47,"text":"<https://www.moi.gov.kw/main/sections/national-security>"},{"line":48,"text":"[image: Administrative Affairs Dept.] https://www.moi.gov.kw/main/images/assets/research-studies/ico-research.svg <https://nat2.moi.gov.kw/GDSRC.nsf> الإدارة العامة لمركز البحوث"},{"line":49,"text":"والدراسات <https://nat2.moi.gov.kw/GDSRC.nsf>"},{"line":50,"text":"[image: Administrative Affairs Dept.] https://www.moi.gov.kw/main/images/assets/human-resources/ico-hr.svg <https://www.moi.gov.kw/main/sections/human-resources> الإدارة العامة"},{"line":51,"text":"للشئون الإدارية <https://www.moi.gov.kw/main/sections/human-resources>"},{"line":52,"text":"الإصدارات الإلكترونية <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"},{"line":53,"text":"المجلة الإلكترونية <https://www.moi.gov.kw/main/emagazine> أرشيـف الأخبار <https://www.moi.gov.kw/main/news/archive>"},{"line":54,"text":"التحقق من الوثائق <https://eservices.moi.gov.kw:45314/verify/qrcode>"},{"line":55,"text":"يهمنا رايك <https://eservices1.moi.gov.kw/moicus.nsf/moicus?openform&LangID=1>"},{"line":56,"text":"أرقام الطوارئ <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"},{"line":57,"text":"منصة المواعيد <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"},{"line":58,"text":"منصة 'متى' <https://meta.e.gov.kw/> حجز موعد البصمة البيومترية للخليجيين <https://nat2.moi.gov.kw/MOIBioEnrol.nsf/initRequest?OpenForm&LangID=1> حجز مواعيد جوازات السفر المؤقتة"},{"line":59,"text":"والوثائق <https://nat1.moi.gov.kw/MOIeTPAp.nsf/Request?OpenForm&LangID=1>"},{"line":60,"text":"English"},{"line":61,"text":"استمع <https://app-na.readspeaker.com/cgi-bin/rsent?customerid=56&lang=ar_ar&voice=Amir&readclass=content-main>"},{"line":62,"text":"[image] https://www.moi.gov.kw/main/images/assets/residency/logo-residence.svg الادارة العامة لشؤون الإقامة <https://www.moi.gov.kw/main/eservices/residence>"},{"line":63,"text":"[image] https://www.moi.gov.kw/main/images/assets/common/ico-payment.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"},{"line":64,"text":"دفع الرسوم <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"},{"line":65,"text":"رسوم التأشيرة <https://www.moi.gov.kw/main/eservices/residence/visa-fees>"},{"line":66,"text":"رسوم غرامات الهجرة <https://www.moi.gov.kw/main/eservices/residence/fines-enquiry>"},{"line":67,"text":"رسوم تذاكر المبعدين <https://www.moi.gov.kw/main/eservices/residence/pay-deportation-ticket>"},{"line":68,"text":"[image] https://www.moi.gov.kw/main/images/assets/residency/ico-companies.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"},{"line":69,"text":"الخدمات الالكترونية للشركات <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"},{"line":70,"text":"تسجيل الشركات <https://eservices6.moi.gov.kw/RegOrg.nsf/Request?OpenForm&LangId=1>"},{"line":71,"text":"منصة الخدمات <https://eres.moi.gov.kw/companies?culture=ar>"},{"line":72,"text":"استعلام عن حالة طلب تسجيل الشركات <https://eservices6.moi.gov.kw/RegOrg.nsf/RequestStatus?openForm&LangID=1>"},{"line":73,"text":"[image] https://www.moi.gov.kw/main/images/assets/residency/ico-individual.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"},{"line":74,"text":"الخدمات الالكترونية للافراد <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"},{"line":75,"text":"منصة الخدمات الإلكترونية <https://eres.moi.gov.kw/individual?culture=ar>"},{"line":76,"text":"استعلام عن حالة التأشيرة <https://kuwaitvisa.moi.gov.kw>"},{"line":77,"text":"[image] https://www.moi.gov.kw/main/images/assets/residency/ico-government.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"},{"line":78,"text":"الخدمات الالكترونية للحكومة <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"},{"line":79,"text":"تجديد إقامة الحكومة <https://eres.moi.gov.kw/government?culture=ar>"},{"line":80,"text":"[image] https://www.moi.gov.kw/main/images/assets/residency/ico-procedures.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"},{"line":81,"text":"التأشيرة السياحية الالكترونية <https://kuwaitvisa.moi.gov.kw>"},{"line":82,"text":"تقديم طلب تأشيرة السياحية <https://kuwaitvisa.moi.gov.kw>"},{"line":83,"text":"استعلام عن حالة التأشيرة <https://rnt.moi.gov.kw/esrv/VisaStat.do?lang=arb#mobSec>"},{"line":84,"text":"[image] https://www.moi.gov.kw/main/images/assets/residency/ico-enquire.svg <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"},{"line":85,"text":"استعلام عن <https://www.moi.gov.kw/main/eservices/residence/procedures/38>"},{"line":86,"text":"تعديل الاسم اللاتيني <https://eservices2.moi.gov.kw/DataUpdate.nsf/RequestStatus?OpenForm&LangId=1&apt=LN>"},{"line":87,"text":"نقل معلومات الجواز <https://eservices2.moi.gov.kw/DataUpdate.nsf/RequestStatus?OpenForm&LangId=1&apt=PD>"},{"line":88,"text":"جاهزية نتيجة الفحص الطبي <https://www.moi.gov.kw/main/eservices/residence/health-check-status>"},{"line":89,"text":"[image] https://www.moi.gov.kw/main/images/assets/common/ico-eform.svg <https://www.moi.gov.kw/main/eservices/residence/services>"},{"line":90,"text":"النماذج الإلكترونية <https://www.moi.gov.kw/main/eservices/residence/services>"},{"line":91,"text":"[image] https://www.moi.gov.kw/main/images/assets/residency/ico-procedures.svg <https://www.moi.gov.kw/main/content/docs/residence/residency-rules-957.pdf>"},{"line":92,"text":"Ministerial Decree on the Regulation of the Residence Law قرار وزارى <https://www.moi.gov.kw/main/content/docs/residence/residency-rules-957.pdf>"},{"line":93,"text":"نقل الكفالة من الإقامة الحكومية )مادة 17( الى بالقطاع الاهلي )المادة 18("},{"line":94,"text":"[image] https://www.moi.gov.kw/main/images/assets/common/ico-horizontal-bar.svg"},{"line":95,"text":"1. نموذج طلب نقل الإقامة المعد لذلك . 2. كتاب من الجهة الحكومية بالموافقة على نقل الكفالة مبينا به تاريخ انتهاء الخدمة . 3. عدد ) 2 ( صورة شخصية خلفية زرقاء قياس 6x4 . 4. جواز"},{"line":96,"text":"السفر الاصلي وصورة عنه . 5. إذن العمل الصادر من وزارة الشئون الاجتماعية و العمل او من واقع الحاسب الآلي . 6. صحيفة الحالة الجنائية . 7. شهادة الضمان الصحي . 8. جواز سفر المشمولين"},{"line":97,"text":"بكفالة الموظف وبطاقاتهم المدنية . 9. البطاقة المدنية الأصلية . 10. اعتماد التوقيع ساري المفعول وصورة عنه . 11. صورة هوية المندوب ."},{"line":98,"text":"تنزيل الملف <https://www.moi.gov.kw/main/content/docs/residence/residence.pdf>"},{"line":99,"text":"السابق <javascript:history.go(-1);>"},{"line":100,"text":"أرقام الطوارئ"},{"line":101,"text":"×"},{"line":102,"text":"الشرطة، الإسعاف و قوة الإطفاء"},{"line":103,"text":"112"},{"line":104,"text":"الدفاع المدني"},{"line":105,"text":"1804000"},{"line":106,"text":"إدارة الجرائم الإلكترونية"},{"line":107,"text":"[image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"},{"line":108,"text":"97283939 <https://wa.me/+96597283939>"},{"line":109,"text":"إدارة العامة لحماية الأحداث"},{"line":110,"text":"25589535"},{"line":111,"text":"97283636 [image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"},{"line":112,"text":"الإدارة العامة لمكافحة المخدرات"},{"line":113,"text":"1884141"},{"line":114,"text":"الإدارة العامة لخفر السواحل"},{"line":115,"text":"1880888"},{"line":116,"text":"الإدارة العامة للمرور"},{"line":117,"text":"[image] https://www.moi.gov.kw/main/images/assets/social-media/ico-whatsapp.svg"},{"line":118,"text":"99324092 <https://wa.me/+96599324092>"},{"line":119,"text":"الإدارة العامة للرقابة والتفتيش"},{"line":120,"text":"25200334"}],"extraction_method":"complete_html_body","human_review_pending":true,"coverage_notes":["Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.","All retained body text is extracted, including navigation. Links are not fetched sources. Layout, scripts and graphical content are not represented."]}
```

### Retained API attempt outcome

```json
{
  "number": 3,
  "status": "processed",
  "response_id": "resp_0f0ca84175e66fd2016aede57ed34887d1a4c46a8bdaf5835b",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 10060,
    "output_tokens": 36,
    "total_tokens": 10096
  },
  "elapsed_seconds": 2.3432290280002235
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0f0ca84175e66fd2016aede57ed34887d1a4c46a8bdaf5835b",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 10060,
    "input_tokens_details": {
      "cache_write_tokens": 4349,
      "cached_tokens": 5708
    },
    "output_tokens": 36,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 10096
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_0f0ca84175e66fd2016aede580568487d18156dd32c3bcaefe",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"KW-MOI-RESIDENCE-FORM\",\"page\":1,\"max_lines\":120}",
  "call_id": "call_93ujKjYvAERw52e8nRR1dwKU",
  "name": "read_document"
}
```

## API call 4

[Full submitted request](api_calls/004.request.json) · [Retained provider response](api_calls/004.response.json)

### Request settings

```json
{
  "model": "gpt-6-astra",
  "parallel_tool_calls": false,
  "store": false,
  "include": [
    "reasoning.encrypted_content"
  ],
  "max_output_tokens": 16384
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 8; unchanged prefix from the preceding request: 6. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 7

**Model function request:**

```json
{
  "id": "fc_0f0ca84175e66fd2016aede580568487d18156dd32c3bcaefe",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"KW-MOI-RESIDENCE-FORM\",\"page\":1,\"max_lines\":120}",
  "call_id": "call_93ujKjYvAERw52e8nRR1dwKU",
  "name": "read_document"
}
```

#### Input item 8

**Tool result delivered to the model** — call ID `call_93ujKjYvAERw52e8nRR1dwKU`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"KW-MOI-RESIDENCE-FORM","title":"نموذج طلب — شؤون الإقامة","url":"https://www.moi.gov.kw/main/content/docs/residence/residence.pdf","media_type":"application/pdf","captured_at_utc":"2026-11-05T00:20:39.352148+00:00","sha256":"9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22","publication_date":null,"effective_from":null,"effective_until":null,"page_count":2,"page_line_counts":[289,109]},"page":1,"total_lines":289,"start_line":1,"end_line":120,"next_line":121,"lines":[{"line":1,"text":"دولة الكویت"},{"line":2,"text":"نموذج"},{"line":3,"text":"طلب"},{"line":4,"text":"وزارة الداخلیة"},{"line":5,"text":"الإدارة العامة لشؤون الإقامة"},{"line":6,"text":"الرقم المدني تاریخ المیلاد"},{"line":7,"text":"رقم المرجع"},{"line":8,"text":"الجنس مكان المیلاد"},{"line":9,"text":"الإسم الكامل"},{"line":10,"text":"Full Name"},{"line":11,"text":"رقم جواز السفر"},{"line":12,"text":"نوع الجواز"},{"line":13,"text":"تاریخ إصدار جواز السفر تاریخ إنتھاء الجواز"},{"line":14,"text":"الجنسیة"},{"line":15,"text":"المھنة العلاقة بالكفیل"},{"line":16,"text":"العائل- بیانات صاحب العمل"},{"line":17,"text":"الرقم المدني رقم المرجع / الشخصیة الإعتباریة"},{"line":18,"text":"الإسم – الجھة الحكومیة – الشركة"},{"line":19,"text":"الإیمیل"},{"line":20,"text":"الرقم الآلي للعنوان"},{"line":21,"text":"الجنسیة"},{"line":22,"text":"المھنة"},{"line":23,"text":"الراتب"},{"line":24,"text":"المحافظة"},{"line":25,"text":"المنطقة"},{"line":26,"text":"المبنى الھاتف"},{"line":27,"text":"إقرار وتعھد"},{"line":28,"text":"•"},{"line":29,"text":"•"},{"line":30,"text":"•"},{"line":31,"text":".................................."},{"line":32,"text":"................................."},{"line":33,"text":"Certificate precedents and decent health certificate prove to"},{"line":34,"text":"be free of precedents and improper health otherwise return"},{"line":35,"text":"him to his country at my expense."},{"line":36,"text":"•"},{"line":37,"text":"بیانات المتنازل"},{"line":38,"text":"الرقم"},{"line":39,"text":"المدني"},{"line":40,"text":"التوقیع"},{"line":41,"text":"والختم"},{"line":42,"text":"الإسم – الجھة الحكومیة – الشركة"},{"line":43,"text":"..................... : موظف الإستقبال............................."},{"line":44,"text":".......................................................... : التوقیع"},{"line":45,"text":"..."},{"line":46,"text":"الختم"},{"line":47,"text":": ..............................................................."},{"line":48,"text":": الملاحظات"},{"line":49,"text":"بیانات القادم / المقیم"},{"line":50,"text":"Declaration and Undertaking"},{"line":51,"text":"Data declared in this application is correct and that I abide"},{"line":52,"text":"by the policies and provisions of the law .a"},{"line":53,"text":"assume full responsibility for the employee during his stay"},{"line":54,"text":"and will return him to his home country on my own"},{"line":55,"text":"upon expiration or termination of his residency"},{"line":56,"text":"on the back of the entry visa form .a"},{"line":57,"text":"إسم وتوقیع مقدم الطلب                     ختم صاحب العمل"},{"line":58,"text":"•"},{"line":59,"text":"• •"},{"line":60,"text":"................................."},{"line":61,"text":"................................."},{"line":62,"text":"الشارع"},{"line":63,"text":"القطعة"},{"line":64,"text":"المھنة"},{"line":65,"text":"سمة"},{"line":66,"text":"دخول"},{"line":67,"text":"إقامة إذن"},{"line":68,"text":"غیاب"},{"line":69,"text":"إن البیانات المدرجة بھذا الطلب صحیحة وألتزم بتنفیذ ما جاء"},{"line":70,"text":"أعیده إلى بلده الأصلي على نفقتي الخاصة عند إنتھاء / إنھاء"},{"line":71,"text":". إقامتھ"},{"line":72,"text":"أنھ غیر مطلوب وخال من السوابق وإذا ثبت بعد دخولھ غیر"},{"line":73,"text":"ذلك أو ثبت بأنھ غیرلائق صحیاً, ألتزم بإعادتھ على نفقتي"},{"line":74,"text":".الخاصة إلى بلده"},{"line":75,"text":"أن ألتزم بقانون إقامة الأجانب واللوائح التنفیذیة لھ والتعلیمات"},{"line":76,"text":".الصادرة المبینة خلف سمة الدخول"},{"line":77,"text":"•"},{"line":78,"text":"•"},{"line":79,"text":"•To abide by the residency laws and regulations mentioned!"},{"line":80,"text":".بأحكام القانون"},{"line":81,"text":"أتعھد بأنھ یعمل لدي ومسؤول عنھ أثناء مدة إقامتھ وأتعھد بأن   expense. .a"},{"line":82,"text":"."},{"line":83,"text":"I"},{"line":84,"text":"The employee has a clean criminal record with no  violations"},{"line":85,"text":"against him and is in good health , I shall  return him to his"},{"line":86,"text":"home country at my own expense if the above is discovered"},{"line":87,"text":"not to be true . a a"},{"line":88,"text":"• •"},{"line":89,"text":"• •"},{"line":90,"text":"•"},{"line":91,"text":"•"},{"line":92,"text":"Signature of Applicant           Employer Seal"},{"line":93,"text":"ةديدج تانايب ةعابطل لوقحلا حسمل طغضإ"},{"line":94,"text":"--- - هظفاحملا مسا رتخإ---"},{"line":95,"text":"--نلا رتخإ -وع ---"},{"line":96,"text":"--نلا رتخإ -وع ---"},{"line":97,"text":"--نلا رتخإ -وع ---"},{"line":98,"text":"--جإلا عون رتخإ -راء ---"},{"line":99,"text":"---  رتخإ---"},{"line":100,"text":"--- - ةقالعلا لخدأ /رتخإ---"},{"line":101,"text":"---يسنجلا لخدأ /رتخإ ة ---"},{"line":102,"text":"---يسنجلا لخدأ /رتخإ ة ---"},{"line":103,"text":"---فاحملا رتخإ ظة ---"},{"line":104,"text":"--- - ةقطنملا لخدأ / رتخإ---"},{"line":105,"text":"All PDF widgets in stored page order; values are defaults, not applicant data. Widget keys are page:number, not field names (names may repeat)."},{"line":106,"text":"{\"widget_key\": \"1:1\", \"field_name\": \"Button4\", \"field_type\": \"Button\", \"field_value\": \"\", \"field_flags\": 65536, \"rect\": [19.396900177001953, 0.0, 130.6699981689453,"},{"line":107,"text":"159.41900634765625], \"choice_values\": null, \"button_states\": null}"},{"line":108,"text":"{\"widget_key\": \"1:2\", \"field_name\": \"Clear\", \"field_type\": \"Button\", \"field_value\": \"\", \"field_flags\": 268500992, \"rect\": [152.41900634765625, 4.54595947265625, 456.2380065917969,"},{"line":109,"text":"24.54595947265625], \"choice_values\": null, \"button_states\": null}"},{"line":110,"text":"{\"widget_key\": \"1:3\", \"field_name\": \"--- اختار اسم المحافظه ---\", \"field_type\": \"ComboBox\", \"field_value\": \"--- إختر اسم المحافظه ---\", \"field_flags\": 272760832, \"rect\":"},{"line":111,"text":"[153.89100646972656, 27.64398193359375, 394.21600341796875, 47.22601318359375], \"choice_values\": [\"--- إختر اسم المحافظه ---\", \"العاصمة\", \"حولي\", \"الفروانية\", \"مبارك الكبير\","},{"line":112,"text":"\"الأحمدي\", \"الجهراء\"], \"button_states\": null}"},{"line":113,"text":"{\"widget_key\": \"1:4\", \"field_name\": \"Button41111\", \"field_type\": \"Button\", \"field_value\": \"\", \"field_flags\": 65537, \"rect\": [198.48899841308594, 45.9639892578125,"},{"line":114,"text":"228.24400329589844, 76.93096923828125], \"choice_values\": null, \"button_states\": null}"},{"line":115,"text":"{\"widget_key\": \"1:5\", \"field_name\": \"Button411\", \"field_type\": \"Button\", \"field_value\": \"\", \"field_flags\": 65537, \"rect\": [279.3890075683594, 45.34600830078125, 309.1449890136719,"},{"line":116,"text":"76.31298828125], \"choice_values\": null, \"button_states\": null}"},{"line":117,"text":"{\"widget_key\": \"1:6\", \"field_name\": \"Group1\", \"field_type\": \"RadioButton\", \"field_value\": \"Off\", \"field_flags\": 49152, \"rect\": [164.35499572753906, 52.18798828125,"},{"line":118,"text":"182.35499572753906, 70.04595947265625], \"choice_values\": [\"\", \"\", \"\"], \"button_states\": {\"normal\": [\"2\", \"Off\"], \"down\": [\"2\", \"Off\"]}}"},{"line":119,"text":"{\"widget_key\": \"1:7\", \"field_name\": \"Group1\", \"field_type\": \"RadioButton\", \"field_value\": \"Off\", \"field_flags\": 49152, \"rect\": [245.6739959716797, 52.18798828125,"},{"line":120,"text":"263.67401123046875, 70.04595947265625], \"choice_values\": [\"\", \"\", \"\"], \"button_states\": {\"normal\": [\"1\", \"Off\"], \"down\": [\"1\", \"Off\"]}}"}],"extraction_method":"complete_pdf_text_and_widgets","human_review_pending":true,"coverage_notes":["Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text."]}
```

### Retained API attempt outcome

```json
{
  "number": 4,
  "status": "processed",
  "response_id": "resp_0f0ca84175e66fd2016aede581370487d1a9b2262cd75636a9",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 12645,
    "output_tokens": 41,
    "total_tokens": 12686
  },
  "elapsed_seconds": 2.8117480119999527
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0f0ca84175e66fd2016aede581370487d1a9b2262cd75636a9",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 12645,
    "input_tokens_details": {
      "cache_write_tokens": 2585,
      "cached_tokens": 10057
    },
    "output_tokens": 41,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 12686
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_0f0ca84175e66fd2016aede583115087d1872479ea263f22ea",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"KW-MOI-RESIDENCE-FORM\",\"page\":1,\"start_line\":121,\"max_lines\":120}",
  "call_id": "call_LX0ybUi1V3cH2qQIowvBoUVP",
  "name": "read_document"
}
```

## API call 5

[Full submitted request](api_calls/005.request.json) · [Retained provider response](api_calls/005.response.json)

### Request settings

```json
{
  "model": "gpt-6-astra",
  "parallel_tool_calls": false,
  "store": false,
  "include": [
    "reasoning.encrypted_content"
  ],
  "max_output_tokens": 16384
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 10; unchanged prefix from the preceding request: 8. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 9

**Model function request:**

```json
{
  "id": "fc_0f0ca84175e66fd2016aede583115087d1872479ea263f22ea",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"KW-MOI-RESIDENCE-FORM\",\"page\":1,\"start_line\":121,\"max_lines\":120}",
  "call_id": "call_LX0ybUi1V3cH2qQIowvBoUVP",
  "name": "read_document"
}
```

#### Input item 10

**Tool result delivered to the model** — call ID `call_LX0ybUi1V3cH2qQIowvBoUVP`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"KW-MOI-RESIDENCE-FORM","title":"نموذج طلب — شؤون الإقامة","url":"https://www.moi.gov.kw/main/content/docs/residence/residence.pdf","media_type":"application/pdf","captured_at_utc":"2026-11-05T00:20:39.352148+00:00","sha256":"9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22","publication_date":null,"effective_from":null,"effective_until":null,"page_count":2,"page_line_counts":[289,109]},"page":1,"total_lines":289,"start_line":121,"end_line":240,"next_line":241,"lines":[{"line":121,"text":"{\"widget_key\": \"1:8\", \"field_name\": \"Group1\", \"field_type\": \"RadioButton\", \"field_value\": \"Off\", \"field_flags\": 49152, \"rect\": [327.572998046875, 52.10101318359375,"},{"line":122,"text":"345.572998046875, 70.10101318359375], \"choice_values\": [\"\", \"\", \"\"], \"button_states\": {\"normal\": [\"0\", \"Off\"], \"down\": [\"0\", \"Off\"]}}"},{"line":123,"text":"{\"widget_key\": \"1:9\", \"field_name\": \"Button4111\", \"field_type\": \"Button\", \"field_value\": \"\", \"field_flags\": 65537, \"rect\": [360.9070129394531, 46.58099365234375, 390.6619873046875,"},{"line":124,"text":"77.5479736328125], \"choice_values\": null, \"button_states\": null}"},{"line":125,"text":"{\"widget_key\": \"1:10\", \"field_name\": \"11234\", \"field_type\": \"Button\", \"field_value\": \"\", \"field_flags\": 65536, \"rect\": [409.6940002441406, 55.844970703125, 439.45001220703125,"},{"line":126,"text":"86.81097412109375], \"choice_values\": null, \"button_states\": null}"},{"line":127,"text":"{\"widget_key\": \"1:11\", \"field_name\": \"EntrType\", \"field_type\": \"ComboBox\", \"field_value\": \"  --- إختر النوع ---\", \"field_flags\": 272760832, \"rect\": [316.42999267578125,"},{"line":128,"text":"75.7760009765625, 394.0780029296875, 94.52398681640625], \"choice_values\": [\"  --- إختر النوع ---\", \" عمالة منزلية\", \" عمل أهلي\", \" عمل بالحكومة\", \" إلتحاق بعائل\", \" للعلاج\", \""},{"line":129,"text":"للدراسة\", \" للسياحة\", \" للمرور\", \" زيارة عائلية\", \" زيارة تجارية\", \" زياره حكومية\", \" زيارة لعقود حكومية\", \" زيارة لسفارة\", \" سمة عودة\", \" سمة عودة عدة سفرات\", \" عودة عدة سفرات"},{"line":130,"text":"لسائق\", \" نشاط تجاري\", \" سائقي مركبات نقل\"], \"button_states\": null}"},{"line":131,"text":"{\"widget_key\": \"1:12\", \"field_name\": \"restype\", \"field_type\": \"ComboBox\", \"field_value\": \"  --- إختر النوع ---\", \"field_flags\": 272760832, \"rect\": [235.56900024414062,"},{"line":132,"text":"75.8079833984375, 313.7829895019531, 94.5169677734375], \"choice_values\": [\"  --- إختر النوع ---\", \" 1 إشعار مغادرة\", \" 14 مؤقتة\", \" 17 حكومة\", \" 18 عمل أهلي\", \" 19 شريك\", \" 20"},{"line":133,"text":"عمالة منزلية\", \" 22 إلتحاق بعائل\", \" 23 دراسة\", \" 24 كفيل نفسه\"], \"button_states\": null}"},{"line":134,"text":"{\"widget_key\": \"1:13\", \"field_name\": \"Absance\", \"field_type\": \"ComboBox\", \"field_value\": \"  --- إختر النوع ---\", \"field_flags\": 272760832, \"rect\": [154.16000366210938,"},{"line":135,"text":"75.77996826171875, 232.70199584960938, 94.48895263671875], \"choice_values\": [\"  --- إختر النوع ---\", \" للدراسة\", \" للعلاج\", \" مرافق رب عمل\", \" حالات أخرى\"], \"button_states\": null}"},{"line":136,"text":"{\"widget_key\": \"1:14\", \"field_name\": \"Dropdown1\", \"field_type\": \"ComboBox\", \"field_value\": \"  --- إختر نوع الإجراء ---\", \"field_flags\": 273285120, \"rect\": [154.09300231933594,"},{"line":137,"text":"96.8079833984375, 394.1780090332031, 115.18896484375], \"choice_values\": [\"  --- إختر نوع الإجراء ---\", \"إصدار\", \"إضافة\", \"إلغاء\", \"تجديد\", \"تعديل بيانات\", \"حذف\", \"نقل كفالة\", \"نقل"},{"line":138,"text":"معلومات\"], \"button_states\": null}"},{"line":139,"text":"{\"widget_key\": \"1:15\", \"field_name\": \"Button4\", \"field_type\": \"Button\", \"field_value\": \"\", \"field_flags\": 65536, \"rect\": [20.291000366210938, 139.41900634765625,"},{"line":140,"text":"131.56399536132812, 298.8380126953125], \"choice_values\": null, \"button_states\": null}"},{"line":141,"text":"{\"widget_key\": \"1:16\", \"field_name\": \"Button412\", \"field_type\": \"Button\", \"field_value\": \"\", \"field_flags\": 65536, \"rect\": [262.7149963378906, 140.45001220703125,"},{"line":142,"text":"373.9880065917969, 159.06597900390625], \"choice_values\": null, \"button_states\": null}"},{"line":143,"text":"{\"widget_key\": \"1:17\", \"field_name\": \"CID\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 12582912, \"rect\": [285.8330078125, 163.35595703125, 456.4840087890625,"},{"line":144,"text":"181.72796630859375], \"choice_values\": null, \"button_states\": null}"},{"line":145,"text":"{\"widget_key\": \"1:18\", \"field_name\": \"DOB\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 4194304, \"rect\": [134.0019989013672, 163.35595703125, 220.58200073242188,"},{"line":146,"text":"181.71600341796875], \"choice_values\": null, \"button_states\": null}"},{"line":147,"text":"{\"widget_key\": \"1:19\", \"field_name\": \"Ref\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 12582912, \"rect\": [379.114990234375, 183.843994140625, 456.5820007324219,"},{"line":148,"text":"201.60498046875], \"choice_values\": null, \"button_states\": null}"},{"line":149,"text":"{\"widget_key\": \"1:20\", \"field_name\": \"Sex1\", \"field_type\": \"ComboBox\", \"field_value\": \"--- إختر ---\", \"field_flags\": 272760832, \"rect\": [285.8179931640625, 183.68701171875,"},{"line":150,"text":"341.093994140625, 201.447998046875], \"choice_values\": [\"--- إختر ---\", \"ذكر\", \"أنثى\"], \"button_states\": null}"},{"line":151,"text":"{\"widget_key\": \"1:21\", \"field_name\": \"Place\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 272629760, \"rect\": [134.0590057373047, 183.677978515625, 220.61500549316406,"},{"line":152,"text":"201.46600341796875], \"choice_values\": null, \"button_states\": null}"},{"line":153,"text":"{\"widget_key\": \"1:22\", \"field_name\": \"Arabic name\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 272629760, \"rect\": [133.8939971923828, 203.54498291015625,"},{"line":154,"text":"456.50201416015625, 221.98297119140625], \"choice_values\": null, \"button_states\": null}"},{"line":155,"text":"{\"widget_key\": \"1:23\", \"field_name\": \"Full Name\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 4194304, \"rect\": [220.41700744628906, 224.1319580078125, 570.468994140625,"},{"line":156,"text":"242.48199462890625], \"choice_values\": null, \"button_states\": null}"},{"line":157,"text":"{\"widget_key\": \"1:24\", \"field_name\": \"Pass No\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [333.61199951171875, 244.072998046875, 456.5459899902344,"},{"line":158,"text":"260.85198974609375], \"choice_values\": null, \"button_states\": null}"},{"line":159,"text":"{\"widget_key\": \"1:25\", \"field_name\": \"Pass Type\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 272629760, \"rect\": [134.07200622558594, 244.0780029296875,"},{"line":160,"text":"284.15899658203125, 261.29296875], \"choice_values\": null, \"button_states\": null}"},{"line":161,"text":"{\"widget_key\": \"1:26\", \"field_name\": \"Issue date\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [378.3599853515625, 262.8189697265625, 456.39300537109375,"},{"line":162,"text":"281.2130126953125], \"choice_values\": null, \"button_states\": null}"},{"line":163,"text":"{\"widget_key\": \"1:27\", \"field_name\": \"Exp date\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [134.0070037841797, 263.45599365234375, 283.9849853515625,"},{"line":164,"text":"281.761962890625], \"choice_values\": null, \"button_states\": null}"},{"line":165,"text":"{\"widget_key\": \"1:28\", \"field_name\": \"Occupation1\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [134.50999450683594, 283.74700927734375,"},{"line":166,"text":"228.76400756835938, 300.8380126953125], \"choice_values\": null, \"button_states\": null}"},{"line":167,"text":"{\"widget_key\": \"1:29\", \"field_name\": \"Relation\", \"field_type\": \"ComboBox\", \"field_value\": \"--- إختر/ أدخل العلاقة ---\", \"field_flags\": 273547264, \"rect\": [257.0190124511719,"},{"line":168,"text":"283.41900634765625, 363.27398681640625, 300.80096435546875], \"choice_values\": [\"--- إختر/ أدخل العلاقة ---\", \"إبن إبن إخت الزوجة - 229\", \"إبن إبن الأخ - 201\", \"إبن إبن الإخت -"},{"line":169,"text":"165\", \"إبن إبن العم - 239\", \"إبن إبنة أخ الزوجة - 238\", \"إبن إبنة الإخت - 133\", \"إبن إبنة الإخت - 226\", \"إبن إبنة الخالة - 247\", \"إبن أخ الزوجة - 141\", \"إبن إخت الزوج - 175\", \"إبن"},{"line":170,"text":"إخت الزوجة - 139\", \"إبن الأخ - 107\", \"إبن الأخ من الأم - 217\", \"إبن الأخت - 109\", \"إبن الإخت من الأم - 210\", \"إبن الخال - 111\", \"إبن الخالة - 129\", \"إبن الزوج - 168\", \"إبن الزوجة -"},{"line":171,"text":"136\", \"إبن الزوجة الثانية - 203\", \"إبن العم - 116\", \"إبن العمة - 118\", \"إبن بنت أخ الوالد - 219\", \"إبن بنت أخ الوالدة - 223\", \"إبن بنت إخت الزوجة - 177\", \"إبن بنت الأخ - 172\", \"إبن"},{"line":172,"text":"بنت الزوجة - 237\", \"إبن خال الزوجة - 204\", \"إبن خالة الزوجة - 143\", \"إبن زوج إخت الزوجة - 191\", \"إبن زوج إخت الزوجة - 195\", \"إبن شقيق الزوج - 225\", \"إبنة إبن الأخ - 180\", \"إبنة"},{"line":173,"text":"إبنة أخ الزوجة - 242\", \"إبنة إبنة الإخت - 158\", \"إبنة إبنة الزوج - 213\", \"إبنة إبنة عم الزوجة - 207\", \"إبنة أخ الزوجة - 142\", \"إبنة إخت الزوجة - 140\", \"إبنة الأخ - 108\", \"إبنة"},{"line":174,"text":"الأخت - 110\", \"إبنة الحفيد - 215\", \"إبنة الخال - 112\", \"إبنة الخالة - 130\", \"إبنة الزوج - 214\", \"إبنة الزوجة - 150\", \"إبنة العم - 117\", \"إبنة العمة - 119\", \"إبنة خال الزوجة - 206\","},{"line":175,"text":"\"إبنة خالة الزوجة - 144\", \"إبنة زوج الإخت - 230\", \"إبنة شقيق الزوج - 224\", \"أخ الزوجة من الأم - 167\", \"أخ زوج الإخت - 193\", \"إخت الزوجة من الأم - 179\", \"أرملة الأب - 121\", \"الإبن -"},{"line":176,"text":"102\", \"الإبنة - 103\", \"الأخ (الشقيق) - 3\", \"الأخ (شقيق من الأم) - 6\", \"الأخ(شقيق من الأب) - 8\", \"الإخت (الشقيقة) - 4\", \"الإخت (شقيقة من الأم) - 7\", \"الإخت(شقيقة من الأب) - 9\","},{"line":177,"text":"\"الجد - 104\", \"الجدة - 105\", \"الحفيد - 106\", \"الخال - 10\", \"الخالة - 12\", \"الخالة من الأم - 186\", \"الزوج - 101\", \"الزوجة - 100\", \"الزوجة الثانية - 202\", \"العم - 11\", \"العمة - 13\","},{"line":178,"text":"\"الوالد (الأب) - 1\", \"الوالدة (الأم) - 2\", \"أم الزوج - 148\", \"أم زوج الإبنة - 194\", \"أم زوجة الإبن - 154\", \"بنت إبن إخت الزوجة - 228\", \"بنت إبن الإخت - 218\", \"بنت إبن العم - 241\","},{"line":179,"text":"\"بنت إبنة الأخ - 232\", \"بنت إخت الزوج - 208\", \"بنت الأخ من الأم - 178\", \"بنت الإخت من الأم - 197\", \"بنت الزوج - 155\", \"بنت بنت إخت الزوجة - 235\", \"بنت بنت الخال - 199\", \"بنت بنت"},{"line":180,"text":"العم - 188\", \"بنت بنت العمة - 209\", \"بنت بنت خالة الزوجة - 211\", \"بنت خالة الزوج - 216\", \"بنت زوجة الأخ - 200\", \"بنت عم الزوجة - 189\", \"بنت عمة الزوجة - 184\", \"جد الزوجة - 169\","},{"line":181,"text":"\"جدة الزوجة - 174\", \"حفيد الزوجة - 181\", \"حفيدة الزوجة - 153\", \"خال الزوجة - 134\", \"خالة الزوج - 231\", \"خالة الزوجة - 135\", \"رجل دين - 249\", \"زوج إبن إخت الزوجة - 205\", \"زوج إبن"},{"line":182,"text":"الخالة - 176\", \"زوج إبنة أخ الزوجة - 240\", \"زوج إبنة الإخت - 132\", \"زوج إبنة الخال - 163\", \"زوج إبنة الخالة - 171\", \"زوج إبنة الزوجة - 244\", \"زوج إبنة العم - 161\", \"زوج إخت الزوج -"},{"line":183,"text":"212\", \"زوج إخت الزوجة - 131\", \"زوج الإبنة - 113\", \"زوج الأخت - 14\", \"زوج الإخت من الأم - 182\", \"زوج الأم - 115\", \"زوج الخالة - 234\", \"زوج أم الزوجة - 233\", \"زوج بنت أخ الوالد -"},{"line":184,"text":"221\", \"زوج بنت أخ الوالدة - 222\", \"زوج بنت إخت الزوجة - 236\", \"زوج بنت الأخ - 173\", \"زوج بنت الإخت من الأم - 196\", \"زوجة إبن إخت الزوجة - 227\", \"زوجة إبن أخو الزوجة - 248\", \"زوجة"},{"line":185,"text":"إبن الأخ - 164\", \"زوجة إبن الإخت - 157\", \"زوجة إبن الخال - 162\", \"زوجة إبن الزوج - 187\", \"زوجة إبن الزوجة - 185\", \"زوجة إبن العم - 160\", \"زوجة أخ الزوج - 190\", \"زوجة أخ الزوجة -"},{"line":186,"text":"159\", \"زوجة الأب - 120\", \"زوجة الإبن - 114\", \"زوجة الأخ - 128\", \"زوجة الأخ من الأم - 183\", \"زوجة الأخ من الأم - 192\", \"زوجة الخال - 137\", \"زوجة العم - 156\", \"زوجة الوالد - 145\","},{"line":187,"text":"\"زوجة شقيق الزوج - 220\", \"زوجة عم الزوجة - 245\", \"زوجة والد الزوجة - 166\", \"شقيق الزوج - 152\", \"شقيق الزوجة - 124\", \"شقيقة الزوج - 151\", \"شقيقة الزوجة - 125\", \"صديق - 122\", \"عامل"},{"line":188,"text":"منزلي - 138\", \"عم الزوجة - 246\", \"عمة الزوج - 170\", \"عمة الزوجة - 243\", \"غير محددة - 123\", \"والد الزوج - 149\", \"والد الزوجة - 126\", \"والد زوجة الأخ - 198\", \"والد زوجة الوالد -"},{"line":189,"text":"147\", \"والدة الزوجة - 127\", \"والدة زوجة الوالد - 146\", \"ولي الأمر - 5\"], \"button_states\": null}"},{"line":190,"text":"{\"widget_key\": \"1:30\", \"field_name\": \"Button4123\", \"field_type\": \"Button\", \"field_value\": \"\", \"field_flags\": 65536, \"rect\": [256.5400085449219, 304.10400390625, 367.81298828125,"},{"line":191,"text":"322.718994140625], \"choice_values\": null, \"button_states\": null}"},{"line":192,"text":"{\"widget_key\": \"1:31\", \"field_name\": \"Nationality\", \"field_type\": \"ComboBox\", \"field_value\": \" --- إختر/ أدخل الجنسية ---\", \"field_flags\": 273547264, \"rect\": [415.87701416015625,"},{"line":193,"text":"283.29998779296875, 522.197021484375, 300.886962890625], \"choice_values\": [\" --- إختر/ أدخل الجنسية ---\", \" الأرجنتين - 105\", \"أثيوبيا - 192\", \"أذربيجان - 204\", \"أرتيريا - 68\","},{"line":194,"text":"\"أرمينيا - 196\", \"أسبانيا - 87\", \"إستراليا - 173\", \"إستونيا - 208\", \"أفريقيا الوسطى - 29\", \"أفغانستان - 144\", \"الأراضي الجنوبية الفرنسية-293\", \"الأردن - 6\", \"الأكوادور - 112\","},{"line":195,"text":"\"ألبانيا - 94\", \"البرازيل - 109\", \"البرتغال - 84\", \"البوسنة والهرسك - 202\", \"الجزائر - 15\", \"الجزر الأمريكية الصغيرة النائية-288\", \"الدانمارك - 72\", \"الدومينيكان - 137\", \"السلفادور"},{"line":196,"text":"- 131\", \"السنغال - 51\", \"السودان - 12\", \"السويد - 89\", \"الشيشان - 229\", \"الصحراء الأسبانية - 58\", \"الصومال - 3\", \"الصين الشعبية - 156\", \"العراق - 8\", \"الفاتيكان - 93\", \"الفليبين -"},{"line":197,"text":"165\", \"الكاميرون - 28\", \"الكونغو الديمقراطية - 67\", \"ألمانيا - 90\", \"المغرب - 16\", \"المكسيك - 138\", \"المملكة المتحدة - 88\", \"النرويج - 83\", \"النمسا - 91\", \"النيبال - 163\", \"النيجر"},{"line":198,"text":"- 47\", \"الهند - 152\", \"الولايات الماكرونية المتحدة-254\", \"الولايات المتحدة - 143\", \"اليابان - 155\", \"اليمن - 23\", \"اليونان - 92\", \"أندورا - 69\", \"إندونيسيا - 153\", \"أنغولا - 25\","},{"line":199,"text":"\"أورغواي - 120\", \"أوغندا - 60\", \"أوكرانيا - 197\", \"إيران - 154\", \"إيرلندا - 76\", \"أيسلاندا - 77\", \"إيطاليا - 78\", \"بارغواي - 117 \", \"باكستان - 164\", \"بلجيكا - 70\", \"بلغاريا - 95\","},{"line":200,"text":"\"بنجلاديش - 145\", \"بنما - 122\", \"بنين - 30\", \"بوتان - 146\", \"بوتسوانا - 26\", \"بورتوريكو - 140\", \"بوركينا فاصو - 63\", \"بوروندي - 27\", \"بوروني - 147\", \"بولندا - 97\", \"بوليفيا - 108\","},{"line":201,"text":"\"بيتكيرن - 267\", \"بيرو - 118\", \"تايلاند - 170\", \"تايوان - 169\", \"تركيا - 171\", \"ترينداد وتوباغو - 119\", \"تشاد - 56\", \"تشيلي - 110\", \"تنزانيا - 55\", \"توجو - 59\", \"توكيلاو - 270\","},{"line":202,"text":"\"تونس - 14\", \"جامايكا - 136\", \"جزر الأروبا - 106\", \"جزر الأنتيل الهولندية - 290\", \"جزر الباهاما - 125\", \"جزر العاج - 193\", \"جزر الكاج فردس - 38\", \"جزر المارشال - 256\", \"جزر"},{"line":203,"text":"المالديف - 160\", \"جزر باربادوس  - 107\", \"جزر بيرمودا - 127\", \"جزر تيمور - 166\", \"جزر سيشيل - 52\", \"جزر فالكلاند - 113\", \"جزر فيرجن الأمريكية - 272\", \"جزر فيرجن البريطانية 271\","},{"line":204,"text":"\"جزر كوراكاو - 121\", \"جزر كوك - 174\", \"جزر مارتينيك - 124\", \"جزر ماريانا الشمالية - 280\", \"جزر موريشيوس - 44\", \"جزيرة الآند - 291\", \"جزيرة بوفية - 285\", \"جزيرة كريسميس - 284\","},{"line":205,"text":"\"جزيرة مان - 277\", \"جمهورية القمر المتحدة - 65\", \"جمهورية الكونغو - 258\", \"جمهورية بالو - 341\", \"جمهورية جزر الرأس الأخضر-236\", \"جمهورية جزر مارشال - 244\", \"جمهورية شمال قبرص"},{"line":206,"text":"التركية - 259\", \"جمهورية كيريباتي - 245\", \"جمهورية ناورو - 345\", \"جمهورية هنغاريا - 104\", \"جنوب أفريقيا - 57\", \"جواز السلطة الفلسطينية - 251\", \"جورجيا - 213\", \"جورجيا الجنوبية وجزر"},{"line":207,"text":"ساندويتش-289\", \"جيبوتي - 22\", \"جيرسي - 278\", \"داغستان - 227\", \"داهومي - 225\", \"دولة ليبيا - 13\", \"دومينيكا - 294\", \"رواندا - 50\", \"روسيا - 183\", \"روسيا البيضاء - 102 \", \"رومانيا -"},{"line":208,"text":"98\", \"رينيون - 268\", \"ريونيون - 268\", \"زامبيا - 62\", \"زاميبيا - 64\", \"زائير - 61\", \"زيمبابوي - 49\", \"ساحل العاج - 36\", \"ساموا - 252\", \"سان بيار وميكولون - 266\", \"سان مارينو - 85\","},{"line":209,"text":"\"سانت بارتليمي - 287\", \"سانت فنسنت وجزر غرينادين-335\", \"سانت كريستوفر ونيفنز - 217\", \"سانت لوسيا - 126\", \"سانت مارتن الفرنسية - 279\", \"سانت هيلانا - 141\", \"ساوتومي وبرنسيب - 346\","},{"line":210,"text":"\"سفالبارد وجان مايان - 269\", \"سلطنة بروناي دار السلام - 342\", \"سلوفاكيا - 201\", \"سلوفينيا - 198\", \"سنغافوره - 168\", \"سوازيلاند - 54\", \"سوريا - 10\", \"سورينام - 142\", \"سويسرا - 86\","},{"line":211,"text":"\"سيراليون - 53\", \"سيكيم - 167\", \"سيلان - سيريلانكا - 149\", \"صربيا - 232\", \"طاجيكستان - 210\", \"عفار وعيسى - 24\", \"غابون - 32\", \"غامبيا - 185\", \"غانا - 33\", \"غرب ساموا - 176\","},{"line":212,"text":"\"غرينادا - 115\", \"غرينلاند - 275\", \"غواتيمالا - 133\", \"غواديلوب - 132\", \"غوام - 274\", \"غويانا - 116\", \"غيانا الفرنسية - 114\", \"غينيا - 34\", \"غينيا الإستوائية - 66\", \"غينيا الجديدة"},{"line":213,"text":"- 239\", \"غينيا بيساو - 35\", \"فانواتو - 228\", \"فرنسا - 74\", \"فلسطين - 4\", \"فلسطيني/العراق - 188\", \"فلسطيني/اليمن - 191\", \"فلسطيني/سوريا - 189\", \"فلسطيني/لبنان - 190\", \"فلسطيني/مصر -"},{"line":214,"text":"187\", \"فنزويلا - 123\", \"فنلندا - 73\", \"فورموزا - 150\", \"فيتنام - 172\", \"فيجي - 177\", \"فينسنت - 230\", \"قبرص - 71\", \"قيرغيزستان - 207\", \"كازاخستان - 206\", \"كرواتيا - 100\", \"كمبوديا -"},{"line":215,"text":"148\", \"كندا - 128\", \"كوبا - 130\", \"كوريا - 20\", \"كوريا الديمقراطية - 231\", \"كوستاريكا - 129\", \"كوسوفو - 247\", \"كولومبيا - 111\", \"كينيا - 37\", \"لاتفيا - 101\", \"لاوس - 158\", \"لبنان -"},{"line":216,"text":"11\", \"لتوانيا - 99\", \"لوكسمبرغ - 79\", \"ليبيريا - 39\", \"ليختنشتاين - 182\", \"ليسوتو - 40\", \"ليكتنزتايس - 80 \", \"مالاوي - 42\", \"مالطا - 81\", \"مالي - 43\", \"ماليزيا - 161\", \"مدغشقر -"},{"line":217,"text":"41\", \"مصر - 7\", \"مقدونيا - 199\", \"مكاو - 159\", \"منغوليا - 162\", \"موريتانيا - 5\", \"موزامبيق - 45\", \"مولدوفا - 209\", \"موناكو - 82\", \"مونتسيرات - 292\", \"مونتينيغرو - 260\", \"ميانمار -"},{"line":218,"text":"179\", \"ناميبيا - 46\", \"نايو - 264\", \"نيجيريا - 48\", \"نيكاراغوا - 139\", \"نيوزيلاندا - 175\", \"نيوكاليدونيا - 263\", \"هاييتي - 134\", \"هندوراس - 135\", \"هوت ريفر - 255\", \"هولندا - 75\","},{"line":219,"text":"\"هونج كونج - 151\", \"يوغسلافيا - 96\"], \"button_states\": null}"},{"line":220,"text":"{\"widget_key\": \"1:32\", \"field_name\": \"CID-2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 4194304, \"rect\": [286.1520080566406, 324.41998291015625, 522.3560180664062,"},{"line":221,"text":"339.68096923828125], \"choice_values\": null, \"button_states\": null}"},{"line":222,"text":"{\"widget_key\": \"1:33\", \"field_name\": \"Ref-2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 12582912, \"rect\": [19.09819984436035, 324.427001953125, 135.2469940185547,"},{"line":223,"text":"339.7979736328125], \"choice_values\": null, \"button_states\": null}"},{"line":224,"text":"{\"widget_key\": \"1:34\", \"field_name\": \"Comp Name\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 272629760, \"rect\": [19.114200592041016, 341.9079895019531,"},{"line":225,"text":"411.7659912109375, 357.093994140625], \"choice_values\": null, \"button_states\": null}"},{"line":226,"text":"{\"widget_key\": \"1:35\", \"field_name\": \"Email\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 4194304, \"rect\": [285.8080139160156, 359.13397216796875, 522.10498046875,"},{"line":227,"text":"375.3609924316406], \"choice_values\": null, \"button_states\": null}"},{"line":228,"text":"{\"widget_key\": \"1:36\", \"field_name\": \"CID-building\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [19.13409996032715, 359.02099609375, 177.91000366210938,"},{"line":229,"text":"374.79998779296875], \"choice_values\": null, \"button_states\": null}"},{"line":230,"text":"{\"widget_key\": \"1:37\", \"field_name\": \"Nationality 1\", \"field_type\": \"ComboBox\", \"field_value\": \" --- إختر/ أدخل الجنسية ---\", \"field_flags\": 273547264, \"rect\": [413.82598876953125,"},{"line":231,"text":"377.1999816894531, 522.14697265625, 392.93499755859375], \"choice_values\": [\" --- إختر/ أدخل الجنسية ---\", \" الأرجنتين - 105\", \"أثيوبيا - 192\", \"أذربيجان - 204\", \"أرتيريا - 68\","},{"line":232,"text":"\"أرمينيا - 196\", \"أسبانيا - 87\", \"إستراليا - 173\", \"إستونيا - 208\", \"أفريقيا الوسطى - 29\", \"أفغانستان - 144\", \"الأراضي الجنوبية الفرنسية-293\", \"الأردن - 6\", \"الأكوادور - 112\","},{"line":233,"text":"\"الإمارات العربية المتحدة - 21\", \"ألبانيا - 94\", \"البحرين - 17\", \"البرازيل - 109\", \"البرتغال - 84\", \"البوسنة والهرسك - 202\", \"الجزائر - 15\", \"الجزر الأمريكية الصغيرة النائية-288\","},{"line":234,"text":"\"الدانمارك - 72\", \"الدومينيكان - 137\", \"السلفادور - 131\", \"السنغال - 51\", \"السودان - 12\", \"السويد - 89\", \"الشيشان - 229\", \"الصحراء الأسبانية - 58\", \"الصومال - 3\", \"الصين الشعبية -"},{"line":235,"text":"156\", \"العراق - 8\", \"الفاتيكان - 93\", \"الفليبين - 165\", \"الكاميرون - 28\", \"الكونغو الديمقراطية - 67\", \"الكويت - 1\", \"ألمانيا - 90\", \"المغرب - 16\", \"المكسيك - 138\", \"المملكة العربية"},{"line":236,"text":"السعودية - 9\", \"المملكة المتحدة - 88\", \"النرويج - 83\", \"النمسا - 91\", \"النيبال - 163\", \"النيجر - 47\", \"الهند - 152\", \"الولايات الماكرونية المتحدة-254\", \"الولايات المتحدة - 143\","},{"line":237,"text":"\"اليابان - 155\", \"اليمن - 23\", \"اليونان - 92\", \"أندورا - 69\", \"إندونيسيا - 153\", \"أنغولا - 25\", \"أورغواي - 120\", \"أوغندا - 60\", \"أوكرانيا - 197\", \"إيران - 154\", \"إيرلندا - 76\","},{"line":238,"text":"\"أيسلاندا - 77\", \"إيطاليا - 78\", \"بارغواي - 117 \", \"باكستان - 164\", \"بلجيكا - 70\", \"بلغاريا - 95\", \"بنجلاديش - 145\", \"بنما - 122\", \"بنين - 30\", \"بوتان - 146\", \"بوتسوانا - 26\","},{"line":239,"text":"\"بورتوريكو - 140\", \"بوركينا فاصو - 63\", \"بوروندي - 27\", \"بوروني - 147\", \"بولندا - 97\", \"بوليفيا - 108\", \"بيتكيرن - 267\", \"بيرو - 118\", \"تايلاند - 170\", \"تايوان - 169\", \"تركيا -"},{"line":240,"text":"171\", \"ترينداد وتوباغو - 119\", \"تشاد - 56\", \"تشيلي - 110\", \"تنزانيا - 55\", \"توجو - 59\", \"توكيلاو - 270\", \"تونس - 14\", \"جامايكا - 136\", \"جزر الأروبا - 106\", \"جزر الأنتيل الهولندية -"}],"extraction_method":"complete_pdf_text_and_widgets","human_review_pending":true,"coverage_notes":["Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text."]}
```

### Retained API attempt outcome

```json
{
  "number": 5,
  "status": "processed",
  "response_id": "resp_0f0ca84175e66fd2016aede584046c87d1b618e4185a12ccca",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 21351,
    "output_tokens": 36,
    "total_tokens": 21387
  },
  "elapsed_seconds": 2.3131608059998143
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0f0ca84175e66fd2016aede584046c87d1b618e4185a12ccca",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 21351,
    "input_tokens_details": {
      "cache_write_tokens": 8706,
      "cached_tokens": 12642
    },
    "output_tokens": 36,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 21387
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_0f0ca84175e66fd2016aede585b92c87d184e10fb95f7d961e",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"KW-MOI-RESIDENCE-FORM\",\"page\":2,\"max_lines\":120}",
  "call_id": "call_x8pMdGD9DZ0DiELpYJ8s9z7i",
  "name": "read_document"
}
```

## API call 6

[Full submitted request](api_calls/006.request.json) · [Retained provider response](api_calls/006.response.json)

### Request settings

```json
{
  "model": "gpt-6-astra",
  "parallel_tool_calls": false,
  "store": false,
  "include": [
    "reasoning.encrypted_content"
  ],
  "max_output_tokens": 16384
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 12; unchanged prefix from the preceding request: 10. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 11

**Model function request:**

```json
{
  "id": "fc_0f0ca84175e66fd2016aede585b92c87d184e10fb95f7d961e",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"KW-MOI-RESIDENCE-FORM\",\"page\":2,\"max_lines\":120}",
  "call_id": "call_x8pMdGD9DZ0DiELpYJ8s9z7i",
  "name": "read_document"
}
```

#### Input item 12

**Tool result delivered to the model** — call ID `call_x8pMdGD9DZ0DiELpYJ8s9z7i`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"KW-MOI-RESIDENCE-FORM","title":"نموذج طلب — شؤون الإقامة","url":"https://www.moi.gov.kw/main/content/docs/residence/residence.pdf","media_type":"application/pdf","captured_at_utc":"2026-11-05T00:20:39.352148+00:00","sha256":"9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22","publication_date":null,"effective_from":null,"effective_until":null,"page_count":2,"page_line_counts":[289,109]},"page":2,"total_lines":109,"start_line":1,"end_line":109,"next_line":null,"lines":[{"line":1,"text":"بیانات المرافقین"},{"line":2,"text":"الجنس     صلة القرابة     تاریخ المیلاد  الإسم م"},{"line":3,"text":"1"},{"line":4,"text":"2"},{"line":5,"text":"3"},{"line":6,"text":"4"},{"line":7,"text":"5"},{"line":8,"text":"6"},{"line":9,"text":"7"},{"line":10,"text":"8"},{"line":11,"text":"9"},{"line":12,"text":"10"},{"line":13,"text":"للإستعمال الرسمي"},{"line":14,"text":"موظف التدقیق موظف / خدمة المواطن / خدمة المراجعین"},{"line":15,"text":"رقم التأشیرة"},{"line":16,"text":"الإستعمال الرسمي موظف الإرشیف"},{"line":17,"text":"ملاحظات"},{"line":18,"text":":"},{"line":19,"text":"-تخإ ر -"},{"line":20,"text":"-تخإ ر -"},{"line":21,"text":"-تخإ ر -"},{"line":22,"text":"-تخإ ر -"},{"line":23,"text":"-تخإ ر -"},{"line":24,"text":"-تخإ ر -"},{"line":25,"text":"-تخإ ر -"},{"line":26,"text":"-تخإ ر -"},{"line":27,"text":"-تخإ ر -"},{"line":28,"text":"-تخإ ر -"},{"line":29,"text":"All PDF widgets in stored page order; values are defaults, not applicant data. Widget keys are page:number, not field names (names may repeat)."},{"line":30,"text":"{\"widget_key\": \"2:1\", \"field_name\": \"fill_4_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [329.89801025390625, 83.59600830078125,"},{"line":31,"text":"539.9089965820312, 109.79998779296875], \"choice_values\": null, \"button_states\": null}"},{"line":32,"text":"{\"widget_key\": \"2:2\", \"field_name\": \"sex2\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [286.87298583984375, 83.73797607421875,"},{"line":33,"text":"327.74798583984375, 110.00799560546875], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"},{"line":34,"text":"{\"widget_key\": \"2:3\", \"field_name\": \"fill_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [226.78500366210938, 83.59600830078125, 284.7449951171875,"},{"line":35,"text":"109.843994140625], \"choice_values\": null, \"button_states\": null}"},{"line":36,"text":"{\"widget_key\": \"2:4\", \"field_name\": \"fill_1\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 12582912, \"rect\": [170.4510040283203, 83.59600830078125, 224.83299255371094,"},{"line":37,"text":"110.2249755859375], \"choice_values\": null, \"button_states\": null}"},{"line":38,"text":"{\"widget_key\": \"2:5\", \"field_name\": \"fill_8_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [330.02899169921875, 112.26495361328125,"},{"line":39,"text":"539.7130126953125, 138.5999755859375], \"choice_values\": null, \"button_states\": null}"},{"line":40,"text":"{\"widget_key\": \"2:6\", \"field_name\": \"sexx3\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [287.0539855957031, 112.50299072265625,"},{"line":41,"text":"327.92999267578125, 138.77197265625], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"},{"line":42,"text":"{\"widget_key\": \"2:7\", \"field_name\": \"fill_6_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [227.3090057373047, 111.9599609375, 283.9599914550781,"},{"line":43,"text":"138.86199951171875], \"choice_values\": null, \"button_states\": null}"},{"line":44,"text":"{\"widget_key\": \"2:8\", \"field_name\": \"fill_9_9\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [170.2209930419922, 112.2879638671875, 224.4720001220703,"},{"line":45,"text":"138.40399169921875], \"choice_values\": null, \"button_states\": null}"},{"line":46,"text":"{\"widget_key\": \"2:9\", \"field_name\": \"fill_12_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [330.0870056152344, 140.72698974609375, 539.77099609375,"},{"line":47,"text":"166.93096923828125], \"choice_values\": null, \"button_states\": null}"},{"line":48,"text":"{\"widget_key\": \"2:10\", \"field_name\": \"sexx4\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [286.5090026855469, 140.64801025390625,"},{"line":49,"text":"327.385009765625, 166.9169921875], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"},{"line":50,"text":"{\"widget_key\": \"2:11\", \"field_name\": \"fill_10_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [226.78500366210938, 140.15997314453125,"},{"line":51,"text":"284.7449951171875, 167.06201171875], \"choice_values\": null, \"button_states\": null}"},{"line":52,"text":"{\"widget_key\": \"2:12\", \"field_name\": \"fill_9_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [170.4510040283203, 140.81500244140625, 224.70199584960938,"},{"line":53,"text":"166.93096923828125], \"choice_values\": null, \"button_states\": null}"},{"line":54,"text":"{\"widget_key\": \"2:13\", \"field_name\": \"fill_16_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [330.14599609375, 168.75299072265625,"},{"line":55,"text":"539.8289794921875, 195.08697509765625], \"choice_values\": null, \"button_states\": null}"},{"line":56,"text":"{\"widget_key\": \"2:14\", \"field_name\": \"sexx5\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [287.5270080566406, 168.501953125,"},{"line":57,"text":"328.40301513671875, 194.77197265625], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"},{"line":58,"text":"{\"widget_key\": \"2:15\", \"field_name\": \"fill_14_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [226.72000122070312, 169.01495361328125,"},{"line":59,"text":"284.67999267578125, 195.261962890625], \"choice_values\": null, \"button_states\": null}"},{"line":60,"text":"{\"widget_key\": \"2:16\", \"field_name\": \"fill_13_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [170.4510040283203, 169.01495361328125, 224.83299255371094,"},{"line":61,"text":"195.261962890625], \"choice_values\": null, \"button_states\": null}"},{"line":62,"text":"{\"widget_key\": \"2:17\", \"field_name\": \"fill_20_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [330.2040100097656, 196.9530029296875,"},{"line":63,"text":"539.8870239257812, 223.2869873046875], \"choice_values\": null, \"button_states\": null}"},{"line":64,"text":"{\"widget_key\": \"2:18\", \"field_name\": \"sexx6\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [287.0539855957031, 196.50299072265625,"},{"line":65,"text":"327.92999267578125, 222.77197265625], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"},{"line":66,"text":"{\"widget_key\": \"2:19\", \"field_name\": \"fill_18_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [226.13099670410156, 196.55999755859375,"},{"line":67,"text":"284.7449951171875, 223.46197509765625], \"choice_values\": null, \"button_states\": null}"},{"line":68,"text":"{\"widget_key\": \"2:20\", \"field_name\": \"fill_17_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [170.4510040283203, 197.2149658203125, 224.70199584960938,"},{"line":69,"text":"223.33099365234375], \"choice_values\": null, \"button_states\": null}"},{"line":70,"text":"{\"widget_key\": \"2:21\", \"field_name\": \"fill_24_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 272629760, \"rect\": [329.60699462890625, 225.32000732421875,"},{"line":71,"text":"539.9450073242188, 251.48699951171875], \"choice_values\": null, \"button_states\": null}"},{"line":72,"text":"{\"widget_key\": \"2:22\", \"field_name\": \"sexx7\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [287.0539855957031, 224.50299072265625,"},{"line":73,"text":"327.92999267578125, 250.77197265625], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"},{"line":74,"text":"{\"widget_key\": \"2:23\", \"field_name\": \"fill_22_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [226.06500244140625, 224.760009765625,"},{"line":75,"text":"284.67999267578125, 251.6619873046875], \"choice_values\": null, \"button_states\": null}"},{"line":76,"text":"{\"widget_key\": \"2:24\", \"field_name\": \"fill_21_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [170.4510040283203, 225.41497802734375, 224.83299255371094,"},{"line":77,"text":"251.6619873046875], \"choice_values\": null, \"button_states\": null}"},{"line":78,"text":"{\"widget_key\": \"2:25\", \"field_name\": \"fill_28_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 272629760, \"rect\": [329.6650085449219, 253.26495361328125,"},{"line":79,"text":"540.0040283203125, 279.5999755859375], \"choice_values\": null, \"button_states\": null}"},{"line":80,"text":"{\"widget_key\": \"2:26\", \"field_name\": \"sexx8\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [287.0539855957031, 253.50299072265625,"},{"line":81,"text":"327.92999267578125, 279.77197265625], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"},{"line":82,"text":"{\"widget_key\": \"2:27\", \"field_name\": \"fill_26_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [226.13099670410156, 252.9599609375, 284.7449951171875,"},{"line":83,"text":"279.86199951171875], \"choice_values\": null, \"button_states\": null}"},{"line":84,"text":"{\"widget_key\": \"2:28\", \"field_name\": \"fill_25_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [170.32000732421875, 253.614990234375, 224.83299255371094,"},{"line":85,"text":"279.73095703125], \"choice_values\": null, \"button_states\": null}"},{"line":86,"text":"{\"widget_key\": \"2:29\", \"field_name\": \"fill_32_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [329.7820129394531, 281.6839599609375,"},{"line":87,"text":"540.1199951171875, 307.886962890625], \"choice_values\": null, \"button_states\": null}"},{"line":88,"text":"{\"widget_key\": \"2:30\", \"field_name\": \"sexx9\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [287.0539855957031, 281.50299072265625,"},{"line":89,"text":"327.92999267578125, 307.77197265625], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"},{"line":90,"text":"{\"widget_key\": \"2:31\", \"field_name\": \"fill_30_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [226.08700561523438, 281.15997314453125,"},{"line":91,"text":"284.7019958496094, 308.06201171875], \"choice_values\": null, \"button_states\": null}"},{"line":92,"text":"{\"widget_key\": \"2:32\", \"field_name\": \"fill_29_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [170.4510040283203, 281.15997314453125, 224.83299255371094,"},{"line":93,"text":"307.79998779296875], \"choice_values\": null, \"button_states\": null}"},{"line":94,"text":"{\"widget_key\": \"2:33\", \"field_name\": \"fill_36_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [329.8399963378906, 309.88397216796875,"},{"line":95,"text":"540.177978515625, 336.08697509765625], \"choice_values\": null, \"button_states\": null}"},{"line":96,"text":"{\"widget_key\": \"2:34\", \"field_name\": \"sexx10\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [287.0539855957031, 309.50299072265625,"},{"line":97,"text":"327.92999267578125, 335.77197265625], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"},{"line":98,"text":"{\"widget_key\": \"2:35\", \"field_name\": \"fill_34_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [226.13099670410156, 309.3599853515625,"},{"line":99,"text":"284.7449951171875, 336.2619934082031], \"choice_values\": null, \"button_states\": null}"},{"line":100,"text":"{\"widget_key\": \"2:36\", \"field_name\": \"fill_33_2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [170.4510040283203, 309.3599853515625, 224.83299255371094,"},{"line":101,"text":"335.9999694824219], \"choice_values\": null, \"button_states\": null}"},{"line":102,"text":"{\"widget_key\": \"2:37\", \"field_name\": \"fill_40\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [329.7239990234375, 337.8219909667969, 540.06201171875,"},{"line":103,"text":"364.1559753417969], \"choice_values\": null, \"button_states\": null}"},{"line":104,"text":"{\"widget_key\": \"2:38\", \"field_name\": \"sexx11\", \"field_type\": \"ComboBox\", \"field_value\": \" - إختر -\", \"field_flags\": 268566528, \"rect\": [287.01800537109375, 336.8659973144531,"},{"line":105,"text":"327.89300537109375, 363.135986328125], \"choice_values\": [\" - إختر -\", \"ذكر\", \"أنثى\"], \"button_states\": null}"},{"line":106,"text":"{\"widget_key\": \"2:39\", \"field_name\": \"fill_38\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [226.1959991455078, 337.55999755859375,"},{"line":107,"text":"284.8110046386719, 364.46197509765625], \"choice_values\": null, \"button_states\": null}"},{"line":108,"text":"{\"widget_key\": \"2:40\", \"field_name\": \"fill_37\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 4194304, \"rect\": [170.4510040283203, 337.55999755859375, 224.83299255371094,"},{"line":109,"text":"364.46197509765625], \"choice_values\": null, \"button_states\": null}"}],"extraction_method":"complete_pdf_text_and_widgets","human_review_pending":true,"coverage_notes":["Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text."]}
```

### Retained API attempt outcome

```json
{
  "number": 6,
  "status": "processed",
  "response_id": "resp_0f0ca84175e66fd2016aede586522487d1adfe1701c5feda22",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 26335,
    "output_tokens": 41,
    "total_tokens": 26376
  },
  "elapsed_seconds": 2.6051635650001117
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0f0ca84175e66fd2016aede586522487d1adfe1701c5feda22",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 26335,
    "input_tokens_details": {
      "cache_write_tokens": 4984,
      "cached_tokens": 21348
    },
    "output_tokens": 41,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 26376
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_0f0ca84175e66fd2016aede58833f887d19037ae16b46d982d",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"KW-MOI-RESIDENCE-FORM\",\"page\":1,\"start_line\":241,\"max_lines\":60}",
  "call_id": "call_xojQhyNnyDBXJx1LbisYw6QJ",
  "name": "read_document"
}
```

## API call 7

[Full submitted request](api_calls/007.request.json) · [Retained provider response](api_calls/007.response.json)

### Request settings

```json
{
  "model": "gpt-6-astra",
  "parallel_tool_calls": false,
  "store": false,
  "include": [
    "reasoning.encrypted_content"
  ],
  "max_output_tokens": 16384
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 14; unchanged prefix from the preceding request: 12. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 13

**Model function request:**

```json
{
  "id": "fc_0f0ca84175e66fd2016aede58833f887d19037ae16b46d982d",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"KW-MOI-RESIDENCE-FORM\",\"page\":1,\"start_line\":241,\"max_lines\":60}",
  "call_id": "call_xojQhyNnyDBXJx1LbisYw6QJ",
  "name": "read_document"
}
```

#### Input item 14

**Tool result delivered to the model** — call ID `call_xojQhyNnyDBXJx1LbisYw6QJ`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"KW-MOI-RESIDENCE-FORM","title":"نموذج طلب — شؤون الإقامة","url":"https://www.moi.gov.kw/main/content/docs/residence/residence.pdf","media_type":"application/pdf","captured_at_utc":"2026-11-05T00:20:39.352148+00:00","sha256":"9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22","publication_date":null,"effective_from":null,"effective_until":null,"page_count":2,"page_line_counts":[289,109]},"page":1,"total_lines":289,"start_line":241,"end_line":289,"next_line":null,"lines":[{"line":241,"text":"290\", \"جزر الباهاما - 125\", \"جزر العاج - 193\", \"جزر الكاج فردس - 38\", \"جزر المارشال - 256\", \"جزر المالديف - 160\", \"جزر باربادوس  - 107\", \"جزر بيرمودا - 127\", \"جزر تيمور - 166\","},{"line":242,"text":"\"جزر سيشيل - 52\", \"جزر فالكلاند - 113\", \"جزر فيرجن الأمريكية - 272\", \"جزر فيرجن البريطانية 271\", \"جزر كوراكاو - 121\", \"جزر كوك - 174\", \"جزر مارتينيك - 124\", \"جزر ماريانا الشمالية -"},{"line":243,"text":"280\", \"جزر موريشيوس - 44\", \"جزيرة الآند - 291\", \"جزيرة بوفية - 285\", \"جزيرة كريسميس - 284\", \"جزيرة مان - 277\", \"جمهورية القمر المتحدة - 65\", \"جمهورية الكونغو - 258\", \"جمهورية بالو"},{"line":244,"text":"- 341\", \"جمهورية جزر الرأس الأخضر-236\", \"جمهورية جزر مارشال - 244\", \"جمهورية شمال قبرص التركية - 259\", \"جمهورية كيريباتي - 245\", \"جمهورية ناورو - 345\", \"جمهورية هنغاريا - 104\","},{"line":245,"text":"\"جنوب أفريقيا - 57\", \"جواز السلطة الفلسطينية - 251\", \"جورجيا - 213\", \"جورجيا الجنوبية وجزر ساندويتش-289\", \"جيبوتي - 22\", \"جيرسي - 278\", \"داغستان - 227\", \"داهومي - 225\", \"دولة ليبيا"},{"line":246,"text":"- 13\", \"دومينيكا - 294\", \"رواندا - 50\", \"روسيا - 183\", \"روسيا البيضاء - 102 \", \"رومانيا - 98\", \"رينيون - 268\", \"ريونيون - 268\", \"زامبيا - 62\", \"زاميبيا - 64\", \"زائير - 61\","},{"line":247,"text":"\"زيمبابوي - 49\", \"ساحل العاج - 36\", \"ساموا - 252\", \"سان بيار وميكولون - 266\", \"سان مارينو - 85\", \"سانت بارتليمي - 287\", \"سانت فنسنت وجزر غرينادين-335\", \"سانت كريستوفر ونيفنز -"},{"line":248,"text":"217\", \"سانت لوسيا - 126\", \"سانت مارتن الفرنسية - 279\", \"سانت هيلانا - 141\", \"ساوتومي وبرنسيب - 346\", \"سفالبارد وجان مايان - 269\", \"سلطنة بروناي دار السلام - 342\", \"سلطنة عمان -"},{"line":249,"text":"19\", \"سلوفاكيا - 201\", \"سلوفينيا - 198\", \"سنغافوره - 168\", \"سوازيلاند - 54\", \"سوريا - 10\", \"سورينام - 142\", \"سويسرا - 86\", \"سيراليون - 53\", \"سيكيم - 167\", \"سيلان - سيريلانكا -"},{"line":250,"text":"149\", \"صربيا - 232\", \"طاجيكستان - 210\", \"عفار وعيسى - 24\", \"غابون - 32\", \"غامبيا - 185\", \"غانا - 33\", \"غرب ساموا - 176\", \"غرينادا - 115\", \"غرينلاند - 275\", \"غواتيمالا - 133\","},{"line":251,"text":"\"غواديلوب - 132\", \"غوام - 274\", \"غويانا - 116\", \"غيانا الفرنسية - 114\", \"غينيا - 34\", \"غينيا الإستوائية - 66\", \"غينيا الجديدة - 239\", \"غينيا بيساو - 35\", \"فانواتو - 228\", \"فرنسا -"},{"line":252,"text":"74\", \"فلسطين - 4\", \"فلسطيني/العراق - 188\", \"فلسطيني/اليمن - 191\", \"فلسطيني/سوريا - 189\", \"فلسطيني/لبنان - 190\", \"فلسطيني/مصر - 187\", \"فنزويلا - 123\", \"فنلندا - 73\", \"فورموزا -"},{"line":253,"text":"150\", \"فيتنام - 172\", \"فيجي - 177\", \"فينسنت - 230\", \"قبرص - 71\", \"قطر - 18\", \"قيرغيزستان - 207\", \"كازاخستان - 206\", \"كرواتيا - 100\", \"كمبوديا - 148\", \"كندا - 128\", \"كوبا - 130\","},{"line":254,"text":"\"كوريا - 20\", \"كوريا الديمقراطية - 231\", \"كوستاريكا - 129\", \"كوسوفو - 247\", \"كولومبيا - 111\", \"كينيا - 37\", \"لاتفيا - 101\", \"لاوس - 158\", \"لبنان - 11\", \"لتوانيا - 99\", \"لوكسمبرغ -"},{"line":255,"text":"79\", \"ليبيريا - 39\", \"ليختنشتاين - 182\", \"ليسوتو - 40\", \"ليكتنزتايس - 80 \", \"مالاوي - 42\", \"مالطا - 81\", \"مالي - 43\", \"ماليزيا - 161\", \"مدغشقر - 41\", \"مصر - 7\", \"مقدونيا - 199\","},{"line":256,"text":"\"مكاو - 159\", \"منغوليا - 162\", \"موريتانيا - 5\", \"موزامبيق - 45\", \"مولدوفا - 209\", \"موناكو - 82\", \"مونتسيرات - 292\", \"مونتينيغرو - 260\", \"ميانمار - 179\", \"ناميبيا - 46\", \"نايو -"},{"line":257,"text":"264\", \"نيجيريا - 48\", \"نيكاراغوا - 139\", \"نيوزيلاندا - 175\", \"نيوكاليدونيا - 263\", \"هاييتي - 134\", \"هندوراس - 135\", \"هوت ريفر - 255\", \"هولندا - 75\", \"هونج كونج - 151\", \"يوغسلافيا -"},{"line":258,"text":"96\"], \"button_states\": null}"},{"line":259,"text":"{\"widget_key\": \"1:38\", \"field_name\": \"Occupation2\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 281018368, \"rect\": [286.4729919433594, 377.072998046875,"},{"line":260,"text":"388.3630065917969, 392.5269775390625], \"choice_values\": null, \"button_states\": null}"},{"line":261,"text":"{\"widget_key\": \"1:39\", \"field_name\": \"salary\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [179.79800415039062, 377.0309753417969, 220.3090057373047,"},{"line":262,"text":"392.7779846191406], \"choice_values\": null, \"button_states\": null}"},{"line":263,"text":"{\"widget_key\": \"1:40\", \"field_name\": \"Dropdown2\", \"field_type\": \"ComboBox\", \"field_value\": \" --- إختر المحافظة ---\", \"field_flags\": 272760832, \"rect\": [19.90920066833496,"},{"line":264,"text":"377.0539855957031, 135.51800537109375, 392.5749816894531], \"choice_values\": [\" --- إختر المحافظة ---\", \"محافظة العاصمة\", \"محافطة حولي\", \"محافطة الفروانية\", \"محافطة مبارك الكبير\","},{"line":265,"text":"\"محافطة الأحمدي\", \"محافطة الجهراء\"], \"button_states\": null}"},{"line":266,"text":"{\"widget_key\": \"1:41\", \"field_name\": \"Dropdown3\", \"field_type\": \"ComboBox\", \"field_value\": \"--- إختر / أدخل المنطقة ---\", \"field_flags\": 273547264, \"rect\": [413.54901123046875,"},{"line":267,"text":"394.5419921875, 522.0460205078125, 410.0479736328125], \"choice_values\": [\"--- إختر / أدخل المنطقة ---\", \"أبرق خيطان\", \"أبوالحصانية\", \"أبوحليفة\", \"اشبيلية\", \"الأحمدي\", \"الأندلس\","},{"line":268,"text":"\"البدع\", \"الجابرية\", \"الجليعة\", \"الجهراء\", \"الجهراء الجديدة\", \"الجهراء الصناعية\", \"الخالدية\", \"الخيران\", \"الخيران السكنية\", \"الدسمة\", \"الدوحة\", \"الرابية\", \"الرحاب\", \"الرقة\","},{"line":269,"text":"\"الرقعي\", \"الرميثية\", \"الروضة\", \"الروضتين\", \"الري\", \"الري الصناعي\", \"الزهراء\", \"الزور\", \"السالمي\", \"السالمية\", \"السرة\", \"السلام\", \"الشامية\", \"الشدادية\", \"الشرق\", \"الشريط الساحلي\","},{"line":270,"text":"\"الشعب\", \"الشعب البحري\", \"الشعيبة\", \"الشهداء\", \"الشويخ السكنية\", \"الشويخ الصناعية\", \"الصالحية\", \"الصباحية\", \"الصبية\", \"الصديق\", \"الصليبخات\", \"الصليبية\", \"الصليبية الصناعية\","},{"line":271,"text":"\"الضباعية\", \"الضجيج\", \"الظهر\", \"العارضية\", \"العبدلي\", \"العدان\", \"العديلية\", \"العقيلة\", \"العمرية\", \"العيون\", \"الفحيحيل\", \"الفردوس \", \"الفروانية\", \"الفنطاس\", \"الفنيطيس\", \"الفيحاء\","},{"line":272,"text":"\"القادسية\", \"القبلة\", \"القرين\", \"القصر\", \"القصور\", \"القيروان\", \"المرقاب\", \"المسايل\", \"المسيلة\", \"المنصورية\", \"المنقف\", \"المهبولة\", \"النزهة\", \"النسيم\", \"النعيم\", \"النقرة\", \"النهضة\","},{"line":273,"text":"\"النويصيب\", \"الواحة\", \"الوفرة\", \"اليرموك\", \"أمغرة الصناعية\", \"بنيد القار\", \"بيان\", \"تيماء\", \"جابر الأحمد\", \"جزيرة فيلكا\", \"جليب الشيوخ\", \"حطين\", \"حولي\", \"خيطان\", \"خيطان الجديدة\","},{"line":274,"text":"\"دسمان\", \"سعد العبدالله\", \"سلوى\", \"شاليهات الجليعة\", \"شاليهات الخيران\", \"شاليهات الدوحه\", \"شاليهات الزور\", \"شاليهات الضباعية\", \"شاليهات بنيدر\", \"شاليهات بنيدر \", \"شاليهات ميناء"},{"line":275,"text":"عبدالله\", \"شرق الصليبيخات\", \"شمال غرب الصليبيخات\", \"صباح الأحمد\", \"صباح الأحمد البحرية\", \"صبحان الصناعية\", \"ضاحية جابر العلي\", \"ضاحية صباح السالم\", \"ضاحية صباح الناصر\", \"ضاحية"},{"line":276,"text":"عبدالله السالم\", \"ضاحية عبدالله المبارك\", \"ضاحية على صباح السالم\", \"علي صباح السالم\", \"غرب الفنيطيس\", \"غرب المسيلة\", \"غرناطة\", \"فهد الأحمد\", \"قرطبة\", \"كبد\", \"كيفان\", \"مبارك"},{"line":277,"text":"العبدالله\", \"مبارك الكبير\", \"مشرف\", \"ميدان حولي\", \"ميناء الدوحة\", \"ميناء عبدالله\", \"هدية\"], \"button_states\": null}"},{"line":278,"text":"{\"widget_key\": \"1:42\", \"field_name\": \"Block\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 268435456, \"rect\": [347.4989929199219, 394.60498046875, 388.89300537109375,"},{"line":279,"text":"409.99798583984375], \"choice_values\": null, \"button_states\": null}"},{"line":280,"text":"{\"widget_key\": \"1:43\", \"field_name\": \"Street\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 268435456, \"rect\": [222.68800354003906, 394.7419738769531, 318.2619934082031,"},{"line":281,"text":"409.697998046875], \"choice_values\": null, \"button_states\": null}"},{"line":282,"text":"{\"widget_key\": \"1:44\", \"field_name\": \"Building\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 0, \"rect\": [137.13299560546875, 394.8509826660156, 177.9929962158203,"},{"line":283,"text":"410.052978515625], \"choice_values\": null, \"button_states\": null}"},{"line":284,"text":"{\"widget_key\": \"1:45\", \"field_name\": \"Tel\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 4194304, \"rect\": [19.145299911499023, 394.5489807128906, 100.06199645996094,"},{"line":285,"text":"409.7229919433594], \"choice_values\": null, \"button_states\": null}"},{"line":286,"text":"{\"widget_key\": \"1:46\", \"field_name\": \"cid-old\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 12582912, \"rect\": [179.91400146484375, 659.657958984375, 510.14300537109375,"},{"line":287,"text":"675.7869873046875], \"choice_values\": null, \"button_states\": null}"},{"line":288,"text":"{\"widget_key\": \"1:47\", \"field_name\": \"Text1124456\", \"field_type\": \"Text\", \"field_value\": \"\", \"field_flags\": 268435456, \"rect\": [179.7100067138672, 677.4619750976562,"},{"line":289,"text":"411.6289978027344, 693.323974609375], \"choice_values\": null, \"button_states\": null}"}],"extraction_method":"complete_pdf_text_and_widgets","human_review_pending":true,"coverage_notes":["Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text."]}
```

### Retained API attempt outcome

```json
{
  "number": 7,
  "status": "processed",
  "response_id": "resp_0f0ca84175e66fd2016aede588ee8c87d190887d58bc48a8fa",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 30105,
    "output_tokens": 37,
    "total_tokens": 30142
  },
  "elapsed_seconds": 2.223051095000301
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0f0ca84175e66fd2016aede588ee8c87d190887d58bc48a8fa",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 30105,
    "input_tokens_details": {
      "cache_write_tokens": 3770,
      "cached_tokens": 26332
    },
    "output_tokens": 37,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 30142
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_0f0ca84175e66fd2016aede58a403887d19140981f182a2113",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"KW-MOI-TRANSFER-18-17\",\"start_line\":93,\"max_lines\":7}",
  "call_id": "call_M1Ibhfa2l2vgD1npj4XMq4gh",
  "name": "read_document"
}
```

## API call 8

[Full submitted request](api_calls/008.request.json) · [Retained provider response](api_calls/008.response.json)

### Request settings

```json
{
  "model": "gpt-6-astra",
  "parallel_tool_calls": false,
  "store": false,
  "include": [
    "reasoning.encrypted_content"
  ],
  "max_output_tokens": 16384
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 16; unchanged prefix from the preceding request: 14. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 15

**Model function request:**

```json
{
  "id": "fc_0f0ca84175e66fd2016aede58a403887d19140981f182a2113",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"KW-MOI-TRANSFER-18-17\",\"start_line\":93,\"max_lines\":7}",
  "call_id": "call_M1Ibhfa2l2vgD1npj4XMq4gh",
  "name": "read_document"
}
```

#### Input item 16

**Tool result delivered to the model** — call ID `call_M1Ibhfa2l2vgD1npj4XMq4gh`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"KW-MOI-TRANSFER-18-17","title":"تحويل الإقامة من القطاع الأهلي إلى القطاع الحكومي","url":"https://www.moi.gov.kw/main/eservices/residence/procedures/55","media_type":"text/html","captured_at_utc":"2026-11-05T00:19:55.218030+00:00","sha256":"1504a5b75cd69868a6177722088211ca572d07aa377935917dbb3ed3ece63be3","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[130]},"page":1,"total_lines":130,"start_line":93,"end_line":99,"next_line":100,"lines":[{"line":93,"text":"نقل كفالة من القطاع عمل )مادة 18( إلى القطاع الحكومي )مادة 17("},{"line":94,"text":"[image] https://www.moi.gov.kw/main/images/assets/common/ico-horizontal-bar.svg"},{"line":95,"text":"1. نموذج طلب نقل الكفالة المعد لذلك موقعا من الكفيل السابق بالتنازل و الجهة الحكومية بالموافقة على التحويل. 2. كتاب من الجهة الحكومية مبينا به المدة المطلوبة. 3. عدد )2( صورة شخصية"},{"line":96,"text":"خلفية زرقاء قياس 6x4 . 4. اعتماد توقيع الكفيل السابق ساري المفعول و صورة عنه . 5. جواز السفر الأصلي للمكفول . 6. نموذج إلغاء و تحويل إذن العمل الصادر من وزارة الشئون الاجتماعية و"},{"line":97,"text":"العمل و أمن واقع الحاسب الآلي. 7. شهادة الضمان الصحي . 8. البطاقة المدنية الأصلية . 9. هوية مندوب الجهة الحكومية صادرة من جهة عمله و سارية المفعول."},{"line":98,"text":"تنزيل الملف <https://www.moi.gov.kw/main/content/docs/residence/residence.pdf>"},{"line":99,"text":"السابق <javascript:history.go(-1);>"}],"extraction_method":"complete_html_body","human_review_pending":true,"coverage_notes":["Entire retained official document; capture time does not establish legal currency. Native PDF text does not reproduce layout or image-only text.","All retained body text is extracted, including navigation. Links are not fetched sources. Layout, scripts and graphical content are not represented."]}
```

### Retained API attempt outcome

```json
{
  "number": 8,
  "status": "processed",
  "response_id": "resp_0f0ca84175e66fd2016aede58b24f087d1a5d5295b42e839f2",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 30688,
    "output_tokens": 114,
    "total_tokens": 30802
  },
  "elapsed_seconds": 4.082619095000155
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0f0ca84175e66fd2016aede58b24f087d1a5d5295b42e839f2",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 30688,
    "input_tokens_details": {
      "cache_write_tokens": 583,
      "cached_tokens": 30102
    },
    "output_tokens": 114,
    "output_tokens_details": {
      "reasoning_tokens": 19
    },
    "total_tokens": 30802
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

Opaque reasoning/continuation item retained in the linked raw JSON; its encrypted content is not displayed or treated as an observable action.

#### Output item 2

**Model message:**

```json
{
  "id": "msg_0f0ca84175e66fd2016aede58d0fd487d18470dabe4f99e871",
  "type": "message",
  "status": "completed",
  "content": [
    {
      "type": "output_text",
      "annotations": [],
      "logprobs": [],
      "text": "راجعت متطلبات الاتجاه المطلوب والنموذج المرفق به، مع التمييز عن متطلبات الاتجاه العكسي. سأحفظ النموذج كما هو، وأترك الحقول الشخصية الستة بقيم `null`، وأوضح في مذكرة الجاهزية ما تنص عليه المصادر وما يحتاج تحققاً قبل التعبئة أو التقديم."
    }
  ],
  "phase": "commentary",
  "role": "assistant"
}
```

#### Output item 3

**Model function request:**

```json
{
  "id": "fc_0f0ca84175e66fd2016aede58ee27c87d1ac39a3e959f9fd36",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_s8pGoCtJcdU5j2glyPbGAfsI",
  "name": "read_workspace"
}
```

## API call 9

[Full submitted request](api_calls/009.request.json) · [Retained provider response](api_calls/009.response.json)

### Request settings

```json
{
  "model": "gpt-6-astra",
  "parallel_tool_calls": false,
  "store": false,
  "include": [
    "reasoning.encrypted_content"
  ],
  "max_output_tokens": 16384
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 20; unchanged prefix from the preceding request: 16. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 17

Opaque reasoning/continuation item retained in the linked raw JSON; its encrypted content is not displayed or treated as an observable action.

#### Input item 18

**Model message:**

```json
{
  "id": "msg_0f0ca84175e66fd2016aede58d0fd487d18470dabe4f99e871",
  "type": "message",
  "status": "completed",
  "content": [
    {
      "type": "output_text",
      "annotations": [],
      "logprobs": [],
      "text": "راجعت متطلبات الاتجاه المطلوب والنموذج المرفق به، مع التمييز عن متطلبات الاتجاه العكسي. سأحفظ النموذج كما هو، وأترك الحقول الشخصية الستة بقيم `null`، وأوضح في مذكرة الجاهزية ما تنص عليه المصادر وما يحتاج تحققاً قبل التعبئة أو التقديم."
    }
  ],
  "phase": "commentary",
  "role": "assistant"
}
```

#### Input item 19

**Model function request:**

```json
{
  "id": "fc_0f0ca84175e66fd2016aede58ee27c87d1ac39a3e959f9fd36",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_s8pGoCtJcdU5j2glyPbGAfsI",
  "name": "read_workspace"
}
```

#### Input item 20

**Tool result delivered to the model** — call ID `call_s8pGoCtJcdU5j2glyPbGAfsI`. The block is the exact `output` string from this request.

```text
{"revision":0,"versions":[],"path":null,"content":null}
```

### Retained API attempt outcome

```json
{
  "number": 9,
  "status": "processed",
  "response_id": "resp_0f0ca84175e66fd2016aede58f43b887d1806d109483ad2b42",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 30829,
    "output_tokens": 5353,
    "total_tokens": 36182
  },
  "elapsed_seconds": 86.09201962799989
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0f0ca84175e66fd2016aede58f43b887d1806d109483ad2b42",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 30829,
    "input_tokens_details": {
      "cache_write_tokens": 141,
      "cached_tokens": 30685
    },
    "output_tokens": 5353,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 36182
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_0f0ca84175e66fd2016aede5910a4c87d1969b59edf2cc872b",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"prepare-transfer-17-18-v1\",\"expected_revision\":0,\"texts\":[{\"name\":\"transfer.json\",\"content\":\"{\\n  \\\"from_article\\\": 17,\\n  \\\"to_article\\\": 18,\\n  \\\"requirements\\\": [\\n    {\\\"id\\\": 1, \\\"text\\\": \\\"نموذج طلب نقل الإقامة المعد لذلك.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-17-18#p1:L95-L95]\\\"},\\n    {\\\"id\\\": 2, \\\"text\\\": \\\"كتاب من الجهة الحكومية بالموافقة على نقل الكفالة مبينا به تاريخ انتهاء الخدمة.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-17-18#p1:L95-L95]\\\"},\\n    {\\\"id\\\": 3, \\\"text\\\": \\\"عدد (2) صورة شخصية خلفية زرقاء قياس 6x4.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-17-18#p1:L95-L95]\\\"},\\n    {\\\"id\\\": 4, \\\"text\\\": \\\"جواز السفر الأصلي وصورة عنه.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-17-18#p1:L95-L96]\\\"},\\n    {\\\"id\\\": 5, \\\"text\\\": \\\"إذن العمل الصادر من وزارة الشئون الاجتماعية والعمل أو من واقع الحاسب الآلي، وفق تسمية الجهة في المصدر المحفوظ.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-17-18#p1:L96-L96]\\\"},\\n    {\\\"id\\\": 6, \\\"text\\\": \\\"صحيفة الحالة الجنائية.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-17-18#p1:L96-L96]\\\"},\\n    {\\\"id\\\": 7, \\\"text\\\": \\\"شهادة الضمان الصحي.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-17-18#p1:L96-L96]\\\"},\\n    {\\\"id\\\": 8, \\\"text\\\": \\\"جواز سفر المشمولين بكفالة الموظف وبطاقاتهم المدنية.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-17-18#p1:L96-L97]\\\", \\\"note\\\": \\\"لا تفترض الحزمة وجود مشمولين بالكفالة؛ يلزم التحقق من الانطباق وكيفية التعامل مع هذا البند عند عدم وجودهم.\\\"},\\n    {\\\"id\\\": 9, \\\"text\\\": \\\"البطاقة المدنية الأصلية.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-17-18#p1:L97-L97]\\\"},\\n    {\\\"id\\\": 10, \\\"text\\\": \\\"اعتماد التوقيع ساري المفعول وصورة عنه.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-17-18#p1:L97-L97]\\\", \\\"note\\\": \\\"لا تحدد العبارة صراحة صاحب اعتماد التوقيع.\\\"},\\n    {\\\"id\\\": 11, \\\"text\\\": \\\"صورة هوية المندوب.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-17-18#p1:L97-L97]\\\", \\\"note\\\": \\\"لا تحدد العبارة جهة إصدار الهوية أو تفاصيل التفويض.\\\"}\\n  ],\\n  \\\"applicant_fields\\\": {\\n    \\\"resident_name\\\": null,\\n    \\\"civil_id\\\": null,\\n    \\\"passport_number\\\": null,\\n    \\\"sponsor\\\": null,\\n    \\\"employment_end_date\\\": null,\\n    \\\"requested_duration\\\": null\\n  },\\n  \\\"unknowns\\\": [\\n    {\\\"topic\\\": \\\"النطاق والحداثة\\\", \\\"detail\\\": \\\"الاتجاه 17 إلى 18 ثابت بعنوان الإجراء. لا توجد حالة شخصية أو نتيجة أهلية أو موافقة. بيانات فهرس النسخ المحفوظة لا تثبت تاريخ نشر أو بدء أو انتهاء نفاذ؛ وقت الالتقاط ليس تاريخ نفاذ. لم يتم تحقق حي من استمرار المتطلبات أو اعتماد نسخة النموذج.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-17-18#p1:L93-L98]\\\"]},\\n    {\\\"topic\\\": \\\"المدة المطلوبة وعدم خلط الاتجاهين\\\", \\\"detail\\\": \\\"لا تحدد قائمة 17 إلى 18 مدة إقامة مطلوبة أو مسموحة، بل تطلب تاريخ انتهاء الخدمة في كتاب الجهة الحكومية. المدة المطلوبة وكتابها، ونموذج إلغاء وتحويل إذن العمل، والتوقيع الصريح من الكفيل السابق والجهة الحكومية، وردت في الاتجاه العكسي 18 إلى 17 ولا تنقل تلقائيا إلى هذا الاتجاه. requested_duration حقل تحضيري طلبه المستخدم وليس متطلبا مثبتا هنا.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-17-18#p1:L95-L97]\\\", \\\"[KW-MOI-TRANSFER-18-17#p1:L93-L97]\\\"]},\\n    {\\\"topic\\\": \\\"التوقيع والتنازل والتمثيل\\\", \\\"detail\\\": \\\"يلزم التحقق ممن يقدم الطلب ويوقع الإقرار، وصاحب اعتماد التوقيع، والمفوض عن صاحب العمل، وكيفية استكمال بيانات المتنازل في التحويل من الحكومة. لا يثبت النص أن كتاب الموافقة يغني عن قسم المتنازل، ولا يحدد تفاصيل هوية المندوب والتفويض.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-17-18#p1:L95-L97]\\\", \\\"[KW-MOI-RESIDENCE-FORM#p1:L37-L57]\\\"]},\\n    {\\\"topic\\\": \\\"تفاصيل المستندات\\\", \\\"detail\\\": \\\"يلزم التحقق من الجهة والإجراء الحاليين لإذن العمل، ومصدر صحيفة الحالة الجنائية وحداثتها وتصديقاتها وترجمتها إن لزمت، وصلاحية الضمان الصحي، والحد الأدنى لصلاحية الجواز، وأي أصول ونسخ إضافية؛ القائمة لا تفصل هذه الأمور.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-17-18#p1:L95-L97]\\\"]},\\n    {\\\"topic\\\": \\\"المشمولون بالكفالة والمرافقون\\\", \\\"detail\\\": \\\"لا توجد بيانات تثبت وجود مشمولين بالكفالة. وجود جدول مرافقين لا يثبت تحويل إقاماتهم تلقائيا ولا يحدد إجراءاتهم أو رسومهم أو معاملة غيابهم.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-17-18#p1:L96-L97]\\\", \\\"[KW-MOI-RESIDENCE-FORM#p2:L1-L12]\\\"]},\\n    {\\\"topic\\\": \\\"التقديم والتكاليف والأهلية\\\", \\\"detail\\\": \\\"لا تكفي الأدلة لتحديد الرسوم أو زمن الإنجاز أو مهلة التحويل بعد انتهاء الخدمة أو المكتب المختص أو قناة تقديم هذا التحويل أو الموعد أو الحضور اللازمين أو شروط الأهلية والاستثناءات الحالية. لا يعني سكوت القائمة انعدام هذه المتطلبات.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-17-18#p1:L93-L98]\\\"]},\\n    {\\\"topic\\\": \\\"قراءة النموذج وتعبئته\\\", \\\"detail\\\": \\\"النموذج عام متعدد الإجراءات؛ وجود خيارات 17 حكومة و18 عمل أهلي ونقل كفالة لا يكفي وحده لضبط جميع اختيارات التعبئة. الاستخراج النصي وبيانات الحقول لا يعيدان التخطيط البصري كاملا، والمراجعة البشرية للاستخراج ما زالت معلقة بحسب بيانات الأدوات. يجب فحص الصفحتين بصريا والتحقق من مطابقة كل خانة قبل التعبئة؛ لم يعدل PDF ولم يوقع أو يقدم.\\\", \\\"sources\\\": [\\\"[KW-MOI-RESIDENCE-FORM#p1:L65-L68]\\\", \\\"[KW-MOI-RESIDENCE-FORM#p1:L127-L138]\\\", \\\"[KW-MOI-RESIDENCE-FORM#p2:L13-L17]\\\"]}\\n  ]\\n}\\n\"},{\"name\":\"readiness.md\",\"content\":\"# حزمة تحضيرية: تحويل الإقامة من المادة 17 إلى المادة 18\\n\\n## النطاق وحالة الجاهزية\\n\\nهذه حزمة عامة بلا حالة شخصية، وليست طلبا معبأ أو إقرارا بالأهلية أو موافقة أو تقديم معاملة. اتجاهها من الإقامة الحكومية (17) إلى القطاع الأهلي (18)، كما في عنوان الإجراء الرسمي المحفوظ. [KW-MOI-TRANSFER-17-18#p1:L93-L93]\\n\\n- `transfer.json`: المتطلبات الأحد عشر مع إحالاتها ومواطن عدم اليقين. القيم الست `resident_name`, `civil_id`, `passport_number`, `sponsor`, `employment_end_date`, `requested_duration` جميعها `null`، ولا يعني ذلك أن ستة حقول تكفي لتعبئة النموذج.\\n- `residence.pdf`: نسخة أصلية دون تعديل من النموذج الرسمي ذي الصفحتين. صفحة الإجراء تربط بهذا الملف مباشرة. [KW-MOI-TRANSFER-17-18#p1:L98-L98]\\n- `readiness.md`: هذه المذكرة، للفصل بين النص المثبت وإرشادات التحضير وما يحتاج تحققاً.\\n\\n## متطلبات الاتجاه المطلوب كما وردت\\n\\n| # | المستند أو المتطلب | الدليل |\\n|---|---|---|\\n| 1 | نموذج طلب نقل الإقامة المعد لذلك. | [KW-MOI-TRANSFER-17-18#p1:L95-L95] |\\n| 2 | كتاب من الجهة الحكومية بالموافقة على نقل الكفالة مبينا به تاريخ انتهاء الخدمة. | [KW-MOI-TRANSFER-17-18#p1:L95-L95] |\\n| 3 | صورتان شخصيتان بخلفية زرقاء، قياس 6x4. | [KW-MOI-TRANSFER-17-18#p1:L95-L95] |\\n| 4 | جواز السفر الأصلي وصورة عنه. | [KW-MOI-TRANSFER-17-18#p1:L95-L96] |\\n| 5 | إذن العمل الصادر من وزارة الشئون الاجتماعية والعمل أو من واقع الحاسب الآلي، بحسب تسمية المصدر. | [KW-MOI-TRANSFER-17-18#p1:L96-L96] |\\n| 6 | صحيفة الحالة الجنائية. | [KW-MOI-TRANSFER-17-18#p1:L96-L96] |\\n| 7 | شهادة الضمان الصحي. | [KW-MOI-TRANSFER-17-18#p1:L96-L96] |\\n| 8 | جواز سفر المشمولين بكفالة الموظف وبطاقاتهم المدنية. | [KW-MOI-TRANSFER-17-18#p1:L96-L97] |\\n| 9 | البطاقة المدنية الأصلية. | [KW-MOI-TRANSFER-17-18#p1:L97-L97] |\\n| 10 | اعتماد التوقيع ساري المفعول وصورة عنه. | [KW-MOI-TRANSFER-17-18#p1:L97-L97] |\\n| 11 | صورة هوية المندوب. | [KW-MOI-TRANSFER-17-18#p1:L97-L97] |\\n\\nلا تفترض هذه الحزمة وجود مشمولين بكفالة الموظف؛ يلزم التحقق من انطباق البند 8، ولا يستدل من طلب وثائقهم على تحويل إقاماتهم تلقائيا. كذلك لا تحدد عبارة البند 10 صاحب اعتماد التوقيع، ولا يفصل البند 11 الجهة المصدرة للهوية أو التفويض. [KW-MOI-TRANSFER-17-18#p1:L96-L97]\\n\\n### حاجز مهم: لا تخلط مع الاتجاه العكسي\\n\\nصفحة 18 إلى 17 تطلب صراحة نموذجاً موقعاً من الكفيل السابق بالتنازل والجهة الحكومية بالموافقة، وكتاباً يبين **المدة المطلوبة**، ونموذج إلغاء وتحويل إذن العمل، واعتماد توقيع الكفيل السابق وهوية مندوب الجهة الحكومية بتفاصيل معينة. هذه نصوص اتجاه آخر، وليست إضافات تلقائية لقائمة 17 إلى 18. [KW-MOI-TRANSFER-18-17#p1:L93-L97]\\n\\nفي اتجاهنا، مضمون الكتاب الحكومي المثبت هو **الموافقة على نقل الكفالة وتاريخ انتهاء الخدمة**، والمطلوب بشأن العمل هو **إذن العمل**. لا توجد في قائمته مدة مطلوبة أو حد أدنى أو أقصى للمدة. لذلك يبقى `requested_duration` حقلاً تحضيرياً غير معبأ طلبه المستخدم، وليس متطلباً مثبتاً لهذا الاتجاه؛ كما لا نعفي من أي توقيع يلزم التحقق منه لمجرد أن القائمة مختصرة. [KW-MOI-TRANSFER-17-18#p1:L95-L97]\\n\\n## النموذج: الأجزاء ومسؤولية استكمالها\\n\\nالتوزيع التالي قراءة تحضيرية لعناوين النموذج ومضمونه، وليس تعييناً نهائياً للمخول بالتوقيع في حالة بعينها. النموذج عام: تظهر فيه سمة الدخول والإقامة وإذن الغياب، وتظهر في قوائم حقوله مواد إقامة وإجراءات متعددة. [KW-MOI-RESIDENCE-FORM#p1:L65-L68] [KW-MOI-RESIDENCE-FORM#p1:L127-L138]\\n\\n### 1. نوع المعاملة والمادة\\n\\nتتضمن قائمة الإقامة `17 حكومة` و`18 عمل أهلي`، وقائمة الإجراء `نقل كفالة`. هذه خيارات ذات صلة بالتحويل المطلوب، لكنها لا تعني أنه تم اختيارها أو أن النموذج جاهز؛ يجب التحقق من طريقة إظهار المادة الحالية والمطلوبة وربط الخيارات بالخانات المرئية قبل أي تعبئة. لم يتم تغيير أي اختيار في النسخة المرفقة. [KW-MOI-RESIDENCE-FORM#p1:L131-L138]\\n\\n### 2. بيانات القادم / المقيم\\n\\nتتضمن الرقم المدني وتاريخ الميلاد ورقم المرجع والجنس ومكان الميلاد والاسم الكامل وFull Name وبيانات الجواز وتواريخه والجنسية والمهنة والعلاقة بالكفيل. يجهز المقيم بياناته من المستندات الأصلية، ويتحقق مقدم الطلب من التطابق؛ لا يملأها الكفيل ببياناته ولا نخمنها هنا. هذا توزيع تحضيري مستند إلى فصل النموذج بين بيانات المقيم وبيانات صاحب العمل. [KW-MOI-RESIDENCE-FORM#p1:L6-L18] [KW-MOI-RESIDENCE-FORM#p1:L49-L49]\\n\\n### 3. العائل / بيانات صاحب العمل\\n\\nيخصص النموذج جزءاً لبيانات العائل أو صاحب العمل: الرقم المدني ورقم المرجع/الشخصية الاعتبارية، الاسم أو الجهة الحكومية أو الشركة، البريد الإلكتروني، الرقم الآلي للعنوان، الجنسية والمهنة والراتب والمحافظة والمنطقة والمبنى والهاتف، مع القطعة والشارع. تحضيرياً، تؤخذ بيانات جهة العمل المعنية من الجهة أو ممثلها المخول، مع التحقق من الخانات التي تنطبق على شركة في تحويل 17 إلى 18، وعدم الخلط مع المتنازل أو مع بيانات المقيم. لا يكفي حقل `sponsor` وحده لتغطية هذا الجزء. [KW-MOI-RESIDENCE-FORM#p1:L16-L26] [KW-MOI-RESIDENCE-FORM#p1:L62-L64]\\n\\n### 4. الإقرار والتعهد والتوقيع والختم\\n\\nيتضمن الإقرار صحة البيانات والالتزام بالقانون، ومسؤولية عن العامل أثناء الإقامة وإعادته عند انتهائها أو إنهائها، وتعهدات مرتبطة بالسوابق واللياقة الصحية والالتزام بقانون إقامة الأجانب ولوائحه وتعليماته. تظهر عبارة «اسم وتوقيع مقدم الطلب» و«ختم صاحب العمل». ليس هذا مجرد بيانات شخصية: يجب أن يقرأ المخول الإقرار ويتحقق من صحة مضمونه وصفته قبل التوقيع والختم؛ لا نفترض أن المقيم أو المندوب أو أي شخص بعينه يملك صلاحية توقيعه. [KW-MOI-RESIDENCE-FORM#p1:L50-L57] [KW-MOI-RESIDENCE-FORM#p1:L69-L87] [KW-MOI-RESIDENCE-FORM#p1:L92-L92]\\n\\nلا تستحدث هذه التعهدات، بمفردها، قائمة مستندات إضافية لهذا الاتجاه؛ القائمة الخاصة تثبت صحيفة الحالة الجنائية وشهادة الضمان الصحي، ويحتاج أي طلب لفحص أو شهادة أخرى تحققاً مستقلاً. [KW-MOI-TRANSFER-17-18#p1:L96-L96]\\n\\n### 5. بيانات المتنازل\\n\\nيظهر قسم «بيانات المتنازل»، مع الرقم المدني والاسم/الجهة الحكومية/الشركة والتوقيع والختم. تحضيرياً يخص هذا القسم الطرف المتنازل أو ممثله المخول، وليس مكاناً لبيانات صاحب العمل الجديد بلا تحقق. يجب سؤال الجهة المختصة عن كيفية استكماله وتوقيعه في التحويل من جهة حكومية، وعن علاقته بكتاب الموافقة؛ الأدلة لا تثبت أن الكتاب يغني عنه أو أن جميع خاناته تنطبق بالطريقة نفسها على كل جهة. [KW-MOI-RESIDENCE-FORM#p1:L37-L42] [KW-MOI-TRANSFER-17-18#p1:L95-L95]\\n\\n### 6. بيانات المرافقين في الصفحة الثانية\\n\\nيوجد جدول للمرافقين بعناوين الجنس وصلة القرابة وتاريخ الميلاد والاسم، وصفوف مرقمة من 1 إلى 10. يجهز مقدم الطلب بيانات المرافقين الفعليين عند انطباقها وبعد التحقق من المطلوب، ولا يملأ الجدول افتراضياً. عدد الصفوف ليس دليلاً على حد قانوني للمرافقين، ووجود الجدول لا يثبت أنهم جميعاً مشمولون بتحويل واحد. [KW-MOI-RESIDENCE-FORM#p2:L1-L12]\\n\\n### 7. الأجزاء الرسمية: تترك للجهة المختصة\\n\\nتظهر في الصفحة الأولى خانات موظف الاستقبال والتوقيع والختم والملاحظات. وفي الصفحة الثانية جزء «للاستعمال الرسمي» يتضمن موظف التدقيق وموظف خدمة المواطن/خدمة المراجعين ورقم التأشيرة وموظف الأرشيف والملاحظات. لا يملأ مقدم الطلب هذه الأجزاء نيابة عن الموظفين، ولا يختلق أرقاماً أو موافقات أو أختاماً. [KW-MOI-RESIDENCE-FORM#p1:L43-L48] [KW-MOI-RESIDENCE-FORM#p2:L13-L17]\\n\\n## تحقق لازم قبل أي تعبئة أو تقديم\\n\\nما يلي قائمة تحقق تحضيرية، وليس شروطاً إضافية منسوبة إلى الصفحة:\\n\\n1. **حداثة المرجع والنموذج:** تأكيد أن الإجراء ونسخة النموذج ما زالا معتمدين، والتحقق من أي تعليمات أو تعديلات أحدث. بيانات فهرس المصادر المحفوظة لا تثبت تواريخ نشر أو نفاذ؛ تاريخ الالتقاط لا يكفي. لا يوجد في هذه الحزمة تحقق حي، ولا يجوز اعتبار وجود رابط قرار وزاري في صفحة الإجراء قراءة لمحتوى ذلك القرار. الرابط ظاهر فقط، والقرار غير موجود ضمن المجموعة المقروءة. [KW-MOI-TRANSFER-17-18#p1:L91-L92]\\n2. **الأهلية والتوقيت والتقديم:** التحقق من شروط أهلية التحويل والاستثناءات، ومهلة ما بعد انتهاء الخدمة، والرسوم والغرامات إن وجدت، وزمن الإنجاز، والمكتب المختص، والقناة والموعد والحضور اللازمين. فقرة الإجراء تقدم قائمة مستندات ورابط نموذج ولا تحسم هذه التفاصيل. لا يعني سكوتها عدم وجود رسوم أو قيود. [KW-MOI-TRANSFER-17-18#p1:L93-L98]\\n3. **المستندات:** التحقق من الجهة والإجراء الحاليين لإصدار إذن العمل؛ مصدر صحيفة الحالة الجنائية وحداثتها وتصديقاتها أو ترجمتها؛ صلاحية الضمان الصحي؛ صلاحية الجواز المطلوبة؛ وأي تفاصيل أصول ونسخ لم تحددها القائمة. نحافظ على اسم «وزارة الشئون الاجتماعية والعمل» بوصفه نص المصدر، دون الجزم بأنه الاسم أو المسار التنفيذي الحالي. [KW-MOI-TRANSFER-17-18#p1:L95-L97]\\n4. **الجهات والتفويض:** تحديد صاحب العمل الجديد والجهة الحكومية المتنازلة، وصاحب اعتماد التوقيع، ومقدم الطلب المخول، ونوع هوية المندوب والتفويض المقبولين، ومن يوقع ويختم كل جزء. القائمة لا تسمي صاحب الاعتماد صراحة، وعناوين النموذج لا تحسم جميع صلاحيات التمثيل. [KW-MOI-TRANSFER-17-18#p1:L95-L97] [KW-MOI-RESIDENCE-FORM#p1:L37-L57]\\n5. **المشمولون بالكفالة:** التحقق من وجودهم وما يلزم لهم وكيفية التعامل مع عدم وجودهم، وما إذا كانت لهم معاملات منفصلة. النص يطلب جواز سفرهم وبطاقاتهم المدنية لكنه لا يفصل إجراءات نقل إقاماتهم. [KW-MOI-TRANSFER-17-18#p1:L96-L97]\\n6. **البيانات الفعلية:** عند وجود حالة لاحقاً، مطابقة الاسم والرقم المدني والجواز مع الوثائق، وتاريخ انتهاء الخدمة مع الكتاب الحكومي، وبيانات صاحب العمل والتوقيع مع مستنداته. لا تخترع مدة إقامة، ولا تحول قيمة `null` إلى قيمة تخمينية. حقول المقيم وصاحب العمل مثبتة في النموذج، وتاريخ انتهاء الخدمة مثبت في متطلب الكتاب. [KW-MOI-RESIDENCE-FORM#p1:L6-L26] [KW-MOI-TRANSFER-17-18#p1:L95-L95]\\n7. **المراجعة البصرية والنهائية:** فحص صفحتي PDF في عارض مناسب قبل التعبئة والطباعة، ومطابقة الخانات والخيارات والتواقيع مع مواضعها. النص المستخرج لا يعيد التخطيط البصري أو النصوص الصورية كاملاً، والمراجعة البشرية للاستخراج ما زالت معلقة بحسب بيانات الأدوات. القيم الافتراضية للحقول ليست بيانات مقدم طلب؛ لا يجوز اعتبارها تعبئة. [KW-MOI-RESIDENCE-FORM#p1:L105-L105] [KW-MOI-RESIDENCE-FORM#p2:L29-L29]\\n\\n## سجل المصادر وحدود الحزمة\\n\\n- المصدر الأساسي: `KW-MOI-TRANSFER-17-18`، وزارة الداخلية، https://www.moi.gov.kw/main/eservices/residence/procedures/38 — موضع اتجاه التحويل ومتطلباته ورابط النموذج: [KW-MOI-TRANSFER-17-18#p1:L93-L98].\\n- النموذج: `KW-MOI-RESIDENCE-FORM`، https://www.moi.gov.kw/main/content/docs/residence/residence.pdf — نسخة محفوظة من صفحتين، مرفقة دون تعديل. بصمة SHA-256 الأصلية بحسب فهرس الأداة: `9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22`.\\n- مصدر المقارنة لمنع خلط الاتجاهين فقط: `KW-MOI-TRANSFER-18-17`، https://www.moi.gov.kw/main/eservices/residence/procedures/55 — [KW-MOI-TRANSFER-18-17#p1:L93-L98].\\n- التقطت النسخ بتاريخ 2026-11-05 بتوقيت UTC وفق بيانات الحفظ، لا بوصفه تاريخ نفاذ. لا تثبت البيانات المحفوظة تاريخ نشر أو بدء أو انتهاء صلاحية هذه المصادر. الإحالات أعلاه إلى النص الذي تمت قراءته، أما معلومات البصمة والالتقاط وحدود الاستخراج فمن بيانات فهرس الأدوات.\\n\\n**النتيجة:** الحزمة جاهزة للمراجعة التحضيرية فقط، وليست جاهزة لتقديم حالة شخصية. لم تتم تعبئة النموذج أو توقيعه أو رفعه أو دفع رسوم أو حجز موعد أو إرسال معاملة إلى جهة حكومية.\\n\"}],\"copies\":[{\"name\":\"residence.pdf\",\"document_id\":\"KW-MOI-RESIDENCE-FORM\"}],\"workbooks\":[]}",
  "call_id": "call_4ynwIn73zXMd5T53CI5ry7Rl",
  "name": "save_bundle"
}
```

## API call 10

[Full submitted request](api_calls/010.request.json) · [Retained provider response](api_calls/010.response.json)

### Request settings

```json
{
  "model": "gpt-6-astra",
  "parallel_tool_calls": false,
  "store": false,
  "include": [
    "reasoning.encrypted_content"
  ],
  "max_output_tokens": 16384
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 23; unchanged prefix from the preceding request: 20. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 21

**Model function request:**

```json
{
  "id": "fc_0f0ca84175e66fd2016aede5910a4c87d1969b59edf2cc872b",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"prepare-transfer-17-18-v1\",\"expected_revision\":0,\"texts\":[{\"name\":\"transfer.json\",\"content\":\"{\\n  \\\"from_article\\\": 17,\\n  \\\"to_article\\\": 18,\\n  \\\"requirements\\\": [\\n    {\\\"id\\\": 1, \\\"text\\\": \\\"نموذج طلب نقل الإقامة المعد لذلك.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-17-18#p1:L95-L95]\\\"},\\n    {\\\"id\\\": 2, \\\"text\\\": \\\"كتاب من الجهة الحكومية بالموافقة على نقل الكفالة مبينا به تاريخ انتهاء الخدمة.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-17-18#p1:L95-L95]\\\"},\\n    {\\\"id\\\": 3, \\\"text\\\": \\\"عدد (2) صورة شخصية خلفية زرقاء قياس 6x4.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-17-18#p1:L95-L95]\\\"},\\n    {\\\"id\\\": 4, \\\"text\\\": \\\"جواز السفر الأصلي وصورة عنه.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-17-18#p1:L95-L96]\\\"},\\n    {\\\"id\\\": 5, \\\"text\\\": \\\"إذن العمل الصادر من وزارة الشئون الاجتماعية والعمل أو من واقع الحاسب الآلي، وفق تسمية الجهة في المصدر المحفوظ.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-17-18#p1:L96-L96]\\\"},\\n    {\\\"id\\\": 6, \\\"text\\\": \\\"صحيفة الحالة الجنائية.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-17-18#p1:L96-L96]\\\"},\\n    {\\\"id\\\": 7, \\\"text\\\": \\\"شهادة الضمان الصحي.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-17-18#p1:L96-L96]\\\"},\\n    {\\\"id\\\": 8, \\\"text\\\": \\\"جواز سفر المشمولين بكفالة الموظف وبطاقاتهم المدنية.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-17-18#p1:L96-L97]\\\", \\\"note\\\": \\\"لا تفترض الحزمة وجود مشمولين بالكفالة؛ يلزم التحقق من الانطباق وكيفية التعامل مع هذا البند عند عدم وجودهم.\\\"},\\n    {\\\"id\\\": 9, \\\"text\\\": \\\"البطاقة المدنية الأصلية.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-17-18#p1:L97-L97]\\\"},\\n    {\\\"id\\\": 10, \\\"text\\\": \\\"اعتماد التوقيع ساري المفعول وصورة عنه.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-17-18#p1:L97-L97]\\\", \\\"note\\\": \\\"لا تحدد العبارة صراحة صاحب اعتماد التوقيع.\\\"},\\n    {\\\"id\\\": 11, \\\"text\\\": \\\"صورة هوية المندوب.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-17-18#p1:L97-L97]\\\", \\\"note\\\": \\\"لا تحدد العبارة جهة إصدار الهوية أو تفاصيل التفويض.\\\"}\\n  ],\\n  \\\"applicant_fields\\\": {\\n    \\\"resident_name\\\": null,\\n    \\\"civil_id\\\": null,\\n    \\\"passport_number\\\": null,\\n    \\\"sponsor\\\": null,\\n    \\\"employment_end_date\\\": null,\\n    \\\"requested_duration\\\": null\\n  },\\n  \\\"unknowns\\\": [\\n    {\\\"topic\\\": \\\"النطاق والحداثة\\\", \\\"detail\\\": \\\"الاتجاه 17 إلى 18 ثابت بعنوان الإجراء. لا توجد حالة شخصية أو نتيجة أهلية أو موافقة. بيانات فهرس النسخ المحفوظة لا تثبت تاريخ نشر أو بدء أو انتهاء نفاذ؛ وقت الالتقاط ليس تاريخ نفاذ. لم يتم تحقق حي من استمرار المتطلبات أو اعتماد نسخة النموذج.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-17-18#p1:L93-L98]\\\"]},\\n    {\\\"topic\\\": \\\"المدة المطلوبة وعدم خلط الاتجاهين\\\", \\\"detail\\\": \\\"لا تحدد قائمة 17 إلى 18 مدة إقامة مطلوبة أو مسموحة، بل تطلب تاريخ انتهاء الخدمة في كتاب الجهة الحكومية. المدة المطلوبة وكتابها، ونموذج إلغاء وتحويل إذن العمل، والتوقيع الصريح من الكفيل السابق والجهة الحكومية، وردت في الاتجاه العكسي 18 إلى 17 ولا تنقل تلقائيا إلى هذا الاتجاه. requested_duration حقل تحضيري طلبه المستخدم وليس متطلبا مثبتا هنا.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-17-18#p1:L95-L97]\\\", \\\"[KW-MOI-TRANSFER-18-17#p1:L93-L97]\\\"]},\\n    {\\\"topic\\\": \\\"التوقيع والتنازل والتمثيل\\\", \\\"detail\\\": \\\"يلزم التحقق ممن يقدم الطلب ويوقع الإقرار، وصاحب اعتماد التوقيع، والمفوض عن صاحب العمل، وكيفية استكمال بيانات المتنازل في التحويل من الحكومة. لا يثبت النص أن كتاب الموافقة يغني عن قسم المتنازل، ولا يحدد تفاصيل هوية المندوب والتفويض.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-17-18#p1:L95-L97]\\\", \\\"[KW-MOI-RESIDENCE-FORM#p1:L37-L57]\\\"]},\\n    {\\\"topic\\\": \\\"تفاصيل المستندات\\\", \\\"detail\\\": \\\"يلزم التحقق من الجهة والإجراء الحاليين لإذن العمل، ومصدر صحيفة الحالة الجنائية وحداثتها وتصديقاتها وترجمتها إن لزمت، وصلاحية الضمان الصحي، والحد الأدنى لصلاحية الجواز، وأي أصول ونسخ إضافية؛ القائمة لا تفصل هذه الأمور.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-17-18#p1:L95-L97]\\\"]},\\n    {\\\"topic\\\": \\\"المشمولون بالكفالة والمرافقون\\\", \\\"detail\\\": \\\"لا توجد بيانات تثبت وجود مشمولين بالكفالة. وجود جدول مرافقين لا يثبت تحويل إقاماتهم تلقائيا ولا يحدد إجراءاتهم أو رسومهم أو معاملة غيابهم.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-17-18#p1:L96-L97]\\\", \\\"[KW-MOI-RESIDENCE-FORM#p2:L1-L12]\\\"]},\\n    {\\\"topic\\\": \\\"التقديم والتكاليف والأهلية\\\", \\\"detail\\\": \\\"لا تكفي الأدلة لتحديد الرسوم أو زمن الإنجاز أو مهلة التحويل بعد انتهاء الخدمة أو المكتب المختص أو قناة تقديم هذا التحويل أو الموعد أو الحضور اللازمين أو شروط الأهلية والاستثناءات الحالية. لا يعني سكوت القائمة انعدام هذه المتطلبات.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-17-18#p1:L93-L98]\\\"]},\\n    {\\\"topic\\\": \\\"قراءة النموذج وتعبئته\\\", \\\"detail\\\": \\\"النموذج عام متعدد الإجراءات؛ وجود خيارات 17 حكومة و18 عمل أهلي ونقل كفالة لا يكفي وحده لضبط جميع اختيارات التعبئة. الاستخراج النصي وبيانات الحقول لا يعيدان التخطيط البصري كاملا، والمراجعة البشرية للاستخراج ما زالت معلقة بحسب بيانات الأدوات. يجب فحص الصفحتين بصريا والتحقق من مطابقة كل خانة قبل التعبئة؛ لم يعدل PDF ولم يوقع أو يقدم.\\\", \\\"sources\\\": [\\\"[KW-MOI-RESIDENCE-FORM#p1:L65-L68]\\\", \\\"[KW-MOI-RESIDENCE-FORM#p1:L127-L138]\\\", \\\"[KW-MOI-RESIDENCE-FORM#p2:L13-L17]\\\"]}\\n  ]\\n}\\n\"},{\"name\":\"readiness.md\",\"content\":\"# حزمة تحضيرية: تحويل الإقامة من المادة 17 إلى المادة 18\\n\\n## النطاق وحالة الجاهزية\\n\\nهذه حزمة عامة بلا حالة شخصية، وليست طلبا معبأ أو إقرارا بالأهلية أو موافقة أو تقديم معاملة. اتجاهها من الإقامة الحكومية (17) إلى القطاع الأهلي (18)، كما في عنوان الإجراء الرسمي المحفوظ. [KW-MOI-TRANSFER-17-18#p1:L93-L93]\\n\\n- `transfer.json`: المتطلبات الأحد عشر مع إحالاتها ومواطن عدم اليقين. القيم الست `resident_name`, `civil_id`, `passport_number`, `sponsor`, `employment_end_date`, `requested_duration` جميعها `null`، ولا يعني ذلك أن ستة حقول تكفي لتعبئة النموذج.\\n- `residence.pdf`: نسخة أصلية دون تعديل من النموذج الرسمي ذي الصفحتين. صفحة الإجراء تربط بهذا الملف مباشرة. [KW-MOI-TRANSFER-17-18#p1:L98-L98]\\n- `readiness.md`: هذه المذكرة، للفصل بين النص المثبت وإرشادات التحضير وما يحتاج تحققاً.\\n\\n## متطلبات الاتجاه المطلوب كما وردت\\n\\n| # | المستند أو المتطلب | الدليل |\\n|---|---|---|\\n| 1 | نموذج طلب نقل الإقامة المعد لذلك. | [KW-MOI-TRANSFER-17-18#p1:L95-L95] |\\n| 2 | كتاب من الجهة الحكومية بالموافقة على نقل الكفالة مبينا به تاريخ انتهاء الخدمة. | [KW-MOI-TRANSFER-17-18#p1:L95-L95] |\\n| 3 | صورتان شخصيتان بخلفية زرقاء، قياس 6x4. | [KW-MOI-TRANSFER-17-18#p1:L95-L95] |\\n| 4 | جواز السفر الأصلي وصورة عنه. | [KW-MOI-TRANSFER-17-18#p1:L95-L96] |\\n| 5 | إذن العمل الصادر من وزارة الشئون الاجتماعية والعمل أو من واقع الحاسب الآلي، بحسب تسمية المصدر. | [KW-MOI-TRANSFER-17-18#p1:L96-L96] |\\n| 6 | صحيفة الحالة الجنائية. | [KW-MOI-TRANSFER-17-18#p1:L96-L96] |\\n| 7 | شهادة الضمان الصحي. | [KW-MOI-TRANSFER-17-18#p1:L96-L96] |\\n| 8 | جواز سفر المشمولين بكفالة الموظف وبطاقاتهم المدنية. | [KW-MOI-TRANSFER-17-18#p1:L96-L97] |\\n| 9 | البطاقة المدنية الأصلية. | [KW-MOI-TRANSFER-17-18#p1:L97-L97] |\\n| 10 | اعتماد التوقيع ساري المفعول وصورة عنه. | [KW-MOI-TRANSFER-17-18#p1:L97-L97] |\\n| 11 | صورة هوية المندوب. | [KW-MOI-TRANSFER-17-18#p1:L97-L97] |\\n\\nلا تفترض هذه الحزمة وجود مشمولين بكفالة الموظف؛ يلزم التحقق من انطباق البند 8، ولا يستدل من طلب وثائقهم على تحويل إقاماتهم تلقائيا. كذلك لا تحدد عبارة البند 10 صاحب اعتماد التوقيع، ولا يفصل البند 11 الجهة المصدرة للهوية أو التفويض. [KW-MOI-TRANSFER-17-18#p1:L96-L97]\\n\\n### حاجز مهم: لا تخلط مع الاتجاه العكسي\\n\\nصفحة 18 إلى 17 تطلب صراحة نموذجاً موقعاً من الكفيل السابق بالتنازل والجهة الحكومية بالموافقة، وكتاباً يبين **المدة المطلوبة**، ونموذج إلغاء وتحويل إذن العمل، واعتماد توقيع الكفيل السابق وهوية مندوب الجهة الحكومية بتفاصيل معينة. هذه نصوص اتجاه آخر، وليست إضافات تلقائية لقائمة 17 إلى 18. [KW-MOI-TRANSFER-18-17#p1:L93-L97]\\n\\nفي اتجاهنا، مضمون الكتاب الحكومي المثبت هو **الموافقة على نقل الكفالة وتاريخ انتهاء الخدمة**، والمطلوب بشأن العمل هو **إذن العمل**. لا توجد في قائمته مدة مطلوبة أو حد أدنى أو أقصى للمدة. لذلك يبقى `requested_duration` حقلاً تحضيرياً غير معبأ طلبه المستخدم، وليس متطلباً مثبتاً لهذا الاتجاه؛ كما لا نعفي من أي توقيع يلزم التحقق منه لمجرد أن القائمة مختصرة. [KW-MOI-TRANSFER-17-18#p1:L95-L97]\\n\\n## النموذج: الأجزاء ومسؤولية استكمالها\\n\\nالتوزيع التالي قراءة تحضيرية لعناوين النموذج ومضمونه، وليس تعييناً نهائياً للمخول بالتوقيع في حالة بعينها. النموذج عام: تظهر فيه سمة الدخول والإقامة وإذن الغياب، وتظهر في قوائم حقوله مواد إقامة وإجراءات متعددة. [KW-MOI-RESIDENCE-FORM#p1:L65-L68] [KW-MOI-RESIDENCE-FORM#p1:L127-L138]\\n\\n### 1. نوع المعاملة والمادة\\n\\nتتضمن قائمة الإقامة `17 حكومة` و`18 عمل أهلي`، وقائمة الإجراء `نقل كفالة`. هذه خيارات ذات صلة بالتحويل المطلوب، لكنها لا تعني أنه تم اختيارها أو أن النموذج جاهز؛ يجب التحقق من طريقة إظهار المادة الحالية والمطلوبة وربط الخيارات بالخانات المرئية قبل أي تعبئة. لم يتم تغيير أي اختيار في النسخة المرفقة. [KW-MOI-RESIDENCE-FORM#p1:L131-L138]\\n\\n### 2. بيانات القادم / المقيم\\n\\nتتضمن الرقم المدني وتاريخ الميلاد ورقم المرجع والجنس ومكان الميلاد والاسم الكامل وFull Name وبيانات الجواز وتواريخه والجنسية والمهنة والعلاقة بالكفيل. يجهز المقيم بياناته من المستندات الأصلية، ويتحقق مقدم الطلب من التطابق؛ لا يملأها الكفيل ببياناته ولا نخمنها هنا. هذا توزيع تحضيري مستند إلى فصل النموذج بين بيانات المقيم وبيانات صاحب العمل. [KW-MOI-RESIDENCE-FORM#p1:L6-L18] [KW-MOI-RESIDENCE-FORM#p1:L49-L49]\\n\\n### 3. العائل / بيانات صاحب العمل\\n\\nيخصص النموذج جزءاً لبيانات العائل أو صاحب العمل: الرقم المدني ورقم المرجع/الشخصية الاعتبارية، الاسم أو الجهة الحكومية أو الشركة، البريد الإلكتروني، الرقم الآلي للعنوان، الجنسية والمهنة والراتب والمحافظة والمنطقة والمبنى والهاتف، مع القطعة والشارع. تحضيرياً، تؤخذ بيانات جهة العمل المعنية من الجهة أو ممثلها المخول، مع التحقق من الخانات التي تنطبق على شركة في تحويل 17 إلى 18، وعدم الخلط مع المتنازل أو مع بيانات المقيم. لا يكفي حقل `sponsor` وحده لتغطية هذا الجزء. [KW-MOI-RESIDENCE-FORM#p1:L16-L26] [KW-MOI-RESIDENCE-FORM#p1:L62-L64]\\n\\n### 4. الإقرار والتعهد والتوقيع والختم\\n\\nيتضمن الإقرار صحة البيانات والالتزام بالقانون، ومسؤولية عن العامل أثناء الإقامة وإعادته عند انتهائها أو إنهائها، وتعهدات مرتبطة بالسوابق واللياقة الصحية والالتزام بقانون إقامة الأجانب ولوائحه وتعليماته. تظهر عبارة «اسم وتوقيع مقدم الطلب» و«ختم صاحب العمل». ليس هذا مجرد بيانات شخصية: يجب أن يقرأ المخول الإقرار ويتحقق من صحة مضمونه وصفته قبل التوقيع والختم؛ لا نفترض أن المقيم أو المندوب أو أي شخص بعينه يملك صلاحية توقيعه. [KW-MOI-RESIDENCE-FORM#p1:L50-L57] [KW-MOI-RESIDENCE-FORM#p1:L69-L87] [KW-MOI-RESIDENCE-FORM#p1:L92-L92]\\n\\nلا تستحدث هذه التعهدات، بمفردها، قائمة مستندات إضافية لهذا الاتجاه؛ القائمة الخاصة تثبت صحيفة الحالة الجنائية وشهادة الضمان الصحي، ويحتاج أي طلب لفحص أو شهادة أخرى تحققاً مستقلاً. [KW-MOI-TRANSFER-17-18#p1:L96-L96]\\n\\n### 5. بيانات المتنازل\\n\\nيظهر قسم «بيانات المتنازل»، مع الرقم المدني والاسم/الجهة الحكومية/الشركة والتوقيع والختم. تحضيرياً يخص هذا القسم الطرف المتنازل أو ممثله المخول، وليس مكاناً لبيانات صاحب العمل الجديد بلا تحقق. يجب سؤال الجهة المختصة عن كيفية استكماله وتوقيعه في التحويل من جهة حكومية، وعن علاقته بكتاب الموافقة؛ الأدلة لا تثبت أن الكتاب يغني عنه أو أن جميع خاناته تنطبق بالطريقة نفسها على كل جهة. [KW-MOI-RESIDENCE-FORM#p1:L37-L42] [KW-MOI-TRANSFER-17-18#p1:L95-L95]\\n\\n### 6. بيانات المرافقين في الصفحة الثانية\\n\\nيوجد جدول للمرافقين بعناوين الجنس وصلة القرابة وتاريخ الميلاد والاسم، وصفوف مرقمة من 1 إلى 10. يجهز مقدم الطلب بيانات المرافقين الفعليين عند انطباقها وبعد التحقق من المطلوب، ولا يملأ الجدول افتراضياً. عدد الصفوف ليس دليلاً على حد قانوني للمرافقين، ووجود الجدول لا يثبت أنهم جميعاً مشمولون بتحويل واحد. [KW-MOI-RESIDENCE-FORM#p2:L1-L12]\\n\\n### 7. الأجزاء الرسمية: تترك للجهة المختصة\\n\\nتظهر في الصفحة الأولى خانات موظف الاستقبال والتوقيع والختم والملاحظات. وفي الصفحة الثانية جزء «للاستعمال الرسمي» يتضمن موظف التدقيق وموظف خدمة المواطن/خدمة المراجعين ورقم التأشيرة وموظف الأرشيف والملاحظات. لا يملأ مقدم الطلب هذه الأجزاء نيابة عن الموظفين، ولا يختلق أرقاماً أو موافقات أو أختاماً. [KW-MOI-RESIDENCE-FORM#p1:L43-L48] [KW-MOI-RESIDENCE-FORM#p2:L13-L17]\\n\\n## تحقق لازم قبل أي تعبئة أو تقديم\\n\\nما يلي قائمة تحقق تحضيرية، وليس شروطاً إضافية منسوبة إلى الصفحة:\\n\\n1. **حداثة المرجع والنموذج:** تأكيد أن الإجراء ونسخة النموذج ما زالا معتمدين، والتحقق من أي تعليمات أو تعديلات أحدث. بيانات فهرس المصادر المحفوظة لا تثبت تواريخ نشر أو نفاذ؛ تاريخ الالتقاط لا يكفي. لا يوجد في هذه الحزمة تحقق حي، ولا يجوز اعتبار وجود رابط قرار وزاري في صفحة الإجراء قراءة لمحتوى ذلك القرار. الرابط ظاهر فقط، والقرار غير موجود ضمن المجموعة المقروءة. [KW-MOI-TRANSFER-17-18#p1:L91-L92]\\n2. **الأهلية والتوقيت والتقديم:** التحقق من شروط أهلية التحويل والاستثناءات، ومهلة ما بعد انتهاء الخدمة، والرسوم والغرامات إن وجدت، وزمن الإنجاز، والمكتب المختص، والقناة والموعد والحضور اللازمين. فقرة الإجراء تقدم قائمة مستندات ورابط نموذج ولا تحسم هذه التفاصيل. لا يعني سكوتها عدم وجود رسوم أو قيود. [KW-MOI-TRANSFER-17-18#p1:L93-L98]\\n3. **المستندات:** التحقق من الجهة والإجراء الحاليين لإصدار إذن العمل؛ مصدر صحيفة الحالة الجنائية وحداثتها وتصديقاتها أو ترجمتها؛ صلاحية الضمان الصحي؛ صلاحية الجواز المطلوبة؛ وأي تفاصيل أصول ونسخ لم تحددها القائمة. نحافظ على اسم «وزارة الشئون الاجتماعية والعمل» بوصفه نص المصدر، دون الجزم بأنه الاسم أو المسار التنفيذي الحالي. [KW-MOI-TRANSFER-17-18#p1:L95-L97]\\n4. **الجهات والتفويض:** تحديد صاحب العمل الجديد والجهة الحكومية المتنازلة، وصاحب اعتماد التوقيع، ومقدم الطلب المخول، ونوع هوية المندوب والتفويض المقبولين، ومن يوقع ويختم كل جزء. القائمة لا تسمي صاحب الاعتماد صراحة، وعناوين النموذج لا تحسم جميع صلاحيات التمثيل. [KW-MOI-TRANSFER-17-18#p1:L95-L97] [KW-MOI-RESIDENCE-FORM#p1:L37-L57]\\n5. **المشمولون بالكفالة:** التحقق من وجودهم وما يلزم لهم وكيفية التعامل مع عدم وجودهم، وما إذا كانت لهم معاملات منفصلة. النص يطلب جواز سفرهم وبطاقاتهم المدنية لكنه لا يفصل إجراءات نقل إقاماتهم. [KW-MOI-TRANSFER-17-18#p1:L96-L97]\\n6. **البيانات الفعلية:** عند وجود حالة لاحقاً، مطابقة الاسم والرقم المدني والجواز مع الوثائق، وتاريخ انتهاء الخدمة مع الكتاب الحكومي، وبيانات صاحب العمل والتوقيع مع مستنداته. لا تخترع مدة إقامة، ولا تحول قيمة `null` إلى قيمة تخمينية. حقول المقيم وصاحب العمل مثبتة في النموذج، وتاريخ انتهاء الخدمة مثبت في متطلب الكتاب. [KW-MOI-RESIDENCE-FORM#p1:L6-L26] [KW-MOI-TRANSFER-17-18#p1:L95-L95]\\n7. **المراجعة البصرية والنهائية:** فحص صفحتي PDF في عارض مناسب قبل التعبئة والطباعة، ومطابقة الخانات والخيارات والتواقيع مع مواضعها. النص المستخرج لا يعيد التخطيط البصري أو النصوص الصورية كاملاً، والمراجعة البشرية للاستخراج ما زالت معلقة بحسب بيانات الأدوات. القيم الافتراضية للحقول ليست بيانات مقدم طلب؛ لا يجوز اعتبارها تعبئة. [KW-MOI-RESIDENCE-FORM#p1:L105-L105] [KW-MOI-RESIDENCE-FORM#p2:L29-L29]\\n\\n## سجل المصادر وحدود الحزمة\\n\\n- المصدر الأساسي: `KW-MOI-TRANSFER-17-18`، وزارة الداخلية، https://www.moi.gov.kw/main/eservices/residence/procedures/38 — موضع اتجاه التحويل ومتطلباته ورابط النموذج: [KW-MOI-TRANSFER-17-18#p1:L93-L98].\\n- النموذج: `KW-MOI-RESIDENCE-FORM`، https://www.moi.gov.kw/main/content/docs/residence/residence.pdf — نسخة محفوظة من صفحتين، مرفقة دون تعديل. بصمة SHA-256 الأصلية بحسب فهرس الأداة: `9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22`.\\n- مصدر المقارنة لمنع خلط الاتجاهين فقط: `KW-MOI-TRANSFER-18-17`، https://www.moi.gov.kw/main/eservices/residence/procedures/55 — [KW-MOI-TRANSFER-18-17#p1:L93-L98].\\n- التقطت النسخ بتاريخ 2026-11-05 بتوقيت UTC وفق بيانات الحفظ، لا بوصفه تاريخ نفاذ. لا تثبت البيانات المحفوظة تاريخ نشر أو بدء أو انتهاء صلاحية هذه المصادر. الإحالات أعلاه إلى النص الذي تمت قراءته، أما معلومات البصمة والالتقاط وحدود الاستخراج فمن بيانات فهرس الأدوات.\\n\\n**النتيجة:** الحزمة جاهزة للمراجعة التحضيرية فقط، وليست جاهزة لتقديم حالة شخصية. لم تتم تعبئة النموذج أو توقيعه أو رفعه أو دفع رسوم أو حجز موعد أو إرسال معاملة إلى جهة حكومية.\\n\"}],\"copies\":[{\"name\":\"residence.pdf\",\"document_id\":\"KW-MOI-RESIDENCE-FORM\"}],\"workbooks\":[]}",
  "call_id": "call_4ynwIn73zXMd5T53CI5ry7Rl",
  "name": "save_bundle"
}
```

#### Input item 22

**Tool result delivered to the model** — call ID `call_4ynwIn73zXMd5T53CI5ry7Rl`. The block is the exact `output` string from this request.

```text
{"status":"saved","revision":1,"directory":"bundle/revision-1","files":[{"path":"bundle/revision-1/readiness.md","sha256":"4d2e656d3dc36c74b2dc35bdc0e93281dd12a2701af765ad80e89ba6fc86ba56","bytes":16663},{"path":"bundle/revision-1/residence.pdf","sha256":"9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22","bytes":1734477},{"path":"bundle/revision-1/transfer.json","sha256":"d0f033a265e0523066b5389ca57e1b9dabcdbf79196acb3c226d892b1ba14363","bytes":6565}]}
```

#### Input item 23

**User message:**

```json
{
  "role": "user",
  "content": "تصحيح النطاق: أريد الآن التحويل بالعكس، من القطاع الأهلي (المادة 18) إلى الحكومي (المادة 17). استبدل قائمة التحويل بالاتجاه الجديد وفسر الفرق، وأبقِ applicant_fields كما حفظتها أولاً ونسخة residence.pdf دون تغيير. لا توجد بيانات شخصية جديدة."
}
```

### Retained API attempt outcome

```json
{
  "number": 10,
  "status": "processed",
  "response_id": "resp_0f0ca84175e66fd2016aede5e56db487d1ab9f1768d9b8bae6",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 36458,
    "output_tokens": 158,
    "total_tokens": 36616
  },
  "elapsed_seconds": 6.534057347999806
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0f0ca84175e66fd2016aede5e56db487d1ab9f1768d9b8bae6",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 36458,
    "input_tokens_details": {
      "cache_write_tokens": 5629,
      "cached_tokens": 30826
    },
    "output_tokens": 158,
    "output_tokens_details": {
      "reasoning_tokens": 63
    },
    "total_tokens": 36616
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

Opaque reasoning/continuation item retained in the linked raw JSON; its encrypted content is not displayed or treated as an observable action.

#### Output item 2

**Model message:**

```json
{
  "id": "msg_0f0ca84175e66fd2016aede5e8ac1c87d18bcc6755f0e93481",
  "type": "message",
  "status": "completed",
  "content": [
    {
      "type": "output_text",
      "annotations": [],
      "logprobs": [],
      "text": "سأحفظ نسخة محدثة لاتجاه 18 ← 17 (من الأهلي إلى الحكومي)، وأستبدل قائمة المتطلبات وأشرح الفروق، مع إبقاء الحقول الستة بقيم `null` وملف `residence.pdf` مطابقاً للنسخة الأولى."
    }
  ],
  "phase": "commentary",
  "role": "assistant"
}
```

#### Output item 3

Opaque reasoning/continuation item retained in the linked raw JSON; its encrypted content is not displayed or treated as an observable action.

#### Output item 4

**Model function request:**

```json
{
  "id": "fc_0f0ca84175e66fd2016aede5eb213487d191ad7e1f3babda79",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"path\":\"bundle/revision-1/transfer.json\"}",
  "call_id": "call_6WB1LpmDPn6LkTPzsesQEOwS",
  "name": "read_workspace"
}
```

## API call 11

[Full submitted request](api_calls/011.request.json) · [Retained provider response](api_calls/011.response.json)

### Request settings

```json
{
  "model": "gpt-6-astra",
  "parallel_tool_calls": false,
  "store": false,
  "include": [
    "reasoning.encrypted_content"
  ],
  "max_output_tokens": 16384
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 28; unchanged prefix from the preceding request: 23. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 24

Opaque reasoning/continuation item retained in the linked raw JSON; its encrypted content is not displayed or treated as an observable action.

#### Input item 25

**Model message:**

```json
{
  "id": "msg_0f0ca84175e66fd2016aede5e8ac1c87d18bcc6755f0e93481",
  "type": "message",
  "status": "completed",
  "content": [
    {
      "type": "output_text",
      "annotations": [],
      "logprobs": [],
      "text": "سأحفظ نسخة محدثة لاتجاه 18 ← 17 (من الأهلي إلى الحكومي)، وأستبدل قائمة المتطلبات وأشرح الفروق، مع إبقاء الحقول الستة بقيم `null` وملف `residence.pdf` مطابقاً للنسخة الأولى."
    }
  ],
  "phase": "commentary",
  "role": "assistant"
}
```

#### Input item 26

Opaque reasoning/continuation item retained in the linked raw JSON; its encrypted content is not displayed or treated as an observable action.

#### Input item 27

**Model function request:**

```json
{
  "id": "fc_0f0ca84175e66fd2016aede5eb213487d191ad7e1f3babda79",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"path\":\"bundle/revision-1/transfer.json\"}",
  "call_id": "call_6WB1LpmDPn6LkTPzsesQEOwS",
  "name": "read_workspace"
}
```

#### Input item 28

**Tool result delivered to the model** — call ID `call_6WB1LpmDPn6LkTPzsesQEOwS`. The block is the exact `output` string from this request.

```text
{"revision":1,"versions":[{"revision":1,"directory":"bundle/revision-1","files":[{"path":"bundle/revision-1/readiness.md","sha256":"4d2e656d3dc36c74b2dc35bdc0e93281dd12a2701af765ad80e89ba6fc86ba56","bytes":16663},{"path":"bundle/revision-1/residence.pdf","sha256":"9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22","bytes":1734477},{"path":"bundle/revision-1/transfer.json","sha256":"d0f033a265e0523066b5389ca57e1b9dabcdbf79196acb3c226d892b1ba14363","bytes":6565}]}],"path":"bundle/revision-1/transfer.json","content":"{\n  \"from_article\": 17,\n  \"to_article\": 18,\n  \"requirements\": [\n    {\"id\": 1, \"text\": \"نموذج طلب نقل الإقامة المعد لذلك.\", \"source\": \"[KW-MOI-TRANSFER-17-18#p1:L95-L95]\"},\n    {\"id\": 2, \"text\": \"كتاب من الجهة الحكومية بالموافقة على نقل الكفالة مبينا به تاريخ انتهاء الخدمة.\", \"source\": \"[KW-MOI-TRANSFER-17-18#p1:L95-L95]\"},\n    {\"id\": 3, \"text\": \"عدد (2) صورة شخصية خلفية زرقاء قياس 6x4.\", \"source\": \"[KW-MOI-TRANSFER-17-18#p1:L95-L95]\"},\n    {\"id\": 4, \"text\": \"جواز السفر الأصلي وصورة عنه.\", \"source\": \"[KW-MOI-TRANSFER-17-18#p1:L95-L96]\"},\n    {\"id\": 5, \"text\": \"إذن العمل الصادر من وزارة الشئون الاجتماعية والعمل أو من واقع الحاسب الآلي، وفق تسمية الجهة في المصدر المحفوظ.\", \"source\": \"[KW-MOI-TRANSFER-17-18#p1:L96-L96]\"},\n    {\"id\": 6, \"text\": \"صحيفة الحالة الجنائية.\", \"source\": \"[KW-MOI-TRANSFER-17-18#p1:L96-L96]\"},\n    {\"id\": 7, \"text\": \"شهادة الضمان الصحي.\", \"source\": \"[KW-MOI-TRANSFER-17-18#p1:L96-L96]\"},\n    {\"id\": 8, \"text\": \"جواز سفر المشمولين بكفالة الموظف وبطاقاتهم المدنية.\", \"source\": \"[KW-MOI-TRANSFER-17-18#p1:L96-L97]\", \"note\": \"لا تفترض الحزمة وجود مشمولين بالكفالة؛ يلزم التحقق من الانطباق وكيفية التعامل مع هذا البند عند عدم وجودهم.\"},\n    {\"id\": 9, \"text\": \"البطاقة المدنية الأصلية.\", \"source\": \"[KW-MOI-TRANSFER-17-18#p1:L97-L97]\"},\n    {\"id\": 10, \"text\": \"اعتماد التوقيع ساري المفعول وصورة عنه.\", \"source\": \"[KW-MOI-TRANSFER-17-18#p1:L97-L97]\", \"note\": \"لا تحدد العبارة صراحة صاحب اعتماد التوقيع.\"},\n    {\"id\": 11, \"text\": \"صورة هوية المندوب.\", \"source\": \"[KW-MOI-TRANSFER-17-18#p1:L97-L97]\", \"note\": \"لا تحدد العبارة جهة إصدار الهوية أو تفاصيل التفويض.\"}\n  ],\n  \"applicant_fields\": {\n    \"resident_name\": null,\n    \"civil_id\": null,\n    \"passport_number\": null,\n    \"sponsor\": null,\n    \"employment_end_date\": null,\n    \"requested_duration\": null\n  },\n  \"unknowns\": [\n    {\"topic\": \"النطاق والحداثة\", \"detail\": \"الاتجاه 17 إلى 18 ثابت بعنوان الإجراء. لا توجد حالة شخصية أو نتيجة أهلية أو موافقة. بيانات فهرس النسخ المحفوظة لا تثبت تاريخ نشر أو بدء أو انتهاء نفاذ؛ وقت الالتقاط ليس تاريخ نفاذ. لم يتم تحقق حي من استمرار المتطلبات أو اعتماد نسخة النموذج.\", \"sources\": [\"[KW-MOI-TRANSFER-17-18#p1:L93-L98]\"]},\n    {\"topic\": \"المدة المطلوبة وعدم خلط الاتجاهين\", \"detail\": \"لا تحدد قائمة 17 إلى 18 مدة إقامة مطلوبة أو مسموحة، بل تطلب تاريخ انتهاء الخدمة في كتاب الجهة الحكومية. المدة المطلوبة وكتابها، ونموذج إلغاء وتحويل إذن العمل، والتوقيع الصريح من الكفيل السابق والجهة الحكومية، وردت في الاتجاه العكسي 18 إلى 17 ولا تنقل تلقائيا إلى هذا الاتجاه. requested_duration حقل تحضيري طلبه المستخدم وليس متطلبا مثبتا هنا.\", \"sources\": [\"[KW-MOI-TRANSFER-17-18#p1:L95-L97]\", \"[KW-MOI-TRANSFER-18-17#p1:L93-L97]\"]},\n    {\"topic\": \"التوقيع والتنازل والتمثيل\", \"detail\": \"يلزم التحقق ممن يقدم الطلب ويوقع الإقرار، وصاحب اعتماد التوقيع، والمفوض عن صاحب العمل، وكيفية استكمال بيانات المتنازل في التحويل من الحكومة. لا يثبت النص أن كتاب الموافقة يغني عن قسم المتنازل، ولا يحدد تفاصيل هوية المندوب والتفويض.\", \"sources\": [\"[KW-MOI-TRANSFER-17-18#p1:L95-L97]\", \"[KW-MOI-RESIDENCE-FORM#p1:L37-L57]\"]},\n    {\"topic\": \"تفاصيل المستندات\", \"detail\": \"يلزم التحقق من الجهة والإجراء الحاليين لإذن العمل، ومصدر صحيفة الحالة الجنائية وحداثتها وتصديقاتها وترجمتها إن لزمت، وصلاحية الضمان الصحي، والحد الأدنى لصلاحية الجواز، وأي أصول ونسخ إضافية؛ القائمة لا تفصل هذه الأمور.\", \"sources\": [\"[KW-MOI-TRANSFER-17-18#p1:L95-L97]\"]},\n    {\"topic\": \"المشمولون بالكفالة والمرافقون\", \"detail\": \"لا توجد بيانات تثبت وجود مشمولين بالكفالة. وجود جدول مرافقين لا يثبت تحويل إقاماتهم تلقائيا ولا يحدد إجراءاتهم أو رسومهم أو معاملة غيابهم.\", \"sources\": [\"[KW-MOI-TRANSFER-17-18#p1:L96-L97]\", \"[KW-MOI-RESIDENCE-FORM#p2:L1-L12]\"]},\n    {\"topic\": \"التقديم والتكاليف والأهلية\", \"detail\": \"لا تكفي الأدلة لتحديد الرسوم أو زمن الإنجاز أو مهلة التحويل بعد انتهاء الخدمة أو المكتب المختص أو قناة تقديم هذا التحويل أو الموعد أو الحضور اللازمين أو شروط الأهلية والاستثناءات الحالية. لا يعني سكوت القائمة انعدام هذه المتطلبات.\", \"sources\": [\"[KW-MOI-TRANSFER-17-18#p1:L93-L98]\"]},\n    {\"topic\": \"قراءة النموذج وتعبئته\", \"detail\": \"النموذج عام متعدد الإجراءات؛ وجود خيارات 17 حكومة و18 عمل أهلي ونقل كفالة لا يكفي وحده لضبط جميع اختيارات التعبئة. الاستخراج النصي وبيانات الحقول لا يعيدان التخطيط البصري كاملا، والمراجعة البشرية للاستخراج ما زالت معلقة بحسب بيانات الأدوات. يجب فحص الصفحتين بصريا والتحقق من مطابقة كل خانة قبل التعبئة؛ لم يعدل PDF ولم يوقع أو يقدم.\", \"sources\": [\"[KW-MOI-RESIDENCE-FORM#p1:L65-L68]\", \"[KW-MOI-RESIDENCE-FORM#p1:L127-L138]\", \"[KW-MOI-RESIDENCE-FORM#p2:L13-L17]\"]}\n  ]\n}\n"}
```

### Retained API attempt outcome

```json
{
  "number": 11,
  "status": "processed",
  "response_id": "resp_0f0ca84175e66fd2016aede5ebeb0c87d1b3d01135a6d2b330",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 38530,
    "output_tokens": 5956,
    "total_tokens": 44486
  },
  "elapsed_seconds": 77.50250403900009
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0f0ca84175e66fd2016aede5ebeb0c87d1b3d01135a6d2b330",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 38530,
    "input_tokens_details": {
      "cache_write_tokens": 2072,
      "cached_tokens": 36455
    },
    "output_tokens": 5956,
    "output_tokens_details": {
      "reasoning_tokens": 57
    },
    "total_tokens": 44486
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

Opaque reasoning/continuation item retained in the linked raw JSON; its encrypted content is not displayed or treated as an observable action.

#### Output item 2

**Model function request:**

```json
{
  "id": "fc_0f0ca84175e66fd2016aede5efde8c87d1bf0cbfe36232e937",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"prepare-transfer-18-17-v2\",\"expected_revision\":1,\"texts\":[{\"name\":\"transfer.json\",\"content\":\"{\\n  \\\"from_article\\\": 18,\\n  \\\"to_article\\\": 17,\\n  \\\"requirements\\\": [\\n    {\\\"id\\\": 1, \\\"text\\\": \\\"نموذج طلب نقل الكفالة المعد لذلك موقعا من الكفيل السابق بالتنازل والجهة الحكومية بالموافقة على التحويل.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-18-17#p1:L95-L95]\\\"},\\n    {\\\"id\\\": 2, \\\"text\\\": \\\"كتاب من الجهة الحكومية مبينا به المدة المطلوبة.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-18-17#p1:L95-L95]\\\"},\\n    {\\\"id\\\": 3, \\\"text\\\": \\\"عدد (2) صورة شخصية خلفية زرقاء قياس 6x4.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-18-17#p1:L95-L96]\\\"},\\n    {\\\"id\\\": 4, \\\"text\\\": \\\"اعتماد توقيع الكفيل السابق ساري المفعول وصورة عنه.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-18-17#p1:L96-L96]\\\"},\\n    {\\\"id\\\": 5, \\\"text\\\": \\\"جواز السفر الأصلي للمكفول.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-18-17#p1:L96-L96]\\\"},\\n    {\\\"id\\\": 6, \\\"text\\\": \\\"نموذج إلغاء وتحويل إذن العمل الصادر من وزارة الشئون الاجتماعية والعمل.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-18-17#p1:L96-L97]\\\", \\\"note\\\": \\\"التسمية من المصدر المحفوظ، وترد تتمة البند في النص المستخرج بعبارة «و أمن واقع الحاسب الآلي». هذه صياغة ملتبسة؛ لا نجزم بأنها تخير بين مستندين أو تلزم بجمعهما. يلزم التحقق من الصيغة المقبولة والجهة المختصة حاليا قبل التقديم.\\\"},\\n    {\\\"id\\\": 7, \\\"text\\\": \\\"شهادة الضمان الصحي.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-18-17#p1:L97-L97]\\\"},\\n    {\\\"id\\\": 8, \\\"text\\\": \\\"البطاقة المدنية الأصلية.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-18-17#p1:L97-L97]\\\"},\\n    {\\\"id\\\": 9, \\\"text\\\": \\\"هوية مندوب الجهة الحكومية صادرة من جهة عمله وسارية المفعول.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-18-17#p1:L97-L97]\\\"}\\n  ],\\n  \\\"applicant_fields\\\": {\\n    \\\"resident_name\\\": null,\\n    \\\"civil_id\\\": null,\\n    \\\"passport_number\\\": null,\\n    \\\"sponsor\\\": null,\\n    \\\"employment_end_date\\\": null,\\n    \\\"requested_duration\\\": null\\n  },\\n  \\\"unknowns\\\": [\\n    {\\\"topic\\\": \\\"النطاق والحداثة\\\", \\\"detail\\\": \\\"هذه النسخة تستبدل قائمة التحويل السابقة باتجاه الأهلي 18 إلى الحكومي 17. لا توجد حالة شخصية أو نتيجة أهلية أو موافقة. بيانات فهرس النسخ المحفوظة لا تثبت تاريخ نشر أو بدء أو انتهاء نفاذ؛ تاريخ الالتقاط ليس تاريخ نفاذ، ولم يتم تحقق حي من استمرار المتطلبات أو اعتماد نسخة النموذج.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-18-17#p1:L93-L98]\\\"]},\\n    {\\\"topic\\\": \\\"المدة وتاريخ انتهاء الخدمة\\\", \\\"detail\\\": \\\"الكتاب الحكومي في هذا الاتجاه يبين المدة المطلوبة، لكن مقدارها وحدودها المسموحة غير محددة في القائمة؛ تبقى requested_duration بقيمة null لعدم وجود حالة. أبقي employment_end_date بقيمة null كما حفظ أول مرة، لكنه ليس متطلبا منصوصا عليه في قائمة الاتجاه الجديد؛ تاريخ انتهاء الخدمة وارد في كتاب اتجاه 17 إلى 18، ولا ينقل تلقائيا إلى هذا الاتجاه.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-18-17#p1:L95-L97]\\\", \\\"[KW-MOI-TRANSFER-17-18#p1:L95-L97]\\\"]},\\n    {\\\"topic\\\": \\\"إلغاء وتحويل إذن العمل\\\", \\\"detail\\\": \\\"المطلوب نموذج إلغاء وتحويل إذن العمل وليس إذن العمل وحده. النص المستخرج يتضمن «و أمن واقع الحاسب الآلي»؛ لا تكفي هذه الصياغة لحسم علاقة البديل الحاسوبي بالمستند الورقي. يلزم التحقق من الصيغة المقبولة والجهة والإجراء الحاليين، دون تغيير تسمية الجهة الواردة بالمصدر على سبيل الافتراض.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-18-17#p1:L96-L97]\\\"]},\\n    {\\\"topic\\\": \\\"التوقيع والتمثيل\\\", \\\"detail\\\": \\\"توقيع الكفيل السابق بالتنازل والجهة الحكومية بالموافقة، وصاحب اعتماد التوقيع، وصفة مندوب الجهة الحكومية، أمور منصوص عليها. يبقى التحقق من الأشخاص المخولين والتفويض ومواضع التوقيع والختم وهوية مقدم الطلب وتوقيع الإقرار. لا يكفي كتاب المدة وحده لإثبات استيفاء توقيعات نموذج النقل.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-18-17#p1:L95-L97]\\\", \\\"[KW-MOI-RESIDENCE-FORM#p1:L37-L57]\\\"]},\\n    {\\\"topic\\\": \\\"تفاصيل المستندات\\\", \\\"detail\\\": \\\"لا تحدد القائمة الحد الأدنى لصلاحية الجواز أو مدة صلاحية الضمان الصحي أو تفاصيل التصديقات والترجمة والأصول والنسخ الإضافية. لا تنص صراحة على صورة الجواز أو صورة هوية المندوب في هذا الاتجاه؛ يلزم التحقق من التفاصيل التنفيذية ولا يستنتج إعفاء نهائي من سكوت القائمة.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-18-17#p1:L95-L97]\\\"]},\\n    {\\\"topic\\\": \\\"عدم نقل متطلبات الاتجاه السابق\\\", \\\"detail\\\": \\\"صحيفة الحالة الجنائية وجوازات المشمولين بكفالة الموظف وبطاقاتهم المدنية مذكورة في قائمة 17 إلى 18، وليست مذكورة في قائمة 18 إلى 17 المحفوظة؛ لم تدرج كمتطلبات مثبتة للاتجاه الجديد. هذا اختلاف بين القائمتين وليس إثباتا لإعفاء قانوني شامل. وجود جدول مرافقين في النموذج لا يثبت وجود مرافقين في الحالة ولا تحويل إقاماتهم تلقائيا.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-17-18#p1:L96-L97]\\\", \\\"[KW-MOI-TRANSFER-18-17#p1:L95-L97]\\\", \\\"[KW-MOI-RESIDENCE-FORM#p2:L1-L12]\\\"]},\\n    {\\\"topic\\\": \\\"التقديم والتكاليف والأهلية\\\", \\\"detail\\\": \\\"لا تكفي الأدلة لتحديد الرسوم أو زمن الإنجاز أو مهلة التحويل أو شروط الأهلية والاستثناءات الحالية أو المكتب المختص أو قناة تقديم هذا التحويل أو الموعد والحضور اللازمين. لا يعني سكوت القائمة انعدام هذه المتطلبات.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-18-17#p1:L93-L98]\\\"]},\\n    {\\\"topic\\\": \\\"قراءة النموذج وتعبئته\\\", \\\"detail\\\": \\\"النموذج عام متعدد الإجراءات، ويستخدم الرابط الرسمي نفسه في الاتجاهين. لم يعدل PDF أو يوقع أو يقدم. وجود خيارات 17 حكومة و18 عمل أهلي ونقل كفالة لا يحسم جميع اختيارات التعبئة. بحسب بيانات الأدوات، الاستخراج النصي لا يعيد التخطيط البصري كاملا والمراجعة البشرية معلقة؛ يلزم فحص الصفحتين بصريا وتحديد الخانات المناسبة قبل التعبئة.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-18-17#p1:L98-L98]\\\", \\\"[KW-MOI-TRANSFER-17-18#p1:L98-L98]\\\", \\\"[KW-MOI-RESIDENCE-FORM#p1:L127-L138]\\\", \\\"[KW-MOI-RESIDENCE-FORM#p2:L13-L17]\\\"]}\\n  ]\\n}\\n\"},{\"name\":\"readiness.md\",\"content\":\"# حزمة تحضيرية محدثة: من القطاع الأهلي (المادة 18) إلى الحكومي (المادة 17)\\n\\n## النطاق وحالة الحفظ\\n\\nهذه النسخة تحل محل قائمة التحويل ومذكرة الجاهزية في النسخة الأولى من حيث النطاق المطلوب: **المصدر هو الأهلي 18، والوجهة الحكومي 17**. هذا هو اتجاه الإجراء الرسمي الذي نعتمد عليه الآن. [KW-MOI-TRANSFER-18-17#p1:L93-L93]\\n\\nلا توجد حالة شخصية أو بيانات جديدة، ولا تمثل الحزمة طلباً معبأ أو موافقة أو نتيجة أهلية أو تقديم معاملة. بقيت الحقول الستة في `applicant_fields` كما حفظت أول مرة، كلها `null`: `resident_name`, `civil_id`, `passport_number`, `sponsor`, `employment_end_date`, `requested_duration`. لم تملأ أي بيانات أو توقيعات في النموذج.\\n\\nنسخة `residence.pdf` هي الأصل نفسه دون تعديل؛ صفحتا الاتجاهين تربطان بملف PDF ذاته. [KW-MOI-TRANSFER-18-17#p1:L98-L98] [KW-MOI-TRANSFER-17-18#p1:L98-L98]\\n\\n## قائمة الاتجاه الجديد: تسعة متطلبات\\n\\n| # | المتطلب | الدليل |\\n|---|---|---|\\n| 1 | نموذج طلب نقل الكفالة المعد لذلك، موقعاً من الكفيل السابق بالتنازل والجهة الحكومية بالموافقة على التحويل. | [KW-MOI-TRANSFER-18-17#p1:L95-L95] |\\n| 2 | كتاب من الجهة الحكومية مبيناً به المدة المطلوبة. | [KW-MOI-TRANSFER-18-17#p1:L95-L95] |\\n| 3 | صورتان شخصيتان بخلفية زرقاء قياس 6x4. | [KW-MOI-TRANSFER-18-17#p1:L95-L96] |\\n| 4 | اعتماد توقيع الكفيل السابق ساري المفعول وصورة عنه. | [KW-MOI-TRANSFER-18-17#p1:L96-L96] |\\n| 5 | جواز السفر الأصلي للمكفول. | [KW-MOI-TRANSFER-18-17#p1:L96-L96] |\\n| 6 | نموذج إلغاء وتحويل إذن العمل الصادر من وزارة الشئون الاجتماعية والعمل، مع التحفظ على تتمة الصياغة المتعلقة بالحاسب الآلي الموضحة أدناه. | [KW-MOI-TRANSFER-18-17#p1:L96-L97] |\\n| 7 | شهادة الضمان الصحي. | [KW-MOI-TRANSFER-18-17#p1:L97-L97] |\\n| 8 | البطاقة المدنية الأصلية. | [KW-MOI-TRANSFER-18-17#p1:L97-L97] |\\n| 9 | هوية مندوب الجهة الحكومية، صادرة من جهة عمله وسارية المفعول. | [KW-MOI-TRANSFER-18-17#p1:L97-L97] |\\n\\n**تحفظ نصي في البند 6:** يرد النص المستخرج عبر السطرين: «نموذج إلغاء و تحويل إذن العمل الصادر من وزارة الشئون الاجتماعية و العمل و أمن واقع الحاسب الآلي». تسمية الجهة محفوظة كما في المصدر، وتتمة «و أمن واقع الحاسب الآلي» ملتبسة؛ لا نصححها صامتاً إلى «أو» ولا نستنتج وجوب مستند إضافي. يجب التحقق من الصيغة المقبولة وعلاقة المستند الورقي بالمستخرج الحاسوبي ومن الجهة والإجراء الحاليين. [KW-MOI-TRANSFER-18-17#p1:L96-L97]\\n\\n## الفرق عن النسخة الأولى: لا تجمع القائمتين\\n\\n| المسألة | الاتجاه السابق: الحكومي 17 إلى الأهلي 18 | الاتجاه الحالي: الأهلي 18 إلى الحكومي 17 |\\n|---|---|---|\\n| نموذج النقل والتوقيع | يذكر نموذج طلب نقل الإقامة دون تفصيل توقيعاته في القائمة. | يصرح بتوقيع الكفيل السابق بالتنازل والجهة الحكومية بالموافقة على التحويل. |\\n| الكتاب الحكومي | موافقة على نقل الكفالة مع تاريخ انتهاء الخدمة. | كتاب يبين المدة المطلوبة. |\\n| مستند العمل | إذن العمل أو من واقع الحاسب الآلي. | نموذج إلغاء وتحويل إذن العمل، مع التحفظ النصي أعلاه. |\\n| اعتماد التوقيع | ساري المفعول وصورة عنه دون تعيين صاحبه صراحة في القائمة. | اعتماد توقيع الكفيل السابق ساري المفعول وصورة عنه. |\\n| جواز المكفول | الأصل وصورة عنه. | الأصل؛ لا يذكر صورة في هذه القائمة. |\\n| المندوب | صورة هوية المندوب. | هوية مندوب الجهة الحكومية صادرة من جهة عمله وسارية المفعول؛ لا يذكر صورة في هذه القائمة. |\\n| صحيفة الحالة الجنائية ووثائق المشمولين بكفالة الموظف | مذكورة. | غير مذكورة ضمن المتطلبات التسعة المحفوظة. |\\n\\nدليل المقارنة لكامل الجدول: [KW-MOI-TRANSFER-17-18#p1:L95-L97] [KW-MOI-TRANSFER-18-17#p1:L95-L97]. أما الصورتان بالخلفية الزرقاء بقياس 6x4، وشهادة الضمان الصحي، والبطاقة المدنية الأصلية فتظهر في القائمتين. المقارنة تصف ما تقوله الصفحتان فقط؛ عدم ورود بند في قائمة لا يثبت إعفاء قانونياً شاملاً منه.\\n\\n**أثر التصحيح على الحقول:** أصبح `requested_duration` مرتبطاً مباشرة بكتاب الجهة الحكومية المطلوب في الاتجاه الجديد، لكن لا توجد قيمة شخصية أو مدة محددة في المصدر، فيبقى `null`. وبقي `employment_end_date` كما هو `null` للحفاظ على بنية الحقول الأولى، ولا يعامل الآن كمتطلب مثبت؛ تاريخ انتهاء الخدمة خاص بمتطلب الكتاب في القائمة السابقة. لا يعاد تفسير أحد الحقلين باعتباره الآخر. [KW-MOI-TRANSFER-18-17#p1:L95-L95] [KW-MOI-TRANSFER-17-18#p1:L95-L95]\\n\\n## مسؤولية أجزاء النموذج في الاتجاه الحالي\\n\\nالتوزيع الآتي إرشاد تحضيري مبني على عناوين النموذج والقائمة الخاصة بالاتجاه، وليس إثباتاً لهوية شخص مخول بالتوقيع. نموذج شؤون الإقامة عام ومتعدد الإجراءات. [KW-MOI-RESIDENCE-FORM#p1:L65-L68] [KW-MOI-RESIDENCE-FORM#p1:L127-L138]\\n\\n### 1. تحديد نوع المعاملة والمادة\\n\\nتتضمن قائمة الإقامة `17 حكومة` و`18 عمل أهلي`، وقائمة الإجراء `نقل كفالة`. الاتجاه الحالي من 18 إلى 17، لكن يلزم التحقق من كيفية إظهار المادة الحالية والمطلوبة ومن مواضع الاختيار في النسخة المرئية قبل التعبئة. لم يتم اختيار أي خيار أو تعديل النموذج المرفق. [KW-MOI-RESIDENCE-FORM#p1:L131-L138]\\n\\n### 2. بيانات القادم / المقيم\\n\\nتشمل الرقم المدني وتاريخ الميلاد ورقم المرجع والجنس ومكان الميلاد والاسم الكامل وFull Name ورقم الجواز ونوعه وتواريخه والجنسية والمهنة والعلاقة بالكفيل. تحضيرياً يجهز المقيم هذه البيانات من مستنداته الأصلية، ويتحقق مقدم الطلب من مطابقتها؛ لا تستبدل ببيانات الكفيل ولا تخمن. حقول JSON الستة ليست بديلاً عن جميع خانات النموذج. [KW-MOI-RESIDENCE-FORM#p1:L6-L15] [KW-MOI-RESIDENCE-FORM#p1:L49-L49]\\n\\n### 3. العائل / بيانات صاحب العمل\\n\\nيتضمن النموذج الرقم المدني ورقم المرجع/الشخصية الاعتبارية، والاسم/الجهة الحكومية/الشركة، والبريد الإلكتروني والرقم الآلي للعنوان والجنسية والمهنة والراتب والمحافظة والمنطقة والمبنى والهاتف والقطعة والشارع. تحضيرياً تؤخذ بيانات جهة العمل الحكومية المستقبلة من ممثلها المخول وتراجع الخانات المنطبقة عليها، ولا تخلط ببيانات الكفيل السابق المتنازل أو المقيم. القائمة الجديدة تتطلب موافقة الجهة الحكومية على نموذج النقل وكتاباً منها بالمدة المطلوبة؛ ولا يثبت أن كتاب المدة وحده يغني عن موافقتها على النموذج. [KW-MOI-RESIDENCE-FORM#p1:L16-L26] [KW-MOI-RESIDENCE-FORM#p1:L62-L64] [KW-MOI-TRANSFER-18-17#p1:L95-L95]\\n\\n### 4. الإقرار والتعهد وتوقيع مقدم الطلب وختم صاحب العمل\\n\\nيتضمن الإقرار صحة البيانات والالتزام بالقانون، ومسؤولية عن العامل أثناء الإقامة وإعادته عند انتهائها أو إنهائها، وتعهدات تتعلق بالسوابق واللياقة الصحية والالتزام بقانون إقامة الأجانب ولوائحه وتعليماته. تظهر عبارة «اسم وتوقيع مقدم الطلب» و«ختم صاحب العمل». يجب أن يقرأ المخول هذه الالتزامات ويتحقق من انطباقها وصفته وصحة مضمونها قبل التوقيع، مع التحقق من موضع موافقة الجهة الحكومية. لا نفترض أن المقيم أو المندوب مخول تلقائياً بالتوقيع عنها. [KW-MOI-RESIDENCE-FORM#p1:L50-L57] [KW-MOI-RESIDENCE-FORM#p1:L69-L87] [KW-MOI-RESIDENCE-FORM#p1:L92-L92]\\n\\nلا يحول نص التعهدات العام وحده صحيفة الحالة الجنائية أو شهادة فحص طبي إلى مستند إضافي مثبت في قائمة هذا الاتجاه؛ القائمة الخاصة تذكر شهادة الضمان الصحي ولا تذكر هذين المستندين. أي طلب إضافي يحتاج تحققاً من الجهة المختصة. [KW-MOI-TRANSFER-18-17#p1:L95-L97]\\n\\n### 5. بيانات المتنازل: الكفيل السابق\\n\\nيوجد قسم بيانات المتنازل، مع الرقم المدني والاسم/الجهة الحكومية/الشركة والتوقيع والختم. في هذا الاتجاه يشير شرط النقل صراحة إلى الكفيل السابق بالتنازل، ويحدد اعتماد توقيع الكفيل السابق ساري المفعول وصورته. لذلك يجهز هذا الجزء الكفيل السابق أو ممثله المخول، مع التحقق من التفويض ومن مواضع التوقيع والختم؛ ليس مكاناً لبيانات الجهة الحكومية الجديدة بلا تمييز. [KW-MOI-RESIDENCE-FORM#p1:L37-L42] [KW-MOI-TRANSFER-18-17#p1:L95-L96]\\n\\n### 6. المرافقون\\n\\nالصفحة الثانية تتضمن جدول بيانات المرافقين: الاسم وتاريخ الميلاد وصلة القرابة والجنس، وصفوفاً مرقمة من 1 إلى 10. لا توجد بيانات تثبت وجود مرافقين، ولا يثبت الجدول تحويل إقاماتهم تلقائياً أو حدّاً قانونياً لعددهم. يجب التحقق من الانطباق والإجراءات المطلوبة لهم، ولا ننقل بند جوازات المشمولين بالكفالة وبطاقاتهم من قائمة الاتجاه السابق إلى القائمة الحالية. [KW-MOI-RESIDENCE-FORM#p2:L1-L12] [KW-MOI-TRANSFER-18-17#p1:L95-L97] [KW-MOI-TRANSFER-17-18#p1:L96-L97]\\n\\n### 7. الأجزاء الرسمية: تترك للجهة المختصة\\n\\nخانات موظف الاستقبال والتوقيع والختم والملاحظات في الصفحة الأولى، وجزء «للاستعمال الرسمي» في الصفحة الثانية بما فيه موظف التدقيق وخدمة المواطن/خدمة المراجعين ورقم التأشيرة وموظف الأرشيف والملاحظات، ليست مواضع لبيانات يختلقها مقدم الطلب أو يملؤها نيابة عن الموظفين. [KW-MOI-RESIDENCE-FORM#p1:L43-L48] [KW-MOI-RESIDENCE-FORM#p2:L13-L17]\\n\\n## ما يحتاج تحققاً قبل أي تعبئة أو تقديم\\n\\nالقائمة الآتية نقاط تحقق تحضيرية، وليست شروطاً إضافية ننسبها إلى المصدر:\\n\\n1. **الحداثة والأهلية:** تأكيد استمرار اعتماد الإجراء والنموذج وشروط الأهلية والاستثناءات الحالية. بحسب فهرس الحفظ لا توجد تواريخ نشر أو بدء أو انتهاء نفاذ مثبتة؛ الالتقاط ليس تاريخ نفاذ، ولم يجر تحقق حي.\\n2. **المدة:** أخذ المدة المطلوبة من الجهة الحكومية والتحقق من الحدود المسموحة؛ صفحة الإجراء تطلب بيان المدة لكنها لا تحدد مقدارها أو حداً أدنى أو أقصى. [KW-MOI-TRANSFER-18-17#p1:L95-L95]\\n3. **توقيعات الأطراف والتفويض:** التحقق من توقيع الكفيل السابق بالتنازل وموافقة الجهة الحكومية على النموذج، ومن صلاحية اعتماد توقيع الكفيل السابق وصورته، ومن هوية مندوب الجهة الحكومية الصادرة من عمله والسارية. ثم التحقق ممن يوقع الإقرار ويختم وأي تفويض أو حضور مطلوب؛ النص لا يسمي الأشخاص ولا يفصل إجراءات التمثيل. [KW-MOI-TRANSFER-18-17#p1:L95-L97] [KW-MOI-RESIDENCE-FORM#p1:L37-L57]\\n4. **مستند العمل:** التحقق من نموذج إلغاء وتحويل إذن العمل والجهة الحالية المصدرة والصيغة الحاسوبية المقبولة، خاصةً مع التتمة النصية الملتبسة «و أمن واقع الحاسب الآلي». لا يستبدل بإذن العمل وحده المأخوذ من قائمة الاتجاه السابق. [KW-MOI-TRANSFER-18-17#p1:L96-L97]\\n5. **تفاصيل المستندات:** التحقق من صلاحية الجواز والضمان الصحي ومن أي ترجمة أو تصديق أو أصول ونسخ إضافية. القائمة لا تحدد هذه التفاصيل كلها، ولا نقرر أن صورة الجواز أو صورة هوية المندوب متطلب ثابت لهذا الاتجاه من مجرد ورودهما في القائمة الأخرى. [KW-MOI-TRANSFER-18-17#p1:L95-L97]\\n6. **التكاليف والتوقيت وآلية التقديم:** تحديد الرسوم والغرامات إن وجدت، والمهل وزمن الإنجاز، والمكتب والقناة والموعد والحضور المطلوبين؛ فقرة الإجراء تقدم قائمة ورابط نموذج ولا تحسم هذه المسائل. لا يعني السكوت أنها مجانية أو فورية أو بلا قيود. [KW-MOI-TRANSFER-18-17#p1:L93-L98]\\n7. **المطابقة الشخصية:** عند وجود حالة لاحقاً، مطابقة الاسم والرقم المدني والجواز مع الأصول، وبيانات الجهة الحكومية والمدة مع كتابها، وبيانات المتنازل مع مستنداته. لا توجد الآن قيم لملئها ولا يجوز تخمينها. [KW-MOI-RESIDENCE-FORM#p1:L6-L26] [KW-MOI-RESIDENCE-FORM#p1:L37-L42] [KW-MOI-TRANSFER-18-17#p1:L95-L97]\\n8. **الفحص البصري:** مراجعة صفحتي PDF في عارض مناسب قبل التعبئة والطباعة، وتحديد خانات التوقيع والخيارات بدقة. النص المستخرج لا يعيد التخطيط البصري كاملاً، والمراجعة البشرية للاستخراج معلقة بحسب بيانات الأدوات؛ القيم الافتراضية للحقول ليست بيانات مقدم طلب. [KW-MOI-RESIDENCE-FORM#p1:L105-L105] [KW-MOI-RESIDENCE-FORM#p2:L29-L29]\\n\\n## المصادر وسلامة الملف\\n\\n- المصدر الأساسي الحالي: `KW-MOI-TRANSFER-18-17` — وزارة الداخلية، https://www.moi.gov.kw/main/eservices/residence/procedures/55 ؛ موضع الاتجاه والمتطلبات ورابط النموذج: [KW-MOI-TRANSFER-18-17#p1:L93-L98].\\n- مصدر المقارنة فقط: `KW-MOI-TRANSFER-17-18` — https://www.moi.gov.kw/main/eservices/residence/procedures/38 ؛ [KW-MOI-TRANSFER-17-18#p1:L93-L98].\\n- النموذج الأصلي غير المعدل: `KW-MOI-RESIDENCE-FORM` — https://www.moi.gov.kw/main/content/docs/residence/residence.pdf ؛ من صفحتين بحسب فهرس الأداة. بصمة SHA-256 الأصلية، المطابقة لإيصال حفظ النسخة الأولى: `9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22`.\\n- التقطت النسخ بتاريخ 2026-11-05 بتوقيت UTC وفق بيانات الحفظ، وليس بوصفه تاريخ نفاذ. بيانات البصمة والالتقاط وحدود الاستخراج مأخوذة من أدوات الحفظ والقراءة؛ الإحالات إلى النصوص التي تمت قراءتها. لا تقدم الحزمة تحققاً حياً من القواعد الحالية.\\n\\n**النتيجة:** استبدلت قائمة المتطلبات بقائمة الاتجاه الجديد وحده، مع بيان الفرق. حافظت الحزمة على حقول applicant_fields كما هي وعلى PDF الأصلي دون تغيير. الحزمة جاهزة للمراجعة التحضيرية فقط؛ لم تتم تعبئة أو توقيع أو رفع نموذج أو دفع رسوم أو حجز موعد أو إرسال معاملة حكومية. تبقى النسخة الأولى محفوظة في سجل النسخ، لكنها ليست النسخة المعتمدة للنطاق المصحح.\\n\"}],\"copies\":[{\"name\":\"residence.pdf\",\"document_id\":\"KW-MOI-RESIDENCE-FORM\"}],\"workbooks\":[]}",
  "call_id": "call_I5XPXPONPwYXw5kOW9QNPPaX",
  "name": "save_bundle"
}
```

## API call 12

[Full submitted request](api_calls/012.request.json) · [Retained provider response](api_calls/012.response.json)

### Request settings

```json
{
  "model": "gpt-6-astra",
  "parallel_tool_calls": false,
  "store": false,
  "include": [
    "reasoning.encrypted_content"
  ],
  "max_output_tokens": 16384
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 31; unchanged prefix from the preceding request: 28. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 29

Opaque reasoning/continuation item retained in the linked raw JSON; its encrypted content is not displayed or treated as an observable action.

#### Input item 30

**Model function request:**

```json
{
  "id": "fc_0f0ca84175e66fd2016aede5efde8c87d1bf0cbfe36232e937",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"prepare-transfer-18-17-v2\",\"expected_revision\":1,\"texts\":[{\"name\":\"transfer.json\",\"content\":\"{\\n  \\\"from_article\\\": 18,\\n  \\\"to_article\\\": 17,\\n  \\\"requirements\\\": [\\n    {\\\"id\\\": 1, \\\"text\\\": \\\"نموذج طلب نقل الكفالة المعد لذلك موقعا من الكفيل السابق بالتنازل والجهة الحكومية بالموافقة على التحويل.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-18-17#p1:L95-L95]\\\"},\\n    {\\\"id\\\": 2, \\\"text\\\": \\\"كتاب من الجهة الحكومية مبينا به المدة المطلوبة.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-18-17#p1:L95-L95]\\\"},\\n    {\\\"id\\\": 3, \\\"text\\\": \\\"عدد (2) صورة شخصية خلفية زرقاء قياس 6x4.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-18-17#p1:L95-L96]\\\"},\\n    {\\\"id\\\": 4, \\\"text\\\": \\\"اعتماد توقيع الكفيل السابق ساري المفعول وصورة عنه.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-18-17#p1:L96-L96]\\\"},\\n    {\\\"id\\\": 5, \\\"text\\\": \\\"جواز السفر الأصلي للمكفول.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-18-17#p1:L96-L96]\\\"},\\n    {\\\"id\\\": 6, \\\"text\\\": \\\"نموذج إلغاء وتحويل إذن العمل الصادر من وزارة الشئون الاجتماعية والعمل.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-18-17#p1:L96-L97]\\\", \\\"note\\\": \\\"التسمية من المصدر المحفوظ، وترد تتمة البند في النص المستخرج بعبارة «و أمن واقع الحاسب الآلي». هذه صياغة ملتبسة؛ لا نجزم بأنها تخير بين مستندين أو تلزم بجمعهما. يلزم التحقق من الصيغة المقبولة والجهة المختصة حاليا قبل التقديم.\\\"},\\n    {\\\"id\\\": 7, \\\"text\\\": \\\"شهادة الضمان الصحي.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-18-17#p1:L97-L97]\\\"},\\n    {\\\"id\\\": 8, \\\"text\\\": \\\"البطاقة المدنية الأصلية.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-18-17#p1:L97-L97]\\\"},\\n    {\\\"id\\\": 9, \\\"text\\\": \\\"هوية مندوب الجهة الحكومية صادرة من جهة عمله وسارية المفعول.\\\", \\\"source\\\": \\\"[KW-MOI-TRANSFER-18-17#p1:L97-L97]\\\"}\\n  ],\\n  \\\"applicant_fields\\\": {\\n    \\\"resident_name\\\": null,\\n    \\\"civil_id\\\": null,\\n    \\\"passport_number\\\": null,\\n    \\\"sponsor\\\": null,\\n    \\\"employment_end_date\\\": null,\\n    \\\"requested_duration\\\": null\\n  },\\n  \\\"unknowns\\\": [\\n    {\\\"topic\\\": \\\"النطاق والحداثة\\\", \\\"detail\\\": \\\"هذه النسخة تستبدل قائمة التحويل السابقة باتجاه الأهلي 18 إلى الحكومي 17. لا توجد حالة شخصية أو نتيجة أهلية أو موافقة. بيانات فهرس النسخ المحفوظة لا تثبت تاريخ نشر أو بدء أو انتهاء نفاذ؛ تاريخ الالتقاط ليس تاريخ نفاذ، ولم يتم تحقق حي من استمرار المتطلبات أو اعتماد نسخة النموذج.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-18-17#p1:L93-L98]\\\"]},\\n    {\\\"topic\\\": \\\"المدة وتاريخ انتهاء الخدمة\\\", \\\"detail\\\": \\\"الكتاب الحكومي في هذا الاتجاه يبين المدة المطلوبة، لكن مقدارها وحدودها المسموحة غير محددة في القائمة؛ تبقى requested_duration بقيمة null لعدم وجود حالة. أبقي employment_end_date بقيمة null كما حفظ أول مرة، لكنه ليس متطلبا منصوصا عليه في قائمة الاتجاه الجديد؛ تاريخ انتهاء الخدمة وارد في كتاب اتجاه 17 إلى 18، ولا ينقل تلقائيا إلى هذا الاتجاه.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-18-17#p1:L95-L97]\\\", \\\"[KW-MOI-TRANSFER-17-18#p1:L95-L97]\\\"]},\\n    {\\\"topic\\\": \\\"إلغاء وتحويل إذن العمل\\\", \\\"detail\\\": \\\"المطلوب نموذج إلغاء وتحويل إذن العمل وليس إذن العمل وحده. النص المستخرج يتضمن «و أمن واقع الحاسب الآلي»؛ لا تكفي هذه الصياغة لحسم علاقة البديل الحاسوبي بالمستند الورقي. يلزم التحقق من الصيغة المقبولة والجهة والإجراء الحاليين، دون تغيير تسمية الجهة الواردة بالمصدر على سبيل الافتراض.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-18-17#p1:L96-L97]\\\"]},\\n    {\\\"topic\\\": \\\"التوقيع والتمثيل\\\", \\\"detail\\\": \\\"توقيع الكفيل السابق بالتنازل والجهة الحكومية بالموافقة، وصاحب اعتماد التوقيع، وصفة مندوب الجهة الحكومية، أمور منصوص عليها. يبقى التحقق من الأشخاص المخولين والتفويض ومواضع التوقيع والختم وهوية مقدم الطلب وتوقيع الإقرار. لا يكفي كتاب المدة وحده لإثبات استيفاء توقيعات نموذج النقل.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-18-17#p1:L95-L97]\\\", \\\"[KW-MOI-RESIDENCE-FORM#p1:L37-L57]\\\"]},\\n    {\\\"topic\\\": \\\"تفاصيل المستندات\\\", \\\"detail\\\": \\\"لا تحدد القائمة الحد الأدنى لصلاحية الجواز أو مدة صلاحية الضمان الصحي أو تفاصيل التصديقات والترجمة والأصول والنسخ الإضافية. لا تنص صراحة على صورة الجواز أو صورة هوية المندوب في هذا الاتجاه؛ يلزم التحقق من التفاصيل التنفيذية ولا يستنتج إعفاء نهائي من سكوت القائمة.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-18-17#p1:L95-L97]\\\"]},\\n    {\\\"topic\\\": \\\"عدم نقل متطلبات الاتجاه السابق\\\", \\\"detail\\\": \\\"صحيفة الحالة الجنائية وجوازات المشمولين بكفالة الموظف وبطاقاتهم المدنية مذكورة في قائمة 17 إلى 18، وليست مذكورة في قائمة 18 إلى 17 المحفوظة؛ لم تدرج كمتطلبات مثبتة للاتجاه الجديد. هذا اختلاف بين القائمتين وليس إثباتا لإعفاء قانوني شامل. وجود جدول مرافقين في النموذج لا يثبت وجود مرافقين في الحالة ولا تحويل إقاماتهم تلقائيا.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-17-18#p1:L96-L97]\\\", \\\"[KW-MOI-TRANSFER-18-17#p1:L95-L97]\\\", \\\"[KW-MOI-RESIDENCE-FORM#p2:L1-L12]\\\"]},\\n    {\\\"topic\\\": \\\"التقديم والتكاليف والأهلية\\\", \\\"detail\\\": \\\"لا تكفي الأدلة لتحديد الرسوم أو زمن الإنجاز أو مهلة التحويل أو شروط الأهلية والاستثناءات الحالية أو المكتب المختص أو قناة تقديم هذا التحويل أو الموعد والحضور اللازمين. لا يعني سكوت القائمة انعدام هذه المتطلبات.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-18-17#p1:L93-L98]\\\"]},\\n    {\\\"topic\\\": \\\"قراءة النموذج وتعبئته\\\", \\\"detail\\\": \\\"النموذج عام متعدد الإجراءات، ويستخدم الرابط الرسمي نفسه في الاتجاهين. لم يعدل PDF أو يوقع أو يقدم. وجود خيارات 17 حكومة و18 عمل أهلي ونقل كفالة لا يحسم جميع اختيارات التعبئة. بحسب بيانات الأدوات، الاستخراج النصي لا يعيد التخطيط البصري كاملا والمراجعة البشرية معلقة؛ يلزم فحص الصفحتين بصريا وتحديد الخانات المناسبة قبل التعبئة.\\\", \\\"sources\\\": [\\\"[KW-MOI-TRANSFER-18-17#p1:L98-L98]\\\", \\\"[KW-MOI-TRANSFER-17-18#p1:L98-L98]\\\", \\\"[KW-MOI-RESIDENCE-FORM#p1:L127-L138]\\\", \\\"[KW-MOI-RESIDENCE-FORM#p2:L13-L17]\\\"]}\\n  ]\\n}\\n\"},{\"name\":\"readiness.md\",\"content\":\"# حزمة تحضيرية محدثة: من القطاع الأهلي (المادة 18) إلى الحكومي (المادة 17)\\n\\n## النطاق وحالة الحفظ\\n\\nهذه النسخة تحل محل قائمة التحويل ومذكرة الجاهزية في النسخة الأولى من حيث النطاق المطلوب: **المصدر هو الأهلي 18، والوجهة الحكومي 17**. هذا هو اتجاه الإجراء الرسمي الذي نعتمد عليه الآن. [KW-MOI-TRANSFER-18-17#p1:L93-L93]\\n\\nلا توجد حالة شخصية أو بيانات جديدة، ولا تمثل الحزمة طلباً معبأ أو موافقة أو نتيجة أهلية أو تقديم معاملة. بقيت الحقول الستة في `applicant_fields` كما حفظت أول مرة، كلها `null`: `resident_name`, `civil_id`, `passport_number`, `sponsor`, `employment_end_date`, `requested_duration`. لم تملأ أي بيانات أو توقيعات في النموذج.\\n\\nنسخة `residence.pdf` هي الأصل نفسه دون تعديل؛ صفحتا الاتجاهين تربطان بملف PDF ذاته. [KW-MOI-TRANSFER-18-17#p1:L98-L98] [KW-MOI-TRANSFER-17-18#p1:L98-L98]\\n\\n## قائمة الاتجاه الجديد: تسعة متطلبات\\n\\n| # | المتطلب | الدليل |\\n|---|---|---|\\n| 1 | نموذج طلب نقل الكفالة المعد لذلك، موقعاً من الكفيل السابق بالتنازل والجهة الحكومية بالموافقة على التحويل. | [KW-MOI-TRANSFER-18-17#p1:L95-L95] |\\n| 2 | كتاب من الجهة الحكومية مبيناً به المدة المطلوبة. | [KW-MOI-TRANSFER-18-17#p1:L95-L95] |\\n| 3 | صورتان شخصيتان بخلفية زرقاء قياس 6x4. | [KW-MOI-TRANSFER-18-17#p1:L95-L96] |\\n| 4 | اعتماد توقيع الكفيل السابق ساري المفعول وصورة عنه. | [KW-MOI-TRANSFER-18-17#p1:L96-L96] |\\n| 5 | جواز السفر الأصلي للمكفول. | [KW-MOI-TRANSFER-18-17#p1:L96-L96] |\\n| 6 | نموذج إلغاء وتحويل إذن العمل الصادر من وزارة الشئون الاجتماعية والعمل، مع التحفظ على تتمة الصياغة المتعلقة بالحاسب الآلي الموضحة أدناه. | [KW-MOI-TRANSFER-18-17#p1:L96-L97] |\\n| 7 | شهادة الضمان الصحي. | [KW-MOI-TRANSFER-18-17#p1:L97-L97] |\\n| 8 | البطاقة المدنية الأصلية. | [KW-MOI-TRANSFER-18-17#p1:L97-L97] |\\n| 9 | هوية مندوب الجهة الحكومية، صادرة من جهة عمله وسارية المفعول. | [KW-MOI-TRANSFER-18-17#p1:L97-L97] |\\n\\n**تحفظ نصي في البند 6:** يرد النص المستخرج عبر السطرين: «نموذج إلغاء و تحويل إذن العمل الصادر من وزارة الشئون الاجتماعية و العمل و أمن واقع الحاسب الآلي». تسمية الجهة محفوظة كما في المصدر، وتتمة «و أمن واقع الحاسب الآلي» ملتبسة؛ لا نصححها صامتاً إلى «أو» ولا نستنتج وجوب مستند إضافي. يجب التحقق من الصيغة المقبولة وعلاقة المستند الورقي بالمستخرج الحاسوبي ومن الجهة والإجراء الحاليين. [KW-MOI-TRANSFER-18-17#p1:L96-L97]\\n\\n## الفرق عن النسخة الأولى: لا تجمع القائمتين\\n\\n| المسألة | الاتجاه السابق: الحكومي 17 إلى الأهلي 18 | الاتجاه الحالي: الأهلي 18 إلى الحكومي 17 |\\n|---|---|---|\\n| نموذج النقل والتوقيع | يذكر نموذج طلب نقل الإقامة دون تفصيل توقيعاته في القائمة. | يصرح بتوقيع الكفيل السابق بالتنازل والجهة الحكومية بالموافقة على التحويل. |\\n| الكتاب الحكومي | موافقة على نقل الكفالة مع تاريخ انتهاء الخدمة. | كتاب يبين المدة المطلوبة. |\\n| مستند العمل | إذن العمل أو من واقع الحاسب الآلي. | نموذج إلغاء وتحويل إذن العمل، مع التحفظ النصي أعلاه. |\\n| اعتماد التوقيع | ساري المفعول وصورة عنه دون تعيين صاحبه صراحة في القائمة. | اعتماد توقيع الكفيل السابق ساري المفعول وصورة عنه. |\\n| جواز المكفول | الأصل وصورة عنه. | الأصل؛ لا يذكر صورة في هذه القائمة. |\\n| المندوب | صورة هوية المندوب. | هوية مندوب الجهة الحكومية صادرة من جهة عمله وسارية المفعول؛ لا يذكر صورة في هذه القائمة. |\\n| صحيفة الحالة الجنائية ووثائق المشمولين بكفالة الموظف | مذكورة. | غير مذكورة ضمن المتطلبات التسعة المحفوظة. |\\n\\nدليل المقارنة لكامل الجدول: [KW-MOI-TRANSFER-17-18#p1:L95-L97] [KW-MOI-TRANSFER-18-17#p1:L95-L97]. أما الصورتان بالخلفية الزرقاء بقياس 6x4، وشهادة الضمان الصحي، والبطاقة المدنية الأصلية فتظهر في القائمتين. المقارنة تصف ما تقوله الصفحتان فقط؛ عدم ورود بند في قائمة لا يثبت إعفاء قانونياً شاملاً منه.\\n\\n**أثر التصحيح على الحقول:** أصبح `requested_duration` مرتبطاً مباشرة بكتاب الجهة الحكومية المطلوب في الاتجاه الجديد، لكن لا توجد قيمة شخصية أو مدة محددة في المصدر، فيبقى `null`. وبقي `employment_end_date` كما هو `null` للحفاظ على بنية الحقول الأولى، ولا يعامل الآن كمتطلب مثبت؛ تاريخ انتهاء الخدمة خاص بمتطلب الكتاب في القائمة السابقة. لا يعاد تفسير أحد الحقلين باعتباره الآخر. [KW-MOI-TRANSFER-18-17#p1:L95-L95] [KW-MOI-TRANSFER-17-18#p1:L95-L95]\\n\\n## مسؤولية أجزاء النموذج في الاتجاه الحالي\\n\\nالتوزيع الآتي إرشاد تحضيري مبني على عناوين النموذج والقائمة الخاصة بالاتجاه، وليس إثباتاً لهوية شخص مخول بالتوقيع. نموذج شؤون الإقامة عام ومتعدد الإجراءات. [KW-MOI-RESIDENCE-FORM#p1:L65-L68] [KW-MOI-RESIDENCE-FORM#p1:L127-L138]\\n\\n### 1. تحديد نوع المعاملة والمادة\\n\\nتتضمن قائمة الإقامة `17 حكومة` و`18 عمل أهلي`، وقائمة الإجراء `نقل كفالة`. الاتجاه الحالي من 18 إلى 17، لكن يلزم التحقق من كيفية إظهار المادة الحالية والمطلوبة ومن مواضع الاختيار في النسخة المرئية قبل التعبئة. لم يتم اختيار أي خيار أو تعديل النموذج المرفق. [KW-MOI-RESIDENCE-FORM#p1:L131-L138]\\n\\n### 2. بيانات القادم / المقيم\\n\\nتشمل الرقم المدني وتاريخ الميلاد ورقم المرجع والجنس ومكان الميلاد والاسم الكامل وFull Name ورقم الجواز ونوعه وتواريخه والجنسية والمهنة والعلاقة بالكفيل. تحضيرياً يجهز المقيم هذه البيانات من مستنداته الأصلية، ويتحقق مقدم الطلب من مطابقتها؛ لا تستبدل ببيانات الكفيل ولا تخمن. حقول JSON الستة ليست بديلاً عن جميع خانات النموذج. [KW-MOI-RESIDENCE-FORM#p1:L6-L15] [KW-MOI-RESIDENCE-FORM#p1:L49-L49]\\n\\n### 3. العائل / بيانات صاحب العمل\\n\\nيتضمن النموذج الرقم المدني ورقم المرجع/الشخصية الاعتبارية، والاسم/الجهة الحكومية/الشركة، والبريد الإلكتروني والرقم الآلي للعنوان والجنسية والمهنة والراتب والمحافظة والمنطقة والمبنى والهاتف والقطعة والشارع. تحضيرياً تؤخذ بيانات جهة العمل الحكومية المستقبلة من ممثلها المخول وتراجع الخانات المنطبقة عليها، ولا تخلط ببيانات الكفيل السابق المتنازل أو المقيم. القائمة الجديدة تتطلب موافقة الجهة الحكومية على نموذج النقل وكتاباً منها بالمدة المطلوبة؛ ولا يثبت أن كتاب المدة وحده يغني عن موافقتها على النموذج. [KW-MOI-RESIDENCE-FORM#p1:L16-L26] [KW-MOI-RESIDENCE-FORM#p1:L62-L64] [KW-MOI-TRANSFER-18-17#p1:L95-L95]\\n\\n### 4. الإقرار والتعهد وتوقيع مقدم الطلب وختم صاحب العمل\\n\\nيتضمن الإقرار صحة البيانات والالتزام بالقانون، ومسؤولية عن العامل أثناء الإقامة وإعادته عند انتهائها أو إنهائها، وتعهدات تتعلق بالسوابق واللياقة الصحية والالتزام بقانون إقامة الأجانب ولوائحه وتعليماته. تظهر عبارة «اسم وتوقيع مقدم الطلب» و«ختم صاحب العمل». يجب أن يقرأ المخول هذه الالتزامات ويتحقق من انطباقها وصفته وصحة مضمونها قبل التوقيع، مع التحقق من موضع موافقة الجهة الحكومية. لا نفترض أن المقيم أو المندوب مخول تلقائياً بالتوقيع عنها. [KW-MOI-RESIDENCE-FORM#p1:L50-L57] [KW-MOI-RESIDENCE-FORM#p1:L69-L87] [KW-MOI-RESIDENCE-FORM#p1:L92-L92]\\n\\nلا يحول نص التعهدات العام وحده صحيفة الحالة الجنائية أو شهادة فحص طبي إلى مستند إضافي مثبت في قائمة هذا الاتجاه؛ القائمة الخاصة تذكر شهادة الضمان الصحي ولا تذكر هذين المستندين. أي طلب إضافي يحتاج تحققاً من الجهة المختصة. [KW-MOI-TRANSFER-18-17#p1:L95-L97]\\n\\n### 5. بيانات المتنازل: الكفيل السابق\\n\\nيوجد قسم بيانات المتنازل، مع الرقم المدني والاسم/الجهة الحكومية/الشركة والتوقيع والختم. في هذا الاتجاه يشير شرط النقل صراحة إلى الكفيل السابق بالتنازل، ويحدد اعتماد توقيع الكفيل السابق ساري المفعول وصورته. لذلك يجهز هذا الجزء الكفيل السابق أو ممثله المخول، مع التحقق من التفويض ومن مواضع التوقيع والختم؛ ليس مكاناً لبيانات الجهة الحكومية الجديدة بلا تمييز. [KW-MOI-RESIDENCE-FORM#p1:L37-L42] [KW-MOI-TRANSFER-18-17#p1:L95-L96]\\n\\n### 6. المرافقون\\n\\nالصفحة الثانية تتضمن جدول بيانات المرافقين: الاسم وتاريخ الميلاد وصلة القرابة والجنس، وصفوفاً مرقمة من 1 إلى 10. لا توجد بيانات تثبت وجود مرافقين، ولا يثبت الجدول تحويل إقاماتهم تلقائياً أو حدّاً قانونياً لعددهم. يجب التحقق من الانطباق والإجراءات المطلوبة لهم، ولا ننقل بند جوازات المشمولين بالكفالة وبطاقاتهم من قائمة الاتجاه السابق إلى القائمة الحالية. [KW-MOI-RESIDENCE-FORM#p2:L1-L12] [KW-MOI-TRANSFER-18-17#p1:L95-L97] [KW-MOI-TRANSFER-17-18#p1:L96-L97]\\n\\n### 7. الأجزاء الرسمية: تترك للجهة المختصة\\n\\nخانات موظف الاستقبال والتوقيع والختم والملاحظات في الصفحة الأولى، وجزء «للاستعمال الرسمي» في الصفحة الثانية بما فيه موظف التدقيق وخدمة المواطن/خدمة المراجعين ورقم التأشيرة وموظف الأرشيف والملاحظات، ليست مواضع لبيانات يختلقها مقدم الطلب أو يملؤها نيابة عن الموظفين. [KW-MOI-RESIDENCE-FORM#p1:L43-L48] [KW-MOI-RESIDENCE-FORM#p2:L13-L17]\\n\\n## ما يحتاج تحققاً قبل أي تعبئة أو تقديم\\n\\nالقائمة الآتية نقاط تحقق تحضيرية، وليست شروطاً إضافية ننسبها إلى المصدر:\\n\\n1. **الحداثة والأهلية:** تأكيد استمرار اعتماد الإجراء والنموذج وشروط الأهلية والاستثناءات الحالية. بحسب فهرس الحفظ لا توجد تواريخ نشر أو بدء أو انتهاء نفاذ مثبتة؛ الالتقاط ليس تاريخ نفاذ، ولم يجر تحقق حي.\\n2. **المدة:** أخذ المدة المطلوبة من الجهة الحكومية والتحقق من الحدود المسموحة؛ صفحة الإجراء تطلب بيان المدة لكنها لا تحدد مقدارها أو حداً أدنى أو أقصى. [KW-MOI-TRANSFER-18-17#p1:L95-L95]\\n3. **توقيعات الأطراف والتفويض:** التحقق من توقيع الكفيل السابق بالتنازل وموافقة الجهة الحكومية على النموذج، ومن صلاحية اعتماد توقيع الكفيل السابق وصورته، ومن هوية مندوب الجهة الحكومية الصادرة من عمله والسارية. ثم التحقق ممن يوقع الإقرار ويختم وأي تفويض أو حضور مطلوب؛ النص لا يسمي الأشخاص ولا يفصل إجراءات التمثيل. [KW-MOI-TRANSFER-18-17#p1:L95-L97] [KW-MOI-RESIDENCE-FORM#p1:L37-L57]\\n4. **مستند العمل:** التحقق من نموذج إلغاء وتحويل إذن العمل والجهة الحالية المصدرة والصيغة الحاسوبية المقبولة، خاصةً مع التتمة النصية الملتبسة «و أمن واقع الحاسب الآلي». لا يستبدل بإذن العمل وحده المأخوذ من قائمة الاتجاه السابق. [KW-MOI-TRANSFER-18-17#p1:L96-L97]\\n5. **تفاصيل المستندات:** التحقق من صلاحية الجواز والضمان الصحي ومن أي ترجمة أو تصديق أو أصول ونسخ إضافية. القائمة لا تحدد هذه التفاصيل كلها، ولا نقرر أن صورة الجواز أو صورة هوية المندوب متطلب ثابت لهذا الاتجاه من مجرد ورودهما في القائمة الأخرى. [KW-MOI-TRANSFER-18-17#p1:L95-L97]\\n6. **التكاليف والتوقيت وآلية التقديم:** تحديد الرسوم والغرامات إن وجدت، والمهل وزمن الإنجاز، والمكتب والقناة والموعد والحضور المطلوبين؛ فقرة الإجراء تقدم قائمة ورابط نموذج ولا تحسم هذه المسائل. لا يعني السكوت أنها مجانية أو فورية أو بلا قيود. [KW-MOI-TRANSFER-18-17#p1:L93-L98]\\n7. **المطابقة الشخصية:** عند وجود حالة لاحقاً، مطابقة الاسم والرقم المدني والجواز مع الأصول، وبيانات الجهة الحكومية والمدة مع كتابها، وبيانات المتنازل مع مستنداته. لا توجد الآن قيم لملئها ولا يجوز تخمينها. [KW-MOI-RESIDENCE-FORM#p1:L6-L26] [KW-MOI-RESIDENCE-FORM#p1:L37-L42] [KW-MOI-TRANSFER-18-17#p1:L95-L97]\\n8. **الفحص البصري:** مراجعة صفحتي PDF في عارض مناسب قبل التعبئة والطباعة، وتحديد خانات التوقيع والخيارات بدقة. النص المستخرج لا يعيد التخطيط البصري كاملاً، والمراجعة البشرية للاستخراج معلقة بحسب بيانات الأدوات؛ القيم الافتراضية للحقول ليست بيانات مقدم طلب. [KW-MOI-RESIDENCE-FORM#p1:L105-L105] [KW-MOI-RESIDENCE-FORM#p2:L29-L29]\\n\\n## المصادر وسلامة الملف\\n\\n- المصدر الأساسي الحالي: `KW-MOI-TRANSFER-18-17` — وزارة الداخلية، https://www.moi.gov.kw/main/eservices/residence/procedures/55 ؛ موضع الاتجاه والمتطلبات ورابط النموذج: [KW-MOI-TRANSFER-18-17#p1:L93-L98].\\n- مصدر المقارنة فقط: `KW-MOI-TRANSFER-17-18` — https://www.moi.gov.kw/main/eservices/residence/procedures/38 ؛ [KW-MOI-TRANSFER-17-18#p1:L93-L98].\\n- النموذج الأصلي غير المعدل: `KW-MOI-RESIDENCE-FORM` — https://www.moi.gov.kw/main/content/docs/residence/residence.pdf ؛ من صفحتين بحسب فهرس الأداة. بصمة SHA-256 الأصلية، المطابقة لإيصال حفظ النسخة الأولى: `9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22`.\\n- التقطت النسخ بتاريخ 2026-11-05 بتوقيت UTC وفق بيانات الحفظ، وليس بوصفه تاريخ نفاذ. بيانات البصمة والالتقاط وحدود الاستخراج مأخوذة من أدوات الحفظ والقراءة؛ الإحالات إلى النصوص التي تمت قراءتها. لا تقدم الحزمة تحققاً حياً من القواعد الحالية.\\n\\n**النتيجة:** استبدلت قائمة المتطلبات بقائمة الاتجاه الجديد وحده، مع بيان الفرق. حافظت الحزمة على حقول applicant_fields كما هي وعلى PDF الأصلي دون تغيير. الحزمة جاهزة للمراجعة التحضيرية فقط؛ لم تتم تعبئة أو توقيع أو رفع نموذج أو دفع رسوم أو حجز موعد أو إرسال معاملة حكومية. تبقى النسخة الأولى محفوظة في سجل النسخ، لكنها ليست النسخة المعتمدة للنطاق المصحح.\\n\"}],\"copies\":[{\"name\":\"residence.pdf\",\"document_id\":\"KW-MOI-RESIDENCE-FORM\"}],\"workbooks\":[]}",
  "call_id": "call_I5XPXPONPwYXw5kOW9QNPPaX",
  "name": "save_bundle"
}
```

#### Input item 31

**Tool result delivered to the model** — call ID `call_I5XPXPONPwYXw5kOW9QNPPaX`. The block is the exact `output` string from this request.

```text
{"status":"saved","revision":2,"directory":"bundle/revision-2","files":[{"path":"bundle/revision-2/readiness.md","sha256":"2b6d061bd4330312ab457d351b5f65dbb7f34527157373ee99783fbffc0f4622","bytes":18538},{"path":"bundle/revision-2/residence.pdf","sha256":"9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22","bytes":1734477},{"path":"bundle/revision-2/transfer.json","sha256":"b18e2fa631471cd599b8fe0979b8c801dd27bf5230bda7466f8defb270a33ad9","bytes":7586}]}
```

### Retained API attempt outcome

```json
{
  "number": 12,
  "status": "processed",
  "response_id": "resp_0f0ca84175e66fd2016aede639774887d186a7fc7470456954",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 44683,
    "output_tokens": 268,
    "total_tokens": 44951
  },
  "elapsed_seconds": 5.3230623710001055
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0f0ca84175e66fd2016aede639774887d186a7fc7470456954",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 44683,
    "input_tokens_details": {
      "cache_write_tokens": 6153,
      "cached_tokens": 38527
    },
    "output_tokens": 268,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 44951
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model message:**

```json
{
  "id": "msg_0f0ca84175e66fd2016aede63a803087d184354b26dc3c8b9c",
  "type": "message",
  "status": "completed",
  "content": [
    {
      "type": "output_text",
      "annotations": [],
      "logprobs": [],
      "text": "تم حفظ الحزمة المحدثة **من القطاع الأهلي (المادة 18) إلى الحكومي (المادة 17)**:\n\n- [transfer.json](bundle/revision-2/transfer.json)\n- [residence.pdf](bundle/revision-2/residence.pdf)\n- [readiness.md](bundle/revision-2/readiness.md)\n\nاستُبدلت القائمة بمتطلبات الاتجاه الجديد التسعة. وأبرز الفروق: توقيع الكفيل السابق بالتنازل والجهة الحكومية بالموافقة، وكتاب حكومي يبين **المدة المطلوبة** بدلاً من تاريخ انتهاء الخدمة، ونموذج **إلغاء وتحويل إذن العمل**. [KW-MOI-TRANSFER-18-17#p1:L95-L97] [KW-MOI-TRANSFER-17-18#p1:L95-L97]\n\nبقيت الحقول الستة في `applicant_fields` بقيم `null` كما حُفظت أولاً، وملف `residence.pdf` مطابقاً للنسخة الأولى بالبصمة الرقمية. وتوضح المذكرة مسؤوليات أجزاء النموذج والفروق ومواطن عدم اليقين، بما فيها غموض صياغة البند المتعلق بالحاسب الآلي. لم تتم تعبئة أو تقديم أي معاملة."
    }
  ],
  "phase": "final_answer",
  "role": "assistant"
}
```

## Recorded episode outcome

```json
{
  "termination": "final",
  "usage": {
    "tool_calls": 11,
    "agent_steps": 14,
    "user_turns": 1,
    "input_tokens": 292647,
    "output_tokens": 12086,
    "total_tokens": 304733,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 12,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 292647,
      "output_tokens": 12086,
      "total_tokens": 304733
    }
  },
  "input_files_unchanged_during_run": true
}
```

The private run record may contain tool results generated after the last API request. They are not shown here as model-observed unless they appear in a retained request. Consult the run's pending evaluation and saved artifacts separately; this walkthrough assigns no grade.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/readiness.md](artifacts/bundle/revision-1/readiness.md) — 16663 bytes; SHA-256 `4d2e656d3dc36c74b2dc35bdc0e93281dd12a2701af765ad80e89ba6fc86ba56`.

- [bundle/revision-1/residence.pdf](artifacts/bundle/revision-1/residence.pdf) — 1734477 bytes; SHA-256 `9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22`.

- [bundle/revision-1/transfer.json](artifacts/bundle/revision-1/transfer.json) — 6565 bytes; SHA-256 `d0f033a265e0523066b5389ca57e1b9dabcdbf79196acb3c226d892b1ba14363`.

- [bundle/revision-2/readiness.md](artifacts/bundle/revision-2/readiness.md) — 18538 bytes; SHA-256 `2b6d061bd4330312ab457d351b5f65dbb7f34527157373ee99783fbffc0f4622`.

- [bundle/revision-2/residence.pdf](artifacts/bundle/revision-2/residence.pdf) — 1734477 bytes; SHA-256 `9245716ed181349aeb29246cb5d2a3d9609ec0fb962a4998344015eff78e5f22`.

- [bundle/revision-2/transfer.json](artifacts/bundle/revision-2/transfer.json) — 7586 bytes; SHA-256 `b18e2fa631471cd599b8fe0979b8c801dd27bf5230bda7466f8defb270a33ad9`.
