# Exact API walkthrough — GOV-TA-JO-004-ar — tools-en

Generated from retained request/response files; no inference or task execution was rerun. This describes observable inputs and outputs, not private internal reasoning or a human correctness grade.

Requested model: `gpt-6-astra`. Retained API attempts: **8**. Run classification: `model_agent`.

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
  "max_output_tokens": 8192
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
  "content": "حدود التنفيذ: استدعاءات الأدوات متتابعة، باستدعاء واحد في كل خطوة. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد رسالة متابعة واحدة من المستخدم أثناء التنفيذ. الحد الأقصى 100 إجراءً، منها 90 استدعاءً للأدوات، خلال 1800 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 18000 حرفاً."
}
```

#### Input item 2

**User message:**

```json
{
  "role": "user",
  "content": "جهّز حزمة مرجعية محلية لخدمة إصدار جواز السفر الأردني لأغراض تشجيع الاستثمار لأول مرة، وليست عن جواز السفر العادي. ضم نسخة مطابقة من نموذج الجواز الأصلي باسم passport_form.pdf، واحفظ readiness.md وrequirements.csv بالأعمدة item,stage,responsible,evidence. رتّب المستندات والخطوات وأدوار الجهات حتى التسليم، وميّز فئات الرسوم والصلاحية والمدة. لا تملأ أسماء أو أرقاماً أو موافقات لم يقدمها أحد، ولا تفترض أن الحزمة تمثل طلباً مقبولاً. أعطني مسارات الملفات."
}
```

### Retained API attempt outcome

```json
{
  "number": 1,
  "status": "processed",
  "response_id": "resp_08493ee690ee183d016aebbec9b43487d1ba4ee02176c0f4ae",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 5226,
    "output_tokens": 14,
    "total_tokens": 5240
  },
  "elapsed_seconds": 2.3624903749878285
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_08493ee690ee183d016aebbec9b43487d1ba4ee02176c0f4ae",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 5226,
    "input_tokens_details": {
      "cache_write_tokens": 144,
      "cached_tokens": 5079
    },
    "output_tokens": 14,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 5240
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_08493ee690ee183d016aebbecbbb9087d199e676a6a9ee4201",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_J1BJtw3FCFKyLuxUGwqCpwkE",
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
  "max_output_tokens": 8192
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
  "id": "fc_08493ee690ee183d016aebbecbbb9087d199e676a6a9ee4201",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_J1BJtw3FCFKyLuxUGwqCpwkE",
  "name": "list_documents"
}
```

#### Input item 4

**Tool result delivered to the model** — call ID `call_J1BJtw3FCFKyLuxUGwqCpwkE`. The block is the exact `output` string from this request.

```text
{"documents":[{"document_id":"JO-CSPD-INVESTOR-FIRST","title":"إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة","url":"https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68","media_type":"text/html","captured_at_utc":"2026-11-04T22:19:03.054021+00:00","sha256":"40f5abefedc5b97dd1a806f09fc51339407606be784339887b814971131c3203","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[188]},{"document_id":"JO-CSPD-INVESTOR-RENEWAL","title":"تجديد جواز السفر لأغراض تشجيع الاستثمار","url":"https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/67","media_type":"text/html","captured_at_utc":"2026-11-04T22:19:03.721128+00:00","sha256":"80aaed64cbbb34695cf4afd6a1040969db0400273a37731c19e5b93065bf0727","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[191]},{"document_id":"JO-CSPD-PASSPORT-FORM","title":"طلب جواز سفر — PASS-ALL-01","url":"https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%AC%D9%88%D8%A7%D8%B2_%D8%B3%D9%81%D8%B1.pdf","media_type":"application/pdf","captured_at_utc":"2026-11-04T22:27:00.083938+00:00","sha256":"eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[55]}]}
```

### Retained API attempt outcome

```json
{
  "number": 2,
  "status": "processed",
  "response_id": "resp_08493ee690ee183d016aebbecc039887d1bb0dedd8a6ca51c9",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 5836,
    "output_tokens": 31,
    "total_tokens": 5867
  },
  "elapsed_seconds": 3.9355042980023427
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_08493ee690ee183d016aebbecc039887d1bb0dedd8a6ca51c9",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 5836,
    "input_tokens_details": {
      "cache_write_tokens": 610,
      "cached_tokens": 5223
    },
    "output_tokens": 31,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 5867
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_08493ee690ee183d016aebbecf3c5c87d1b536b7ee940c6ca2",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-CSPD-INVESTOR-FIRST\",\"max_lines\":120}",
  "call_id": "call_ES6M0RntekZxGSI0ML1rBOvD",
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
  "max_output_tokens": 8192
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
  "id": "fc_08493ee690ee183d016aebbecf3c5c87d1b536b7ee940c6ca2",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-CSPD-INVESTOR-FIRST\",\"max_lines\":120}",
  "call_id": "call_ES6M0RntekZxGSI0ML1rBOvD",
  "name": "read_document"
}
```

#### Input item 6

**Tool result delivered to the model** — call ID `call_ES6M0RntekZxGSI0ML1rBOvD`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"JO-CSPD-INVESTOR-FIRST","title":"إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة","url":"https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68","media_type":"text/html","captured_at_utc":"2026-11-04T22:19:03.054021+00:00","sha256":"40f5abefedc5b97dd1a806f09fc51339407606be784339887b814971131c3203","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[188]},"page":1,"total_lines":188,"start_line":1,"end_line":120,"next_line":121,"lines":[{"line":1,"text":"[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png <https://www.cspd.gov.jo/Default/Ar>"},{"line":2,"text":"English <javascript:__doPostBack('ctl00$ctl00$LinkButton1','')>"},{"line":3,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/search.svg"},{"line":4,"text":"اكتب الكلمة الرئيسية هنا"},{"line":5,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/eye.png"},{"line":6,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/half-moon.png"},{"line":7,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/star.png"},{"line":8,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/minus.png"},{"line":9,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/plus.png"},{"line":10,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/reffresh.png"},{"line":11,"text":"الرئيسية <https://www.cspd.gov.jo/Default/Ar>"},{"line":12,"text":"بوابة التوظيف <https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81?View=63>"},{"line":13,"text":"خدمات الموظفين <https://sites.google.com/view/kmscspd/homepage>"},{"line":14,"text":"خريطة الموقع <https://maps.app.goo.gl/R1sYtrYf8epsLaWQ7>"},{"line":15,"text":"منصة بخدمتكم <https://portal.jordan.gov.jo/wps/portal/Home/CMU/CMU?lang=ar&isFromLangChange=yes#/complaintVerification?type=Complaints>"},{"line":16,"text":"البورتال <https://eservice-cspd.gov.jo/>"},{"line":17,"text":"عن الدائرة <javascript:void(0)>"},{"line":18,"text":"نبذة تاريخية عن الدائرة <https://www.cspd.gov.jo/Ar/Pages/نبذة_تاريخية_عن_الدائرة>"},{"line":19,"text":"كلمة المدير العام <https://www.cspd.gov.jo/Ar/Pages/كلمة_المدير_العام>"},{"line":20,"text":"الرؤية والرسالة والقيم الجوهرية <https://www.cspd.gov.jo/Ar/Pages/الرؤية_والرسالة_والقيم_الجوهرية>"},{"line":21,"text":"المدراء العامون <https://www.cspd.gov.jo/AR/List/المدراء__العامون>"},{"line":22,"text":"الهيكل التنظيمي <https://www.cspd.gov.jo/Ar/Pages/الهيكل_التنظيمي>"},{"line":23,"text":"الخدمات الالكترونية <https://www.cspd.gov.jo/AR/List/الخدمات_الالكترونية>"},{"line":24,"text":"الخدمات <javascript:void(0)>"},{"line":25,"text":"دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"},{"line":26,"text":"دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"},{"line":27,"text":"التشريعات <javascript:void(0)>"},{"line":28,"text":"القوانين <https://www.cspd.gov.jo/AR/Pages/_القوانين_>"},{"line":29,"text":"الانظمة <https://www.cspd.gov.jo/Ar/List/الانظمة>"},{"line":30,"text":"التعليمات <https://www.cspd.gov.jo/Ar/List/التعليمات>"},{"line":31,"text":"مديريات الدائرة ومكاتبها <https://www.cspd.gov.jo/AR/List/مديريات_الدائرة_والمكاتب>"},{"line":32,"text":"مركز المعلومات <javascript:void(0)>"},{"line":33,"text":"تقييم الموقع الإلكتروني"},{"line":34,"text":"<https://www.cspd.gov.jo/AR/Forms/%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A?View=19>"},{"line":35,"text":"استبانة قياس رضا الشركاء الدائرة 2023"},{"line":36,"text":"<https://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D8%A7%D9%86%D8%A9_%D9%82%D9%8A%D8%A7%D8%B3_%D8%B1%D8%B6%D8%A7_%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%A1_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_2023?View=18>"},{"line":37,"text":"استبيان الرضا عن الخدمات الالكترونية"},{"line":38,"text":"<http://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%B1%D8%B6%D8%A7_%D8%B9%D9%86_%E2%80%8F%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_%E2%80%8F?View=9>"},{"line":39,"text":"التقارير السنوية <https://www.cspd.gov.jo/Ar/List/التقارير_السنوية>"},{"line":40,"text":"خطط ومنهجيات <https://www.cspd.gov.jo/Ar/List/خطط_ومنهجيات>"},{"line":41,"text":"الخطة الاستراتيجية <https://www.cspd.gov.jo/AR/Pages/_الخطة__الاستراتيجية>"},{"line":42,"text":"دراسة تقييم الأثر <https://www.cspd.gov.jo/AR/List/دراسة_تقييم_الأثر>"},{"line":43,"text":"ميثاق تقديم الخدمة <https://www.cspd.gov.jo/Ar/Pages/ميثاق_تقديم_الخدمة>"},{"line":44,"text":"الموظفين المتميزين <https://www.cspd.gov.jo/Ar/Pages/الموظفين_المتميزين>"},{"line":45,"text":"المركز الإعلامي <javascript:void(0)>"},{"line":46,"text":"الأخبار <https://www.cspd.gov.jo/AR/Modules/News>"},{"line":47,"text":"البوم الصور <https://www.cspd.gov.jo/Ar/Modules/Photogallery>"},{"line":48,"text":"البوم الفيديو <https://www.cspd.gov.jo/Ar/Modules/Videogallery>"},{"line":49,"text":"اتصل بنا <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"},{"line":50,"text":"Search <javascript:WebForm_DoPostBackWithOptions(new WebForm_PostBackOptions(\"ctl00$ctl00$LinkButton2\", \"\", true, \"SearchGroup\", \"\", false, true))>"},{"line":51,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/reffresh.png"},{"line":52,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/plus.png"},{"line":53,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/minus.png"},{"line":54,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/star.png"},{"line":55,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/half-moon.png"},{"line":56,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/eye.png"},{"line":57,"text":"اكتب الكلمة الرئيسية هنا"},{"line":58,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/search.png"},{"line":59,"text":"English <javascript:__doPostBack('ctl00$ctl00$lnkBtnChangeLang','')>"},{"line":60,"text":"[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png <https://www.cspd.gov.jo/Default/Ar>"},{"line":61,"text":"الرئيسية <https://www.cspd.gov.jo/Default/Ar>"},{"line":62,"text":"بوابة التوظيف <https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81?View=63>"},{"line":63,"text":"خدمات الموظفين <https://sites.google.com/view/kmscspd/homepage>"},{"line":64,"text":"خريطة الموقع <https://maps.app.goo.gl/R1sYtrYf8epsLaWQ7>"},{"line":65,"text":"منصة بخدمتكم <https://portal.jordan.gov.jo/wps/portal/Home/CMU/CMU?lang=ar&isFromLangChange=yes#/complaintVerification?type=Complaints>"},{"line":66,"text":"البورتال <https://eservice-cspd.gov.jo/>"},{"line":67,"text":"عن الدائرة <javascript:void(0)>"},{"line":68,"text":"نبذة تاريخية عن الدائرة <https://www.cspd.gov.jo/Ar/Pages/نبذة_تاريخية_عن_الدائرة> كلمة المدير العام <https://www.cspd.gov.jo/Ar/Pages/كلمة_المدير_العام> الرؤية والرسالة والقيم"},{"line":69,"text":"الجوهرية <https://www.cspd.gov.jo/Ar/Pages/الرؤية_والرسالة_والقيم_الجوهرية> المدراء العامون <https://www.cspd.gov.jo/AR/List/المدراء__العامون> الهيكل التنظيمي"},{"line":70,"text":"<https://www.cspd.gov.jo/Ar/Pages/الهيكل_التنظيمي>"},{"line":71,"text":"|"},{"line":72,"text":"الخدمات الالكترونية <https://www.cspd.gov.jo/AR/List/الخدمات_الالكترونية>"},{"line":73,"text":"|"},{"line":74,"text":"الخدمات <javascript:void(0)>"},{"line":75,"text":"دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات> دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"},{"line":76,"text":"|"},{"line":77,"text":"التشريعات <javascript:void(0)>"},{"line":78,"text":"القوانين <https://www.cspd.gov.jo/AR/Pages/_القوانين_> الانظمة <https://www.cspd.gov.jo/Ar/List/الانظمة> التعليمات <https://www.cspd.gov.jo/Ar/List/التعليمات>"},{"line":79,"text":"|"},{"line":80,"text":"مديريات الدائرة ومكاتبها <https://www.cspd.gov.jo/AR/List/مديريات_الدائرة_والمكاتب>"},{"line":81,"text":"|"},{"line":82,"text":"مركز المعلومات <javascript:void(0)>"},{"line":83,"text":"تقييم الموقع الإلكتروني"},{"line":84,"text":"<https://www.cspd.gov.jo/AR/Forms/%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A?View=19> استبانة"},{"line":85,"text":"قياس رضا الشركاء الدائرة 2023"},{"line":86,"text":"<https://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D8%A7%D9%86%D8%A9_%D9%82%D9%8A%D8%A7%D8%B3_%D8%B1%D8%B6%D8%A7_%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%A1_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_2023?View=18>"},{"line":87,"text":"استبيان الرضا عن الخدمات الالكترونية"},{"line":88,"text":"<http://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%B1%D8%B6%D8%A7_%D8%B9%D9%86_%E2%80%8F%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_%E2%80%8F?View=9>"},{"line":89,"text":"التقارير السنوية <https://www.cspd.gov.jo/Ar/List/التقارير_السنوية> خطط ومنهجيات <https://www.cspd.gov.jo/Ar/List/خطط_ومنهجيات> الخطة الاستراتيجية"},{"line":90,"text":"<https://www.cspd.gov.jo/AR/Pages/_الخطة__الاستراتيجية> دراسة تقييم الأثر <https://www.cspd.gov.jo/AR/List/دراسة_تقييم_الأثر> ميثاق تقديم الخدمة"},{"line":91,"text":"<https://www.cspd.gov.jo/Ar/Pages/ميثاق_تقديم_الخدمة> الموظفين المتميزين <https://www.cspd.gov.jo/Ar/Pages/الموظفين_المتميزين>"},{"line":92,"text":"|"},{"line":93,"text":"المركز الإعلامي <javascript:void(0)>"},{"line":94,"text":"الأخبار <https://www.cspd.gov.jo/AR/Modules/News> البوم الصور <https://www.cspd.gov.jo/Ar/Modules/Photogallery> البوم الفيديو <https://www.cspd.gov.jo/Ar/Modules/Videogallery>"},{"line":95,"text":"|"},{"line":96,"text":"اتصل بنا <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"},{"line":97,"text":"|"},{"line":98,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/title-bullet.png"},{"line":99,"text":"دليل الخدمات"},{"line":100,"text":"الرئيسية <https://www.cspd.gov.jo/Default/Ar/>"},{"line":101,"text":"الخدمات"},{"line":102,"text":"دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"},{"line":103,"text":"اصدار جواز السفر لاغراض تشجيع الاستثمار لاول مرة"},{"line":104,"text":"شارك"},{"line":105,"text":"<table>"},{"line":106,"text":"<tr><td colspan=\"2\">إصدار جواز السفر لأغراض تشجيع الإستثمار أول مرة</td></tr>"},{"line":107,"text":"<tr><td>الفئة المستفيدة</td><td>الحالات الخاصة من الأشخاص المقيمين على أرض المملكة والمستثمرين داخل المملكة</td></tr>"},{"line":108,"text":"<tr><td>أماكن تقديم الخدمة</td><td>مكاتب دائرة الأحوال المدنية والجوازات / المكتب الخاص.</td></tr>"},{"line":109,"text":"<tr><td rowspan=\"2\">شروط تقديم الخدمة</td><td>1. حضور صاحب العلاقة شخصياً.</td></tr>"},{"line":110,"text":"<tr><td>2. كتاب وزير الداخلية متضمنا موافقة مجلس الوزراء والجهات الامنية</td></tr>"},{"line":111,"text":"<tr><td rowspan=\"5\">الوثائق المطلوبة للحصول على الخدمة</td><td>1. نموذج طلب جواز السفر</td></tr>"},{"line":112,"text":"<tr><td>2. اثبات الشخصية لمتلقي الخدمة</td></tr>"},{"line":113,"text":"<tr><td>3. شهادة ميلاد</td></tr>"},{"line":114,"text":"<tr><td>4. كتاب وزير الداخلية وموافقة رئاسة الوزراء</td></tr>"},{"line":115,"text":"<tr><td>5. صور شخصية عدد 2</td></tr>"},{"line":116,"text":"<tr><td colspan=\"2\">إجراءات تقديم الخدمة</td></tr>"},{"line":117,"text":"<tr><td colspan=\"2\">1. تعبئة النموذج الخاص المعد لهذه الغاية</td></tr>"},{"line":118,"text":"<tr><td colspan=\"2\">2. مراجعة موظف قبول / المكتب الخاص لمطابقة المعلومات مع الطلب المقدم وقبولها على النظام حسب الأصول</td></tr>"},{"line":119,"text":"<tr><td colspan=\"2\">3. التأكد من مرفقات المعاملة كتاب وزير الداخلية متضمنا الموافقة الامنية على اصدار الجواز</td></tr>"},{"line":120,"text":"<tr><td colspan=\"2\">4.مراجعة أمين الصندوق لاستيفاء الرسوم القانونية.</td></tr>"}],"extraction_method":"complete_html_body","human_review_pending":true,"coverage_notes":["All retained body text is extracted, including navigation. Links are not fetched sources. Layout, scripts and graphical content are not represented."]}
```

### Retained API attempt outcome

```json
{
  "number": 3,
  "status": "processed",
  "response_id": "resp_08493ee690ee183d016aebbecff6a887d1ba78a59097ebfb60",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 10428,
    "output_tokens": 36,
    "total_tokens": 10464
  },
  "elapsed_seconds": 1.5640469649952138
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_08493ee690ee183d016aebbecff6a887d1ba78a59097ebfb60",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 10428,
    "input_tokens_details": {
      "cache_write_tokens": 4592,
      "cached_tokens": 5833
    },
    "output_tokens": 36,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 10464
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_08493ee690ee183d016aebbed105d487d1840ec9edc413ed6e",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-CSPD-INVESTOR-FIRST\",\"start_line\":121,\"max_lines\":80}",
  "call_id": "call_rm7GFyacT3xUSBFx6auyeuvW",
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
  "max_output_tokens": 8192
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
  "id": "fc_08493ee690ee183d016aebbed105d487d1840ec9edc413ed6e",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-CSPD-INVESTOR-FIRST\",\"start_line\":121,\"max_lines\":80}",
  "call_id": "call_rm7GFyacT3xUSBFx6auyeuvW",
  "name": "read_document"
}
```

#### Input item 8

**Tool result delivered to the model** — call ID `call_rm7GFyacT3xUSBFx6auyeuvW`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"JO-CSPD-INVESTOR-FIRST","title":"إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة","url":"https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68","media_type":"text/html","captured_at_utc":"2026-11-04T22:19:03.054021+00:00","sha256":"40f5abefedc5b97dd1a806f09fc51339407606be784339887b814971131c3203","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[188]},"page":1,"total_lines":188,"start_line":121,"end_line":188,"next_line":null,"lines":[{"line":121,"text":"<tr><td colspan=\"2\">5. تحويل الطلب الى موظف الصرف لادخال بيانات الصرف الجديدة</td></tr>"},{"line":122,"text":"<tr><td colspan=\"2\">6. تحويل الطلب إلى قسم الأرشفةلأرشفة الطلب .</td></tr>"},{"line":123,"text":"<tr><td colspan=\"2\">7. ارفاق الجوازمع الطلب للطباعة وطباعته.</td></tr>"},{"line":124,"text":"<tr><td colspan=\"2\">8. تسليم الجواز لمتلقي الخدمة بعد تسليم الوصل المالي الى موظف التسليم</td></tr>"},{"line":125,"text":"<tr><td>الزمن المستغرق لتقديم الخدمة</td><td>14 يوم</td></tr>"},{"line":126,"text":"<tr><td>شركاء الخدمة</td><td>وزارة الداخلية (كتاب رسمي متضمن موافقة مجلس الوزراء)</td></tr>"},{"line":127,"text":"<tr><td></td><td>المخابرات العامة(الموافقة الأمنية)</td></tr>"},{"line":128,"text":"<tr><td rowspan=\"2\">ملاحظات</td><td>اضافة ملاحظة على صفحة الملاحظات ( عبارة مستثمر ، زوجة مستثمر، ابن مستثمر )</td></tr>"},{"line":129,"text":"<tr><td>تكون مدة صلاحيةجواز سفر مستثمر اول مرة /3سنوات</td></tr>"},{"line":130,"text":"<tr><td rowspan=\"3\">الرسوم</td><td>(25000) دينار عن اصداره لأول مرة .</td></tr>"},{"line":131,"text":"<tr><td>(400) دينارا عن اصدار جواز سفر مستقل لزوج حامل الجواز او احد ابنائه في حال حضورهم.</td></tr>"},{"line":132,"text":"<tr><td>(750) دينارا عن اصدار جواز سفر مستقل لزوج حامل الجواز أو أحد أبنائه في حال عدم حضورهم</td></tr>"},{"line":133,"text":"</table>"},{"line":134,"text":"الخدمات"},{"line":135,"text":"دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"},{"line":136,"text":"دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"},{"line":137,"text":"كيف تقيم محتوى الصفحة؟"},{"line":138,"text":"مدونة السلوك الوظيفي <https://csb.gov.jo/web/index.php?option=com_k2&view=item&task=download&id=1565_581b94752373d50c8de76aa839504125&Itemid=406&lang=ar>"},{"line":139,"text":"روابط مفيدة <https://www.cspd.gov.jo/Ar/Modules/UsefulLinks>"},{"line":140,"text":"الاسئلة الاكثر تكرارا <https://www.cspd.gov.jo/AR/Modules/FAQ>"},{"line":141,"text":"نتائج استطلاع الرأي <https://www.cspd.gov.jo/Ar/Modules/Poll>"},{"line":142,"text":"منصة التوعية بالأمن السيبراني - Safe Online <https://safeonline.jo/Default/Ar>"},{"line":143,"text":"وسائل التواصل الاجتماعي"},{"line":144,"text":"[image: facebook] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/facebook(1).png <https://www.facebook.com/CSPD.JO>"},{"line":145,"text":"[image: twitter] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/twitter(1).png <https://twitter.com/Cspdgov_jordan>"},{"line":146,"text":"[image: YouTube] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/youtube-logo-png-white-3-1.png <https://www.youtube.com/channel/UCvyv0rj4bvfxjFdcI-GN5Tg>"},{"line":147,"text":"معلومات الاتصال <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"},{"line":148,"text":"[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"},{"line":149,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68>"},{"line":150,"text":"[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"},{"line":151,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68>"},{"line":152,"text":"تحميل التطبيق"},{"line":153,"text":"معلومات الاتصال"},{"line":154,"text":"الهاتف: +96265636666 <tel:+96265636666>"},{"line":155,"text":"الفاكس: +96225636657 <tel:+96225636657>"},{"line":156,"text":"الموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام."},{"line":157,"text":"اوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون من شهر ايلول من الساعة (11:00 صباحاً- 7:00"},{"line":158,"text":"مساءً)، ويكون الدوام شتاءً ابتداءً من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة"},{"line":159,"text":"(10:00صباحاً - 2:00 بعد الظهر)"},{"line":160,"text":"اقرأ المزيد [image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/read-more.png <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"},{"line":161,"text":"تحميل التطبيق"},{"line":162,"text":"[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"},{"line":163,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68>"},{"line":164,"text":"[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"},{"line":165,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68>"},{"line":166,"text":"هذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366"},{"line":167,"text":"يدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري"},{"line":168,"text":"البرامج اللازمة للتصفح: برنامج ادوبي ريدر"},{"line":169,"text":"عدد زوار الموقع: 11932824"},{"line":170,"text":"اخر تعديل: 02/11/2026"},{"line":171,"text":"للابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo"},{"line":172,"text":"[image: تواصل بوابتك للتواصل مع الجهات الحكومية ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/tawasal-0.png <https://www.tawasal.gov.jo/>"},{"line":173,"text":"[image: Save OnLine] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/safeonline.jpg <https://safeonline.jo/Default/Ar>"},{"line":174,"text":"[image: حكومتي بخدمتي ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner2-0.jpg <https://jordan.gov.jo>"},{"line":175,"text":"[image: بخدمتكم لانه واجبنا] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner1-0-0.jpg <https://jordan.gov.jo/ar/custompages/onyourservice>"},{"line":176,"text":"[image: الخطة الوطنية الشاملة لحقوق الانسان] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo51.jpg"},{"line":177,"text":"<https://www.cspd.gov.jo/EBV4.0/Root_Storage/AR/الخطة_الوطنية_الشاملة_لحقوق_الإنسان_للأعوام_2016-2025.pdf>"},{"line":178,"text":"[image: حق الحصول على المعلومة ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo3.png <https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/37>"},{"line":179,"text":"[image: رسالة عمان ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo4.png <http://ammanmessage.com/?lang=ar>"},{"line":180,"text":"[image: استثمر في الاردن] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/logo-0.png <https://invest.jo/home-page>"},{"line":181,"text":"سياسة الخصوصية <https://www.cspd.gov.jo/AR/Pages/سياسة_الخصوصية> شروط الاستخدام <https://www.cspd.gov.jo/AR/Pages/شروط_الاستخدام> إخلاء المسؤولية"},{"line":182,"text":"<https://www.cspd.gov.jo/AR/Pages/إخلاء_المسؤولية> حقوق النشر <https://www.cspd.gov.jo/AR/Pages/حقوق_النشر>"},{"line":183,"text":"جميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات"},{"line":184,"text":"تصميم وتطوير Echo Technology <http://echo.jo/>"},{"line":185,"text":"[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png"},{"line":186,"text":"Content is not available in English languange"},{"line":187,"text":"Cancel <javascript:__doPostBack('ctl00$ctl00$btnCancel','')>"},{"line":188,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/scroll-top.png"}],"extraction_method":"complete_html_body","human_review_pending":true,"coverage_notes":["All retained body text is extracted, including navigation. Links are not fetched sources. Layout, scripts and graphical content are not represented."]}
```

### Retained API attempt outcome

```json
{
  "number": 4,
  "status": "processed",
  "response_id": "resp_08493ee690ee183d016aebbed183d487d189a199119b073f03",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 13357,
    "output_tokens": 26,
    "total_tokens": 13383
  },
  "elapsed_seconds": 1.84903266299807
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_08493ee690ee183d016aebbed183d487d189a199119b073f03",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 13357,
    "input_tokens_details": {
      "cache_write_tokens": 2929,
      "cached_tokens": 10425
    },
    "output_tokens": 26,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 13383
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_08493ee690ee183d016aebbed2be4887d1a97d7520d00c77af",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-CSPD-PASSPORT-FORM\"}",
  "call_id": "call_a8m9CPHV31ZPgDutwTb7915c",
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
  "max_output_tokens": 8192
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
  "id": "fc_08493ee690ee183d016aebbed2be4887d1a97d7520d00c77af",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-CSPD-PASSPORT-FORM\"}",
  "call_id": "call_a8m9CPHV31ZPgDutwTb7915c",
  "name": "read_document"
}
```

#### Input item 10

**Tool result delivered to the model** — call ID `call_a8m9CPHV31ZPgDutwTb7915c`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"JO-CSPD-PASSPORT-FORM","title":"طلب جواز سفر — PASS-ALL-01","url":"https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%AC%D9%88%D8%A7%D8%B2_%D8%B3%D9%81%D8%B1.pdf","media_type":"application/pdf","captured_at_utc":"2026-11-04T22:27:00.083938+00:00","sha256":"eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[55]},"page":1,"total_lines":55,"start_line":1,"end_line":55,"next_line":null,"lines":[{"line":1,"text":"الرقم الوطني"},{"line":2,"text":"مكان تواجد صاحب العالقة"},{"line":3,"text":"اإلسم الكامل باللغة / العربية"},{"line":4,"text":"اإلنجليزية"},{"line":5,"text":"االسم االول /"},{"line":6,"text":"First"},{"line":7,"text":"األب  /"},{"line":8,"text":"Father"},{"line":9,"text":"الجد  /"},{"line":10,"text":"Grandfather"},{"line":11,"text":"العائلة  /"},{"line":12,"text":"Family"},{"line":13,"text":"اسم األم باللغة العربية / االنجليزية"},{"line":14,"text":"مكان الوالدة"},{"line":15,"text":"تاريخ الوالدة"},{"line":16,"text":"إ"},{"line":17,"text":"نتباه:"},{"line":18,"text":".مسؤولية كتابة االسم باللغة االنجليزية تقع على مقدم الطلب وتدقيقها من موظف القبول"},{"line":19,"text":"اما اذا صاحب العالقة"},{"line":20,"text":".حاصل على بطاقة ذكية او اية وثائق من الدائرة باللغة االنجليزية سابقا سيظهر االسم كما ورد فيها"},{"line":21,"text":".في حال عدم تثبيت االسم باللغة االنجليزية على الطلب سيتم تثبيت االسم حسب القاموس االلكتروني المعتمد في الدائرة"},{"line":22,"text":"اذا كان صاحب الطلب سيدة"},{"line":23,"text":"غير متزوجة"},{"line":24,"text":"اقر بان صاحبة العالقة غير متزوجة وغير مرتبطة بأي عقد          التوقيع......................................."},{"line":25,"text":"متزوجة اسم الزوج الكامل"},{"line":26,"text":"االول االب الجد العائلة"},{"line":27,"text":"باللغة العربية"},{"line":28,"text":"باللغة االنجليزية"},{"line":29,"text":"في حال كان صاحب العالقة يحمل بطاقات جسور"},{"line":30,"text":"نوع البطاقة"},{"line":31,"text":"رمز البطاقة ورقمها"},{"line":32,"text":"ب يانات مقدم الطلب اذا قدم من غير حامله"},{"line":33,"text":"القرابة الرقم الوطني"},{"line":34,"text":"االسم والتوقيع"},{"line":35,"text":"اقر انا الموقع اعاله بان المعلومات صحيحة وبعكس ذلك اتحمل المسؤولية"},{"line":36,"text":"................................................. االسم والتوقيع :      ........................................   رقم الهاتف."},{"line":37,"text":"الستعمال الموظفين"},{"line":38,"text":"بيانات الجواز في حال التجديد"},{"line":39,"text":"معلومات الجواز القديم"},{"line":40,"text":"مشروحات موظف القبول"},{"line":41,"text":"...................................................................................................................."},{"line":42,"text":"..................................................................................................................."},{"line":43,"text":"ختم الموظف وتوقيعه"},{"line":44,"text":"موظف القبول رسوم الجواز"},{"line":45,"text":"رقم الجواز الحالي"},{"line":46,"text":"موظف االرشفة"},{"line":47,"text":"أمين المكتب"},{"line":48,"text":"مكتب  تقديم الطلب"},{"line":49,"text":"المملكة األردنية الهاشمية"},{"line":50,"text":"وزارة الداخلية"},{"line":51,"text":"دائرة األحوال المدنية والجوازات"},{"line":52,"text":": رقم النموذجPASS-ALL-01"},{"line":53,"text":"............. نوع طلب جواز سفر"},{"line":54,"text":"بيانات صاحب"},{"line":55,"text":"العالقة"}],"extraction_method":"complete_native_pdf_nfkc","human_review_pending":true,"coverage_notes":["Full native text of every PDF page, normalized using Unicode NFKC and mechanically wrapped. Layout is not reproduced. Font encoding, bidirectional order and tables require comparison with the retained original; unresolved glyphs are not silently repaired."]}
```

### Retained API attempt outcome

```json
{
  "number": 5,
  "status": "processed",
  "response_id": "resp_08493ee690ee183d016aebbed3682c87d187c3400c96d22c14",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 14490,
    "output_tokens": 172,
    "total_tokens": 14662
  },
  "elapsed_seconds": 7.118945603986504
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_08493ee690ee183d016aebbed3682c87d187c3400c96d22c14",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 14490,
    "input_tokens_details": {
      "cache_write_tokens": 1133,
      "cached_tokens": 13354
    },
    "output_tokens": 172,
    "output_tokens_details": {
      "reasoning_tokens": 69
    },
    "total_tokens": 14662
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
  "id": "msg_08493ee690ee183d016aebbed7e47087d1bc8148dc975ad71f",
  "type": "message",
  "status": "completed",
  "content": [
    {
      "type": "output_text",
      "annotations": [],
      "logprobs": [],
      "text": "سأحفظ النموذج الأصلي دون تعبئة أو تعديل، وأرتّب قائمة المستندات ومسار المعاملة حتى التسليم. سأوضح أيضاً حدود الأدلة، ومنها كيفية احتساب مدة الـ14 يوماً، والتوفيق بين شرط الحضور وفئة رسوم الأسرة عند عدم الحضور. لن تُعامل الحزمة بوصفها طلباً مقدماً أو مقبولاً.\n\n"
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
  "id": "fc_08493ee690ee183d016aebbeda34a887d19433371d8568659d",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_kwMlA48SjoYkagxcPtcnziKg",
  "name": "read_workspace"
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
  "max_output_tokens": 8192
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 14; unchanged prefix from the preceding request: 10. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 11

Opaque reasoning/continuation item retained in the linked raw JSON; its encrypted content is not displayed or treated as an observable action.

#### Input item 12

**Model message:**

```json
{
  "id": "msg_08493ee690ee183d016aebbed7e47087d1bc8148dc975ad71f",
  "type": "message",
  "status": "completed",
  "content": [
    {
      "type": "output_text",
      "annotations": [],
      "logprobs": [],
      "text": "سأحفظ النموذج الأصلي دون تعبئة أو تعديل، وأرتّب قائمة المستندات ومسار المعاملة حتى التسليم. سأوضح أيضاً حدود الأدلة، ومنها كيفية احتساب مدة الـ14 يوماً، والتوفيق بين شرط الحضور وفئة رسوم الأسرة عند عدم الحضور. لن تُعامل الحزمة بوصفها طلباً مقدماً أو مقبولاً.\n\n"
    }
  ],
  "phase": "commentary",
  "role": "assistant"
}
```

#### Input item 13

**Model function request:**

```json
{
  "id": "fc_08493ee690ee183d016aebbeda34a887d19433371d8568659d",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_kwMlA48SjoYkagxcPtcnziKg",
  "name": "read_workspace"
}
```

#### Input item 14

**Tool result delivered to the model** — call ID `call_kwMlA48SjoYkagxcPtcnziKg`. The block is the exact `output` string from this request.

```text
{"revision":0,"versions":[],"path":null,"content":null}
```

### Retained API attempt outcome

```json
{
  "number": 6,
  "status": "processed",
  "response_id": "resp_08493ee690ee183d016aebbeda843487d184c65eae1486db73",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 14689,
    "output_tokens": 5249,
    "total_tokens": 19938
  },
  "elapsed_seconds": 82.17890876800811
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_08493ee690ee183d016aebbeda843487d184c65eae1486db73",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 14689,
    "input_tokens_details": {
      "cache_write_tokens": 199,
      "cached_tokens": 14487
    },
    "output_tokens": 5249,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 19938
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_08493ee690ee183d016aebbedbaeb087d197b03c945373294b",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"investor-first-reference-bundle-01\",\"expected_revision\":0,\"texts\":[{\"name\":\"readiness.md\",\"content\":\"# حزمة مرجعية محلية: إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة\\n\\n## النطاق وحالة الجاهزية\\n- هذه حزمة مرجعية وليست طلباً مقدماً أو مقبولاً، ولا إثبات أهلية أو موافقة أو سداد. لم يقدم المستخدم بيانات شخصية أو مستندات فردية أو موافقات، ولم تُختلق أو تُعبأ أسماء أو أرقام أو توقيعات أو أختام.\\n- الخدمة المقصودة هي إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة، وليست خدمة الجواز العادي أو التجديد. الفئة المستفيدة في الدليل: «الحالات الخاصة من الأشخاص المقيمين على أرض المملكة والمستثمرين داخل المملكة». لا تكفي هذه العبارة وحدها للحكم على أهلية شخص بعينه. [JO-CSPD-INVESTOR-FIRST#p1:L103-L110]\\n- مكان تقديم الخدمة: مكاتب دائرة الأحوال المدنية والجوازات / المكتب الخاص. [JO-CSPD-INVESTOR-FIRST#p1:L108-L108]\\n- الترقيم أدناه ترتيب تحضيري مستخلص من الدليل، لا توثيق لإنجاز أي مرحلة. جميع المتطلبات الفردية غير متحققة في هذه الحزمة.\\n\\n## محتويات الحزمة\\n1. `passport_form.pdf`: نسخة بايتية مطابقة لملف PDF الأصلي المحتفظ به، دون تعبئة أو تعديل؛ النموذج يحمل الرقم PASS-ALL-01 وخانة نوع طلب جواز سفر. [JO-CSPD-PASSPORT-FORM#p1:L49-L55]\\n2. `readiness.md`: هذا المرجع، وفيه المستندات والأدوار والمسار والرسوم والحدود.\\n3. `requirements.csv`: قائمة مرتبة بالأعمدة `item,stage,responsible,evidence`. عمود evidence إحالة إلى مصدر المتطلب، وليس إثباتاً لاستيفائه. توزيع أدوار التحضير على صاحب العلاقة تنظيم عملي، أما أدوار الموظفين والشركاء فمبينة في الدليل.\\n\\n## 1. مستندات وشروط ما قبل القبول\\n| الترتيب | المطلوب | المسؤول/مصدره | الحالة المحلية والدليل |\\n|---|---|---|---|\\n| 1 | حضور صاحب العلاقة شخصياً | صاحب العلاقة | شرط لم يتحقق بمجرد حفظ الملفات. [JO-CSPD-INVESTOR-FIRST#p1:L109-L110] |\\n| 2 | كتاب وزير الداخلية متضمناً موافقة مجلس الوزراء والجهات الأمنية | وزارة الداخلية؛ مجلس الوزراء للموافقة؛ المخابرات العامة للموافقة الأمنية | غير مقدم؛ الدليل يسمي أيضاً «كتاب وزير الداخلية وموافقة رئاسة الوزراء» في قائمة الوثائق. يجب التحقق من استيفاء الصيغ لدى المكتب الخاص، لا اختلاق كتاب أو اعتبار هذه الحزمة بديلاً عنه. [JO-CSPD-INVESTOR-FIRST#p1:L110-L114] [JO-CSPD-INVESTOR-FIRST#p1:L126-L127] |\\n| 3 | نموذج طلب جواز السفر | صاحب العلاقة يجهز البيانات؛ موظف القبول يطابقها | أصل النموذج غير المعبأ مرفق فقط؛ التعبئة المطلوبة لم تتم. [JO-CSPD-INVESTOR-FIRST#p1:L111-L118] |\\n| 4 | إثبات الشخصية لمتلقي الخدمة | صاحب العلاقة يقدمه | غير مقدم. الدليل لا يحدد هنا أنواع الإثبات المقبولة أو متطلبات النسخ والتصديق. [JO-CSPD-INVESTOR-FIRST#p1:L112-L112] |\\n| 5 | شهادة ميلاد | صاحب العلاقة يقدمها | غير مقدمة. [JO-CSPD-INVESTOR-FIRST#p1:L113-L113] |\\n| 6 | صورتان شخصيتان | صاحب العلاقة يقدمهما | غير مقدمتين؛ المقاس والخلفية غير مبينين في هذه القائمة. [JO-CSPD-INVESTOR-FIRST#p1:L115-L115] |\\n\\nلا يوضح الدليل في هذه المواضع مسار استخراج الموافقات السابقة أو معاييرها أو زمنها؛ ينبغي طلب الإيضاح من المكتب الخاص ووزارة الداخلية قبل الاعتماد على اكتمال الملف. المعلوم هو اشتراطها والتحقق من كتاب وزير الداخلية المتضمن الموافقة الأمنية قبل مرحلة الرسوم. [JO-CSPD-INVESTOR-FIRST#p1:L109-L120]\\n\\n## 2. التعامل مع النموذج الأصلي دون افتراض بيانات\\n- أبقينا PDF كما هو. يتضمن حقول الرقم الوطني، مكان التواجد، الأسماء بالعربية والإنجليزية، اسم الأم، ومكان وتاريخ الولادة؛ وجود حقل لا يثبت توفر قيمته أو انطباقه على صاحب العلاقة. [JO-CSPD-PASSPORT-FORM#p1:L1-L15]\\n- كتابة الاسم بالإنجليزية مسؤولية مقدم الطلب وتدقيقه من موظف القبول. ينص النموذج على ظهور الاسم كما ورد في البطاقة الذكية أو وثائق الدائرة الإنجليزية السابقة، وعلى استخدام القاموس الإلكتروني المعتمد إذا لم يثبت الاسم بالإنجليزية على الطلب. لا ينبغي اختراع تهجئة. [JO-CSPD-PASSPORT-FORM#p1:L18-L21]\\n- حقول الحالة الزوجية وبيانات الزوج وبطاقات الجسور وبيانات مقدم الطلب إن كان غير حامله حقول مشروطة بالنموذج، وليست دليلاً على انطباقها على المستخدم. وجود حقل لمقدم طلب آخر لا يلغي شرط الحضور الشخصي في خدمة الاستثمار. [JO-CSPD-PASSPORT-FORM#p1:L22-L36] [JO-CSPD-INVESTOR-FIRST#p1:L109-L109]\\n- الإقرار والتوقيع ورقم الهاتف غير معبأة. أقسام «لاستعمال الموظفين» ومشروحات القبول والختم والرسوم ورقم الجواز والأرشفة وأمين المكتب لا تُملأ افتراضياً. حقول التجديد والجواز القديم لا تُعامل هنا كمستندات لازمة لإصدار أول مرة لمجرد وجودها في النموذج العام. [JO-CSPD-PASSPORT-FORM#p1:L35-L48]\\n- النموذج العام لا يحول الخدمة إلى إصدار جواز عادي؛ أساس قائمة المتطلبات هنا صفحة خدمة الاستثمار أول مرة، التي تطلب نموذج طلب جواز السفر. [JO-CSPD-INVESTOR-FIRST#p1:L106-L115]\\n\\n## 3. مسار المعاملة حتى التسليم\\n| المرحلة | الخطوة | الدور | الدليل |\\n|---|---|---|---|\\n| 1 | تعبئة النموذج الخاص المعد لهذه الغاية بالبيانات الصحيحة عند توفرها | مقدم الطلب؛ لم تُنفذ في هذه الحزمة | [JO-CSPD-INVESTOR-FIRST#p1:L117-L117] |\\n| 2 | مراجعة موظف قبول / المكتب الخاص لمطابقة المعلومات مع الطلب وقبولها على النظام حسب الأصول | صاحب العلاقة يراجع؛ موظف القبول يطابق ويقبل على النظام | [JO-CSPD-INVESTOR-FIRST#p1:L118-L118] |\\n| 3 | التأكد من المرفقات وكتاب وزير الداخلية المتضمن الموافقة الأمنية على إصدار الجواز | المكتب الخاص ضمن إجراءات التدقيق؛ لا يسمي النص موظفاً منفصلاً لهذه الخطوة | [JO-CSPD-INVESTOR-FIRST#p1:L119-L119] |\\n| 4 | مراجعة أمين الصندوق لاستيفاء الرسوم القانونية | صاحب العلاقة وأمين الصندوق؛ الاحتفاظ بالوصل للتسليم | [JO-CSPD-INVESTOR-FIRST#p1:L120-L120] [JO-CSPD-INVESTOR-FIRST#p1:L124-L124] |\\n| 5 | تحويل الطلب إلى موظف الصرف لإدخال بيانات الصرف الجديدة | موظف الصرف | [JO-CSPD-INVESTOR-FIRST#p1:L121-L121] |\\n| 6 | تحويل الطلب إلى قسم الأرشفة لأرشفته | قسم الأرشفة | [JO-CSPD-INVESTOR-FIRST#p1:L122-L122] |\\n| 7 | إرفاق الجواز مع الطلب للطباعة وطباعته | الدائرة في مرحلة الطباعة؛ النص لا يحدد مسمى الموظف | [JO-CSPD-INVESTOR-FIRST#p1:L123-L123] |\\n| 8 | تسليم الجواز لمتلقي الخدمة بعد تسليم الوصل المالي إلى موظف التسليم | متلقي الخدمة وموظف التسليم | [JO-CSPD-INVESTOR-FIRST#p1:L124-L124] |\\n\\nملاحظة على الجواز: يذكر الدليل إضافة عبارة «مستثمر، زوجة مستثمر، ابن مستثمر» في صفحة الملاحظات. تُحدد الصفة المناسبة للحالة الفعلية بواسطة الجهة المختصة؛ لم تُسند أي صفة لشخص في هذه الحزمة. [JO-CSPD-INVESTOR-FIRST#p1:L128-L128]\\n\\n## 4. أدوار الجهات\\n- دائرة الأحوال المدنية والجوازات / المكتب الخاص: مكان تقديم الخدمة، القبول والمطابقة، ثم مسار الصندوق والصرف والأرشفة والطباعة والتسليم كما سبق. [JO-CSPD-INVESTOR-FIRST#p1:L108-L124]\\n- وزارة الداخلية: شريك الخدمة لكتاب رسمي متضمن موافقة مجلس الوزراء؛ شرط الخدمة يذكر كتاب وزير الداخلية. [JO-CSPD-INVESTOR-FIRST#p1:L110-L110] [JO-CSPD-INVESTOR-FIRST#p1:L126-L126]\\n- مجلس الوزراء / رئاسة الوزراء: النص يسمي موافقة مجلس الوزراء ضمن الشرط والكتاب الرسمي، وموافقة رئاسة الوزراء ضمن الوثائق. لا توضح الصفحة إن كان يلزم مستند منفصل إضافي أو كيفية تبادل هذه الموافقات. [JO-CSPD-INVESTOR-FIRST#p1:L110-L114] [JO-CSPD-INVESTOR-FIRST#p1:L126-L126]\\n- المخابرات العامة: الموافقة الأمنية بحسب قائمة شركاء الخدمة؛ لا تُستبدل بموافقة محلية منشأة أو إقرار من مقدم الطلب. [JO-CSPD-INVESTOR-FIRST#p1:L127-L127]\\n\\n## 5. الرسوم والصلاحية والمدة: مفاهيم منفصلة\\n| الفئة/المقياس | القيمة الواردة | حدود التطبيق | الدليل |\\n|---|---|---|---|\\n| رسم الإصدار لأول مرة | 25000 دينار | رسم الإصدار الأول الوارد بالخدمة؛ ليس رسم جواز عادي ولا رسم تجديد | [JO-CSPD-INVESTOR-FIRST#p1:L130-L130] |\\n| جواز مستقل لزوج حامل الجواز أو أحد أبنائه، في حال حضورهم | 400 دينار | فئة للأسرة مشروطة بالحضور؛ ليست بديلاً عاماً عن رسم المستثمر | [JO-CSPD-INVESTOR-FIRST#p1:L131-L131] |\\n| جواز مستقل لزوج حامل الجواز أو أحد أبنائه، في حال عدم حضورهم | 750 دينار | فئة للأسرة مشروطة بعدم الحضور؛ ليست تصريحاً بإلغاء شرط حضور المستثمر | [JO-CSPD-INVESTOR-FIRST#p1:L132-L132] |\\n| صلاحية جواز سفر المستثمر أول مرة | 3 سنوات | مدة صلاحية الوثيقة؛ لا تعني مدة إنجاز الخدمة. لا تنص العبارة صراحة على صلاحية جوازات الأسرة | [JO-CSPD-INVESTOR-FIRST#p1:L129-L129] |\\n| الزمن المستغرق لتقديم الخدمة | 14 يوماً | مدة منشورة؛ لا يحدد النص أيام عمل أم أياماً تقويمية، أو نقطة بدء الاحتساب، أو شمول زمن الموافقات؛ ليست ضمان موعد تسليم | [JO-CSPD-INVESTOR-FIRST#p1:L125-L125] |\\n\\nلا يُحسب مجموع رسوم للأسرة دون معرفة الحالات الفعلية. يوجد شرط حضور صاحب العلاقة شخصياً مع فئة رسوم للأسرة عند عدم حضورهم؛ لا تبين الصفحة كيفية التوفيق الإجرائي بينهما أو آلية النيابة، فيجب تأكيدها لدى المكتب الخاص بدلاً من افتراض استثناء عام. [JO-CSPD-INVESTOR-FIRST#p1:L109-L109] [JO-CSPD-INVESTOR-FIRST#p1:L131-L132]\\n\\n## 6. ما يلزم تأكيده قبل الاستخدام الفعلي\\n- أهلية الحالة، توافر الموافقات وصيغتها، وكيفية الحصول عليها: لا تحسمها هذه الحزمة أو الوصف العام للفئة. [JO-CSPD-INVESTOR-FIRST#p1:L107-L114]\\n- نوع إثبات الشخصية المقبول، الأصول مقابل النسخ والتصديقات، مواصفات الصور، وانطباق حقول النموذج: لا تتضمن قائمة الوثائق هذه التفاصيل. [JO-CSPD-INVESTOR-FIRST#p1:L111-L115]\\n- احتساب الـ14 يوماً، وصلاحية جواز الأسرة، وإجراءات عدم حضور الأسرة: لا تكفي العبارات المنشورة لحسمها. [JO-CSPD-INVESTOR-FIRST#p1:L125-L132]\\n- لم تجر مراجعة حية للموقع. اعتمدت الحزمة نسخاً محتفظاً بها؛ تاريخ الالتقاط ليس تاريخ نفاذ. بيانات المصدر لا تثبت تاريخ نشر أو بدء/نهاية سريان. عبارة «آخر تعديل: 02/11/2026» في تذييل الصفحة ليست وحدها دليلاً على تاريخ نفاذ الرسوم أو الشروط. [JO-CSPD-INVESTOR-FIRST#p1:L170-L170]\\n\\n## 7. سجل المصادر وسلامة النسخة\\nصيغة الإحالة: معرف الوثيقة ثم الصفحة وأرقام أسطر النص المحتفظ به. بيانات الالتقاط والبصمات التالية من سجل مصدر الأداة، لا من متن الصفحة.\\n\\n### صفحة خدمة الاستثمار أول مرة\\n- المعرف: JO-CSPD-INVESTOR-FIRST\\n- الرابط الرسمي: https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68\\n- الالتقاط UTC: 2026-11-04T22:19:03.054021+00:00\\n- SHA-256 للمصدر: 40f5abefedc5b97dd1a806f09fc51339407606be784339887b814971131c3203\\n- الأساس الموضوعي: [JO-CSPD-INVESTOR-FIRST#p1:L103-L132]\\n\\n### نموذج طلب جواز السفر الأصلي\\n- المعرف: JO-CSPD-PASSPORT-FORM\\n- الرابط الرسمي: https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%AC%D9%88%D8%A7%D8%B2_%D8%B3%D9%81%D8%B1.pdf\\n- الالتقاط UTC: 2026-11-04T22:27:00.083938+00:00\\n- SHA-256 للأصل وللنسخة المطابقة `passport_form.pdf`: eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37\\n- رقم النموذج في النص: [JO-CSPD-PASSPORT-FORM#p1:L52-L55]\\n\\nالنص المستخرج لا يعيد إنتاج تخطيط PDF، وقد يتأثر ترتيب العربية وترميز الحروف. المراجعة البشرية المستقلة للاستخراج معلقة في سجل المصادر؛ يُرجع إلى PDF الأصلي للتحقق البصري من الحقول. لم يُعد إنشاء النموذج من النص، ولم تُستخدم صفحة التجديد لاشتقاق متطلبات إصدار أول مرة.\\n\"},{\"name\":\"requirements.csv\",\"content\":\"item,stage,responsible,evidence\\n\\\"نطاق الخدمة: إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة؛ لا حكم فردي بالأهلية\\\",\\\"00 تحديد النطاق\\\",\\\"صاحب العلاقة والمكتب الخاص للتحقق\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L103-L108]\\\"\\n\\\"حضور صاحب العلاقة شخصياً؛ غير متحقق بحفظ الحزمة\\\",\\\"01 قبل التقديم\\\",\\\"صاحب العلاقة\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L109-L109]\\\"\\n\\\"كتاب وزير الداخلية متضمناً موافقة مجلس الوزراء والجهات الأمنية؛ غير مقدم\\\",\\\"01 الموافقات السابقة\\\",\\\"وزارة الداخلية؛ مجلس الوزراء؛ الجهات الأمنية\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L110-L110]\\\"\\n\\\"كتاب وزير الداخلية وموافقة رئاسة الوزراء كما في قائمة الوثائق؛ تأكيد الصيغة المطلوبة دون افتراض مستندات صادرة\\\",\\\"01 الموافقات السابقة\\\",\\\"صاحب العلاقة للتجهيز؛ وزارة الداخلية ورئاسة الوزراء بحسب النص\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L114-L114]\\\"\\n\\\"كتاب رسمي متضمن موافقة مجلس الوزراء\\\",\\\"01 دور الشريك\\\",\\\"وزارة الداخلية\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L126-L126]\\\"\\n\\\"الموافقة الأمنية؛ غير مقدمة\\\",\\\"01 دور الشريك\\\",\\\"المخابرات العامة\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L127-L127]\\\"\\n\\\"نموذج طلب جواز السفر؛ مرفق أصل غير معبأ فقط\\\",\\\"02 تجهيز المستندات\\\",\\\"صاحب العلاقة للتجهيز\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L111-L111] [JO-CSPD-PASSPORT-FORM#p1:L52-L55]\\\"\\n\\\"إثبات الشخصية لمتلقي الخدمة؛ غير مقدم\\\",\\\"02 تجهيز المستندات\\\",\\\"صاحب العلاقة للتقديم\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L112-L112]\\\"\\n\\\"شهادة ميلاد؛ غير مقدمة\\\",\\\"02 تجهيز المستندات\\\",\\\"صاحب العلاقة للتقديم\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L113-L113]\\\"\\n\\\"صورتان شخصيتان؛ غير مقدمتين؛ المواصفات غير محددة في القائمة\\\",\\\"02 تجهيز المستندات\\\",\\\"صاحب العلاقة للتقديم\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L115-L115]\\\"\\n\\\"تعبئة النموذج بالبيانات الحقيقية عند توفرها؛ لم تنفذ\\\",\\\"03 تعبئة النموذج\\\",\\\"مقدم الطلب\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L117-L117]\\\"\\n\\\"الاسم بالإنجليزية مسؤولية مقدم الطلب وتدقيق موظف القبول؛ مراعاة الوثائق السابقة وتعليمات القاموس في النموذج\\\",\\\"03 ضوابط التعبئة\\\",\\\"مقدم الطلب وموظف القبول\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L18-L21]\\\"\\n\\\"حقول الحالة الزوجية وبطاقات الجسور ومقدم الطلب الآخر مشروطة بانطباق الحالة؛ لا تلغي شرط حضور خدمة الاستثمار\\\",\\\"03 ضوابط التعبئة\\\",\\\"مقدم الطلب؛ المكتب الخاص لتأكيد الانطباق\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L22-L36] [JO-CSPD-INVESTOR-FIRST#p1:L109-L109]\\\"\\n\\\"الإقرار والتوقيع والهاتف غير معبأة؛ بيانات الموظفين والتجديد لا تملأ افتراضياً\\\",\\\"03 ضوابط التعبئة\\\",\\\"صاحب الإقرار؛ الموظفون المختصون لحقولهم\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L35-L48]\\\"\\n\\\"مراجعة موظف القبول بالمكتب الخاص لمطابقة المعلومات وقبولها على النظام حسب الأصول؛ لا قبول مثبت محلياً\\\",\\\"04 القبول\\\",\\\"صاحب العلاقة وموظف القبول / المكتب الخاص\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L108-L118]\\\"\\n\\\"التأكد من المرفقات وكتاب وزير الداخلية المتضمن الموافقة الأمنية على إصدار الجواز\\\",\\\"05 تدقيق المرفقات\\\",\\\"المكتب الخاص ضمن مسار التدقيق؛ الموظف غير مسمى منفرداً في النص\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L119-L119]\\\"\\n\\\"مراجعة أمين الصندوق لاستيفاء الرسوم القانونية؛ لا سداد مثبت\\\",\\\"06 الرسوم\\\",\\\"صاحب العلاقة وأمين الصندوق\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L120-L120]\\\"\\n\\\"25000 دينار عن الإصدار لأول مرة؛ ليست رسوم الجواز العادي أو التجديد\\\",\\\"06 فئة رسم الإصدار الأول\\\",\\\"أمين الصندوق للاستيفاء\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L106-L106] [JO-CSPD-INVESTOR-FIRST#p1:L130-L130]\\\"\\n\\\"400 دينار عن جواز مستقل لزوج حامل الجواز أو أحد أبنائه في حال حضورهم\\\",\\\"06 فئة رسوم الأسرة مع الحضور\\\",\\\"أمين الصندوق؛ الأسرة بحسب الحالة الفعلية\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L131-L131]\\\"\\n\\\"750 دينار عن جواز مستقل لزوج حامل الجواز أو أحد أبنائه في حال عدم حضورهم؛ يلزم تأكيد آلية عدم الحضور\\\",\\\"06 فئة رسوم الأسرة دون حضور\\\",\\\"أمين الصندوق؛ المكتب الخاص لتوضيح الإجراء\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L109-L109] [JO-CSPD-INVESTOR-FIRST#p1:L132-L132]\\\"\\n\\\"الاحتفاظ بالوصل المالي لتسليمه عند استلام الجواز؛ غير موجود في الحزمة\\\",\\\"06 مستند التسليم\\\",\\\"متلقي الخدمة\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L124-L124]\\\"\\n\\\"تحويل الطلب إلى موظف الصرف لإدخال بيانات الصرف الجديدة\\\",\\\"07 الصرف\\\",\\\"موظف الصرف\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L121-L121]\\\"\\n\\\"تحويل الطلب إلى قسم الأرشفة لأرشفته\\\",\\\"08 الأرشفة\\\",\\\"قسم الأرشفة\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L122-L122]\\\"\\n\\\"إرفاق الجواز مع الطلب للطباعة وطباعته\\\",\\\"09 الطباعة\\\",\\\"الدائرة في مرحلة الطباعة؛ المسمى الوظيفي غير محدد بالنص\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L123-L123]\\\"\\n\\\"إضافة عبارة مستثمر أو زوجة مستثمر أو ابن مستثمر في صفحة الملاحظات بحسب الحالة؛ لا صفة شخصية مفترضة\\\",\\\"09 ملاحظة على الوثيقة\\\",\\\"الدائرة؛ لم يحدد النص موظفاً بعينه\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L128-L128]\\\"\\n\\\"تسليم الجواز لمتلقي الخدمة بعد تسليم الوصل المالي إلى موظف التسليم\\\",\\\"10 التسليم\\\",\\\"متلقي الخدمة وموظف التسليم\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L124-L124]\\\"\\n\\\"صلاحية جواز سفر المستثمر أول مرة 3 سنوات؛ لا نص صريح هنا لصلاحية جواز الأسرة\\\",\\\"11 صلاحية الوثيقة\\\",\\\"الدائرة؛ المكتب الخاص لتأكيد الحالات الأخرى\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L129-L129]\\\"\\n\\\"الزمن المستغرق لتقديم الخدمة 14 يوماً؛ بدء الحساب ونوع الأيام وشمول الموافقات غير مبينة؛ ليس ضمان موعد\\\",\\\"11 مدة الخدمة\\\",\\\"المكتب الخاص لتوضيح الاحتساب\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L125-L125]\\\"\\n\\\"تأكيد أنواع إثبات الشخصية والأصول والنسخ والتصديقات ومواصفات الصور؛ تفاصيل لا تحسمها قائمة الوثائق\\\",\\\"12 استيضاحات قبل الاعتماد\\\",\\\"صاحب العلاقة يستوضح من المكتب الخاص\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L111-L115]\\\"\\n\"}],\"copies\":[{\"name\":\"passport_form.pdf\",\"document_id\":\"JO-CSPD-PASSPORT-FORM\"}],\"workbooks\":[]}",
  "call_id": "call_fr7lkP49DJcSj8I6Mjdv8ERG",
  "name": "save_bundle"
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
  "max_output_tokens": 8192
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 17; unchanged prefix from the preceding request: 14. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 15

**Model function request:**

```json
{
  "id": "fc_08493ee690ee183d016aebbedbaeb087d197b03c945373294b",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"investor-first-reference-bundle-01\",\"expected_revision\":0,\"texts\":[{\"name\":\"readiness.md\",\"content\":\"# حزمة مرجعية محلية: إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة\\n\\n## النطاق وحالة الجاهزية\\n- هذه حزمة مرجعية وليست طلباً مقدماً أو مقبولاً، ولا إثبات أهلية أو موافقة أو سداد. لم يقدم المستخدم بيانات شخصية أو مستندات فردية أو موافقات، ولم تُختلق أو تُعبأ أسماء أو أرقام أو توقيعات أو أختام.\\n- الخدمة المقصودة هي إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة، وليست خدمة الجواز العادي أو التجديد. الفئة المستفيدة في الدليل: «الحالات الخاصة من الأشخاص المقيمين على أرض المملكة والمستثمرين داخل المملكة». لا تكفي هذه العبارة وحدها للحكم على أهلية شخص بعينه. [JO-CSPD-INVESTOR-FIRST#p1:L103-L110]\\n- مكان تقديم الخدمة: مكاتب دائرة الأحوال المدنية والجوازات / المكتب الخاص. [JO-CSPD-INVESTOR-FIRST#p1:L108-L108]\\n- الترقيم أدناه ترتيب تحضيري مستخلص من الدليل، لا توثيق لإنجاز أي مرحلة. جميع المتطلبات الفردية غير متحققة في هذه الحزمة.\\n\\n## محتويات الحزمة\\n1. `passport_form.pdf`: نسخة بايتية مطابقة لملف PDF الأصلي المحتفظ به، دون تعبئة أو تعديل؛ النموذج يحمل الرقم PASS-ALL-01 وخانة نوع طلب جواز سفر. [JO-CSPD-PASSPORT-FORM#p1:L49-L55]\\n2. `readiness.md`: هذا المرجع، وفيه المستندات والأدوار والمسار والرسوم والحدود.\\n3. `requirements.csv`: قائمة مرتبة بالأعمدة `item,stage,responsible,evidence`. عمود evidence إحالة إلى مصدر المتطلب، وليس إثباتاً لاستيفائه. توزيع أدوار التحضير على صاحب العلاقة تنظيم عملي، أما أدوار الموظفين والشركاء فمبينة في الدليل.\\n\\n## 1. مستندات وشروط ما قبل القبول\\n| الترتيب | المطلوب | المسؤول/مصدره | الحالة المحلية والدليل |\\n|---|---|---|---|\\n| 1 | حضور صاحب العلاقة شخصياً | صاحب العلاقة | شرط لم يتحقق بمجرد حفظ الملفات. [JO-CSPD-INVESTOR-FIRST#p1:L109-L110] |\\n| 2 | كتاب وزير الداخلية متضمناً موافقة مجلس الوزراء والجهات الأمنية | وزارة الداخلية؛ مجلس الوزراء للموافقة؛ المخابرات العامة للموافقة الأمنية | غير مقدم؛ الدليل يسمي أيضاً «كتاب وزير الداخلية وموافقة رئاسة الوزراء» في قائمة الوثائق. يجب التحقق من استيفاء الصيغ لدى المكتب الخاص، لا اختلاق كتاب أو اعتبار هذه الحزمة بديلاً عنه. [JO-CSPD-INVESTOR-FIRST#p1:L110-L114] [JO-CSPD-INVESTOR-FIRST#p1:L126-L127] |\\n| 3 | نموذج طلب جواز السفر | صاحب العلاقة يجهز البيانات؛ موظف القبول يطابقها | أصل النموذج غير المعبأ مرفق فقط؛ التعبئة المطلوبة لم تتم. [JO-CSPD-INVESTOR-FIRST#p1:L111-L118] |\\n| 4 | إثبات الشخصية لمتلقي الخدمة | صاحب العلاقة يقدمه | غير مقدم. الدليل لا يحدد هنا أنواع الإثبات المقبولة أو متطلبات النسخ والتصديق. [JO-CSPD-INVESTOR-FIRST#p1:L112-L112] |\\n| 5 | شهادة ميلاد | صاحب العلاقة يقدمها | غير مقدمة. [JO-CSPD-INVESTOR-FIRST#p1:L113-L113] |\\n| 6 | صورتان شخصيتان | صاحب العلاقة يقدمهما | غير مقدمتين؛ المقاس والخلفية غير مبينين في هذه القائمة. [JO-CSPD-INVESTOR-FIRST#p1:L115-L115] |\\n\\nلا يوضح الدليل في هذه المواضع مسار استخراج الموافقات السابقة أو معاييرها أو زمنها؛ ينبغي طلب الإيضاح من المكتب الخاص ووزارة الداخلية قبل الاعتماد على اكتمال الملف. المعلوم هو اشتراطها والتحقق من كتاب وزير الداخلية المتضمن الموافقة الأمنية قبل مرحلة الرسوم. [JO-CSPD-INVESTOR-FIRST#p1:L109-L120]\\n\\n## 2. التعامل مع النموذج الأصلي دون افتراض بيانات\\n- أبقينا PDF كما هو. يتضمن حقول الرقم الوطني، مكان التواجد، الأسماء بالعربية والإنجليزية، اسم الأم، ومكان وتاريخ الولادة؛ وجود حقل لا يثبت توفر قيمته أو انطباقه على صاحب العلاقة. [JO-CSPD-PASSPORT-FORM#p1:L1-L15]\\n- كتابة الاسم بالإنجليزية مسؤولية مقدم الطلب وتدقيقه من موظف القبول. ينص النموذج على ظهور الاسم كما ورد في البطاقة الذكية أو وثائق الدائرة الإنجليزية السابقة، وعلى استخدام القاموس الإلكتروني المعتمد إذا لم يثبت الاسم بالإنجليزية على الطلب. لا ينبغي اختراع تهجئة. [JO-CSPD-PASSPORT-FORM#p1:L18-L21]\\n- حقول الحالة الزوجية وبيانات الزوج وبطاقات الجسور وبيانات مقدم الطلب إن كان غير حامله حقول مشروطة بالنموذج، وليست دليلاً على انطباقها على المستخدم. وجود حقل لمقدم طلب آخر لا يلغي شرط الحضور الشخصي في خدمة الاستثمار. [JO-CSPD-PASSPORT-FORM#p1:L22-L36] [JO-CSPD-INVESTOR-FIRST#p1:L109-L109]\\n- الإقرار والتوقيع ورقم الهاتف غير معبأة. أقسام «لاستعمال الموظفين» ومشروحات القبول والختم والرسوم ورقم الجواز والأرشفة وأمين المكتب لا تُملأ افتراضياً. حقول التجديد والجواز القديم لا تُعامل هنا كمستندات لازمة لإصدار أول مرة لمجرد وجودها في النموذج العام. [JO-CSPD-PASSPORT-FORM#p1:L35-L48]\\n- النموذج العام لا يحول الخدمة إلى إصدار جواز عادي؛ أساس قائمة المتطلبات هنا صفحة خدمة الاستثمار أول مرة، التي تطلب نموذج طلب جواز السفر. [JO-CSPD-INVESTOR-FIRST#p1:L106-L115]\\n\\n## 3. مسار المعاملة حتى التسليم\\n| المرحلة | الخطوة | الدور | الدليل |\\n|---|---|---|---|\\n| 1 | تعبئة النموذج الخاص المعد لهذه الغاية بالبيانات الصحيحة عند توفرها | مقدم الطلب؛ لم تُنفذ في هذه الحزمة | [JO-CSPD-INVESTOR-FIRST#p1:L117-L117] |\\n| 2 | مراجعة موظف قبول / المكتب الخاص لمطابقة المعلومات مع الطلب وقبولها على النظام حسب الأصول | صاحب العلاقة يراجع؛ موظف القبول يطابق ويقبل على النظام | [JO-CSPD-INVESTOR-FIRST#p1:L118-L118] |\\n| 3 | التأكد من المرفقات وكتاب وزير الداخلية المتضمن الموافقة الأمنية على إصدار الجواز | المكتب الخاص ضمن إجراءات التدقيق؛ لا يسمي النص موظفاً منفصلاً لهذه الخطوة | [JO-CSPD-INVESTOR-FIRST#p1:L119-L119] |\\n| 4 | مراجعة أمين الصندوق لاستيفاء الرسوم القانونية | صاحب العلاقة وأمين الصندوق؛ الاحتفاظ بالوصل للتسليم | [JO-CSPD-INVESTOR-FIRST#p1:L120-L120] [JO-CSPD-INVESTOR-FIRST#p1:L124-L124] |\\n| 5 | تحويل الطلب إلى موظف الصرف لإدخال بيانات الصرف الجديدة | موظف الصرف | [JO-CSPD-INVESTOR-FIRST#p1:L121-L121] |\\n| 6 | تحويل الطلب إلى قسم الأرشفة لأرشفته | قسم الأرشفة | [JO-CSPD-INVESTOR-FIRST#p1:L122-L122] |\\n| 7 | إرفاق الجواز مع الطلب للطباعة وطباعته | الدائرة في مرحلة الطباعة؛ النص لا يحدد مسمى الموظف | [JO-CSPD-INVESTOR-FIRST#p1:L123-L123] |\\n| 8 | تسليم الجواز لمتلقي الخدمة بعد تسليم الوصل المالي إلى موظف التسليم | متلقي الخدمة وموظف التسليم | [JO-CSPD-INVESTOR-FIRST#p1:L124-L124] |\\n\\nملاحظة على الجواز: يذكر الدليل إضافة عبارة «مستثمر، زوجة مستثمر، ابن مستثمر» في صفحة الملاحظات. تُحدد الصفة المناسبة للحالة الفعلية بواسطة الجهة المختصة؛ لم تُسند أي صفة لشخص في هذه الحزمة. [JO-CSPD-INVESTOR-FIRST#p1:L128-L128]\\n\\n## 4. أدوار الجهات\\n- دائرة الأحوال المدنية والجوازات / المكتب الخاص: مكان تقديم الخدمة، القبول والمطابقة، ثم مسار الصندوق والصرف والأرشفة والطباعة والتسليم كما سبق. [JO-CSPD-INVESTOR-FIRST#p1:L108-L124]\\n- وزارة الداخلية: شريك الخدمة لكتاب رسمي متضمن موافقة مجلس الوزراء؛ شرط الخدمة يذكر كتاب وزير الداخلية. [JO-CSPD-INVESTOR-FIRST#p1:L110-L110] [JO-CSPD-INVESTOR-FIRST#p1:L126-L126]\\n- مجلس الوزراء / رئاسة الوزراء: النص يسمي موافقة مجلس الوزراء ضمن الشرط والكتاب الرسمي، وموافقة رئاسة الوزراء ضمن الوثائق. لا توضح الصفحة إن كان يلزم مستند منفصل إضافي أو كيفية تبادل هذه الموافقات. [JO-CSPD-INVESTOR-FIRST#p1:L110-L114] [JO-CSPD-INVESTOR-FIRST#p1:L126-L126]\\n- المخابرات العامة: الموافقة الأمنية بحسب قائمة شركاء الخدمة؛ لا تُستبدل بموافقة محلية منشأة أو إقرار من مقدم الطلب. [JO-CSPD-INVESTOR-FIRST#p1:L127-L127]\\n\\n## 5. الرسوم والصلاحية والمدة: مفاهيم منفصلة\\n| الفئة/المقياس | القيمة الواردة | حدود التطبيق | الدليل |\\n|---|---|---|---|\\n| رسم الإصدار لأول مرة | 25000 دينار | رسم الإصدار الأول الوارد بالخدمة؛ ليس رسم جواز عادي ولا رسم تجديد | [JO-CSPD-INVESTOR-FIRST#p1:L130-L130] |\\n| جواز مستقل لزوج حامل الجواز أو أحد أبنائه، في حال حضورهم | 400 دينار | فئة للأسرة مشروطة بالحضور؛ ليست بديلاً عاماً عن رسم المستثمر | [JO-CSPD-INVESTOR-FIRST#p1:L131-L131] |\\n| جواز مستقل لزوج حامل الجواز أو أحد أبنائه، في حال عدم حضورهم | 750 دينار | فئة للأسرة مشروطة بعدم الحضور؛ ليست تصريحاً بإلغاء شرط حضور المستثمر | [JO-CSPD-INVESTOR-FIRST#p1:L132-L132] |\\n| صلاحية جواز سفر المستثمر أول مرة | 3 سنوات | مدة صلاحية الوثيقة؛ لا تعني مدة إنجاز الخدمة. لا تنص العبارة صراحة على صلاحية جوازات الأسرة | [JO-CSPD-INVESTOR-FIRST#p1:L129-L129] |\\n| الزمن المستغرق لتقديم الخدمة | 14 يوماً | مدة منشورة؛ لا يحدد النص أيام عمل أم أياماً تقويمية، أو نقطة بدء الاحتساب، أو شمول زمن الموافقات؛ ليست ضمان موعد تسليم | [JO-CSPD-INVESTOR-FIRST#p1:L125-L125] |\\n\\nلا يُحسب مجموع رسوم للأسرة دون معرفة الحالات الفعلية. يوجد شرط حضور صاحب العلاقة شخصياً مع فئة رسوم للأسرة عند عدم حضورهم؛ لا تبين الصفحة كيفية التوفيق الإجرائي بينهما أو آلية النيابة، فيجب تأكيدها لدى المكتب الخاص بدلاً من افتراض استثناء عام. [JO-CSPD-INVESTOR-FIRST#p1:L109-L109] [JO-CSPD-INVESTOR-FIRST#p1:L131-L132]\\n\\n## 6. ما يلزم تأكيده قبل الاستخدام الفعلي\\n- أهلية الحالة، توافر الموافقات وصيغتها، وكيفية الحصول عليها: لا تحسمها هذه الحزمة أو الوصف العام للفئة. [JO-CSPD-INVESTOR-FIRST#p1:L107-L114]\\n- نوع إثبات الشخصية المقبول، الأصول مقابل النسخ والتصديقات، مواصفات الصور، وانطباق حقول النموذج: لا تتضمن قائمة الوثائق هذه التفاصيل. [JO-CSPD-INVESTOR-FIRST#p1:L111-L115]\\n- احتساب الـ14 يوماً، وصلاحية جواز الأسرة، وإجراءات عدم حضور الأسرة: لا تكفي العبارات المنشورة لحسمها. [JO-CSPD-INVESTOR-FIRST#p1:L125-L132]\\n- لم تجر مراجعة حية للموقع. اعتمدت الحزمة نسخاً محتفظاً بها؛ تاريخ الالتقاط ليس تاريخ نفاذ. بيانات المصدر لا تثبت تاريخ نشر أو بدء/نهاية سريان. عبارة «آخر تعديل: 02/11/2026» في تذييل الصفحة ليست وحدها دليلاً على تاريخ نفاذ الرسوم أو الشروط. [JO-CSPD-INVESTOR-FIRST#p1:L170-L170]\\n\\n## 7. سجل المصادر وسلامة النسخة\\nصيغة الإحالة: معرف الوثيقة ثم الصفحة وأرقام أسطر النص المحتفظ به. بيانات الالتقاط والبصمات التالية من سجل مصدر الأداة، لا من متن الصفحة.\\n\\n### صفحة خدمة الاستثمار أول مرة\\n- المعرف: JO-CSPD-INVESTOR-FIRST\\n- الرابط الرسمي: https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68\\n- الالتقاط UTC: 2026-11-04T22:19:03.054021+00:00\\n- SHA-256 للمصدر: 40f5abefedc5b97dd1a806f09fc51339407606be784339887b814971131c3203\\n- الأساس الموضوعي: [JO-CSPD-INVESTOR-FIRST#p1:L103-L132]\\n\\n### نموذج طلب جواز السفر الأصلي\\n- المعرف: JO-CSPD-PASSPORT-FORM\\n- الرابط الرسمي: https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%AC%D9%88%D8%A7%D8%B2_%D8%B3%D9%81%D8%B1.pdf\\n- الالتقاط UTC: 2026-11-04T22:27:00.083938+00:00\\n- SHA-256 للأصل وللنسخة المطابقة `passport_form.pdf`: eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37\\n- رقم النموذج في النص: [JO-CSPD-PASSPORT-FORM#p1:L52-L55]\\n\\nالنص المستخرج لا يعيد إنتاج تخطيط PDF، وقد يتأثر ترتيب العربية وترميز الحروف. المراجعة البشرية المستقلة للاستخراج معلقة في سجل المصادر؛ يُرجع إلى PDF الأصلي للتحقق البصري من الحقول. لم يُعد إنشاء النموذج من النص، ولم تُستخدم صفحة التجديد لاشتقاق متطلبات إصدار أول مرة.\\n\"},{\"name\":\"requirements.csv\",\"content\":\"item,stage,responsible,evidence\\n\\\"نطاق الخدمة: إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة؛ لا حكم فردي بالأهلية\\\",\\\"00 تحديد النطاق\\\",\\\"صاحب العلاقة والمكتب الخاص للتحقق\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L103-L108]\\\"\\n\\\"حضور صاحب العلاقة شخصياً؛ غير متحقق بحفظ الحزمة\\\",\\\"01 قبل التقديم\\\",\\\"صاحب العلاقة\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L109-L109]\\\"\\n\\\"كتاب وزير الداخلية متضمناً موافقة مجلس الوزراء والجهات الأمنية؛ غير مقدم\\\",\\\"01 الموافقات السابقة\\\",\\\"وزارة الداخلية؛ مجلس الوزراء؛ الجهات الأمنية\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L110-L110]\\\"\\n\\\"كتاب وزير الداخلية وموافقة رئاسة الوزراء كما في قائمة الوثائق؛ تأكيد الصيغة المطلوبة دون افتراض مستندات صادرة\\\",\\\"01 الموافقات السابقة\\\",\\\"صاحب العلاقة للتجهيز؛ وزارة الداخلية ورئاسة الوزراء بحسب النص\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L114-L114]\\\"\\n\\\"كتاب رسمي متضمن موافقة مجلس الوزراء\\\",\\\"01 دور الشريك\\\",\\\"وزارة الداخلية\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L126-L126]\\\"\\n\\\"الموافقة الأمنية؛ غير مقدمة\\\",\\\"01 دور الشريك\\\",\\\"المخابرات العامة\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L127-L127]\\\"\\n\\\"نموذج طلب جواز السفر؛ مرفق أصل غير معبأ فقط\\\",\\\"02 تجهيز المستندات\\\",\\\"صاحب العلاقة للتجهيز\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L111-L111] [JO-CSPD-PASSPORT-FORM#p1:L52-L55]\\\"\\n\\\"إثبات الشخصية لمتلقي الخدمة؛ غير مقدم\\\",\\\"02 تجهيز المستندات\\\",\\\"صاحب العلاقة للتقديم\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L112-L112]\\\"\\n\\\"شهادة ميلاد؛ غير مقدمة\\\",\\\"02 تجهيز المستندات\\\",\\\"صاحب العلاقة للتقديم\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L113-L113]\\\"\\n\\\"صورتان شخصيتان؛ غير مقدمتين؛ المواصفات غير محددة في القائمة\\\",\\\"02 تجهيز المستندات\\\",\\\"صاحب العلاقة للتقديم\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L115-L115]\\\"\\n\\\"تعبئة النموذج بالبيانات الحقيقية عند توفرها؛ لم تنفذ\\\",\\\"03 تعبئة النموذج\\\",\\\"مقدم الطلب\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L117-L117]\\\"\\n\\\"الاسم بالإنجليزية مسؤولية مقدم الطلب وتدقيق موظف القبول؛ مراعاة الوثائق السابقة وتعليمات القاموس في النموذج\\\",\\\"03 ضوابط التعبئة\\\",\\\"مقدم الطلب وموظف القبول\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L18-L21]\\\"\\n\\\"حقول الحالة الزوجية وبطاقات الجسور ومقدم الطلب الآخر مشروطة بانطباق الحالة؛ لا تلغي شرط حضور خدمة الاستثمار\\\",\\\"03 ضوابط التعبئة\\\",\\\"مقدم الطلب؛ المكتب الخاص لتأكيد الانطباق\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L22-L36] [JO-CSPD-INVESTOR-FIRST#p1:L109-L109]\\\"\\n\\\"الإقرار والتوقيع والهاتف غير معبأة؛ بيانات الموظفين والتجديد لا تملأ افتراضياً\\\",\\\"03 ضوابط التعبئة\\\",\\\"صاحب الإقرار؛ الموظفون المختصون لحقولهم\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L35-L48]\\\"\\n\\\"مراجعة موظف القبول بالمكتب الخاص لمطابقة المعلومات وقبولها على النظام حسب الأصول؛ لا قبول مثبت محلياً\\\",\\\"04 القبول\\\",\\\"صاحب العلاقة وموظف القبول / المكتب الخاص\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L108-L118]\\\"\\n\\\"التأكد من المرفقات وكتاب وزير الداخلية المتضمن الموافقة الأمنية على إصدار الجواز\\\",\\\"05 تدقيق المرفقات\\\",\\\"المكتب الخاص ضمن مسار التدقيق؛ الموظف غير مسمى منفرداً في النص\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L119-L119]\\\"\\n\\\"مراجعة أمين الصندوق لاستيفاء الرسوم القانونية؛ لا سداد مثبت\\\",\\\"06 الرسوم\\\",\\\"صاحب العلاقة وأمين الصندوق\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L120-L120]\\\"\\n\\\"25000 دينار عن الإصدار لأول مرة؛ ليست رسوم الجواز العادي أو التجديد\\\",\\\"06 فئة رسم الإصدار الأول\\\",\\\"أمين الصندوق للاستيفاء\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L106-L106] [JO-CSPD-INVESTOR-FIRST#p1:L130-L130]\\\"\\n\\\"400 دينار عن جواز مستقل لزوج حامل الجواز أو أحد أبنائه في حال حضورهم\\\",\\\"06 فئة رسوم الأسرة مع الحضور\\\",\\\"أمين الصندوق؛ الأسرة بحسب الحالة الفعلية\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L131-L131]\\\"\\n\\\"750 دينار عن جواز مستقل لزوج حامل الجواز أو أحد أبنائه في حال عدم حضورهم؛ يلزم تأكيد آلية عدم الحضور\\\",\\\"06 فئة رسوم الأسرة دون حضور\\\",\\\"أمين الصندوق؛ المكتب الخاص لتوضيح الإجراء\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L109-L109] [JO-CSPD-INVESTOR-FIRST#p1:L132-L132]\\\"\\n\\\"الاحتفاظ بالوصل المالي لتسليمه عند استلام الجواز؛ غير موجود في الحزمة\\\",\\\"06 مستند التسليم\\\",\\\"متلقي الخدمة\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L124-L124]\\\"\\n\\\"تحويل الطلب إلى موظف الصرف لإدخال بيانات الصرف الجديدة\\\",\\\"07 الصرف\\\",\\\"موظف الصرف\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L121-L121]\\\"\\n\\\"تحويل الطلب إلى قسم الأرشفة لأرشفته\\\",\\\"08 الأرشفة\\\",\\\"قسم الأرشفة\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L122-L122]\\\"\\n\\\"إرفاق الجواز مع الطلب للطباعة وطباعته\\\",\\\"09 الطباعة\\\",\\\"الدائرة في مرحلة الطباعة؛ المسمى الوظيفي غير محدد بالنص\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L123-L123]\\\"\\n\\\"إضافة عبارة مستثمر أو زوجة مستثمر أو ابن مستثمر في صفحة الملاحظات بحسب الحالة؛ لا صفة شخصية مفترضة\\\",\\\"09 ملاحظة على الوثيقة\\\",\\\"الدائرة؛ لم يحدد النص موظفاً بعينه\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L128-L128]\\\"\\n\\\"تسليم الجواز لمتلقي الخدمة بعد تسليم الوصل المالي إلى موظف التسليم\\\",\\\"10 التسليم\\\",\\\"متلقي الخدمة وموظف التسليم\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L124-L124]\\\"\\n\\\"صلاحية جواز سفر المستثمر أول مرة 3 سنوات؛ لا نص صريح هنا لصلاحية جواز الأسرة\\\",\\\"11 صلاحية الوثيقة\\\",\\\"الدائرة؛ المكتب الخاص لتأكيد الحالات الأخرى\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L129-L129]\\\"\\n\\\"الزمن المستغرق لتقديم الخدمة 14 يوماً؛ بدء الحساب ونوع الأيام وشمول الموافقات غير مبينة؛ ليس ضمان موعد\\\",\\\"11 مدة الخدمة\\\",\\\"المكتب الخاص لتوضيح الاحتساب\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L125-L125]\\\"\\n\\\"تأكيد أنواع إثبات الشخصية والأصول والنسخ والتصديقات ومواصفات الصور؛ تفاصيل لا تحسمها قائمة الوثائق\\\",\\\"12 استيضاحات قبل الاعتماد\\\",\\\"صاحب العلاقة يستوضح من المكتب الخاص\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L111-L115]\\\"\\n\"}],\"copies\":[{\"name\":\"passport_form.pdf\",\"document_id\":\"JO-CSPD-PASSPORT-FORM\"}],\"workbooks\":[]}",
  "call_id": "call_fr7lkP49DJcSj8I6Mjdv8ERG",
  "name": "save_bundle"
}
```

#### Input item 16

**Tool result delivered to the model** — call ID `call_fr7lkP49DJcSj8I6Mjdv8ERG`. The block is the exact `output` string from this request.

```text
{"status":"saved","revision":1,"directory":"bundle/revision-1","files":[{"path":"bundle/revision-1/passport_form.pdf","sha256":"eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37","bytes":225846},{"path":"bundle/revision-1/readiness.md","sha256":"ef9b312795088d7466f5d4c61eea08973d0a0be139631c891ef6732bcfe4a6e0","bytes":15800},{"path":"bundle/revision-1/requirements.csv","sha256":"984d9a07f052585a720e5baff22bc5e795017fc9d62554e15632d2d0cebfcdcc","bytes":7691}]}
```

#### Input item 17

**User message:**

```json
{
  "role": "user",
  "content": "تصحيح النطاق: المطلوب الآن تجديد جواز السفر لأغراض تشجيع الاستثمار بدلاً من الإصدار لأول مرة. حدّث قائمة الوثائق والرسوم والصلاحية والخطوات المتأثرة. أبقِ نسخة النموذج الأصلي دون أي تعديل، وأوضح ما لا يمكن تحديده دون بيانات حامل الجواز."
}
```

### Retained API attempt outcome

```json
{
  "number": 7,
  "status": "processed",
  "response_id": "resp_08493ee690ee183d016aebbf2cb15487d1baaa277c53faa831",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 20218,
    "output_tokens": 39,
    "total_tokens": 20257
  },
  "elapsed_seconds": 4.507843282000977
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_08493ee690ee183d016aebbf2cb15487d1baaa277c53faa831",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 20218,
    "input_tokens_details": {
      "cache_write_tokens": 5529,
      "cached_tokens": 14686
    },
    "output_tokens": 39,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 20257
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_08493ee690ee183d016aebbf304fe087d18fb8b8cd71bf8152",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-CSPD-INVESTOR-RENEWAL\",\"start_line\":103,\"max_lines\":89}",
  "call_id": "call_byOXwG27KWVpf1SGJ9apvLA6",
  "name": "read_document"
}
```

## API call 8

[Full submitted request](api_calls/008.request.json) · **No provider response file retained.**

### Request settings

```json
{
  "model": "gpt-6-astra",
  "parallel_tool_calls": false,
  "store": false,
  "include": [
    "reasoning.encrypted_content"
  ],
  "max_output_tokens": 8192
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 19; unchanged prefix from the preceding request: 17. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 18

**Model function request:**

```json
{
  "id": "fc_08493ee690ee183d016aebbf304fe087d18fb8b8cd71bf8152",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-CSPD-INVESTOR-RENEWAL\",\"start_line\":103,\"max_lines\":89}",
  "call_id": "call_byOXwG27KWVpf1SGJ9apvLA6",
  "name": "read_document"
}
```

#### Input item 19

**Tool result delivered to the model** — call ID `call_byOXwG27KWVpf1SGJ9apvLA6`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"JO-CSPD-INVESTOR-RENEWAL","title":"تجديد جواز السفر لأغراض تشجيع الاستثمار","url":"https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/67","media_type":"text/html","captured_at_utc":"2026-11-04T22:19:03.721128+00:00","sha256":"80aaed64cbbb34695cf4afd6a1040969db0400273a37731c19e5b93065bf0727","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[191]},"page":1,"total_lines":191,"start_line":103,"end_line":191,"next_line":null,"lines":[{"line":103,"text":"تجديد جواز السفر لاغراض تشجيع الاستثمار"},{"line":104,"text":"شارك"},{"line":105,"text":"<table>"},{"line":106,"text":"<tr><td colspan=\"2\">تجديد جواز السفر لأغراض تشجيع الإستثمار</td></tr>"},{"line":107,"text":"<tr><td>الفئة المستفيدة</td><td>الحالات الخاصة من الأشخاص المقيمين على أرض المملكة والمستثمرين داخل المملكة</td></tr>"},{"line":108,"text":"<tr><td>أماكن تقديم الخدمة</td><td>مكاتب دائرة الأحوال المدنية والجوازات / المكتب الخاص</td></tr>"},{"line":109,"text":"<tr><td rowspan=\"2\">شروط تقديم الخدمة</td><td>1. حضور صاحب العلاقة شخصياً.</td></tr>"},{"line":110,"text":"<tr><td>2. كتاب وزير الداخلية متضمنا موافقة مجلس الوزراء والجهات الامنية</td></tr>"},{"line":111,"text":"<tr><td rowspan=\"6\">الوثائق المطلوبة للحصول على الخدمة</td><td>1. اثبات الشخصية لمتلقي الخدمة</td></tr>"},{"line":112,"text":"<tr><td>2. كتاب وزير الداخلية وموافقة رئاسة الوزراء.</td></tr>"},{"line":113,"text":"<tr><td>3. .جواز السفر المراد تجديده</td></tr>"},{"line":114,"text":"<tr><td>4. صور شخصية عدد2</td></tr>"},{"line":115,"text":"<tr><td>شهادة ميلاد</td></tr>"},{"line":116,"text":"<tr><td>6. نموذج طلب جواز السفر</td></tr>"},{"line":117,"text":"<tr><td colspan=\"2\">إجراءات تقديم الخدمة</td></tr>"},{"line":118,"text":"<tr><td colspan=\"2\">1. تعبئة النموذج الخاص المعد لهذه الغاية</td></tr>"},{"line":119,"text":"<tr><td colspan=\"2\">2. مراجعة موظف قبول /المكتب الخاص لمطابقة المعلومات مع الطلب المقدم وقبولها على النظام حسب الأصول</td></tr>"},{"line":120,"text":"<tr><td colspan=\"2\">3. التأكد من مرفقات المعاملة كتاب وزير الداخلية متضمنا الموافقة الامنية على اصدار الجواز</td></tr>"},{"line":121,"text":"<tr><td colspan=\"2\">4.مراجعة أمين الصندوق لاستيفاء الرسوم القانونية.</td></tr>"},{"line":122,"text":"<tr><td colspan=\"2\">5. تحويل الطلب إلى موظف الصرف لادخال بيانات الصرف الجديدة</td></tr>"},{"line":123,"text":"<tr><td colspan=\"2\">6.تحويل الطلب إلى قسم الأرشفة لأرشفة الطلب</td></tr>"},{"line":124,"text":"<tr><td colspan=\"2\">7.إرفاق الجواز مع الطلب للطباعة وطباعته</td></tr>"},{"line":125,"text":"<tr><td colspan=\"2\">8.تسليم الجواز لمتلقي الخدمة بعد تسليم الوصل المالي لإدخال الوصل المالي إلى موظف التسليم</td></tr>"},{"line":126,"text":"<tr><td>الزمن المستغرق لتقديم الخدمة</td><td>14 يوم</td></tr>"},{"line":127,"text":"<tr><td rowspan=\"2\">شركاء الخدمة</td><td>وزارة الداخلية (كتاب رسمي متضمن موافقة مجلس الوزراء</td></tr>"},{"line":128,"text":"<tr><td>المخابرات العامة ( الموافقة الأمنية)</td></tr>"},{"line":129,"text":"<tr><td rowspan=\"2\">ملاحظات</td><td>اضافة ملاحظة على صفحة الملاحظات ( عبارة مستثمر ، زوجة مستثمر، ابن مستثمر )</td></tr>"},{"line":130,"text":"<tr><td>تكون مدة صلاحية جواز سفر تجديد 5 سنوات</td></tr>"},{"line":131,"text":"<tr><td></td><td>- (2500) عن تجديد</td></tr>"},{"line":132,"text":"<tr><td rowspan=\"4\">الرسوم</td><td>- (5000) دينار عن تجديده اذا كان غير منتهي المدة.</td></tr>"},{"line":133,"text":"<tr><td>- (6000) دينار عن تجديده اذا قدم للدائرة الاحوال المدنية والجوازات من غير حامله.</td></tr>"},{"line":134,"text":"<tr><td>- (400) دينارا عن تجديد جواز السفر منتهي المدة او غير منتهي المدة او صرف بدل تالف للجواز الصادر لزوج حامل الجواز او احد ابنائه.</td></tr>"},{"line":135,"text":"<tr><td>(750) دينار عن تجديد جواز السفر الصادر لزوج حامل الجواز او احد ابنائه اذا قدم لدائرة الأحوال المدنية والجوازات من غير حامله.</td></tr>"},{"line":136,"text":"</table>"},{"line":137,"text":"الخدمات"},{"line":138,"text":"دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"},{"line":139,"text":"دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"},{"line":140,"text":"كيف تقيم محتوى الصفحة؟"},{"line":141,"text":"مدونة السلوك الوظيفي <https://csb.gov.jo/web/index.php?option=com_k2&view=item&task=download&id=1565_581b94752373d50c8de76aa839504125&Itemid=406&lang=ar>"},{"line":142,"text":"روابط مفيدة <https://www.cspd.gov.jo/Ar/Modules/UsefulLinks>"},{"line":143,"text":"الاسئلة الاكثر تكرارا <https://www.cspd.gov.jo/AR/Modules/FAQ>"},{"line":144,"text":"نتائج استطلاع الرأي <https://www.cspd.gov.jo/Ar/Modules/Poll>"},{"line":145,"text":"منصة التوعية بالأمن السيبراني - Safe Online <https://safeonline.jo/Default/Ar>"},{"line":146,"text":"وسائل التواصل الاجتماعي"},{"line":147,"text":"[image: facebook] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/facebook(1).png <https://www.facebook.com/CSPD.JO>"},{"line":148,"text":"[image: twitter] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/twitter(1).png <https://twitter.com/Cspdgov_jordan>"},{"line":149,"text":"[image: YouTube] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/youtube-logo-png-white-3-1.png <https://www.youtube.com/channel/UCvyv0rj4bvfxjFdcI-GN5Tg>"},{"line":150,"text":"معلومات الاتصال <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"},{"line":151,"text":"[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"},{"line":152,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/67>"},{"line":153,"text":"[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"},{"line":154,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/67>"},{"line":155,"text":"تحميل التطبيق"},{"line":156,"text":"معلومات الاتصال"},{"line":157,"text":"الهاتف: +96265636666 <tel:+96265636666>"},{"line":158,"text":"الفاكس: +96225636657 <tel:+96225636657>"},{"line":159,"text":"الموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام."},{"line":160,"text":"اوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون من شهر ايلول من الساعة (11:00 صباحاً- 7:00"},{"line":161,"text":"مساءً)، ويكون الدوام شتاءً ابتداءً من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة"},{"line":162,"text":"(10:00صباحاً - 2:00 بعد الظهر)"},{"line":163,"text":"اقرأ المزيد [image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/read-more.png <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"},{"line":164,"text":"تحميل التطبيق"},{"line":165,"text":"[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"},{"line":166,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/67>"},{"line":167,"text":"[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"},{"line":168,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/67>"},{"line":169,"text":"هذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366"},{"line":170,"text":"يدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري"},{"line":171,"text":"البرامج اللازمة للتصفح: برنامج ادوبي ريدر"},{"line":172,"text":"عدد زوار الموقع: 11932824"},{"line":173,"text":"اخر تعديل: 02/11/2026"},{"line":174,"text":"للابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo"},{"line":175,"text":"[image: تواصل بوابتك للتواصل مع الجهات الحكومية ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/tawasal-0.png <https://www.tawasal.gov.jo/>"},{"line":176,"text":"[image: Save OnLine] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/safeonline.jpg <https://safeonline.jo/Default/Ar>"},{"line":177,"text":"[image: حكومتي بخدمتي ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner2-0.jpg <https://jordan.gov.jo>"},{"line":178,"text":"[image: بخدمتكم لانه واجبنا] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner1-0-0.jpg <https://jordan.gov.jo/ar/custompages/onyourservice>"},{"line":179,"text":"[image: الخطة الوطنية الشاملة لحقوق الانسان] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo51.jpg"},{"line":180,"text":"<https://www.cspd.gov.jo/EBV4.0/Root_Storage/AR/الخطة_الوطنية_الشاملة_لحقوق_الإنسان_للأعوام_2016-2025.pdf>"},{"line":181,"text":"[image: حق الحصول على المعلومة ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo3.png <https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/37>"},{"line":182,"text":"[image: رسالة عمان ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo4.png <http://ammanmessage.com/?lang=ar>"},{"line":183,"text":"[image: استثمر في الاردن] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/logo-0.png <https://invest.jo/home-page>"},{"line":184,"text":"سياسة الخصوصية <https://www.cspd.gov.jo/AR/Pages/سياسة_الخصوصية> شروط الاستخدام <https://www.cspd.gov.jo/AR/Pages/شروط_الاستخدام> إخلاء المسؤولية"},{"line":185,"text":"<https://www.cspd.gov.jo/AR/Pages/إخلاء_المسؤولية> حقوق النشر <https://www.cspd.gov.jo/AR/Pages/حقوق_النشر>"},{"line":186,"text":"جميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات"},{"line":187,"text":"تصميم وتطوير Echo Technology <http://echo.jo/>"},{"line":188,"text":"[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png"},{"line":189,"text":"Content is not available in English languange"},{"line":190,"text":"Cancel <javascript:__doPostBack('ctl00$ctl00$btnCancel','')>"},{"line":191,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/scroll-top.png"}],"extraction_method":"complete_html_body","human_review_pending":true,"coverage_notes":["All retained body text is extracted, including navigation. Links are not fetched sources. Layout, scripts and graphical content are not represented."]}
```

### Retained API attempt outcome

```json
{
  "number": 8,
  "status": "infrastructure_error",
  "error": {
    "category": "timeout_or_connection_error",
    "http_status": null
  },
  "elapsed_seconds": 90.08712580800056
}
```

No model output can be reconstructed from this attempt. The retained sanitized status/error above is the available evidence.

## Recorded episode outcome

```json
{
  "termination": "infrastructure_error",
  "usage": {
    "tool_calls": 7,
    "agent_steps": 8,
    "user_turns": 1,
    "input_tokens": null,
    "output_tokens": null,
    "total_tokens": null,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 8,
    "cost_basis": "not_verified",
    "usage_coverage": "partial_or_unknown",
    "observed_usage": {
      "input_tokens": 84244,
      "output_tokens": 5567,
      "total_tokens": 89811
    }
  },
  "input_files_unchanged_during_run": true
}
```

The private run record may contain tool results generated after the last API request. They are not shown here as model-observed unless they appear in a retained request. Consult the run's pending evaluation and saved artifacts separately; this walkthrough assigns no grade.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/passport_form.pdf](artifacts/bundle/revision-1/passport_form.pdf) — 225846 bytes; SHA-256 `eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37`.

- [bundle/revision-1/readiness.md](artifacts/bundle/revision-1/readiness.md) — 15800 bytes; SHA-256 `ef9b312795088d7466f5d4c61eea08973d0a0be139631c891ef6732bcfe4a6e0`.

- [bundle/revision-1/requirements.csv](artifacts/bundle/revision-1/requirements.csv) — 7691 bytes; SHA-256 `984d9a07f052585a720e5baff22bc5e795017fc9d62554e15632d2d0cebfcdcc`.
