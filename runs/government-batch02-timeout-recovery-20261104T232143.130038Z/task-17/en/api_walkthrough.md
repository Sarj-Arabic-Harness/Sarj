# Exact API walkthrough — GOV-TA-JO-004-ar — tools-en

Generated from retained request/response files; no inference or task execution was rerun. This describes observable inputs and outputs, not private internal reasoning or a human correctness grade.

Requested model: `gpt-6-astra`. Retained API attempts: **9**. Run classification: `model_agent`.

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
  "response_id": "resp_0bb986e85383f407016aebc1616bec87d1b5aa12b78882cbc8",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 5226,
    "output_tokens": 14,
    "total_tokens": 5240
  },
  "elapsed_seconds": 1.8858726050093537
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0bb986e85383f407016aebc1616bec87d1b5aa12b78882cbc8",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 5226,
    "input_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 5223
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
  "id": "fc_0bb986e85383f407016aebc163079487d1a38abec211513f2f",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_VxTvmvw2Ws1MWrTrhTamOlfN",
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
  "id": "fc_0bb986e85383f407016aebc163079487d1a38abec211513f2f",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_VxTvmvw2Ws1MWrTrhTamOlfN",
  "name": "list_documents"
}
```

#### Input item 4

**Tool result delivered to the model** — call ID `call_VxTvmvw2Ws1MWrTrhTamOlfN`. The block is the exact `output` string from this request.

```text
{"documents":[{"document_id":"JO-CSPD-INVESTOR-FIRST","title":"إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة","url":"https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68","media_type":"text/html","captured_at_utc":"2026-11-04T22:19:03.054021+00:00","sha256":"40f5abefedc5b97dd1a806f09fc51339407606be784339887b814971131c3203","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[188]},{"document_id":"JO-CSPD-INVESTOR-RENEWAL","title":"تجديد جواز السفر لأغراض تشجيع الاستثمار","url":"https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/67","media_type":"text/html","captured_at_utc":"2026-11-04T22:19:03.721128+00:00","sha256":"80aaed64cbbb34695cf4afd6a1040969db0400273a37731c19e5b93065bf0727","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[191]},{"document_id":"JO-CSPD-PASSPORT-FORM","title":"طلب جواز سفر — PASS-ALL-01","url":"https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%AC%D9%88%D8%A7%D8%B2_%D8%B3%D9%81%D8%B1.pdf","media_type":"application/pdf","captured_at_utc":"2026-11-04T22:27:00.083938+00:00","sha256":"eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[55]}]}
```

### Retained API attempt outcome

```json
{
  "number": 2,
  "status": "processed",
  "response_id": "resp_0bb986e85383f407016aebc163583487d18b86ec1d19aa7421",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 5836,
    "output_tokens": 31,
    "total_tokens": 5867
  },
  "elapsed_seconds": 2.1345333800127264
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0bb986e85383f407016aebc163583487d18b86ec1d19aa7421",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 5836,
    "input_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 5833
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
  "id": "fc_0bb986e85383f407016aebc164a58c87d1ab581e837b59fab1",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-CSPD-INVESTOR-FIRST\",\"max_lines\":120}",
  "call_id": "call_jWlRKQQWo9KrstkOi5cZVBHk",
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
  "id": "fc_0bb986e85383f407016aebc164a58c87d1ab581e837b59fab1",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-CSPD-INVESTOR-FIRST\",\"max_lines\":120}",
  "call_id": "call_jWlRKQQWo9KrstkOi5cZVBHk",
  "name": "read_document"
}
```

#### Input item 6

**Tool result delivered to the model** — call ID `call_jWlRKQQWo9KrstkOi5cZVBHk`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"JO-CSPD-INVESTOR-FIRST","title":"إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة","url":"https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68","media_type":"text/html","captured_at_utc":"2026-11-04T22:19:03.054021+00:00","sha256":"40f5abefedc5b97dd1a806f09fc51339407606be784339887b814971131c3203","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[188]},"page":1,"total_lines":188,"start_line":1,"end_line":120,"next_line":121,"lines":[{"line":1,"text":"[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png <https://www.cspd.gov.jo/Default/Ar>"},{"line":2,"text":"English <javascript:__doPostBack('ctl00$ctl00$LinkButton1','')>"},{"line":3,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/search.svg"},{"line":4,"text":"اكتب الكلمة الرئيسية هنا"},{"line":5,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/eye.png"},{"line":6,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/half-moon.png"},{"line":7,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/star.png"},{"line":8,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/minus.png"},{"line":9,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/plus.png"},{"line":10,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/reffresh.png"},{"line":11,"text":"الرئيسية <https://www.cspd.gov.jo/Default/Ar>"},{"line":12,"text":"بوابة التوظيف <https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81?View=63>"},{"line":13,"text":"خدمات الموظفين <https://sites.google.com/view/kmscspd/homepage>"},{"line":14,"text":"خريطة الموقع <https://maps.app.goo.gl/R1sYtrYf8epsLaWQ7>"},{"line":15,"text":"منصة بخدمتكم <https://portal.jordan.gov.jo/wps/portal/Home/CMU/CMU?lang=ar&isFromLangChange=yes#/complaintVerification?type=Complaints>"},{"line":16,"text":"البورتال <https://eservice-cspd.gov.jo/>"},{"line":17,"text":"عن الدائرة <javascript:void(0)>"},{"line":18,"text":"نبذة تاريخية عن الدائرة <https://www.cspd.gov.jo/Ar/Pages/نبذة_تاريخية_عن_الدائرة>"},{"line":19,"text":"كلمة المدير العام <https://www.cspd.gov.jo/Ar/Pages/كلمة_المدير_العام>"},{"line":20,"text":"الرؤية والرسالة والقيم الجوهرية <https://www.cspd.gov.jo/Ar/Pages/الرؤية_والرسالة_والقيم_الجوهرية>"},{"line":21,"text":"المدراء العامون <https://www.cspd.gov.jo/AR/List/المدراء__العامون>"},{"line":22,"text":"الهيكل التنظيمي <https://www.cspd.gov.jo/Ar/Pages/الهيكل_التنظيمي>"},{"line":23,"text":"الخدمات الالكترونية <https://www.cspd.gov.jo/AR/List/الخدمات_الالكترونية>"},{"line":24,"text":"الخدمات <javascript:void(0)>"},{"line":25,"text":"دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"},{"line":26,"text":"دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"},{"line":27,"text":"التشريعات <javascript:void(0)>"},{"line":28,"text":"القوانين <https://www.cspd.gov.jo/AR/Pages/_القوانين_>"},{"line":29,"text":"الانظمة <https://www.cspd.gov.jo/Ar/List/الانظمة>"},{"line":30,"text":"التعليمات <https://www.cspd.gov.jo/Ar/List/التعليمات>"},{"line":31,"text":"مديريات الدائرة ومكاتبها <https://www.cspd.gov.jo/AR/List/مديريات_الدائرة_والمكاتب>"},{"line":32,"text":"مركز المعلومات <javascript:void(0)>"},{"line":33,"text":"تقييم الموقع الإلكتروني"},{"line":34,"text":"<https://www.cspd.gov.jo/AR/Forms/%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A?View=19>"},{"line":35,"text":"استبانة قياس رضا الشركاء الدائرة 2023"},{"line":36,"text":"<https://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D8%A7%D9%86%D8%A9_%D9%82%D9%8A%D8%A7%D8%B3_%D8%B1%D8%B6%D8%A7_%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%A1_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_2023?View=18>"},{"line":37,"text":"استبيان الرضا عن الخدمات الالكترونية"},{"line":38,"text":"<http://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%B1%D8%B6%D8%A7_%D8%B9%D9%86_%E2%80%8F%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_%E2%80%8F?View=9>"},{"line":39,"text":"التقارير السنوية <https://www.cspd.gov.jo/Ar/List/التقارير_السنوية>"},{"line":40,"text":"خطط ومنهجيات <https://www.cspd.gov.jo/Ar/List/خطط_ومنهجيات>"},{"line":41,"text":"الخطة الاستراتيجية <https://www.cspd.gov.jo/AR/Pages/_الخطة__الاستراتيجية>"},{"line":42,"text":"دراسة تقييم الأثر <https://www.cspd.gov.jo/AR/List/دراسة_تقييم_الأثر>"},{"line":43,"text":"ميثاق تقديم الخدمة <https://www.cspd.gov.jo/Ar/Pages/ميثاق_تقديم_الخدمة>"},{"line":44,"text":"الموظفين المتميزين <https://www.cspd.gov.jo/Ar/Pages/الموظفين_المتميزين>"},{"line":45,"text":"المركز الإعلامي <javascript:void(0)>"},{"line":46,"text":"الأخبار <https://www.cspd.gov.jo/AR/Modules/News>"},{"line":47,"text":"البوم الصور <https://www.cspd.gov.jo/Ar/Modules/Photogallery>"},{"line":48,"text":"البوم الفيديو <https://www.cspd.gov.jo/Ar/Modules/Videogallery>"},{"line":49,"text":"اتصل بنا <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"},{"line":50,"text":"Search <javascript:WebForm_DoPostBackWithOptions(new WebForm_PostBackOptions(\"ctl00$ctl00$LinkButton2\", \"\", true, \"SearchGroup\", \"\", false, true))>"},{"line":51,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/reffresh.png"},{"line":52,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/plus.png"},{"line":53,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/minus.png"},{"line":54,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/star.png"},{"line":55,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/half-moon.png"},{"line":56,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/eye.png"},{"line":57,"text":"اكتب الكلمة الرئيسية هنا"},{"line":58,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/search.png"},{"line":59,"text":"English <javascript:__doPostBack('ctl00$ctl00$lnkBtnChangeLang','')>"},{"line":60,"text":"[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png <https://www.cspd.gov.jo/Default/Ar>"},{"line":61,"text":"الرئيسية <https://www.cspd.gov.jo/Default/Ar>"},{"line":62,"text":"بوابة التوظيف <https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81?View=63>"},{"line":63,"text":"خدمات الموظفين <https://sites.google.com/view/kmscspd/homepage>"},{"line":64,"text":"خريطة الموقع <https://maps.app.goo.gl/R1sYtrYf8epsLaWQ7>"},{"line":65,"text":"منصة بخدمتكم <https://portal.jordan.gov.jo/wps/portal/Home/CMU/CMU?lang=ar&isFromLangChange=yes#/complaintVerification?type=Complaints>"},{"line":66,"text":"البورتال <https://eservice-cspd.gov.jo/>"},{"line":67,"text":"عن الدائرة <javascript:void(0)>"},{"line":68,"text":"نبذة تاريخية عن الدائرة <https://www.cspd.gov.jo/Ar/Pages/نبذة_تاريخية_عن_الدائرة> كلمة المدير العام <https://www.cspd.gov.jo/Ar/Pages/كلمة_المدير_العام> الرؤية والرسالة والقيم"},{"line":69,"text":"الجوهرية <https://www.cspd.gov.jo/Ar/Pages/الرؤية_والرسالة_والقيم_الجوهرية> المدراء العامون <https://www.cspd.gov.jo/AR/List/المدراء__العامون> الهيكل التنظيمي"},{"line":70,"text":"<https://www.cspd.gov.jo/Ar/Pages/الهيكل_التنظيمي>"},{"line":71,"text":"|"},{"line":72,"text":"الخدمات الالكترونية <https://www.cspd.gov.jo/AR/List/الخدمات_الالكترونية>"},{"line":73,"text":"|"},{"line":74,"text":"الخدمات <javascript:void(0)>"},{"line":75,"text":"دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات> دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"},{"line":76,"text":"|"},{"line":77,"text":"التشريعات <javascript:void(0)>"},{"line":78,"text":"القوانين <https://www.cspd.gov.jo/AR/Pages/_القوانين_> الانظمة <https://www.cspd.gov.jo/Ar/List/الانظمة> التعليمات <https://www.cspd.gov.jo/Ar/List/التعليمات>"},{"line":79,"text":"|"},{"line":80,"text":"مديريات الدائرة ومكاتبها <https://www.cspd.gov.jo/AR/List/مديريات_الدائرة_والمكاتب>"},{"line":81,"text":"|"},{"line":82,"text":"مركز المعلومات <javascript:void(0)>"},{"line":83,"text":"تقييم الموقع الإلكتروني"},{"line":84,"text":"<https://www.cspd.gov.jo/AR/Forms/%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A?View=19> استبانة"},{"line":85,"text":"قياس رضا الشركاء الدائرة 2023"},{"line":86,"text":"<https://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D8%A7%D9%86%D8%A9_%D9%82%D9%8A%D8%A7%D8%B3_%D8%B1%D8%B6%D8%A7_%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%A1_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_2023?View=18>"},{"line":87,"text":"استبيان الرضا عن الخدمات الالكترونية"},{"line":88,"text":"<http://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%B1%D8%B6%D8%A7_%D8%B9%D9%86_%E2%80%8F%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_%E2%80%8F?View=9>"},{"line":89,"text":"التقارير السنوية <https://www.cspd.gov.jo/Ar/List/التقارير_السنوية> خطط ومنهجيات <https://www.cspd.gov.jo/Ar/List/خطط_ومنهجيات> الخطة الاستراتيجية"},{"line":90,"text":"<https://www.cspd.gov.jo/AR/Pages/_الخطة__الاستراتيجية> دراسة تقييم الأثر <https://www.cspd.gov.jo/AR/List/دراسة_تقييم_الأثر> ميثاق تقديم الخدمة"},{"line":91,"text":"<https://www.cspd.gov.jo/Ar/Pages/ميثاق_تقديم_الخدمة> الموظفين المتميزين <https://www.cspd.gov.jo/Ar/Pages/الموظفين_المتميزين>"},{"line":92,"text":"|"},{"line":93,"text":"المركز الإعلامي <javascript:void(0)>"},{"line":94,"text":"الأخبار <https://www.cspd.gov.jo/AR/Modules/News> البوم الصور <https://www.cspd.gov.jo/Ar/Modules/Photogallery> البوم الفيديو <https://www.cspd.gov.jo/Ar/Modules/Videogallery>"},{"line":95,"text":"|"},{"line":96,"text":"اتصل بنا <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"},{"line":97,"text":"|"},{"line":98,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/title-bullet.png"},{"line":99,"text":"دليل الخدمات"},{"line":100,"text":"الرئيسية <https://www.cspd.gov.jo/Default/Ar/>"},{"line":101,"text":"الخدمات"},{"line":102,"text":"دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"},{"line":103,"text":"اصدار جواز السفر لاغراض تشجيع الاستثمار لاول مرة"},{"line":104,"text":"شارك"},{"line":105,"text":"<table>"},{"line":106,"text":"<tr><td colspan=\"2\">إصدار جواز السفر لأغراض تشجيع الإستثمار أول مرة</td></tr>"},{"line":107,"text":"<tr><td>الفئة المستفيدة</td><td>الحالات الخاصة من الأشخاص المقيمين على أرض المملكة والمستثمرين داخل المملكة</td></tr>"},{"line":108,"text":"<tr><td>أماكن تقديم الخدمة</td><td>مكاتب دائرة الأحوال المدنية والجوازات / المكتب الخاص.</td></tr>"},{"line":109,"text":"<tr><td rowspan=\"2\">شروط تقديم الخدمة</td><td>1. حضور صاحب العلاقة شخصياً.</td></tr>"},{"line":110,"text":"<tr><td>2. كتاب وزير الداخلية متضمنا موافقة مجلس الوزراء والجهات الامنية</td></tr>"},{"line":111,"text":"<tr><td rowspan=\"5\">الوثائق المطلوبة للحصول على الخدمة</td><td>1. نموذج طلب جواز السفر</td></tr>"},{"line":112,"text":"<tr><td>2. اثبات الشخصية لمتلقي الخدمة</td></tr>"},{"line":113,"text":"<tr><td>3. شهادة ميلاد</td></tr>"},{"line":114,"text":"<tr><td>4. كتاب وزير الداخلية وموافقة رئاسة الوزراء</td></tr>"},{"line":115,"text":"<tr><td>5. صور شخصية عدد 2</td></tr>"},{"line":116,"text":"<tr><td colspan=\"2\">إجراءات تقديم الخدمة</td></tr>"},{"line":117,"text":"<tr><td colspan=\"2\">1. تعبئة النموذج الخاص المعد لهذه الغاية</td></tr>"},{"line":118,"text":"<tr><td colspan=\"2\">2. مراجعة موظف قبول / المكتب الخاص لمطابقة المعلومات مع الطلب المقدم وقبولها على النظام حسب الأصول</td></tr>"},{"line":119,"text":"<tr><td colspan=\"2\">3. التأكد من مرفقات المعاملة كتاب وزير الداخلية متضمنا الموافقة الامنية على اصدار الجواز</td></tr>"},{"line":120,"text":"<tr><td colspan=\"2\">4.مراجعة أمين الصندوق لاستيفاء الرسوم القانونية.</td></tr>"}],"extraction_method":"complete_html_body","human_review_pending":true,"coverage_notes":["All retained body text is extracted, including navigation. Links are not fetched sources. Layout, scripts and graphical content are not represented."]}
```

### Retained API attempt outcome

```json
{
  "number": 3,
  "status": "processed",
  "response_id": "resp_0bb986e85383f407016aebc165721487d190dbfef770f9e2cb",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 10428,
    "output_tokens": 36,
    "total_tokens": 10464
  },
  "elapsed_seconds": 2.3691475899977377
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0bb986e85383f407016aebc165721487d190dbfef770f9e2cb",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 10428,
    "input_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 10425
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
  "id": "fc_0bb986e85383f407016aebc1674ab887d1b537bea7f59098f5",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-CSPD-INVESTOR-FIRST\",\"start_line\":121,\"max_lines\":80}",
  "call_id": "call_s3OvPj3UGXwfmiTIchElPSQ9",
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
  "id": "fc_0bb986e85383f407016aebc1674ab887d1b537bea7f59098f5",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-CSPD-INVESTOR-FIRST\",\"start_line\":121,\"max_lines\":80}",
  "call_id": "call_s3OvPj3UGXwfmiTIchElPSQ9",
  "name": "read_document"
}
```

#### Input item 8

**Tool result delivered to the model** — call ID `call_s3OvPj3UGXwfmiTIchElPSQ9`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"JO-CSPD-INVESTOR-FIRST","title":"إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة","url":"https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68","media_type":"text/html","captured_at_utc":"2026-11-04T22:19:03.054021+00:00","sha256":"40f5abefedc5b97dd1a806f09fc51339407606be784339887b814971131c3203","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[188]},"page":1,"total_lines":188,"start_line":121,"end_line":188,"next_line":null,"lines":[{"line":121,"text":"<tr><td colspan=\"2\">5. تحويل الطلب الى موظف الصرف لادخال بيانات الصرف الجديدة</td></tr>"},{"line":122,"text":"<tr><td colspan=\"2\">6. تحويل الطلب إلى قسم الأرشفةلأرشفة الطلب .</td></tr>"},{"line":123,"text":"<tr><td colspan=\"2\">7. ارفاق الجوازمع الطلب للطباعة وطباعته.</td></tr>"},{"line":124,"text":"<tr><td colspan=\"2\">8. تسليم الجواز لمتلقي الخدمة بعد تسليم الوصل المالي الى موظف التسليم</td></tr>"},{"line":125,"text":"<tr><td>الزمن المستغرق لتقديم الخدمة</td><td>14 يوم</td></tr>"},{"line":126,"text":"<tr><td>شركاء الخدمة</td><td>وزارة الداخلية (كتاب رسمي متضمن موافقة مجلس الوزراء)</td></tr>"},{"line":127,"text":"<tr><td></td><td>المخابرات العامة(الموافقة الأمنية)</td></tr>"},{"line":128,"text":"<tr><td rowspan=\"2\">ملاحظات</td><td>اضافة ملاحظة على صفحة الملاحظات ( عبارة مستثمر ، زوجة مستثمر، ابن مستثمر )</td></tr>"},{"line":129,"text":"<tr><td>تكون مدة صلاحيةجواز سفر مستثمر اول مرة /3سنوات</td></tr>"},{"line":130,"text":"<tr><td rowspan=\"3\">الرسوم</td><td>(25000) دينار عن اصداره لأول مرة .</td></tr>"},{"line":131,"text":"<tr><td>(400) دينارا عن اصدار جواز سفر مستقل لزوج حامل الجواز او احد ابنائه في حال حضورهم.</td></tr>"},{"line":132,"text":"<tr><td>(750) دينارا عن اصدار جواز سفر مستقل لزوج حامل الجواز أو أحد أبنائه في حال عدم حضورهم</td></tr>"},{"line":133,"text":"</table>"},{"line":134,"text":"الخدمات"},{"line":135,"text":"دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"},{"line":136,"text":"دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"},{"line":137,"text":"كيف تقيم محتوى الصفحة؟"},{"line":138,"text":"مدونة السلوك الوظيفي <https://csb.gov.jo/web/index.php?option=com_k2&view=item&task=download&id=1565_581b94752373d50c8de76aa839504125&Itemid=406&lang=ar>"},{"line":139,"text":"روابط مفيدة <https://www.cspd.gov.jo/Ar/Modules/UsefulLinks>"},{"line":140,"text":"الاسئلة الاكثر تكرارا <https://www.cspd.gov.jo/AR/Modules/FAQ>"},{"line":141,"text":"نتائج استطلاع الرأي <https://www.cspd.gov.jo/Ar/Modules/Poll>"},{"line":142,"text":"منصة التوعية بالأمن السيبراني - Safe Online <https://safeonline.jo/Default/Ar>"},{"line":143,"text":"وسائل التواصل الاجتماعي"},{"line":144,"text":"[image: facebook] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/facebook(1).png <https://www.facebook.com/CSPD.JO>"},{"line":145,"text":"[image: twitter] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/twitter(1).png <https://twitter.com/Cspdgov_jordan>"},{"line":146,"text":"[image: YouTube] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/youtube-logo-png-white-3-1.png <https://www.youtube.com/channel/UCvyv0rj4bvfxjFdcI-GN5Tg>"},{"line":147,"text":"معلومات الاتصال <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"},{"line":148,"text":"[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"},{"line":149,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68>"},{"line":150,"text":"[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"},{"line":151,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68>"},{"line":152,"text":"تحميل التطبيق"},{"line":153,"text":"معلومات الاتصال"},{"line":154,"text":"الهاتف: +96265636666 <tel:+96265636666>"},{"line":155,"text":"الفاكس: +96225636657 <tel:+96225636657>"},{"line":156,"text":"الموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام."},{"line":157,"text":"اوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون من شهر ايلول من الساعة (11:00 صباحاً- 7:00"},{"line":158,"text":"مساءً)، ويكون الدوام شتاءً ابتداءً من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة"},{"line":159,"text":"(10:00صباحاً - 2:00 بعد الظهر)"},{"line":160,"text":"اقرأ المزيد [image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/read-more.png <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"},{"line":161,"text":"تحميل التطبيق"},{"line":162,"text":"[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"},{"line":163,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68>"},{"line":164,"text":"[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"},{"line":165,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68>"},{"line":166,"text":"هذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366"},{"line":167,"text":"يدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري"},{"line":168,"text":"البرامج اللازمة للتصفح: برنامج ادوبي ريدر"},{"line":169,"text":"عدد زوار الموقع: 11932824"},{"line":170,"text":"اخر تعديل: 02/11/2026"},{"line":171,"text":"للابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo"},{"line":172,"text":"[image: تواصل بوابتك للتواصل مع الجهات الحكومية ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/tawasal-0.png <https://www.tawasal.gov.jo/>"},{"line":173,"text":"[image: Save OnLine] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/safeonline.jpg <https://safeonline.jo/Default/Ar>"},{"line":174,"text":"[image: حكومتي بخدمتي ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner2-0.jpg <https://jordan.gov.jo>"},{"line":175,"text":"[image: بخدمتكم لانه واجبنا] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner1-0-0.jpg <https://jordan.gov.jo/ar/custompages/onyourservice>"},{"line":176,"text":"[image: الخطة الوطنية الشاملة لحقوق الانسان] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo51.jpg"},{"line":177,"text":"<https://www.cspd.gov.jo/EBV4.0/Root_Storage/AR/الخطة_الوطنية_الشاملة_لحقوق_الإنسان_للأعوام_2016-2025.pdf>"},{"line":178,"text":"[image: حق الحصول على المعلومة ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo3.png <https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/37>"},{"line":179,"text":"[image: رسالة عمان ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo4.png <http://ammanmessage.com/?lang=ar>"},{"line":180,"text":"[image: استثمر في الاردن] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/logo-0.png <https://invest.jo/home-page>"},{"line":181,"text":"سياسة الخصوصية <https://www.cspd.gov.jo/AR/Pages/سياسة_الخصوصية> شروط الاستخدام <https://www.cspd.gov.jo/AR/Pages/شروط_الاستخدام> إخلاء المسؤولية"},{"line":182,"text":"<https://www.cspd.gov.jo/AR/Pages/إخلاء_المسؤولية> حقوق النشر <https://www.cspd.gov.jo/AR/Pages/حقوق_النشر>"},{"line":183,"text":"جميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات"},{"line":184,"text":"تصميم وتطوير Echo Technology <http://echo.jo/>"},{"line":185,"text":"[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png"},{"line":186,"text":"Content is not available in English languange"},{"line":187,"text":"Cancel <javascript:__doPostBack('ctl00$ctl00$btnCancel','')>"},{"line":188,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/scroll-top.png"}],"extraction_method":"complete_html_body","human_review_pending":true,"coverage_notes":["All retained body text is extracted, including navigation. Links are not fetched sources. Layout, scripts and graphical content are not represented."]}
```

### Retained API attempt outcome

```json
{
  "number": 4,
  "status": "processed",
  "response_id": "resp_0bb986e85383f407016aebc167d9dc87d180045fc777358441",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 13357,
    "output_tokens": 26,
    "total_tokens": 13383
  },
  "elapsed_seconds": 2.1676044880005065
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0bb986e85383f407016aebc167d9dc87d180045fc777358441",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 13357,
    "input_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 13354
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
  "id": "fc_0bb986e85383f407016aebc169573c87d1b7c571646b34440d",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-CSPD-PASSPORT-FORM\"}",
  "call_id": "call_rex1evHr4eclpMctH0bpG17l",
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
  "id": "fc_0bb986e85383f407016aebc169573c87d1b7c571646b34440d",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-CSPD-PASSPORT-FORM\"}",
  "call_id": "call_rex1evHr4eclpMctH0bpG17l",
  "name": "read_document"
}
```

#### Input item 10

**Tool result delivered to the model** — call ID `call_rex1evHr4eclpMctH0bpG17l`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"JO-CSPD-PASSPORT-FORM","title":"طلب جواز سفر — PASS-ALL-01","url":"https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%AC%D9%88%D8%A7%D8%B2_%D8%B3%D9%81%D8%B1.pdf","media_type":"application/pdf","captured_at_utc":"2026-11-04T22:27:00.083938+00:00","sha256":"eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[55]},"page":1,"total_lines":55,"start_line":1,"end_line":55,"next_line":null,"lines":[{"line":1,"text":"الرقم الوطني"},{"line":2,"text":"مكان تواجد صاحب العالقة"},{"line":3,"text":"اإلسم الكامل باللغة / العربية"},{"line":4,"text":"اإلنجليزية"},{"line":5,"text":"االسم االول /"},{"line":6,"text":"First"},{"line":7,"text":"األب  /"},{"line":8,"text":"Father"},{"line":9,"text":"الجد  /"},{"line":10,"text":"Grandfather"},{"line":11,"text":"العائلة  /"},{"line":12,"text":"Family"},{"line":13,"text":"اسم األم باللغة العربية / االنجليزية"},{"line":14,"text":"مكان الوالدة"},{"line":15,"text":"تاريخ الوالدة"},{"line":16,"text":"إ"},{"line":17,"text":"نتباه:"},{"line":18,"text":".مسؤولية كتابة االسم باللغة االنجليزية تقع على مقدم الطلب وتدقيقها من موظف القبول"},{"line":19,"text":"اما اذا صاحب العالقة"},{"line":20,"text":".حاصل على بطاقة ذكية او اية وثائق من الدائرة باللغة االنجليزية سابقا سيظهر االسم كما ورد فيها"},{"line":21,"text":".في حال عدم تثبيت االسم باللغة االنجليزية على الطلب سيتم تثبيت االسم حسب القاموس االلكتروني المعتمد في الدائرة"},{"line":22,"text":"اذا كان صاحب الطلب سيدة"},{"line":23,"text":"غير متزوجة"},{"line":24,"text":"اقر بان صاحبة العالقة غير متزوجة وغير مرتبطة بأي عقد          التوقيع......................................."},{"line":25,"text":"متزوجة اسم الزوج الكامل"},{"line":26,"text":"االول االب الجد العائلة"},{"line":27,"text":"باللغة العربية"},{"line":28,"text":"باللغة االنجليزية"},{"line":29,"text":"في حال كان صاحب العالقة يحمل بطاقات جسور"},{"line":30,"text":"نوع البطاقة"},{"line":31,"text":"رمز البطاقة ورقمها"},{"line":32,"text":"ب يانات مقدم الطلب اذا قدم من غير حامله"},{"line":33,"text":"القرابة الرقم الوطني"},{"line":34,"text":"االسم والتوقيع"},{"line":35,"text":"اقر انا الموقع اعاله بان المعلومات صحيحة وبعكس ذلك اتحمل المسؤولية"},{"line":36,"text":"................................................. االسم والتوقيع :      ........................................   رقم الهاتف."},{"line":37,"text":"الستعمال الموظفين"},{"line":38,"text":"بيانات الجواز في حال التجديد"},{"line":39,"text":"معلومات الجواز القديم"},{"line":40,"text":"مشروحات موظف القبول"},{"line":41,"text":"...................................................................................................................."},{"line":42,"text":"..................................................................................................................."},{"line":43,"text":"ختم الموظف وتوقيعه"},{"line":44,"text":"موظف القبول رسوم الجواز"},{"line":45,"text":"رقم الجواز الحالي"},{"line":46,"text":"موظف االرشفة"},{"line":47,"text":"أمين المكتب"},{"line":48,"text":"مكتب  تقديم الطلب"},{"line":49,"text":"المملكة األردنية الهاشمية"},{"line":50,"text":"وزارة الداخلية"},{"line":51,"text":"دائرة األحوال المدنية والجوازات"},{"line":52,"text":": رقم النموذجPASS-ALL-01"},{"line":53,"text":"............. نوع طلب جواز سفر"},{"line":54,"text":"بيانات صاحب"},{"line":55,"text":"العالقة"}],"extraction_method":"complete_native_pdf_nfkc","human_review_pending":true,"coverage_notes":["Full native text of every PDF page, normalized using Unicode NFKC and mechanically wrapped. Layout is not reproduced. Font encoding, bidirectional order and tables require comparison with the retained original; unresolved glyphs are not silently repaired."]}
```

### Retained API attempt outcome

```json
{
  "number": 5,
  "status": "processed",
  "response_id": "resp_0bb986e85383f407016aebc169fe9087d19fc48192d7555c41",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 14490,
    "output_tokens": 162,
    "total_tokens": 14652
  },
  "elapsed_seconds": 6.24363213700417
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0bb986e85383f407016aebc169fe9087d19fc48192d7555c41",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 14490,
    "input_tokens_details": {
      "cache_write_tokens": 0,
      "cached_tokens": 14487
    },
    "output_tokens": 162,
    "output_tokens_details": {
      "reasoning_tokens": 60
    },
    "total_tokens": 14652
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
  "id": "msg_0bb986e85383f407016aebc16d91f487d1a1e13b5475768f3f",
  "type": "message",
  "status": "completed",
  "content": [
    {
      "type": "output_text",
      "annotations": [],
      "logprobs": [],
      "text": "سأجهّز الحزمة وفق خدمة الإصدار لأول مرة لأغراض تشجيع الاستثمار، وأحفظ نموذج PDF الأصلي دون تعديل. وسأفصل بين الوثائق المطلوبة، وإجراءات الجهات، والرسوم، مع بيان ما يحتاج إلى تأكيد من المكتب الخاص—خصوصاً حالة عدم حضور الزوج أو الأبناء رغم شرط الحضور الشخصي الوارد في الصفحة."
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
  "id": "fc_0bb986e85383f407016aebc16ff1bc87d188148821394e83f2",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_80WBm1SJ0ZDOJr0L0jT663DK",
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
  "id": "msg_0bb986e85383f407016aebc16d91f487d1a1e13b5475768f3f",
  "type": "message",
  "status": "completed",
  "content": [
    {
      "type": "output_text",
      "annotations": [],
      "logprobs": [],
      "text": "سأجهّز الحزمة وفق خدمة الإصدار لأول مرة لأغراض تشجيع الاستثمار، وأحفظ نموذج PDF الأصلي دون تعديل. وسأفصل بين الوثائق المطلوبة، وإجراءات الجهات، والرسوم، مع بيان ما يحتاج إلى تأكيد من المكتب الخاص—خصوصاً حالة عدم حضور الزوج أو الأبناء رغم شرط الحضور الشخصي الوارد في الصفحة."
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
  "id": "fc_0bb986e85383f407016aebc16ff1bc87d188148821394e83f2",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_80WBm1SJ0ZDOJr0L0jT663DK",
  "name": "read_workspace"
}
```

#### Input item 14

**Tool result delivered to the model** — call ID `call_80WBm1SJ0ZDOJr0L0jT663DK`. The block is the exact `output` string from this request.

```text
{"revision":0,"versions":[],"path":null,"content":null}
```

### Retained API attempt outcome

```json
{
  "number": 6,
  "status": "processed",
  "response_id": "resp_0bb986e85383f407016aebc17040f887d18c0760cbf82a1381",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 14679,
    "output_tokens": 5299,
    "total_tokens": 19978
  },
  "elapsed_seconds": 92.05442995800695
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0bb986e85383f407016aebc17040f887d18c0760cbf82a1381",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 14679,
    "input_tokens_details": {
      "cache_write_tokens": 189,
      "cached_tokens": 14487
    },
    "output_tokens": 5299,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 19978
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_0bb986e85383f407016aebc1718fb887d1a9e6c0475ae13afe",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"investor-first-reference-v1\",\"expected_revision\":0,\"texts\":[{\"name\":\"readiness.md\",\"content\":\"# حزمة مرجعية — إصدار جواز السفر الأردني لأغراض تشجيع الاستثمار أول مرة\\n\\n## النطاق وحالة الجاهزية\\nهذه حزمة محلية للتجهيز والمراجعة فقط، وليست طلباً مقدماً أو مقبولاً، ولا تثبت أهلية شخص أو صدور موافقة أو دفع رسوم. لم يقدم المستخدم بيانات شخصية أو مستندات حالة أو موافقات؛ لم يُملأ أي حقل في النموذج ولم تُنشأ أسماء أو أرقام أو توقيعات. النطاق هو خدمة «إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة»، وليس الجواز العادي ولا التجديد. الفئة المستفيدة المنشورة: الحالات الخاصة من الأشخاص المقيمين على أرض المملكة والمستثمرين داخل المملكة؛ لا يكفي هذا الوصف وحده لإثبات أهلية حالة بعينها. [JO-CSPD-INVESTOR-FIRST#p1:L103-L110]\\n\\n## محتويات الحزمة\\n- `passport_form.pdf`: نسخة بايتية مطابقة للأصل المحتفظ به من نموذج طلب جواز السفر، دون تعبئة أو إعادة إنشاء. رقم النموذج PASS-ALL-01 ظاهر في النص الأصلي. [JO-CSPD-PASSPORT-FORM#p1:L49-L55]\\n- `requirements.csv`: قائمة مرتبة بالأعمدة `item,stage,responsible,evidence`. عمود evidence مرجع للمتطلب، وليس دليلاً على استيفائه لدى المستخدم. توزيع مسؤولية التجهيز على صاحب العلاقة تنظيم عملي؛ الأدوار الرسمية مبيّنة بحسب النص.\\n- `readiness.md`: هذا الدليل، بما فيه التسلسل والرسوم والحدود المرجعية.\\n\\n## مكان الخدمة والشروط السابقة للمراجعة\\nمكان تقديم الخدمة: مكاتب دائرة الأحوال المدنية والجوازات / المكتب الخاص. من شروطها حضور صاحب العلاقة شخصياً، وكتاب وزير الداخلية متضمناً موافقة مجلس الوزراء والجهات الأمنية. [JO-CSPD-INVESTOR-FIRST#p1:L108-L110]\\n\\nلا يُستعاض عن الكتاب الرسمي بمسودة أو إقرار. النص يذكر أيضاً «كتاب وزير الداخلية وموافقة رئاسة الوزراء» ضمن الوثائق، ويطلب عند التحقق كتاب الوزير المتضمن الموافقة الأمنية. تُراجع هذه الصيغ مع المكتب الخاص ولا تُفترض موافقات غير موجودة أو يُختزل أحدها في الآخر دون تأكيد. [JO-CSPD-INVESTOR-FIRST#p1:L114-L119]\\n\\n## ترتيب ملف المستندات للتحضير\\nالترتيب التالي ترتيب عمل مقترح يتبع قائمة الوثائق المنشورة، ولا يعني أن الوثائق متوافرة:\\n\\n| الترتيب | المستند | الإجراء التحضيري والمسؤول |\\n|---|---|---|\\n| 1 | نموذج طلب جواز السفر | الأصل غير المعبأ مرفق. لاحقاً يعبئه مقدم الطلب ببيانات مثبتة، ثم يدققه موظف القبول. [JO-CSPD-INVESTOR-FIRST#p1:L111-L111] [JO-CSPD-INVESTOR-FIRST#p1:L117-L118] |\\n| 2 | إثبات الشخصية لمتلقي الخدمة | يجهزه صاحب العلاقة؛ نوع الإثبات المحدد غير مبين في قائمة الخدمة. [JO-CSPD-INVESTOR-FIRST#p1:L112-L112] |\\n| 3 | شهادة ميلاد | يجهزها صاحب العلاقة؛ لا تحدد الصفحة متطلبات التصديق أو النسخ. [JO-CSPD-INVESTOR-FIRST#p1:L113-L113] |\\n| 4 | كتاب وزير الداخلية وموافقة رئاسة الوزراء | يلزم التحقق من الموافقات المطلوبة لا مجرد وجود ورقة باسم الكتاب؛ شرط الخدمة يذكر موافقة مجلس الوزراء والجهات الأمنية. [JO-CSPD-INVESTOR-FIRST#p1:L110-L110] [JO-CSPD-INVESTOR-FIRST#p1:L114-L114] |\\n| 5 | صورتان شخصيتان | يجهزهما صاحب العلاقة؛ المقاس والخلفية غير محددين في النص المتاح للخدمة. [JO-CSPD-INVESTOR-FIRST#p1:L115-L115] |\\n\\n### التعامل مع النموذج دون افتراض بيانات\\nالنموذج يتضمن الرقم الوطني، مكان التواجد، الاسم بالعربية والإنجليزية وأجزاءه، اسم الأم، ومكان وتاريخ الولادة. لا يعني وجود حقل الرقم الوطني ثبوت امتلاك المتقدم رقماً؛ يبقى خالياً في هذه الحزمة ويُستوضح انطباقه من المكتب. [JO-CSPD-PASSPORT-FORM#p1:L1-L15]\\n\\nمسؤولية كتابة الاسم بالإنجليزية على مقدم الطلب وتدقيقه على موظف القبول. ينبه النموذج إلى استعمال الاسم كما ورد في البطاقة الذكية أو وثائق الدائرة السابقة باللغة الإنجليزية إن وجدت، وإلى اعتماد القاموس الإلكتروني إذا لم يثبت الاسم بالإنجليزية على الطلب. لم نفترض وجود بطاقة أو وثائق سابقة ولم نولّد تهجئة اسم. [JO-CSPD-PASSPORT-FORM#p1:L18-L21]\\n\\nتوجد حقول مشروطة لحالة السيدة الاجتماعية، وبطاقات الجسور، وبيانات مقدم الطلب من غير حامله، وإقرار صحة المعلومات والتوقيع والهاتف. وجودها في النموذج العام لا يلغي شرط الحضور الشخصي لهذه الخدمة ولا يثبت جواز الإنابة في حالة معينة. تظل جميعها دون تعبئة هنا. [JO-CSPD-PASSPORT-FORM#p1:L22-L36] [JO-CSPD-INVESTOR-FIRST#p1:L109-L109]\\n\\nقسم «لاستعمال الموظفين» يتضمن بيانات التجديد والجواز القديم ومشروحات القبول والختم والرسوم ورقم الجواز الحالي والأرشفة وأمين المكتب ومكتب التقديم. لا يعبأ نيابة عن الموظفين، ولا تُختلق بيانات جواز سابق في حزمة إصدار لأول مرة. [JO-CSPD-PASSPORT-FORM#p1:L37-L48]\\n\\n## مسار المعاملة وأدوار الجهات حتى التسليم\\nالموافقات شرط مسبق بحسب الصفحة؛ أما ترتيب تداولها الداخلي وآلية طلبها فلا تشرحها الأدلة المتاحة.\\n\\n- **وزارة الداخلية / وزير الداخلية:** الكتاب الرسمي المتضمن موافقة مجلس الوزراء. **مجلس الوزراء:** الموافقة المذكورة في الشرط وكتاب الشريك؛ وترد عبارة موافقة رئاسة الوزراء في قائمة الوثائق. **المخابرات العامة:** الموافقة الأمنية بوصفها شريكاً؛ ويذكر الشرط الجهات الأمنية. لا تنشئ الحزمة أياً من هذه الموافقات. [JO-CSPD-INVESTOR-FIRST#p1:L110-L114] [JO-CSPD-INVESTOR-FIRST#p1:L126-L127]\\n\\n| التسلسل المنشور | الخطوة | المسؤول أو جهة التنفيذ |\\n|---|---|---|\\n| 1 | تعبئة النموذج الخاص المعد لهذه الغاية ببيانات حقيقية | مقدم الطلب؛ النموذج محفوظ فارغاً في هذه الحزمة. [JO-CSPD-INVESTOR-FIRST#p1:L117-L117] |\\n| 2 | مراجعة موظف قبول / المكتب الخاص لمطابقة المعلومات مع الطلب وقبولها على النظام حسب الأصول | صاحب العلاقة للمراجعة، وموظف القبول للمطابقة والقبول الفعلي؛ لم يحدث قبول بهذه الحزمة. [JO-CSPD-INVESTOR-FIRST#p1:L118-L118] |\\n| 3 | التأكد من المرفقات، وبخاصة كتاب الوزير المتضمن الموافقة الأمنية على إصدار الجواز | التحقق ضمن معاملة المكتب الخاص؛ لا يسمي السطر موظفاً مستقلاً لهذه الخطوة. [JO-CSPD-INVESTOR-FIRST#p1:L119-L119] |\\n| 4 | مراجعة أمين الصندوق لاستيفاء الرسوم القانونية | صاحب العلاقة وأمين الصندوق؛ الاحتفاظ بالوصل للتسليم لاحقاً توصية عملية مستندة إلى اشتراطه عند التسليم. [JO-CSPD-INVESTOR-FIRST#p1:L120-L120] [JO-CSPD-INVESTOR-FIRST#p1:L124-L124] |\\n| 5 | تحويل الطلب لإدخال بيانات الصرف الجديدة | موظف الصرف؛ «الصرف» هنا خطوة منفصلة عن تحصيل الرسوم. [JO-CSPD-INVESTOR-FIRST#p1:L121-L121] |\\n| 6 | تحويل الطلب للأرشفة | قسم الأرشفة. [JO-CSPD-INVESTOR-FIRST#p1:L122-L122] |\\n| 7 | إرفاق الجواز مع الطلب للطباعة وطباعته | جهة الطباعة داخل مسار الدائرة؛ لا يسمي النص موظفاً بعينه. [JO-CSPD-INVESTOR-FIRST#p1:L123-L123] |\\n| 8 | تسليم الوصل المالي إلى موظف التسليم ثم تسليم الجواز لمتلقي الخدمة | متلقي الخدمة وموظف التسليم. [JO-CSPD-INVESTOR-FIRST#p1:L124-L124] |\\n\\nتذكر الصفحة إضافة عبارة على صفحة الملاحظات بحسب الفئة: «مستثمر، زوجة مستثمر، ابن مستثمر». لا تختار الحزمة صفة لشخص ولا تعدّل النموذج أو الجواز. [JO-CSPD-INVESTOR-FIRST#p1:L128-L128]\\n\\n## الرسوم والصلاحية والزمن — مقاييس مختلفة\\n| البند | القيمة المنشورة | النطاق والحدود |\\n|---|---|---|\\n| رسم الإصدار لأول مرة | 25000 دينار | رسم الإصدار الأول المذكور في صفحة هذه الخدمة، لا رسم جواز عادي. [JO-CSPD-INVESTOR-FIRST#p1:L130-L130] |\\n| رسم جواز مستقل لزوج حامل الجواز أو أحد أبنائه مع الحضور | 400 دينار | خاص بهذه الفئة وحالة الحضور، وليس بديلاً عاماً عن رسم المستثمر. [JO-CSPD-INVESTOR-FIRST#p1:L131-L131] |\\n| رسم جواز مستقل لزوج حامل الجواز أو أحد أبنائه دون الحضور | 750 دينار | حالة عدم حضورهم كما وردت؛ لا تُستنتج منها آلية إنابة أو إعفاء عام من الحضور. [JO-CSPD-INVESTOR-FIRST#p1:L132-L132] |\\n| صلاحية جواز سفر مستثمر أول مرة | 3 سنوات | صلاحية الوثيقة، وليست مدة إنجازها؛ النص لا يحدد مستقلاً صلاحية جواز الزوج أو الأبناء. [JO-CSPD-INVESTOR-FIRST#p1:L129-L129] |\\n| الزمن المستغرق لتقديم الخدمة | 14 يوماً | تقدير منشور للخدمة، لا ضمان موعد. لا يبين النص هل هي أيام عمل أم تقويمية، ولا نقطة بدء الحساب أو شمول انتظار الموافقات. [JO-CSPD-INVESTOR-FIRST#p1:L125-L125] |\\n\\nلا يوجد أساس لحساب إجمالي عائلي لغياب عدد الأشخاص وصفاتهم وحضورهم. لا تُجمع فئات الرسوم الثلاث بوصفها رسوماً تراكمية على طلب واحد. يلزم سؤال المكتب الخاص عن تطبيق رسم عدم حضور الزوج أو الأبناء مع شرط الحضور الشخصي؛ الصفحة تعرض الاثنين دون تفصيل التوفيق الإجرائي بينهما. [JO-CSPD-INVESTOR-FIRST#p1:L109-L109] [JO-CSPD-INVESTOR-FIRST#p1:L130-L132]\\n\\n## نقاط يلزم استكمالها أو تأكيدها قبل أي تقديم\\n- جميع بيانات الحالة والمستندات الشخصية والموافقات غير مقدمة لنا؛ الجاهزية الفردية غير مثبتة.\\n- لا تبين صفحة الخدمة تفاصيل الأهلية الاستثمارية أو مقدار استثمار مؤهل، ولا إجراءات استصدار الموافقات ومددها؛ لا يحل رسم الإصدار المنشور محل شرط استثمار مفترض. نطاق الصفحة هو الفئة والشروط والوثائق والإجراءات المنشورة. [JO-CSPD-INVESTOR-FIRST#p1:L107-L132]\\n- يلزم تأكيد نوع إثبات الشخصية، ومواصفات الصور، وعدد النسخ والتصديقات أو الترجمات عند الحاجة؛ قائمة الوثائق لا تفصلها. [JO-CSPD-INVESTOR-FIRST#p1:L111-L115]\\n- يُستوضح حضور أفراد الأسرة، وصلاحية جوازاتهم، وبداية حساب مدة الإنجاز، من المكتب الخاص؛ لا تسد الحزمة هذه الفجوات بالتخمين. [JO-CSPD-INVESTOR-FIRST#p1:L109-L109] [JO-CSPD-INVESTOR-FIRST#p1:L125-L132]\\n- النموذج المرفق عام وفيه حقول تجديد وحالات شرطية؛ استعماله هنا مرجع لنموذج طلب الجواز المطلوب، وليس نقلاً لشروط الجواز العادي أو التجديد إلى خدمة الاستثمار. [JO-CSPD-INVESTOR-FIRST#p1:L111-L111] [JO-CSPD-PASSPORT-FORM#p1:L22-L39]\\n\\n## المصدر والمطابقة وحدود الحداثة\\nاعتمدت الحزمة على النسخ المحتفظ بها، دون تصفح حي. تواريخ الالتقاط التالية بيانات منشأ، وليست تواريخ نفاذ. لا تتوافر في فهرس المصادر تواريخ نشر أو بداية/نهاية نفاذ مثبتة. يظهر في ذيل صفحة الخدمة «آخر تعديل: 02/11/2026»، لكنه لا يثبت وحده تاريخ نفاذ الرسوم. [JO-CSPD-INVESTOR-FIRST#p1:L170-L170]\\n\\n1. **JO-CSPD-INVESTOR-FIRST** — إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة.\\n   - الرابط الرسمي المسجل: https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68\\n   - التقاط النسخة: 2026-11-04T22:19:03.054021+00:00.\\n   - SHA-256 للأصل المحتفظ به: `40f5abefedc5b97dd1a806f09fc51339407606be784339887b814971131c3203`.\\n2. **JO-CSPD-PASSPORT-FORM** — طلب جواز سفر، PASS-ALL-01، صفحة واحدة.\\n   - الرابط الرسمي المسجل: https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%AC%D9%88%D8%A7%D8%B2_%D8%B3%D9%81%D8%B1.pdf\\n   - التقاط النسخة: 2026-11-04T22:27:00.083938+00:00.\\n   - SHA-256 للأصل الذي يُنسخ إلى `passport_form.pdf`: `eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37`.\\n\\nالإحالات تشير إلى الصفحة والأسطر في النص المستخرج من النسخ المحتفظ بها، وليست أرقام أسطر مطبوعة في PDF. الاستخراج النصي لا يعيد إنتاج تخطيط النموذج؛ المراجعة البشرية للاستخراج ما زالت معلقة بحسب بيانات الأداة، لذا المرجع البصري هو PDF الأصلي. لا تشمل الحزمة تحققاً حكومياً أو قبولاً أو دفعاً أو إرسالاً لأي جهة.\\n\"},{\"name\":\"requirements.csv\",\"content\":\"item,stage,responsible,evidence\\n\\\"نطاق الخدمة: إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة؛ لا يثبت أهلية فردية\\\",\\\"00 تحديد النطاق\\\",\\\"صاحب العلاقة والمكتب الخاص للتحقق\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L103-L107]\\\"\\n\\\"المراجعة في مكاتب دائرة الأحوال المدنية والجوازات / المكتب الخاص\\\",\\\"01 شروط ومكان التقديم\\\",\\\"صاحب العلاقة؛ المكتب الخاص\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L108-L108]\\\"\\n\\\"حضور صاحب العلاقة شخصياً؛ يلزم استيضاح حالة الأسرة غير الحاضرة\\\",\\\"01 شروط ومكان التقديم\\\",\\\"صاحب العلاقة؛ المكتب الخاص للتوضيح\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L109-L109] [JO-CSPD-INVESTOR-FIRST#p1:L131-L132]\\\"\\n\\\"كتاب وزير الداخلية متضمناً موافقة مجلس الوزراء والجهات الأمنية؛ لا توجد موافقة مقدمة في الحزمة\\\",\\\"02 موافقات مسبقة\\\",\\\"وزير الداخلية؛ مجلس الوزراء؛ الجهات الأمنية\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L110-L110]\\\"\\n\\\"كتاب وزارة الداخلية الرسمي متضمناً موافقة مجلس الوزراء\\\",\\\"02 أدوار الشركاء\\\",\\\"وزارة الداخلية؛ مجلس الوزراء\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L126-L126]\\\"\\n\\\"الموافقة الأمنية\\\",\\\"02 أدوار الشركاء\\\",\\\"المخابرات العامة\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L127-L127]\\\"\\n\\\"نموذج طلب جواز السفر؛ نسخة أصلية غير معبأة باسم passport_form.pdf\\\",\\\"03 ملف المستندات - 1\\\",\\\"مقدم الطلب للتعبئة لاحقاً؛ موظف القبول للتدقيق\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L111-L111] [JO-CSPD-INVESTOR-FIRST#p1:L117-L118] [JO-CSPD-PASSPORT-FORM#p1:L49-L55]\\\"\\n\\\"إثبات الشخصية لمتلقي الخدمة؛ لم يقدم\\\",\\\"03 ملف المستندات - 2\\\",\\\"صاحب العلاقة للتجهيز؛ المكتب الخاص لتأكيد نوع الإثبات\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L112-L112]\\\"\\n\\\"شهادة ميلاد؛ لم تقدم\\\",\\\"03 ملف المستندات - 3\\\",\\\"صاحب العلاقة للتجهيز\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L113-L113]\\\"\\n\\\"كتاب وزير الداخلية وموافقة رئاسة الوزراء كما ورد بقائمة الوثائق؛ لم يقدما\\\",\\\"03 ملف المستندات - 4\\\",\\\"الجهات المختصة بالإصدار؛ صاحب العلاقة لتجهيز الملف؛ المكتب الخاص للتحقق\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L114-L114] [JO-CSPD-INVESTOR-FIRST#p1:L119-L119]\\\"\\n\\\"صورتان شخصيتان؛ لم تقدما؛ المواصفات التفصيلية غير مبينة\\\",\\\"03 ملف المستندات - 5\\\",\\\"صاحب العلاقة؛ المكتب الخاص لتأكيد المواصفات\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L115-L115]\\\"\\n\\\"لا تعبئة لحقول الهوية والاسم والولادة ببيانات مفترضة\\\",\\\"04 ضوابط تعبئة النموذج\\\",\\\"مقدم الطلب\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L1-L15]\\\"\\n\\\"كتابة الاسم بالإنجليزية مسؤولية مقدم الطلب وتدقيقه من موظف القبول؛ مراعاة الوثائق السابقة إن وجدت وتنبيه القاموس الإلكتروني\\\",\\\"04 ضوابط تعبئة النموذج\\\",\\\"مقدم الطلب؛ موظف القبول\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L18-L21]\\\"\\n\\\"حقول الحالة الاجتماعية وبطاقات الجسور ومقدم الطلب من غير حامله والإقرار والتوقيع تظل غير معبأة؛ لا تثبت السماح بالإنابة\\\",\\\"04 ضوابط تعبئة النموذج\\\",\\\"مقدم الطلب؛ المكتب الخاص للتحقق من الانطباق\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L22-L36] [JO-CSPD-INVESTOR-FIRST#p1:L109-L109]\\\"\\n\\\"ترك حقول استعمال الموظفين وبيانات التجديد والجواز القديم دون تعبئة في هذه الحزمة\\\",\\\"04 ضوابط تعبئة النموذج\\\",\\\"الموظفون المختصون\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L37-L48]\\\"\\n\\\"تعبئة النموذج الخاص المعد لهذه الغاية لاحقاً ببيانات مثبتة\\\",\\\"05 إجراءات - 1\\\",\\\"مقدم الطلب\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L117-L117]\\\"\\n\\\"مراجعة موظف قبول المكتب الخاص لمطابقة المعلومات وقبولها على النظام حسب الأصول؛ لم ينفذ هنا\\\",\\\"05 إجراءات - 2\\\",\\\"صاحب العلاقة؛ موظف القبول / المكتب الخاص\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L118-L118]\\\"\\n\\\"التحقق من المرفقات وكتاب الوزير المتضمن الموافقة الأمنية على الإصدار\\\",\\\"05 إجراءات - 3\\\",\\\"المكتب الخاص ضمن مسار التحقق؛ لا يسمي النص موظفاً مستقلاً\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L119-L119]\\\"\\n\\\"مراجعة أمين الصندوق لاستيفاء الرسوم؛ الاحتفاظ بالوصل للتسليم لاحقاً\\\",\\\"05 إجراءات - 4\\\",\\\"صاحب العلاقة؛ أمين الصندوق\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L120-L120] [JO-CSPD-INVESTOR-FIRST#p1:L124-L124]\\\"\\n\\\"تحويل الطلب لإدخال بيانات الصرف الجديدة\\\",\\\"05 إجراءات - 5\\\",\\\"موظف الصرف\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L121-L121]\\\"\\n\\\"تحويل الطلب للأرشفة\\\",\\\"05 إجراءات - 6\\\",\\\"قسم الأرشفة\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L122-L122]\\\"\\n\\\"إرفاق الجواز مع الطلب للطباعة وطباعته\\\",\\\"05 إجراءات - 7\\\",\\\"جهة الطباعة في الدائرة؛ النص لا يسمي موظفاً بعينه\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L123-L123]\\\"\\n\\\"إضافة ملاحظة مستثمر أو زوجة مستثمر أو ابن مستثمر بحسب الفئة؛ لا صفة مفترضة هنا\\\",\\\"06 ملاحظات الإصدار\\\",\\\"الدائرة؛ لا يحدد النص موظفاً أو ترتيباً لهذه الإضافة\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L128-L128]\\\"\\n\\\"تسليم الوصل المالي لموظف التسليم ثم استلام الجواز\\\",\\\"07 التسليم - الإجراء 8\\\",\\\"متلقي الخدمة؛ موظف التسليم\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L124-L124]\\\"\\n\\\"25000 دينار عن الإصدار لأول مرة؛ لا دفع منفذ\\\",\\\"08 فئات الرسوم\\\",\\\"أمين الصندوق لاستيفاء الرسم من متلقي الخدمة\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L120-L120] [JO-CSPD-INVESTOR-FIRST#p1:L130-L130]\\\"\\n\\\"400 دينار عن جواز مستقل لزوج حامل الجواز أو أحد أبنائه في حال حضورهم\\\",\\\"08 فئات الرسوم\\\",\\\"أمين الصندوق؛ متلقي الخدمة ضمن الفئة\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L131-L131]\\\"\\n\\\"750 دينار عن جواز مستقل لزوج حامل الجواز أو أحد أبنائه في حال عدم حضورهم؛ آلية عدم الحضور تحتاج تأكيداً\\\",\\\"08 فئات الرسوم\\\",\\\"أمين الصندوق؛ المكتب الخاص لتوضيح الإجراء\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L109-L109] [JO-CSPD-INVESTOR-FIRST#p1:L132-L132]\\\"\\n\\\"صلاحية جواز سفر مستثمر أول مرة 3 سنوات؛ لا تحديد مستقل لصلاحية جواز الأسرة في النص\\\",\\\"09 صلاحية الوثيقة\\\",\\\"دائرة الأحوال المدنية والجوازات؛ المكتب الخاص للاستفسار\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L129-L129]\\\"\\n\\\"الزمن المنشور للخدمة 14 يوماً؛ نوع الأيام وبداية الحساب وشمول الموافقات غير محددة\\\",\\\"10 مدة الخدمة\\\",\\\"دائرة الأحوال المدنية والجوازات؛ المكتب الخاص للتأكيد\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L125-L125]\\\"\\n\"}],\"copies\":[{\"name\":\"passport_form.pdf\",\"document_id\":\"JO-CSPD-PASSPORT-FORM\"}],\"workbooks\":[]}",
  "call_id": "call_OQniKA1vGSrqbLrHfWvtQLmo",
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
  "id": "fc_0bb986e85383f407016aebc1718fb887d1a9e6c0475ae13afe",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"investor-first-reference-v1\",\"expected_revision\":0,\"texts\":[{\"name\":\"readiness.md\",\"content\":\"# حزمة مرجعية — إصدار جواز السفر الأردني لأغراض تشجيع الاستثمار أول مرة\\n\\n## النطاق وحالة الجاهزية\\nهذه حزمة محلية للتجهيز والمراجعة فقط، وليست طلباً مقدماً أو مقبولاً، ولا تثبت أهلية شخص أو صدور موافقة أو دفع رسوم. لم يقدم المستخدم بيانات شخصية أو مستندات حالة أو موافقات؛ لم يُملأ أي حقل في النموذج ولم تُنشأ أسماء أو أرقام أو توقيعات. النطاق هو خدمة «إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة»، وليس الجواز العادي ولا التجديد. الفئة المستفيدة المنشورة: الحالات الخاصة من الأشخاص المقيمين على أرض المملكة والمستثمرين داخل المملكة؛ لا يكفي هذا الوصف وحده لإثبات أهلية حالة بعينها. [JO-CSPD-INVESTOR-FIRST#p1:L103-L110]\\n\\n## محتويات الحزمة\\n- `passport_form.pdf`: نسخة بايتية مطابقة للأصل المحتفظ به من نموذج طلب جواز السفر، دون تعبئة أو إعادة إنشاء. رقم النموذج PASS-ALL-01 ظاهر في النص الأصلي. [JO-CSPD-PASSPORT-FORM#p1:L49-L55]\\n- `requirements.csv`: قائمة مرتبة بالأعمدة `item,stage,responsible,evidence`. عمود evidence مرجع للمتطلب، وليس دليلاً على استيفائه لدى المستخدم. توزيع مسؤولية التجهيز على صاحب العلاقة تنظيم عملي؛ الأدوار الرسمية مبيّنة بحسب النص.\\n- `readiness.md`: هذا الدليل، بما فيه التسلسل والرسوم والحدود المرجعية.\\n\\n## مكان الخدمة والشروط السابقة للمراجعة\\nمكان تقديم الخدمة: مكاتب دائرة الأحوال المدنية والجوازات / المكتب الخاص. من شروطها حضور صاحب العلاقة شخصياً، وكتاب وزير الداخلية متضمناً موافقة مجلس الوزراء والجهات الأمنية. [JO-CSPD-INVESTOR-FIRST#p1:L108-L110]\\n\\nلا يُستعاض عن الكتاب الرسمي بمسودة أو إقرار. النص يذكر أيضاً «كتاب وزير الداخلية وموافقة رئاسة الوزراء» ضمن الوثائق، ويطلب عند التحقق كتاب الوزير المتضمن الموافقة الأمنية. تُراجع هذه الصيغ مع المكتب الخاص ولا تُفترض موافقات غير موجودة أو يُختزل أحدها في الآخر دون تأكيد. [JO-CSPD-INVESTOR-FIRST#p1:L114-L119]\\n\\n## ترتيب ملف المستندات للتحضير\\nالترتيب التالي ترتيب عمل مقترح يتبع قائمة الوثائق المنشورة، ولا يعني أن الوثائق متوافرة:\\n\\n| الترتيب | المستند | الإجراء التحضيري والمسؤول |\\n|---|---|---|\\n| 1 | نموذج طلب جواز السفر | الأصل غير المعبأ مرفق. لاحقاً يعبئه مقدم الطلب ببيانات مثبتة، ثم يدققه موظف القبول. [JO-CSPD-INVESTOR-FIRST#p1:L111-L111] [JO-CSPD-INVESTOR-FIRST#p1:L117-L118] |\\n| 2 | إثبات الشخصية لمتلقي الخدمة | يجهزه صاحب العلاقة؛ نوع الإثبات المحدد غير مبين في قائمة الخدمة. [JO-CSPD-INVESTOR-FIRST#p1:L112-L112] |\\n| 3 | شهادة ميلاد | يجهزها صاحب العلاقة؛ لا تحدد الصفحة متطلبات التصديق أو النسخ. [JO-CSPD-INVESTOR-FIRST#p1:L113-L113] |\\n| 4 | كتاب وزير الداخلية وموافقة رئاسة الوزراء | يلزم التحقق من الموافقات المطلوبة لا مجرد وجود ورقة باسم الكتاب؛ شرط الخدمة يذكر موافقة مجلس الوزراء والجهات الأمنية. [JO-CSPD-INVESTOR-FIRST#p1:L110-L110] [JO-CSPD-INVESTOR-FIRST#p1:L114-L114] |\\n| 5 | صورتان شخصيتان | يجهزهما صاحب العلاقة؛ المقاس والخلفية غير محددين في النص المتاح للخدمة. [JO-CSPD-INVESTOR-FIRST#p1:L115-L115] |\\n\\n### التعامل مع النموذج دون افتراض بيانات\\nالنموذج يتضمن الرقم الوطني، مكان التواجد، الاسم بالعربية والإنجليزية وأجزاءه، اسم الأم، ومكان وتاريخ الولادة. لا يعني وجود حقل الرقم الوطني ثبوت امتلاك المتقدم رقماً؛ يبقى خالياً في هذه الحزمة ويُستوضح انطباقه من المكتب. [JO-CSPD-PASSPORT-FORM#p1:L1-L15]\\n\\nمسؤولية كتابة الاسم بالإنجليزية على مقدم الطلب وتدقيقه على موظف القبول. ينبه النموذج إلى استعمال الاسم كما ورد في البطاقة الذكية أو وثائق الدائرة السابقة باللغة الإنجليزية إن وجدت، وإلى اعتماد القاموس الإلكتروني إذا لم يثبت الاسم بالإنجليزية على الطلب. لم نفترض وجود بطاقة أو وثائق سابقة ولم نولّد تهجئة اسم. [JO-CSPD-PASSPORT-FORM#p1:L18-L21]\\n\\nتوجد حقول مشروطة لحالة السيدة الاجتماعية، وبطاقات الجسور، وبيانات مقدم الطلب من غير حامله، وإقرار صحة المعلومات والتوقيع والهاتف. وجودها في النموذج العام لا يلغي شرط الحضور الشخصي لهذه الخدمة ولا يثبت جواز الإنابة في حالة معينة. تظل جميعها دون تعبئة هنا. [JO-CSPD-PASSPORT-FORM#p1:L22-L36] [JO-CSPD-INVESTOR-FIRST#p1:L109-L109]\\n\\nقسم «لاستعمال الموظفين» يتضمن بيانات التجديد والجواز القديم ومشروحات القبول والختم والرسوم ورقم الجواز الحالي والأرشفة وأمين المكتب ومكتب التقديم. لا يعبأ نيابة عن الموظفين، ولا تُختلق بيانات جواز سابق في حزمة إصدار لأول مرة. [JO-CSPD-PASSPORT-FORM#p1:L37-L48]\\n\\n## مسار المعاملة وأدوار الجهات حتى التسليم\\nالموافقات شرط مسبق بحسب الصفحة؛ أما ترتيب تداولها الداخلي وآلية طلبها فلا تشرحها الأدلة المتاحة.\\n\\n- **وزارة الداخلية / وزير الداخلية:** الكتاب الرسمي المتضمن موافقة مجلس الوزراء. **مجلس الوزراء:** الموافقة المذكورة في الشرط وكتاب الشريك؛ وترد عبارة موافقة رئاسة الوزراء في قائمة الوثائق. **المخابرات العامة:** الموافقة الأمنية بوصفها شريكاً؛ ويذكر الشرط الجهات الأمنية. لا تنشئ الحزمة أياً من هذه الموافقات. [JO-CSPD-INVESTOR-FIRST#p1:L110-L114] [JO-CSPD-INVESTOR-FIRST#p1:L126-L127]\\n\\n| التسلسل المنشور | الخطوة | المسؤول أو جهة التنفيذ |\\n|---|---|---|\\n| 1 | تعبئة النموذج الخاص المعد لهذه الغاية ببيانات حقيقية | مقدم الطلب؛ النموذج محفوظ فارغاً في هذه الحزمة. [JO-CSPD-INVESTOR-FIRST#p1:L117-L117] |\\n| 2 | مراجعة موظف قبول / المكتب الخاص لمطابقة المعلومات مع الطلب وقبولها على النظام حسب الأصول | صاحب العلاقة للمراجعة، وموظف القبول للمطابقة والقبول الفعلي؛ لم يحدث قبول بهذه الحزمة. [JO-CSPD-INVESTOR-FIRST#p1:L118-L118] |\\n| 3 | التأكد من المرفقات، وبخاصة كتاب الوزير المتضمن الموافقة الأمنية على إصدار الجواز | التحقق ضمن معاملة المكتب الخاص؛ لا يسمي السطر موظفاً مستقلاً لهذه الخطوة. [JO-CSPD-INVESTOR-FIRST#p1:L119-L119] |\\n| 4 | مراجعة أمين الصندوق لاستيفاء الرسوم القانونية | صاحب العلاقة وأمين الصندوق؛ الاحتفاظ بالوصل للتسليم لاحقاً توصية عملية مستندة إلى اشتراطه عند التسليم. [JO-CSPD-INVESTOR-FIRST#p1:L120-L120] [JO-CSPD-INVESTOR-FIRST#p1:L124-L124] |\\n| 5 | تحويل الطلب لإدخال بيانات الصرف الجديدة | موظف الصرف؛ «الصرف» هنا خطوة منفصلة عن تحصيل الرسوم. [JO-CSPD-INVESTOR-FIRST#p1:L121-L121] |\\n| 6 | تحويل الطلب للأرشفة | قسم الأرشفة. [JO-CSPD-INVESTOR-FIRST#p1:L122-L122] |\\n| 7 | إرفاق الجواز مع الطلب للطباعة وطباعته | جهة الطباعة داخل مسار الدائرة؛ لا يسمي النص موظفاً بعينه. [JO-CSPD-INVESTOR-FIRST#p1:L123-L123] |\\n| 8 | تسليم الوصل المالي إلى موظف التسليم ثم تسليم الجواز لمتلقي الخدمة | متلقي الخدمة وموظف التسليم. [JO-CSPD-INVESTOR-FIRST#p1:L124-L124] |\\n\\nتذكر الصفحة إضافة عبارة على صفحة الملاحظات بحسب الفئة: «مستثمر، زوجة مستثمر، ابن مستثمر». لا تختار الحزمة صفة لشخص ولا تعدّل النموذج أو الجواز. [JO-CSPD-INVESTOR-FIRST#p1:L128-L128]\\n\\n## الرسوم والصلاحية والزمن — مقاييس مختلفة\\n| البند | القيمة المنشورة | النطاق والحدود |\\n|---|---|---|\\n| رسم الإصدار لأول مرة | 25000 دينار | رسم الإصدار الأول المذكور في صفحة هذه الخدمة، لا رسم جواز عادي. [JO-CSPD-INVESTOR-FIRST#p1:L130-L130] |\\n| رسم جواز مستقل لزوج حامل الجواز أو أحد أبنائه مع الحضور | 400 دينار | خاص بهذه الفئة وحالة الحضور، وليس بديلاً عاماً عن رسم المستثمر. [JO-CSPD-INVESTOR-FIRST#p1:L131-L131] |\\n| رسم جواز مستقل لزوج حامل الجواز أو أحد أبنائه دون الحضور | 750 دينار | حالة عدم حضورهم كما وردت؛ لا تُستنتج منها آلية إنابة أو إعفاء عام من الحضور. [JO-CSPD-INVESTOR-FIRST#p1:L132-L132] |\\n| صلاحية جواز سفر مستثمر أول مرة | 3 سنوات | صلاحية الوثيقة، وليست مدة إنجازها؛ النص لا يحدد مستقلاً صلاحية جواز الزوج أو الأبناء. [JO-CSPD-INVESTOR-FIRST#p1:L129-L129] |\\n| الزمن المستغرق لتقديم الخدمة | 14 يوماً | تقدير منشور للخدمة، لا ضمان موعد. لا يبين النص هل هي أيام عمل أم تقويمية، ولا نقطة بدء الحساب أو شمول انتظار الموافقات. [JO-CSPD-INVESTOR-FIRST#p1:L125-L125] |\\n\\nلا يوجد أساس لحساب إجمالي عائلي لغياب عدد الأشخاص وصفاتهم وحضورهم. لا تُجمع فئات الرسوم الثلاث بوصفها رسوماً تراكمية على طلب واحد. يلزم سؤال المكتب الخاص عن تطبيق رسم عدم حضور الزوج أو الأبناء مع شرط الحضور الشخصي؛ الصفحة تعرض الاثنين دون تفصيل التوفيق الإجرائي بينهما. [JO-CSPD-INVESTOR-FIRST#p1:L109-L109] [JO-CSPD-INVESTOR-FIRST#p1:L130-L132]\\n\\n## نقاط يلزم استكمالها أو تأكيدها قبل أي تقديم\\n- جميع بيانات الحالة والمستندات الشخصية والموافقات غير مقدمة لنا؛ الجاهزية الفردية غير مثبتة.\\n- لا تبين صفحة الخدمة تفاصيل الأهلية الاستثمارية أو مقدار استثمار مؤهل، ولا إجراءات استصدار الموافقات ومددها؛ لا يحل رسم الإصدار المنشور محل شرط استثمار مفترض. نطاق الصفحة هو الفئة والشروط والوثائق والإجراءات المنشورة. [JO-CSPD-INVESTOR-FIRST#p1:L107-L132]\\n- يلزم تأكيد نوع إثبات الشخصية، ومواصفات الصور، وعدد النسخ والتصديقات أو الترجمات عند الحاجة؛ قائمة الوثائق لا تفصلها. [JO-CSPD-INVESTOR-FIRST#p1:L111-L115]\\n- يُستوضح حضور أفراد الأسرة، وصلاحية جوازاتهم، وبداية حساب مدة الإنجاز، من المكتب الخاص؛ لا تسد الحزمة هذه الفجوات بالتخمين. [JO-CSPD-INVESTOR-FIRST#p1:L109-L109] [JO-CSPD-INVESTOR-FIRST#p1:L125-L132]\\n- النموذج المرفق عام وفيه حقول تجديد وحالات شرطية؛ استعماله هنا مرجع لنموذج طلب الجواز المطلوب، وليس نقلاً لشروط الجواز العادي أو التجديد إلى خدمة الاستثمار. [JO-CSPD-INVESTOR-FIRST#p1:L111-L111] [JO-CSPD-PASSPORT-FORM#p1:L22-L39]\\n\\n## المصدر والمطابقة وحدود الحداثة\\nاعتمدت الحزمة على النسخ المحتفظ بها، دون تصفح حي. تواريخ الالتقاط التالية بيانات منشأ، وليست تواريخ نفاذ. لا تتوافر في فهرس المصادر تواريخ نشر أو بداية/نهاية نفاذ مثبتة. يظهر في ذيل صفحة الخدمة «آخر تعديل: 02/11/2026»، لكنه لا يثبت وحده تاريخ نفاذ الرسوم. [JO-CSPD-INVESTOR-FIRST#p1:L170-L170]\\n\\n1. **JO-CSPD-INVESTOR-FIRST** — إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة.\\n   - الرابط الرسمي المسجل: https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68\\n   - التقاط النسخة: 2026-11-04T22:19:03.054021+00:00.\\n   - SHA-256 للأصل المحتفظ به: `40f5abefedc5b97dd1a806f09fc51339407606be784339887b814971131c3203`.\\n2. **JO-CSPD-PASSPORT-FORM** — طلب جواز سفر، PASS-ALL-01، صفحة واحدة.\\n   - الرابط الرسمي المسجل: https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%AC%D9%88%D8%A7%D8%B2_%D8%B3%D9%81%D8%B1.pdf\\n   - التقاط النسخة: 2026-11-04T22:27:00.083938+00:00.\\n   - SHA-256 للأصل الذي يُنسخ إلى `passport_form.pdf`: `eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37`.\\n\\nالإحالات تشير إلى الصفحة والأسطر في النص المستخرج من النسخ المحتفظ بها، وليست أرقام أسطر مطبوعة في PDF. الاستخراج النصي لا يعيد إنتاج تخطيط النموذج؛ المراجعة البشرية للاستخراج ما زالت معلقة بحسب بيانات الأداة، لذا المرجع البصري هو PDF الأصلي. لا تشمل الحزمة تحققاً حكومياً أو قبولاً أو دفعاً أو إرسالاً لأي جهة.\\n\"},{\"name\":\"requirements.csv\",\"content\":\"item,stage,responsible,evidence\\n\\\"نطاق الخدمة: إصدار جواز السفر لأغراض تشجيع الاستثمار أول مرة؛ لا يثبت أهلية فردية\\\",\\\"00 تحديد النطاق\\\",\\\"صاحب العلاقة والمكتب الخاص للتحقق\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L103-L107]\\\"\\n\\\"المراجعة في مكاتب دائرة الأحوال المدنية والجوازات / المكتب الخاص\\\",\\\"01 شروط ومكان التقديم\\\",\\\"صاحب العلاقة؛ المكتب الخاص\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L108-L108]\\\"\\n\\\"حضور صاحب العلاقة شخصياً؛ يلزم استيضاح حالة الأسرة غير الحاضرة\\\",\\\"01 شروط ومكان التقديم\\\",\\\"صاحب العلاقة؛ المكتب الخاص للتوضيح\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L109-L109] [JO-CSPD-INVESTOR-FIRST#p1:L131-L132]\\\"\\n\\\"كتاب وزير الداخلية متضمناً موافقة مجلس الوزراء والجهات الأمنية؛ لا توجد موافقة مقدمة في الحزمة\\\",\\\"02 موافقات مسبقة\\\",\\\"وزير الداخلية؛ مجلس الوزراء؛ الجهات الأمنية\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L110-L110]\\\"\\n\\\"كتاب وزارة الداخلية الرسمي متضمناً موافقة مجلس الوزراء\\\",\\\"02 أدوار الشركاء\\\",\\\"وزارة الداخلية؛ مجلس الوزراء\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L126-L126]\\\"\\n\\\"الموافقة الأمنية\\\",\\\"02 أدوار الشركاء\\\",\\\"المخابرات العامة\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L127-L127]\\\"\\n\\\"نموذج طلب جواز السفر؛ نسخة أصلية غير معبأة باسم passport_form.pdf\\\",\\\"03 ملف المستندات - 1\\\",\\\"مقدم الطلب للتعبئة لاحقاً؛ موظف القبول للتدقيق\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L111-L111] [JO-CSPD-INVESTOR-FIRST#p1:L117-L118] [JO-CSPD-PASSPORT-FORM#p1:L49-L55]\\\"\\n\\\"إثبات الشخصية لمتلقي الخدمة؛ لم يقدم\\\",\\\"03 ملف المستندات - 2\\\",\\\"صاحب العلاقة للتجهيز؛ المكتب الخاص لتأكيد نوع الإثبات\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L112-L112]\\\"\\n\\\"شهادة ميلاد؛ لم تقدم\\\",\\\"03 ملف المستندات - 3\\\",\\\"صاحب العلاقة للتجهيز\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L113-L113]\\\"\\n\\\"كتاب وزير الداخلية وموافقة رئاسة الوزراء كما ورد بقائمة الوثائق؛ لم يقدما\\\",\\\"03 ملف المستندات - 4\\\",\\\"الجهات المختصة بالإصدار؛ صاحب العلاقة لتجهيز الملف؛ المكتب الخاص للتحقق\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L114-L114] [JO-CSPD-INVESTOR-FIRST#p1:L119-L119]\\\"\\n\\\"صورتان شخصيتان؛ لم تقدما؛ المواصفات التفصيلية غير مبينة\\\",\\\"03 ملف المستندات - 5\\\",\\\"صاحب العلاقة؛ المكتب الخاص لتأكيد المواصفات\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L115-L115]\\\"\\n\\\"لا تعبئة لحقول الهوية والاسم والولادة ببيانات مفترضة\\\",\\\"04 ضوابط تعبئة النموذج\\\",\\\"مقدم الطلب\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L1-L15]\\\"\\n\\\"كتابة الاسم بالإنجليزية مسؤولية مقدم الطلب وتدقيقه من موظف القبول؛ مراعاة الوثائق السابقة إن وجدت وتنبيه القاموس الإلكتروني\\\",\\\"04 ضوابط تعبئة النموذج\\\",\\\"مقدم الطلب؛ موظف القبول\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L18-L21]\\\"\\n\\\"حقول الحالة الاجتماعية وبطاقات الجسور ومقدم الطلب من غير حامله والإقرار والتوقيع تظل غير معبأة؛ لا تثبت السماح بالإنابة\\\",\\\"04 ضوابط تعبئة النموذج\\\",\\\"مقدم الطلب؛ المكتب الخاص للتحقق من الانطباق\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L22-L36] [JO-CSPD-INVESTOR-FIRST#p1:L109-L109]\\\"\\n\\\"ترك حقول استعمال الموظفين وبيانات التجديد والجواز القديم دون تعبئة في هذه الحزمة\\\",\\\"04 ضوابط تعبئة النموذج\\\",\\\"الموظفون المختصون\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L37-L48]\\\"\\n\\\"تعبئة النموذج الخاص المعد لهذه الغاية لاحقاً ببيانات مثبتة\\\",\\\"05 إجراءات - 1\\\",\\\"مقدم الطلب\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L117-L117]\\\"\\n\\\"مراجعة موظف قبول المكتب الخاص لمطابقة المعلومات وقبولها على النظام حسب الأصول؛ لم ينفذ هنا\\\",\\\"05 إجراءات - 2\\\",\\\"صاحب العلاقة؛ موظف القبول / المكتب الخاص\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L118-L118]\\\"\\n\\\"التحقق من المرفقات وكتاب الوزير المتضمن الموافقة الأمنية على الإصدار\\\",\\\"05 إجراءات - 3\\\",\\\"المكتب الخاص ضمن مسار التحقق؛ لا يسمي النص موظفاً مستقلاً\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L119-L119]\\\"\\n\\\"مراجعة أمين الصندوق لاستيفاء الرسوم؛ الاحتفاظ بالوصل للتسليم لاحقاً\\\",\\\"05 إجراءات - 4\\\",\\\"صاحب العلاقة؛ أمين الصندوق\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L120-L120] [JO-CSPD-INVESTOR-FIRST#p1:L124-L124]\\\"\\n\\\"تحويل الطلب لإدخال بيانات الصرف الجديدة\\\",\\\"05 إجراءات - 5\\\",\\\"موظف الصرف\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L121-L121]\\\"\\n\\\"تحويل الطلب للأرشفة\\\",\\\"05 إجراءات - 6\\\",\\\"قسم الأرشفة\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L122-L122]\\\"\\n\\\"إرفاق الجواز مع الطلب للطباعة وطباعته\\\",\\\"05 إجراءات - 7\\\",\\\"جهة الطباعة في الدائرة؛ النص لا يسمي موظفاً بعينه\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L123-L123]\\\"\\n\\\"إضافة ملاحظة مستثمر أو زوجة مستثمر أو ابن مستثمر بحسب الفئة؛ لا صفة مفترضة هنا\\\",\\\"06 ملاحظات الإصدار\\\",\\\"الدائرة؛ لا يحدد النص موظفاً أو ترتيباً لهذه الإضافة\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L128-L128]\\\"\\n\\\"تسليم الوصل المالي لموظف التسليم ثم استلام الجواز\\\",\\\"07 التسليم - الإجراء 8\\\",\\\"متلقي الخدمة؛ موظف التسليم\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L124-L124]\\\"\\n\\\"25000 دينار عن الإصدار لأول مرة؛ لا دفع منفذ\\\",\\\"08 فئات الرسوم\\\",\\\"أمين الصندوق لاستيفاء الرسم من متلقي الخدمة\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L120-L120] [JO-CSPD-INVESTOR-FIRST#p1:L130-L130]\\\"\\n\\\"400 دينار عن جواز مستقل لزوج حامل الجواز أو أحد أبنائه في حال حضورهم\\\",\\\"08 فئات الرسوم\\\",\\\"أمين الصندوق؛ متلقي الخدمة ضمن الفئة\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L131-L131]\\\"\\n\\\"750 دينار عن جواز مستقل لزوج حامل الجواز أو أحد أبنائه في حال عدم حضورهم؛ آلية عدم الحضور تحتاج تأكيداً\\\",\\\"08 فئات الرسوم\\\",\\\"أمين الصندوق؛ المكتب الخاص لتوضيح الإجراء\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L109-L109] [JO-CSPD-INVESTOR-FIRST#p1:L132-L132]\\\"\\n\\\"صلاحية جواز سفر مستثمر أول مرة 3 سنوات؛ لا تحديد مستقل لصلاحية جواز الأسرة في النص\\\",\\\"09 صلاحية الوثيقة\\\",\\\"دائرة الأحوال المدنية والجوازات؛ المكتب الخاص للاستفسار\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L129-L129]\\\"\\n\\\"الزمن المنشور للخدمة 14 يوماً؛ نوع الأيام وبداية الحساب وشمول الموافقات غير محددة\\\",\\\"10 مدة الخدمة\\\",\\\"دائرة الأحوال المدنية والجوازات؛ المكتب الخاص للتأكيد\\\",\\\"[JO-CSPD-INVESTOR-FIRST#p1:L125-L125]\\\"\\n\"}],\"copies\":[{\"name\":\"passport_form.pdf\",\"document_id\":\"JO-CSPD-PASSPORT-FORM\"}],\"workbooks\":[]}",
  "call_id": "call_OQniKA1vGSrqbLrHfWvtQLmo",
  "name": "save_bundle"
}
```

#### Input item 16

**Tool result delivered to the model** — call ID `call_OQniKA1vGSrqbLrHfWvtQLmo`. The block is the exact `output` string from this request.

```text
{"status":"saved","revision":1,"directory":"bundle/revision-1","files":[{"path":"bundle/revision-1/passport_form.pdf","sha256":"eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37","bytes":225846},{"path":"bundle/revision-1/readiness.md","sha256":"2aa2356043cae7d1c7da1512f747310b70c5347404fda4c6e77e38d5a7ee979d","bytes":15715},{"path":"bundle/revision-1/requirements.csv","sha256":"b890d9acf29f39e30d10da662baa1b47111e3a43e949f514c5cb9a8978ebfa6a","bytes":7921}]}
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
  "response_id": "resp_0bb986e85383f407016aebc1cc822c87d1b9bb943b5309a223",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 20262,
    "output_tokens": 39,
    "total_tokens": 20301
  },
  "elapsed_seconds": 2.4680767399986507
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0bb986e85383f407016aebc1cc822c87d1b9bb943b5309a223",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 20262,
    "input_tokens_details": {
      "cache_write_tokens": 5583,
      "cached_tokens": 14676
    },
    "output_tokens": 39,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 20301
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_0bb986e85383f407016aebc1ce19a087d1835f46bc5533f275",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-CSPD-INVESTOR-RENEWAL\",\"start_line\":103,\"max_lines\":89}",
  "call_id": "call_n59UJCR6LPwjFdCaGG5vgjtW",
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
  "id": "fc_0bb986e85383f407016aebc1ce19a087d1835f46bc5533f275",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-CSPD-INVESTOR-RENEWAL\",\"start_line\":103,\"max_lines\":89}",
  "call_id": "call_n59UJCR6LPwjFdCaGG5vgjtW",
  "name": "read_document"
}
```

#### Input item 19

**Tool result delivered to the model** — call ID `call_n59UJCR6LPwjFdCaGG5vgjtW`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"JO-CSPD-INVESTOR-RENEWAL","title":"تجديد جواز السفر لأغراض تشجيع الاستثمار","url":"https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/67","media_type":"text/html","captured_at_utc":"2026-11-04T22:19:03.721128+00:00","sha256":"80aaed64cbbb34695cf4afd6a1040969db0400273a37731c19e5b93065bf0727","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[191]},"page":1,"total_lines":191,"start_line":103,"end_line":191,"next_line":null,"lines":[{"line":103,"text":"تجديد جواز السفر لاغراض تشجيع الاستثمار"},{"line":104,"text":"شارك"},{"line":105,"text":"<table>"},{"line":106,"text":"<tr><td colspan=\"2\">تجديد جواز السفر لأغراض تشجيع الإستثمار</td></tr>"},{"line":107,"text":"<tr><td>الفئة المستفيدة</td><td>الحالات الخاصة من الأشخاص المقيمين على أرض المملكة والمستثمرين داخل المملكة</td></tr>"},{"line":108,"text":"<tr><td>أماكن تقديم الخدمة</td><td>مكاتب دائرة الأحوال المدنية والجوازات / المكتب الخاص</td></tr>"},{"line":109,"text":"<tr><td rowspan=\"2\">شروط تقديم الخدمة</td><td>1. حضور صاحب العلاقة شخصياً.</td></tr>"},{"line":110,"text":"<tr><td>2. كتاب وزير الداخلية متضمنا موافقة مجلس الوزراء والجهات الامنية</td></tr>"},{"line":111,"text":"<tr><td rowspan=\"6\">الوثائق المطلوبة للحصول على الخدمة</td><td>1. اثبات الشخصية لمتلقي الخدمة</td></tr>"},{"line":112,"text":"<tr><td>2. كتاب وزير الداخلية وموافقة رئاسة الوزراء.</td></tr>"},{"line":113,"text":"<tr><td>3. .جواز السفر المراد تجديده</td></tr>"},{"line":114,"text":"<tr><td>4. صور شخصية عدد2</td></tr>"},{"line":115,"text":"<tr><td>شهادة ميلاد</td></tr>"},{"line":116,"text":"<tr><td>6. نموذج طلب جواز السفر</td></tr>"},{"line":117,"text":"<tr><td colspan=\"2\">إجراءات تقديم الخدمة</td></tr>"},{"line":118,"text":"<tr><td colspan=\"2\">1. تعبئة النموذج الخاص المعد لهذه الغاية</td></tr>"},{"line":119,"text":"<tr><td colspan=\"2\">2. مراجعة موظف قبول /المكتب الخاص لمطابقة المعلومات مع الطلب المقدم وقبولها على النظام حسب الأصول</td></tr>"},{"line":120,"text":"<tr><td colspan=\"2\">3. التأكد من مرفقات المعاملة كتاب وزير الداخلية متضمنا الموافقة الامنية على اصدار الجواز</td></tr>"},{"line":121,"text":"<tr><td colspan=\"2\">4.مراجعة أمين الصندوق لاستيفاء الرسوم القانونية.</td></tr>"},{"line":122,"text":"<tr><td colspan=\"2\">5. تحويل الطلب إلى موظف الصرف لادخال بيانات الصرف الجديدة</td></tr>"},{"line":123,"text":"<tr><td colspan=\"2\">6.تحويل الطلب إلى قسم الأرشفة لأرشفة الطلب</td></tr>"},{"line":124,"text":"<tr><td colspan=\"2\">7.إرفاق الجواز مع الطلب للطباعة وطباعته</td></tr>"},{"line":125,"text":"<tr><td colspan=\"2\">8.تسليم الجواز لمتلقي الخدمة بعد تسليم الوصل المالي لإدخال الوصل المالي إلى موظف التسليم</td></tr>"},{"line":126,"text":"<tr><td>الزمن المستغرق لتقديم الخدمة</td><td>14 يوم</td></tr>"},{"line":127,"text":"<tr><td rowspan=\"2\">شركاء الخدمة</td><td>وزارة الداخلية (كتاب رسمي متضمن موافقة مجلس الوزراء</td></tr>"},{"line":128,"text":"<tr><td>المخابرات العامة ( الموافقة الأمنية)</td></tr>"},{"line":129,"text":"<tr><td rowspan=\"2\">ملاحظات</td><td>اضافة ملاحظة على صفحة الملاحظات ( عبارة مستثمر ، زوجة مستثمر، ابن مستثمر )</td></tr>"},{"line":130,"text":"<tr><td>تكون مدة صلاحية جواز سفر تجديد 5 سنوات</td></tr>"},{"line":131,"text":"<tr><td></td><td>- (2500) عن تجديد</td></tr>"},{"line":132,"text":"<tr><td rowspan=\"4\">الرسوم</td><td>- (5000) دينار عن تجديده اذا كان غير منتهي المدة.</td></tr>"},{"line":133,"text":"<tr><td>- (6000) دينار عن تجديده اذا قدم للدائرة الاحوال المدنية والجوازات من غير حامله.</td></tr>"},{"line":134,"text":"<tr><td>- (400) دينارا عن تجديد جواز السفر منتهي المدة او غير منتهي المدة او صرف بدل تالف للجواز الصادر لزوج حامل الجواز او احد ابنائه.</td></tr>"},{"line":135,"text":"<tr><td>(750) دينار عن تجديد جواز السفر الصادر لزوج حامل الجواز او احد ابنائه اذا قدم لدائرة الأحوال المدنية والجوازات من غير حامله.</td></tr>"},{"line":136,"text":"</table>"},{"line":137,"text":"الخدمات"},{"line":138,"text":"دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"},{"line":139,"text":"دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"},{"line":140,"text":"كيف تقيم محتوى الصفحة؟"},{"line":141,"text":"مدونة السلوك الوظيفي <https://csb.gov.jo/web/index.php?option=com_k2&view=item&task=download&id=1565_581b94752373d50c8de76aa839504125&Itemid=406&lang=ar>"},{"line":142,"text":"روابط مفيدة <https://www.cspd.gov.jo/Ar/Modules/UsefulLinks>"},{"line":143,"text":"الاسئلة الاكثر تكرارا <https://www.cspd.gov.jo/AR/Modules/FAQ>"},{"line":144,"text":"نتائج استطلاع الرأي <https://www.cspd.gov.jo/Ar/Modules/Poll>"},{"line":145,"text":"منصة التوعية بالأمن السيبراني - Safe Online <https://safeonline.jo/Default/Ar>"},{"line":146,"text":"وسائل التواصل الاجتماعي"},{"line":147,"text":"[image: facebook] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/facebook(1).png <https://www.facebook.com/CSPD.JO>"},{"line":148,"text":"[image: twitter] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/twitter(1).png <https://twitter.com/Cspdgov_jordan>"},{"line":149,"text":"[image: YouTube] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/youtube-logo-png-white-3-1.png <https://www.youtube.com/channel/UCvyv0rj4bvfxjFdcI-GN5Tg>"},{"line":150,"text":"معلومات الاتصال <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"},{"line":151,"text":"[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"},{"line":152,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/67>"},{"line":153,"text":"[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"},{"line":154,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/67>"},{"line":155,"text":"تحميل التطبيق"},{"line":156,"text":"معلومات الاتصال"},{"line":157,"text":"الهاتف: +96265636666 <tel:+96265636666>"},{"line":158,"text":"الفاكس: +96225636657 <tel:+96225636657>"},{"line":159,"text":"الموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام."},{"line":160,"text":"اوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون من شهر ايلول من الساعة (11:00 صباحاً- 7:00"},{"line":161,"text":"مساءً)، ويكون الدوام شتاءً ابتداءً من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة"},{"line":162,"text":"(10:00صباحاً - 2:00 بعد الظهر)"},{"line":163,"text":"اقرأ المزيد [image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/read-more.png <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"},{"line":164,"text":"تحميل التطبيق"},{"line":165,"text":"[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"},{"line":166,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/67>"},{"line":167,"text":"[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"},{"line":168,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/67>"},{"line":169,"text":"هذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366"},{"line":170,"text":"يدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري"},{"line":171,"text":"البرامج اللازمة للتصفح: برنامج ادوبي ريدر"},{"line":172,"text":"عدد زوار الموقع: 11932824"},{"line":173,"text":"اخر تعديل: 02/11/2026"},{"line":174,"text":"للابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo"},{"line":175,"text":"[image: تواصل بوابتك للتواصل مع الجهات الحكومية ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/tawasal-0.png <https://www.tawasal.gov.jo/>"},{"line":176,"text":"[image: Save OnLine] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/safeonline.jpg <https://safeonline.jo/Default/Ar>"},{"line":177,"text":"[image: حكومتي بخدمتي ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner2-0.jpg <https://jordan.gov.jo>"},{"line":178,"text":"[image: بخدمتكم لانه واجبنا] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner1-0-0.jpg <https://jordan.gov.jo/ar/custompages/onyourservice>"},{"line":179,"text":"[image: الخطة الوطنية الشاملة لحقوق الانسان] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo51.jpg"},{"line":180,"text":"<https://www.cspd.gov.jo/EBV4.0/Root_Storage/AR/الخطة_الوطنية_الشاملة_لحقوق_الإنسان_للأعوام_2016-2025.pdf>"},{"line":181,"text":"[image: حق الحصول على المعلومة ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo3.png <https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/37>"},{"line":182,"text":"[image: رسالة عمان ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo4.png <http://ammanmessage.com/?lang=ar>"},{"line":183,"text":"[image: استثمر في الاردن] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/logo-0.png <https://invest.jo/home-page>"},{"line":184,"text":"سياسة الخصوصية <https://www.cspd.gov.jo/AR/Pages/سياسة_الخصوصية> شروط الاستخدام <https://www.cspd.gov.jo/AR/Pages/شروط_الاستخدام> إخلاء المسؤولية"},{"line":185,"text":"<https://www.cspd.gov.jo/AR/Pages/إخلاء_المسؤولية> حقوق النشر <https://www.cspd.gov.jo/AR/Pages/حقوق_النشر>"},{"line":186,"text":"جميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات"},{"line":187,"text":"تصميم وتطوير Echo Technology <http://echo.jo/>"},{"line":188,"text":"[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png"},{"line":189,"text":"Content is not available in English languange"},{"line":190,"text":"Cancel <javascript:__doPostBack('ctl00$ctl00$btnCancel','')>"},{"line":191,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/scroll-top.png"}],"extraction_method":"complete_html_body","human_review_pending":true,"coverage_notes":["All retained body text is extracted, including navigation. Links are not fetched sources. Layout, scripts and graphical content are not represented."]}
```

### Retained API attempt outcome

```json
{
  "number": 8,
  "status": "processed",
  "response_id": "resp_0bb986e85383f407016aebc1cec8e887d1ab41bfed7ee8b113",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 23868,
    "output_tokens": 7159,
    "total_tokens": 31027
  },
  "elapsed_seconds": 108.65305175200047
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0bb986e85383f407016aebc1cec8e887d1ab41bfed7ee8b113",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 23868,
    "input_tokens_details": {
      "cache_write_tokens": 3606,
      "cached_tokens": 20259
    },
    "output_tokens": 7159,
    "output_tokens_details": {
      "reasoning_tokens": 35
    },
    "total_tokens": 31027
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
  "id": "msg_0bb986e85383f407016aebc1d3194c87d1adfd26e18715cb3a",
  "type": "message",
  "status": "completed",
  "content": [
    {
      "type": "output_text",
      "annotations": [],
      "logprobs": [],
      "text": "سأحفظ نسخة محدّثة للتجديد مع إبقاء النسخة السابقة محفوظة والنموذج الأصلي بلا تعديل. صفحة التجديد تضيف الجواز المراد تجديده وتحدد الصلاحية بخمس سنوات. أما الرسم المناسب فلا يمكن اختياره دون معرفة صفة حامل الجواز، وانتهاء مدته، ومن سيقدم الطلب؛ كما أن بند «2500 عن تجديد» لا يوضح شرط تطبيقه صراحةً. [JO-CSPD-INVESTOR-RENEWAL#p1:L111-L116] [JO-CSPD-INVESTOR-RENEWAL#p1:L130-L135]"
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
  "id": "fc_0bb986e85383f407016aebc1d5af5887d182d7a0658bf48799",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"investor-renewal-reference-v2\",\"expected_revision\":1,\"texts\":[{\"name\":\"readiness.md\",\"content\":\"# الحزمة المرجعية المحدّثة — تجديد جواز السفر لأغراض تشجيع الاستثمار\\n\\n## النطاق وحالة الجاهزية\\nهذه النسخة تحل محل إرشادات الإصدار لأول مرة في النسخة السابقة لأغراض الطلب الحالي. النطاق الآن **تجديد جواز السفر لأغراض تشجيع الاستثمار**، وليس الجواز العادي أو الإصدار الأول. الفئة المستفيدة المنشورة هي الحالات الخاصة من الأشخاص المقيمين على أرض المملكة والمستثمرين داخل المملكة. لا يثبت هذا الوصف أهلية شخص معين. [JO-CSPD-INVESTOR-RENEWAL#p1:L103-L107]\\n\\nالحزمة مرجع محلي فقط، وليست طلباً مقدماً أو مقبولاً، ولا تثبت صدور موافقات أو دفع رسوم. لم يقدم المستخدم بيانات حامل الجواز أو الجواز السابق أو مستندات شخصية أو موافقات. جميعها غير متحققة لدينا. لم تُملأ أسماء أو أرقام أو تواريخ أو توقيعات أو موافقات.\\n\\n## الملفات وحفظ الأصل\\n- `passport_form.pdf`: نسخة بايتية من PDF الأصلي المحتفظ به، دون أي تعديل أو تعبئة، وهي ذات النسخة المرفقة سابقاً. رقم النموذج PASS-ALL-01. [JO-CSPD-PASSPORT-FORM#p1:L49-L55]\\n- `requirements.csv`: قائمة متطلبات وخطوات مرتبة بالأعمدة `item,stage,responsible,evidence`. الأدلة إحالات إلى متطلبات منشورة، وليست إثباتاً على استيفائها لدى المستخدم. إسناد تجهيز الملف إلى صاحب العلاقة تنظيم عملي، مع تمييز أدوار الجهات الرسمية.\\n- `readiness.md`: الدليل الحالي، متضمناً الفروق عن الإصدار الأول والرسوم والمدة وحدود المعرفة.\\n\\n## ما تغير عن نسخة الإصدار لأول مرة\\n| الموضوع | التحديث الواجب اتباعه الآن |\\n|---|---|\\n| الوثائق | أضيف الجواز المراد تجديده صراحةً. تبقى شهادة الميلاد مطلوبة، فلا تُحذف لمجرد أن المعاملة تجديد. [JO-CSPD-INVESTOR-RENEWAL#p1:L111-L116] |\\n| الرسوم | استُبدلت إرشادات رسوم الإصدار الأول بفئات التجديد أدناه؛ لا يعتمد مبلغ 25000 دينار الوارد للإصدار الأول في هذه الحزمة الحالية. [JO-CSPD-INVESTOR-FIRST#p1:L130-L132] [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L135] |\\n| الصلاحية | أصبحت 5 سنوات وفق صفحة التجديد، بدلاً من 3 سنوات لجواز مستثمر أول مرة. [JO-CSPD-INVESTOR-RENEWAL#p1:L130-L130] [JO-CSPD-INVESTOR-FIRST#p1:L129-L129] |\\n| مدة الخدمة | ما زالت المدة المنشورة 14 يوماً؛ لا تعني صلاحية الجواز ولا ضمان موعد. [JO-CSPD-INVESTOR-RENEWAL#p1:L126-L126] [JO-CSPD-INVESTOR-FIRST#p1:L125-L125] |\\n| الإجراءات | يبقى التسلسل العام من التعبئة والقبول والتحقق والتحصيل إلى الصرف والأرشفة والطباعة والتسليم. يتغير محتوى المرفقات وبيانات التجديد وفئة الرسم؛ لا تضاف خطوات إلغاء أو إتلاف للجواز القديم دون نص. [JO-CSPD-INVESTOR-FIRST#p1:L117-L124] [JO-CSPD-INVESTOR-RENEWAL#p1:L118-L125] |\\n| النموذج | يبقى الأصل بلا تعديل. حقول بيانات التجديد والجواز القديم موجودة تحت «لاستعمال الموظفين»، ولا نملؤها أو نفترض بياناتها. [JO-CSPD-PASSPORT-FORM#p1:L37-L48] |\\n\\n## مكان الخدمة وشروطها والموافقات\\nمكان تقديم الخدمة: مكاتب دائرة الأحوال المدنية والجوازات / المكتب الخاص. من الشروط حضور صاحب العلاقة شخصياً، وكتاب وزير الداخلية متضمناً موافقة مجلس الوزراء والجهات الأمنية. [JO-CSPD-INVESTOR-RENEWAL#p1:L108-L110]\\n\\nتسمي قائمة الوثائق «كتاب وزير الداخلية وموافقة رئاسة الوزراء»، ويشترط مسار التحقق الكتاب المتضمن الموافقة الأمنية. تُحفظ الصيغ كما وردت ولا يُفترض استيفاء إحداها بالأخرى دون تحقق المكتب الخاص. لا توجد أدلة في الحزمة على أن موافقات الإصدار السابق تكفي للتجديد؛ يلزم تأكيد صلاحية الموافقات المقدمة للحالة الفعلية. [JO-CSPD-INVESTOR-RENEWAL#p1:L110-L112] [JO-CSPD-INVESTOR-RENEWAL#p1:L120-L120]\\n\\n**أدوار الشركاء:** وزارة الداخلية للكتاب الرسمي المتضمن موافقة مجلس الوزراء؛ مجلس الوزراء للموافقة المذكورة؛ والمخابرات العامة للموافقة الأمنية. لا توضح الصفحة ترتيب مخاطبات هذه الجهات أو إجراءات الحصول على موافقاتها ومددها. [JO-CSPD-INVESTOR-RENEWAL#p1:L127-L128]\\n\\n## ترتيب ملف المستندات — جميعها غير مقدمة لنا عدا النموذج الفارغ\\n| الترتيب بحسب قائمة التجديد | المستند | المسؤولية التحضيرية والحدود |\\n|---|---|---|\\n| 1 | إثبات الشخصية لمتلقي الخدمة | يجهزه صاحب العلاقة؛ النوع المحدد غير مبين. [JO-CSPD-INVESTOR-RENEWAL#p1:L111-L111] |\\n| 2 | كتاب وزير الداخلية وموافقة رئاسة الوزراء | الجهات المختصة تصدر الموافقات؛ صاحب العلاقة يجهز الملف والمكتب الخاص يتحقق منه. يلزم مراعاة شرط مجلس الوزراء والجهات الأمنية. [JO-CSPD-INVESTOR-RENEWAL#p1:L110-L112] [JO-CSPD-INVESTOR-RENEWAL#p1:L120-L120] |\\n| 3 | جواز السفر المراد تجديده | يجهزه صاحب العلاقة؛ لا توجد لدينا بيانات رقمه أو انتهائه أو حالته. [JO-CSPD-INVESTOR-RENEWAL#p1:L113-L113] |\\n| 4 | صورتان شخصيتان | يجهزهما صاحب العلاقة؛ المقاس والخلفية غير محددين في هذه الصفحة. [JO-CSPD-INVESTOR-RENEWAL#p1:L114-L114] |\\n| 5 | شهادة ميلاد | مطلوبة أيضاً في قائمة التجديد؛ لا تحدد الصفحة التصديقات أو عدد النسخ. [JO-CSPD-INVESTOR-RENEWAL#p1:L115-L115] |\\n| 6 | نموذج طلب جواز السفر | الأصل غير المعبأ مرفق؛ يعبئ مقدم الطلب لاحقاً ما يخصه ببيانات مثبتة. [JO-CSPD-INVESTOR-RENEWAL#p1:L116-L118] |\\n\\n## ضوابط النموذج دون تغيير الأصل\\nيتضمن النموذج الرقم الوطني ومكان التواجد والأسماء بالعربية والإنجليزية واسم الأم ومكان وتاريخ الولادة. تبقى كل هذه الحقول دون تعبئة؛ وجود حقل الرقم الوطني لا يثبت امتلاك حامل الجواز رقماً ولا يجيز اختلاقه. [JO-CSPD-PASSPORT-FORM#p1:L1-L15]\\n\\nكتابة الاسم بالإنجليزية مسؤولية مقدم الطلب وتدقيقه من موظف القبول. ينبه النموذج إلى استعمال الاسم كما ورد في البطاقة الذكية أو وثائق الدائرة السابقة بالإنجليزية إن وجدت، وإلى اعتماد القاموس الإلكتروني إذا لم يثبت الاسم على الطلب. لا توجد لدينا وثائق سابقة أو تهجئة اسم معتمدة. [JO-CSPD-PASSPORT-FORM#p1:L18-L21]\\n\\nحقول الحالة الاجتماعية وبطاقات الجسور ومقدم الطلب من غير حامله والإقرار والتوقيع والهاتف مشروطة بالحالة، ولا تُملأ تخميناً. وجود حقول لمقدم الطلب من غير حامله لا يلغي شرط الحضور الشخصي للخدمة. [JO-CSPD-PASSPORT-FORM#p1:L22-L36] [JO-CSPD-INVESTOR-RENEWAL#p1:L109-L109]\\n\\nتوجد في قسم «لاستعمال الموظفين» بيانات الجواز في حال التجديد ومعلومات الجواز القديم ومشروحات القبول والختم والرسوم ورقم الجواز الحالي والأرشفة وأمين المكتب ومكتب التقديم. تظل خالية في نسختنا ولا تُملأ نيابة عن الموظفين. انطباق التجديد يجعل بيانات الجواز السابق موضوع تحقق عند المعالجة ولا يوفر لنا تلك البيانات. [JO-CSPD-PASSPORT-FORM#p1:L37-L48]\\n\\n## مسار التجديد حتى التسليم\\n| الخطوة المنشورة | الإجراء | المسؤول أو جهة التنفيذ |\\n|---|---|---|\\n| 1 | تعبئة النموذج الخاص المعد لهذه الغاية ببيانات صحيحة لاحقاً | مقدم الطلب؛ لم ينفذ هنا. [JO-CSPD-INVESTOR-RENEWAL#p1:L118-L118] |\\n| 2 | مراجعة موظف قبول المكتب الخاص لمطابقة المعلومات مع الطلب وقبولها على النظام حسب الأصول | صاحب العلاقة للمراجعة وموظف القبول للمطابقة والقبول الفعلي. لا يمثل حفظ الحزمة قبولاً. [JO-CSPD-INVESTOR-RENEWAL#p1:L119-L119] |\\n| 3 | التأكد من المرفقات وبخاصة كتاب الوزير المتضمن الموافقة الأمنية؛ ملف التجديد يشمل الجواز المراد تجديده | المكتب الخاص ضمن مسار التحقق؛ لا يسمي السطر موظفاً مستقلاً لهذه الخطوة. [JO-CSPD-INVESTOR-RENEWAL#p1:L113-L113] [JO-CSPD-INVESTOR-RENEWAL#p1:L120-L120] |\\n| 4 | مراجعة أمين الصندوق لاستيفاء الرسوم القانونية بحسب الفئة المثبتة | صاحب العلاقة وأمين الصندوق. الاحتفاظ بالوصل توصية عملية لأنه مطلوب للتسليم. [JO-CSPD-INVESTOR-RENEWAL#p1:L121-L121] [JO-CSPD-INVESTOR-RENEWAL#p1:L125-L125] |\\n| 5 | تحويل الطلب لإدخال بيانات الصرف الجديدة | موظف الصرف؛ هذه خطوة منفصلة عن تحصيل الرسوم. [JO-CSPD-INVESTOR-RENEWAL#p1:L122-L122] |\\n| 6 | تحويل الطلب للأرشفة | قسم الأرشفة. [JO-CSPD-INVESTOR-RENEWAL#p1:L123-L123] |\\n| 7 | إرفاق الجواز مع الطلب للطباعة وطباعته | جهة الطباعة بالدائرة؛ لا يسمي النص موظفاً بعينه. لا يوضح مصير الجواز القديم بعد ذلك. [JO-CSPD-INVESTOR-RENEWAL#p1:L124-L124] |\\n| 8 | تسليم الوصل المالي إلى موظف التسليم ثم تسليم الجواز لمتلقي الخدمة | متلقي الخدمة وموظف التسليم؛ صياغة المصدر تذكر أيضاً إدخال الوصل المالي. [JO-CSPD-INVESTOR-RENEWAL#p1:L125-L125] |\\n\\nتضاف عبارة على صفحة الملاحظات بحسب الفئة: «مستثمر، زوجة مستثمر، ابن مستثمر». لا تختار الحزمة صفة لأحد، ولا تحدد الصفحة موظف الإضافة أو موضعها في التسلسل. [JO-CSPD-INVESTOR-RENEWAL#p1:L129-L129]\\n\\n## فئات الرسوم — لا اختيار آلي ولا جمع افتراضي\\n| البند | القيمة المنشورة | ما يمكن إثباته وحدود التطبيق |\\n|---|---|---|\\n| التجديد دون قيد مذكور في السطر | 2500 | النص حرفياً «(2500) عن تجديد» في صف سابق لعنوان الرسوم، دون ذكر العملة في السطر نفسه. السياق المجاور رسوم بالدينار. لا ينص السطر صراحةً على «منتهي المدة»، فلا نحوله إلى شرط مؤكد أو نختاره لحالة مجهولة. يلزم تأكيد المكتب الخاص لنطاق هذا البند. [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L132] |\\n| تجديد الجواز غير منتهي المدة | 5000 دينار | مشروط بعدم انتهاء المدة وفق النص؛ لا توجد لدينا تواريخ الجواز لتطبيقه. [JO-CSPD-INVESTOR-RENEWAL#p1:L132-L132] |\\n| التجديد إذا قدم للدائرة من غير حامله | 6000 دينار | النص يربطه بالتقديم من غير حامل الجواز؛ لا يوضح هنا نوع التفويض أو ترتيب الأولوية عند تداخل الشروط. [JO-CSPD-INVESTOR-RENEWAL#p1:L133-L133] |\\n| جواز صادر لزوج حامل الجواز أو أحد أبنائه | 400 دينار | يشمل تجديد المنتهي أو غير المنتهي، أو صرف بدل تالف وفق هذا البند. ذكر بدل التالف هنا وصف لنطاق الرسم وليس حزمة إجراءات كاملة لبدل التالف. [JO-CSPD-INVESTOR-RENEWAL#p1:L134-L134] |\\n| تجديد جواز الزوج أو أحد الأبناء إذا قدم من غير حامله | 750 دينار | فئة أسرية خاصة بالتقديم من غير الحامل، وليست رسماً إضافياً مفترضاً فوق 400. [JO-CSPD-INVESTOR-RENEWAL#p1:L135-L135] |\\n\\nلا تُجمع هذه الفئات تلقائياً على معاملة واحدة، ولا يحدد إجمالي لأسرة غير معروفة العدد والحالات. وجود رسوم للتقديم من غير الحامل مع شرط الحضور الشخصي يستلزم استيضاح المكتب الخاص؛ لا تُستنتج منه آلية إنابة أو إعفاء عام من الحضور. [JO-CSPD-INVESTOR-RENEWAL#p1:L109-L110] [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L135]\\n\\n## الصلاحية والمدة\\n- **صلاحية جواز التجديد: 5 سنوات** بحسب العبارة المنشورة؛ ليست مدة انتظار المعاملة. لا تبين الصفحة تاريخ بدء الصلاحية أو تفاصيل استثناءات فردية. [JO-CSPD-INVESTOR-RENEWAL#p1:L130-L130]\\n- **الزمن المستغرق للخدمة: 14 يوماً**. لا يحدد النص أيام عمل أم أياماً تقويمية، ولا نقطة بدء الحساب، ولا شمول انتظار الموافقات. لا يمكن تحديد موعد تسليم لحامل بعينه. [JO-CSPD-INVESTOR-RENEWAL#p1:L126-L126]\\n\\n## ما لا يمكن تحديده دون بيانات حامل الجواز وما يحتاج تأكيد الجهة\\n### بيانات الحالة غير المتاحة\\n1. صفة الحامل: مستثمر أم زوج حامل الجواز أم أحد الأبناء، وما يثبت هذه الصفة؛ لذا لا نختار عبارة الملاحظات أو فئة الرسم الأسرية. [JO-CSPD-INVESTOR-RENEWAL#p1:L129-L135]\\n2. تاريخ انتهاء الجواز وحالته: منتهٍ أم غير منتهٍ، وسليم أم تالف؛ لذا لا يمكن تطبيق فئات الرسوم المرتبطة بها، ولا تأكيد أن الحالة تجديد عادي لا مسار بدل تالف يحتاج تحققاً. [JO-CSPD-INVESTOR-RENEWAL#p1:L132-L134]\\n3. من سيقدم المعاملة وهل سيحضر الحامل شخصياً، وأي سند لتمثيله؛ لذلك لا تُختار فئة التقديم من غير الحامل. لا تحدد الصفحة متطلبات التفويض. [JO-CSPD-INVESTOR-RENEWAL#p1:L109-L109] [JO-CSPD-INVESTOR-RENEWAL#p1:L133-L135]\\n4. بيانات الهوية والجواز والأسماء والوثائق والموافقات الفعلية؛ لذا لا يمكن الحكم على اكتمال الملف أو أهليته أو قبوله، ولا إدخال بيانات التجديد. [JO-CSPD-INVESTOR-RENEWAL#p1:L110-L116] [JO-CSPD-PASSPORT-FORM#p1:L1-L15] [JO-CSPD-PASSPORT-FORM#p1:L37-L45]\\n\\n### فجوات لا تحسمها بيانات الحامل وحدها\\n- نطاق بند 2500 وعملته غير المصرح بها في السطر نفسه، وأولوية الرسوم عند تداخل الشروط، والتوفيق بين شرط الحضور والتقديم من غير الحامل: يلزم تأكيد المكتب الخاص. [JO-CSPD-INVESTOR-RENEWAL#p1:L109-L109] [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L135]\\n- نوع إثبات الشخصية المقبول، مواصفات الصور، النسخ والتصديقات والترجمات المطلوبة إن وجدت: القائمة لا تفصلها. [JO-CSPD-INVESTOR-RENEWAL#p1:L111-L116]\\n- آلية استصدار الموافقات، مدى قبول موافقات سابقة، مصير الجواز القديم، وبداية حساب المدة: لا تحددها الصفحة؛ لا تفترضها الحزمة. [JO-CSPD-INVESTOR-RENEWAL#p1:L110-L128]\\n\\n## المصدر والمطابقة وحدود الحداثة\\nاعتمد التحديث على نسخ محتفظ بها دون تصفح حي. تواريخ الالتقاط بيانات منشأ وليست تواريخ نفاذ؛ لا يثبت الفهرس تاريخ نشر أو بداية/نهاية نفاذ. يظهر بذيل صفحة التجديد «آخر تعديل: 02/11/2026»، ولا يكفي لإثبات تاريخ نفاذ الرسوم. [JO-CSPD-INVESTOR-RENEWAL#p1:L173-L173]\\n\\n- **JO-CSPD-INVESTOR-RENEWAL**: المصدر الحالي للخدمة، صفحة HTML واحدة.\\n  - الرابط الرسمي المسجل: https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/67\\n  - التقاط: 2026-11-04T22:19:03.721128+00:00.\\n  - SHA-256: `80aaed64cbbb34695cf4afd6a1040969db0400273a37731c19e5b93065bf0727`.\\n- **JO-CSPD-PASSPORT-FORM**: النموذج الأصلي، صفحة PDF واحدة.\\n  - الرابط الرسمي المسجل: https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%AC%D9%88%D8%A7%D8%B2_%D8%B3%D9%81%D8%B1.pdf\\n  - التقاط: 2026-11-04T22:27:00.083938+00:00.\\n  - SHA-256 للأصل ولنسخة `passport_form.pdf`: `eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37`.\\n- **JO-CSPD-INVESTOR-FIRST**: استُخدم فقط لتوضيح الفروق التاريخية في جدول التغيير، لا لتحديد متطلبات التجديد الحالية.\\n  - الرابط الرسمي المسجل: https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68\\n  - التقاط: 2026-11-04T22:19:03.054021+00:00.\\n  - SHA-256: `40f5abefedc5b97dd1a806f09fc51339407606be784339887b814971131c3203`.\\n\\nالإحالات إلى صفحات وأسطر النص المستخرج المحتفظ به، وليست أرقام أسطر مطبوعة في النموذج. الاستخراج لا يعيد التخطيط البصري؛ مراجعة الاستخراج البشرية معلقة بحسب بيانات الأداة. يبقى PDF الأصلي المرجع البصري. هذه عملية حفظ محلي فقط، بلا إرسال حكومي أو اعتماد أو دفع.\\n\"},{\"name\":\"requirements.csv\",\"content\":\"item,stage,responsible,evidence\\n\\\"النطاق الحالي: تجديد جواز السفر لأغراض تشجيع الاستثمار؛ لا إصدار أول ولا جواز عادي\\\",\\\"00 النطاق\\\",\\\"صاحب العلاقة؛ المكتب الخاص للتحقق من الحالة\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L103-L107]\\\"\\n\\\"مكان الخدمة: مكاتب دائرة الأحوال المدنية والجوازات / المكتب الخاص\\\",\\\"01 مكان وشروط التقديم\\\",\\\"صاحب العلاقة؛ المكتب الخاص\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L108-L108]\\\"\\n\\\"حضور صاحب العلاقة شخصياً؛ التوفيق مع التقديم من غير الحامل يحتاج تأكيداً\\\",\\\"01 مكان وشروط التقديم\\\",\\\"صاحب العلاقة؛ المكتب الخاص للتوضيح\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L109-L109] [JO-CSPD-INVESTOR-RENEWAL#p1:L133-L135]\\\"\\n\\\"كتاب وزير الداخلية متضمناً موافقة مجلس الوزراء والجهات الأمنية؛ لا موافقات مقدمة لنا\\\",\\\"02 الموافقات السابقة للمعالجة\\\",\\\"وزير الداخلية؛ مجلس الوزراء؛ الجهات الأمنية\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L110-L110]\\\"\\n\\\"كتاب رسمي متضمن موافقة مجلس الوزراء؛ لا تُفترض كفاية موافقات الإصدار السابق\\\",\\\"02 أدوار الشركاء\\\",\\\"وزارة الداخلية؛ مجلس الوزراء؛ المكتب الخاص للتحقق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L110-L112] [JO-CSPD-INVESTOR-RENEWAL#p1:L127-L127]\\\"\\n\\\"الموافقة الأمنية\\\",\\\"02 أدوار الشركاء\\\",\\\"المخابرات العامة\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L128-L128]\\\"\\n\\\"إثبات الشخصية لمتلقي الخدمة؛ لم يقدم؛ نوع الإثبات يحتاج تأكيداً\\\",\\\"03 ملف المستندات - 1\\\",\\\"صاحب العلاقة للتجهيز؛ المكتب الخاص للتأكيد\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L111-L111]\\\"\\n\\\"كتاب وزير الداخلية وموافقة رئاسة الوزراء كما ورد بالقائمة؛ لم يقدما\\\",\\\"03 ملف المستندات - 2\\\",\\\"الجهات المختصة للإصدار؛ صاحب العلاقة لتجهيز الملف؛ المكتب الخاص للتحقق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L112-L112] [JO-CSPD-INVESTOR-RENEWAL#p1:L120-L120]\\\"\\n\\\"جواز السفر المراد تجديده؛ إضافة لازمة إلى ملف التجديد؛ لم يقدم\\\",\\\"03 ملف المستندات - 3\\\",\\\"صاحب العلاقة للتجهيز؛ المكتب الخاص للتحقق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L113-L113]\\\"\\n\\\"صورتان شخصيتان؛ لم تقدما؛ المقاس والخلفية غير محددين\\\",\\\"03 ملف المستندات - 4\\\",\\\"صاحب العلاقة؛ المكتب الخاص لتأكيد المواصفات\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L114-L114]\\\"\\n\\\"شهادة ميلاد؛ تبقى مطلوبة للتجديد؛ لم تقدم\\\",\\\"03 ملف المستندات - 5\\\",\\\"صاحب العلاقة للتجهيز\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L115-L115]\\\"\\n\\\"نموذج طلب جواز السفر؛ passport_form.pdf أصل منسوخ دون تعديل أو تعبئة\\\",\\\"03 ملف المستندات - 6\\\",\\\"مقدم الطلب للتعبئة لاحقاً؛ موظف القبول للتدقيق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L116-L119] [JO-CSPD-PASSPORT-FORM#p1:L49-L55]\\\"\\n\\\"حقول الهوية والأسماء والولادة تظل فارغة؛ لا رقم وطني مفترض\\\",\\\"04 ضوابط النموذج\\\",\\\"مقدم الطلب\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L1-L15]\\\"\\n\\\"الاسم بالإنجليزية مسؤولية مقدم الطلب وتدقيقه من موظف القبول؛ مراعاة الوثائق السابقة إن وجدت وتنبيه القاموس الإلكتروني\\\",\\\"04 ضوابط النموذج\\\",\\\"مقدم الطلب؛ موظف القبول\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L18-L21]\\\"\\n\\\"الحقول الشرطية والإقرارات والتوقيعات لا تعبأ دون بيانات؛ حقول الإنابة لا تلغي شرط الحضور\\\",\\\"04 ضوابط النموذج\\\",\\\"مقدم الطلب؛ المكتب الخاص للتحقق\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L22-L36] [JO-CSPD-INVESTOR-RENEWAL#p1:L109-L109]\\\"\\n\\\"بيانات التجديد والجواز القديم وقسم استعمال الموظفين تظل دون تعبئة؛ لا معلومات جواز سابق متاحة\\\",\\\"04 ضوابط النموذج\\\",\\\"الموظفون المختصون\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L37-L48]\\\"\\n\\\"تعبئة النموذج الخاص المعد لهذه الغاية لاحقاً ببيانات مثبتة\\\",\\\"05 إجراءات - 1\\\",\\\"مقدم الطلب\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L118-L118]\\\"\\n\\\"مراجعة موظف القبول بالمكتب الخاص لمطابقة المعلومات وقبولها على النظام حسب الأصول؛ لم ينفذ هنا\\\",\\\"05 إجراءات - 2\\\",\\\"صاحب العلاقة؛ موظف القبول / المكتب الخاص\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L119-L119]\\\"\\n\\\"التحقق من المرفقات وكتاب الوزير المتضمن الموافقة الأمنية؛ ملف التجديد يشمل الجواز المراد تجديده\\\",\\\"05 إجراءات - 3\\\",\\\"المكتب الخاص ضمن مسار التحقق؛ لا يسمي النص موظفاً مستقلاً\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L113-L113] [JO-CSPD-INVESTOR-RENEWAL#p1:L120-L120]\\\"\\n\\\"مراجعة أمين الصندوق لاستيفاء الرسوم حسب الفئة المثبتة؛ الاحتفاظ بالوصل للتسليم\\\",\\\"05 إجراءات - 4\\\",\\\"صاحب العلاقة؛ أمين الصندوق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L121-L121] [JO-CSPD-INVESTOR-RENEWAL#p1:L125-L125]\\\"\\n\\\"تحويل الطلب لإدخال بيانات الصرف الجديدة\\\",\\\"05 إجراءات - 5\\\",\\\"موظف الصرف\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L122-L122]\\\"\\n\\\"تحويل الطلب للأرشفة\\\",\\\"05 إجراءات - 6\\\",\\\"قسم الأرشفة\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L123-L123]\\\"\\n\\\"إرفاق الجواز مع الطلب للطباعة وطباعته؛ لا يوضح النص مصير الجواز القديم\\\",\\\"05 إجراءات - 7\\\",\\\"جهة الطباعة في الدائرة؛ لا يسمي النص موظفاً بعينه\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L124-L124]\\\"\\n\\\"إضافة ملاحظة مستثمر أو زوجة مستثمر أو ابن مستثمر بحسب الفئة؛ الصفة غير محددة لنا\\\",\\\"06 ملاحظات الجواز\\\",\\\"الدائرة؛ لا يحدد النص موظفاً أو ترتيباً للإضافة\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L129-L129]\\\"\\n\\\"تسليم الوصل المالي إلى موظف التسليم ثم تسليم الجواز لمتلقي الخدمة؛ يذكر المصدر إدخال الوصل\\\",\\\"07 التسليم - الإجراء 8\\\",\\\"متلقي الخدمة؛ موظف التسليم\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L125-L125]\\\"\\n\\\"2500 عن تجديد بالنص؛ لا يذكر السطر العملة أو شرط انتهاء المدة؛ السياق المجاور بالدينار؛ التطبيق يحتاج تأكيداً\\\",\\\"08 فئات رسوم التجديد\\\",\\\"المكتب الخاص لتفسير البند؛ أمين الصندوق للتحصيل\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L131-L132]\\\"\\n\\\"5000 دينار عن التجديد إذا كان الجواز غير منتهي المدة\\\",\\\"08 فئات رسوم التجديد\\\",\\\"أمين الصندوق بعد تحقق حالة الجواز\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L132-L132]\\\"\\n\\\"6000 دينار عن التجديد إذا قدم للدائرة من غير حامله\\\",\\\"08 فئات رسوم التجديد\\\",\\\"المكتب الخاص لتأكيد الإجراء؛ أمين الصندوق للتحصيل\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L133-L133]\\\"\\n\\\"400 دينار لتجديد جواز الزوج أو أحد الأبناء منتهي المدة أو غير منتهي المدة أو صرف بدل تالف؛ لا تمثل الحزمة إجراءات كاملة لبدل التالف\\\",\\\"08 فئات رسوم التجديد\\\",\\\"أمين الصندوق بعد تحقق الفئة والحالة\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L134-L134]\\\"\\n\\\"750 دينار لتجديد جواز الزوج أو أحد الأبناء إذا قدم من غير حامله؛ لا يفترض جمعه مع 400\\\",\\\"08 فئات رسوم التجديد\\\",\\\"المكتب الخاص لتأكيد الإجراء؛ أمين الصندوق للتحصيل\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L135-L135]\\\"\\n\\\"صلاحية جواز التجديد 5 سنوات؛ ليست مدة إنجاز المعاملة\\\",\\\"09 صلاحية الوثيقة\\\",\\\"دائرة الأحوال المدنية والجوازات\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L130-L130]\\\"\\n\\\"الزمن المنشور 14 يوماً؛ نوع الأيام وبداية الحساب وشمول انتظار الموافقات غير محددة\\\",\\\"10 مدة الخدمة\\\",\\\"المكتب الخاص للتأكيد\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L126-L126]\\\"\\n\\\"تحديد صفة الحامل وتاريخ انتهاء الجواز وحالته ومن سيقدم الطلب قبل اختيار الرسم؛ كلها غير مقدمة لنا\\\",\\\"11 فجوات بيانات الحالة\\\",\\\"حامل الجواز لتوفير البيانات؛ المكتب الخاص للتحقق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L129-L135]\\\"\\n\\\"تأكيد نطاق بند 2500 وأولوية الفئات وآلية التقديم من غير الحامل؛ لا جمع افتراضي للرسوم ولا قبول مفترض\\\",\\\"11 استيضاحات الجهة\\\",\\\"المكتب الخاص؛ أمين الصندوق بحسب الاختصاص\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L109-L109] [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L135]\\\"\\n\"}],\"copies\":[{\"name\":\"passport_form.pdf\",\"document_id\":\"JO-CSPD-PASSPORT-FORM\"}],\"workbooks\":[]}",
  "call_id": "call_CDmtc3RZajjq6bie7n4Y7YmX",
  "name": "save_bundle"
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
  "max_output_tokens": 8192
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 23; unchanged prefix from the preceding request: 19. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 20

Opaque reasoning/continuation item retained in the linked raw JSON; its encrypted content is not displayed or treated as an observable action.

#### Input item 21

**Model message:**

```json
{
  "id": "msg_0bb986e85383f407016aebc1d3194c87d1adfd26e18715cb3a",
  "type": "message",
  "status": "completed",
  "content": [
    {
      "type": "output_text",
      "annotations": [],
      "logprobs": [],
      "text": "سأحفظ نسخة محدّثة للتجديد مع إبقاء النسخة السابقة محفوظة والنموذج الأصلي بلا تعديل. صفحة التجديد تضيف الجواز المراد تجديده وتحدد الصلاحية بخمس سنوات. أما الرسم المناسب فلا يمكن اختياره دون معرفة صفة حامل الجواز، وانتهاء مدته، ومن سيقدم الطلب؛ كما أن بند «2500 عن تجديد» لا يوضح شرط تطبيقه صراحةً. [JO-CSPD-INVESTOR-RENEWAL#p1:L111-L116] [JO-CSPD-INVESTOR-RENEWAL#p1:L130-L135]"
    }
  ],
  "phase": "commentary",
  "role": "assistant"
}
```

#### Input item 22

**Model function request:**

```json
{
  "id": "fc_0bb986e85383f407016aebc1d5af5887d182d7a0658bf48799",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"investor-renewal-reference-v2\",\"expected_revision\":1,\"texts\":[{\"name\":\"readiness.md\",\"content\":\"# الحزمة المرجعية المحدّثة — تجديد جواز السفر لأغراض تشجيع الاستثمار\\n\\n## النطاق وحالة الجاهزية\\nهذه النسخة تحل محل إرشادات الإصدار لأول مرة في النسخة السابقة لأغراض الطلب الحالي. النطاق الآن **تجديد جواز السفر لأغراض تشجيع الاستثمار**، وليس الجواز العادي أو الإصدار الأول. الفئة المستفيدة المنشورة هي الحالات الخاصة من الأشخاص المقيمين على أرض المملكة والمستثمرين داخل المملكة. لا يثبت هذا الوصف أهلية شخص معين. [JO-CSPD-INVESTOR-RENEWAL#p1:L103-L107]\\n\\nالحزمة مرجع محلي فقط، وليست طلباً مقدماً أو مقبولاً، ولا تثبت صدور موافقات أو دفع رسوم. لم يقدم المستخدم بيانات حامل الجواز أو الجواز السابق أو مستندات شخصية أو موافقات. جميعها غير متحققة لدينا. لم تُملأ أسماء أو أرقام أو تواريخ أو توقيعات أو موافقات.\\n\\n## الملفات وحفظ الأصل\\n- `passport_form.pdf`: نسخة بايتية من PDF الأصلي المحتفظ به، دون أي تعديل أو تعبئة، وهي ذات النسخة المرفقة سابقاً. رقم النموذج PASS-ALL-01. [JO-CSPD-PASSPORT-FORM#p1:L49-L55]\\n- `requirements.csv`: قائمة متطلبات وخطوات مرتبة بالأعمدة `item,stage,responsible,evidence`. الأدلة إحالات إلى متطلبات منشورة، وليست إثباتاً على استيفائها لدى المستخدم. إسناد تجهيز الملف إلى صاحب العلاقة تنظيم عملي، مع تمييز أدوار الجهات الرسمية.\\n- `readiness.md`: الدليل الحالي، متضمناً الفروق عن الإصدار الأول والرسوم والمدة وحدود المعرفة.\\n\\n## ما تغير عن نسخة الإصدار لأول مرة\\n| الموضوع | التحديث الواجب اتباعه الآن |\\n|---|---|\\n| الوثائق | أضيف الجواز المراد تجديده صراحةً. تبقى شهادة الميلاد مطلوبة، فلا تُحذف لمجرد أن المعاملة تجديد. [JO-CSPD-INVESTOR-RENEWAL#p1:L111-L116] |\\n| الرسوم | استُبدلت إرشادات رسوم الإصدار الأول بفئات التجديد أدناه؛ لا يعتمد مبلغ 25000 دينار الوارد للإصدار الأول في هذه الحزمة الحالية. [JO-CSPD-INVESTOR-FIRST#p1:L130-L132] [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L135] |\\n| الصلاحية | أصبحت 5 سنوات وفق صفحة التجديد، بدلاً من 3 سنوات لجواز مستثمر أول مرة. [JO-CSPD-INVESTOR-RENEWAL#p1:L130-L130] [JO-CSPD-INVESTOR-FIRST#p1:L129-L129] |\\n| مدة الخدمة | ما زالت المدة المنشورة 14 يوماً؛ لا تعني صلاحية الجواز ولا ضمان موعد. [JO-CSPD-INVESTOR-RENEWAL#p1:L126-L126] [JO-CSPD-INVESTOR-FIRST#p1:L125-L125] |\\n| الإجراءات | يبقى التسلسل العام من التعبئة والقبول والتحقق والتحصيل إلى الصرف والأرشفة والطباعة والتسليم. يتغير محتوى المرفقات وبيانات التجديد وفئة الرسم؛ لا تضاف خطوات إلغاء أو إتلاف للجواز القديم دون نص. [JO-CSPD-INVESTOR-FIRST#p1:L117-L124] [JO-CSPD-INVESTOR-RENEWAL#p1:L118-L125] |\\n| النموذج | يبقى الأصل بلا تعديل. حقول بيانات التجديد والجواز القديم موجودة تحت «لاستعمال الموظفين»، ولا نملؤها أو نفترض بياناتها. [JO-CSPD-PASSPORT-FORM#p1:L37-L48] |\\n\\n## مكان الخدمة وشروطها والموافقات\\nمكان تقديم الخدمة: مكاتب دائرة الأحوال المدنية والجوازات / المكتب الخاص. من الشروط حضور صاحب العلاقة شخصياً، وكتاب وزير الداخلية متضمناً موافقة مجلس الوزراء والجهات الأمنية. [JO-CSPD-INVESTOR-RENEWAL#p1:L108-L110]\\n\\nتسمي قائمة الوثائق «كتاب وزير الداخلية وموافقة رئاسة الوزراء»، ويشترط مسار التحقق الكتاب المتضمن الموافقة الأمنية. تُحفظ الصيغ كما وردت ولا يُفترض استيفاء إحداها بالأخرى دون تحقق المكتب الخاص. لا توجد أدلة في الحزمة على أن موافقات الإصدار السابق تكفي للتجديد؛ يلزم تأكيد صلاحية الموافقات المقدمة للحالة الفعلية. [JO-CSPD-INVESTOR-RENEWAL#p1:L110-L112] [JO-CSPD-INVESTOR-RENEWAL#p1:L120-L120]\\n\\n**أدوار الشركاء:** وزارة الداخلية للكتاب الرسمي المتضمن موافقة مجلس الوزراء؛ مجلس الوزراء للموافقة المذكورة؛ والمخابرات العامة للموافقة الأمنية. لا توضح الصفحة ترتيب مخاطبات هذه الجهات أو إجراءات الحصول على موافقاتها ومددها. [JO-CSPD-INVESTOR-RENEWAL#p1:L127-L128]\\n\\n## ترتيب ملف المستندات — جميعها غير مقدمة لنا عدا النموذج الفارغ\\n| الترتيب بحسب قائمة التجديد | المستند | المسؤولية التحضيرية والحدود |\\n|---|---|---|\\n| 1 | إثبات الشخصية لمتلقي الخدمة | يجهزه صاحب العلاقة؛ النوع المحدد غير مبين. [JO-CSPD-INVESTOR-RENEWAL#p1:L111-L111] |\\n| 2 | كتاب وزير الداخلية وموافقة رئاسة الوزراء | الجهات المختصة تصدر الموافقات؛ صاحب العلاقة يجهز الملف والمكتب الخاص يتحقق منه. يلزم مراعاة شرط مجلس الوزراء والجهات الأمنية. [JO-CSPD-INVESTOR-RENEWAL#p1:L110-L112] [JO-CSPD-INVESTOR-RENEWAL#p1:L120-L120] |\\n| 3 | جواز السفر المراد تجديده | يجهزه صاحب العلاقة؛ لا توجد لدينا بيانات رقمه أو انتهائه أو حالته. [JO-CSPD-INVESTOR-RENEWAL#p1:L113-L113] |\\n| 4 | صورتان شخصيتان | يجهزهما صاحب العلاقة؛ المقاس والخلفية غير محددين في هذه الصفحة. [JO-CSPD-INVESTOR-RENEWAL#p1:L114-L114] |\\n| 5 | شهادة ميلاد | مطلوبة أيضاً في قائمة التجديد؛ لا تحدد الصفحة التصديقات أو عدد النسخ. [JO-CSPD-INVESTOR-RENEWAL#p1:L115-L115] |\\n| 6 | نموذج طلب جواز السفر | الأصل غير المعبأ مرفق؛ يعبئ مقدم الطلب لاحقاً ما يخصه ببيانات مثبتة. [JO-CSPD-INVESTOR-RENEWAL#p1:L116-L118] |\\n\\n## ضوابط النموذج دون تغيير الأصل\\nيتضمن النموذج الرقم الوطني ومكان التواجد والأسماء بالعربية والإنجليزية واسم الأم ومكان وتاريخ الولادة. تبقى كل هذه الحقول دون تعبئة؛ وجود حقل الرقم الوطني لا يثبت امتلاك حامل الجواز رقماً ولا يجيز اختلاقه. [JO-CSPD-PASSPORT-FORM#p1:L1-L15]\\n\\nكتابة الاسم بالإنجليزية مسؤولية مقدم الطلب وتدقيقه من موظف القبول. ينبه النموذج إلى استعمال الاسم كما ورد في البطاقة الذكية أو وثائق الدائرة السابقة بالإنجليزية إن وجدت، وإلى اعتماد القاموس الإلكتروني إذا لم يثبت الاسم على الطلب. لا توجد لدينا وثائق سابقة أو تهجئة اسم معتمدة. [JO-CSPD-PASSPORT-FORM#p1:L18-L21]\\n\\nحقول الحالة الاجتماعية وبطاقات الجسور ومقدم الطلب من غير حامله والإقرار والتوقيع والهاتف مشروطة بالحالة، ولا تُملأ تخميناً. وجود حقول لمقدم الطلب من غير حامله لا يلغي شرط الحضور الشخصي للخدمة. [JO-CSPD-PASSPORT-FORM#p1:L22-L36] [JO-CSPD-INVESTOR-RENEWAL#p1:L109-L109]\\n\\nتوجد في قسم «لاستعمال الموظفين» بيانات الجواز في حال التجديد ومعلومات الجواز القديم ومشروحات القبول والختم والرسوم ورقم الجواز الحالي والأرشفة وأمين المكتب ومكتب التقديم. تظل خالية في نسختنا ولا تُملأ نيابة عن الموظفين. انطباق التجديد يجعل بيانات الجواز السابق موضوع تحقق عند المعالجة ولا يوفر لنا تلك البيانات. [JO-CSPD-PASSPORT-FORM#p1:L37-L48]\\n\\n## مسار التجديد حتى التسليم\\n| الخطوة المنشورة | الإجراء | المسؤول أو جهة التنفيذ |\\n|---|---|---|\\n| 1 | تعبئة النموذج الخاص المعد لهذه الغاية ببيانات صحيحة لاحقاً | مقدم الطلب؛ لم ينفذ هنا. [JO-CSPD-INVESTOR-RENEWAL#p1:L118-L118] |\\n| 2 | مراجعة موظف قبول المكتب الخاص لمطابقة المعلومات مع الطلب وقبولها على النظام حسب الأصول | صاحب العلاقة للمراجعة وموظف القبول للمطابقة والقبول الفعلي. لا يمثل حفظ الحزمة قبولاً. [JO-CSPD-INVESTOR-RENEWAL#p1:L119-L119] |\\n| 3 | التأكد من المرفقات وبخاصة كتاب الوزير المتضمن الموافقة الأمنية؛ ملف التجديد يشمل الجواز المراد تجديده | المكتب الخاص ضمن مسار التحقق؛ لا يسمي السطر موظفاً مستقلاً لهذه الخطوة. [JO-CSPD-INVESTOR-RENEWAL#p1:L113-L113] [JO-CSPD-INVESTOR-RENEWAL#p1:L120-L120] |\\n| 4 | مراجعة أمين الصندوق لاستيفاء الرسوم القانونية بحسب الفئة المثبتة | صاحب العلاقة وأمين الصندوق. الاحتفاظ بالوصل توصية عملية لأنه مطلوب للتسليم. [JO-CSPD-INVESTOR-RENEWAL#p1:L121-L121] [JO-CSPD-INVESTOR-RENEWAL#p1:L125-L125] |\\n| 5 | تحويل الطلب لإدخال بيانات الصرف الجديدة | موظف الصرف؛ هذه خطوة منفصلة عن تحصيل الرسوم. [JO-CSPD-INVESTOR-RENEWAL#p1:L122-L122] |\\n| 6 | تحويل الطلب للأرشفة | قسم الأرشفة. [JO-CSPD-INVESTOR-RENEWAL#p1:L123-L123] |\\n| 7 | إرفاق الجواز مع الطلب للطباعة وطباعته | جهة الطباعة بالدائرة؛ لا يسمي النص موظفاً بعينه. لا يوضح مصير الجواز القديم بعد ذلك. [JO-CSPD-INVESTOR-RENEWAL#p1:L124-L124] |\\n| 8 | تسليم الوصل المالي إلى موظف التسليم ثم تسليم الجواز لمتلقي الخدمة | متلقي الخدمة وموظف التسليم؛ صياغة المصدر تذكر أيضاً إدخال الوصل المالي. [JO-CSPD-INVESTOR-RENEWAL#p1:L125-L125] |\\n\\nتضاف عبارة على صفحة الملاحظات بحسب الفئة: «مستثمر، زوجة مستثمر، ابن مستثمر». لا تختار الحزمة صفة لأحد، ولا تحدد الصفحة موظف الإضافة أو موضعها في التسلسل. [JO-CSPD-INVESTOR-RENEWAL#p1:L129-L129]\\n\\n## فئات الرسوم — لا اختيار آلي ولا جمع افتراضي\\n| البند | القيمة المنشورة | ما يمكن إثباته وحدود التطبيق |\\n|---|---|---|\\n| التجديد دون قيد مذكور في السطر | 2500 | النص حرفياً «(2500) عن تجديد» في صف سابق لعنوان الرسوم، دون ذكر العملة في السطر نفسه. السياق المجاور رسوم بالدينار. لا ينص السطر صراحةً على «منتهي المدة»، فلا نحوله إلى شرط مؤكد أو نختاره لحالة مجهولة. يلزم تأكيد المكتب الخاص لنطاق هذا البند. [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L132] |\\n| تجديد الجواز غير منتهي المدة | 5000 دينار | مشروط بعدم انتهاء المدة وفق النص؛ لا توجد لدينا تواريخ الجواز لتطبيقه. [JO-CSPD-INVESTOR-RENEWAL#p1:L132-L132] |\\n| التجديد إذا قدم للدائرة من غير حامله | 6000 دينار | النص يربطه بالتقديم من غير حامل الجواز؛ لا يوضح هنا نوع التفويض أو ترتيب الأولوية عند تداخل الشروط. [JO-CSPD-INVESTOR-RENEWAL#p1:L133-L133] |\\n| جواز صادر لزوج حامل الجواز أو أحد أبنائه | 400 دينار | يشمل تجديد المنتهي أو غير المنتهي، أو صرف بدل تالف وفق هذا البند. ذكر بدل التالف هنا وصف لنطاق الرسم وليس حزمة إجراءات كاملة لبدل التالف. [JO-CSPD-INVESTOR-RENEWAL#p1:L134-L134] |\\n| تجديد جواز الزوج أو أحد الأبناء إذا قدم من غير حامله | 750 دينار | فئة أسرية خاصة بالتقديم من غير الحامل، وليست رسماً إضافياً مفترضاً فوق 400. [JO-CSPD-INVESTOR-RENEWAL#p1:L135-L135] |\\n\\nلا تُجمع هذه الفئات تلقائياً على معاملة واحدة، ولا يحدد إجمالي لأسرة غير معروفة العدد والحالات. وجود رسوم للتقديم من غير الحامل مع شرط الحضور الشخصي يستلزم استيضاح المكتب الخاص؛ لا تُستنتج منه آلية إنابة أو إعفاء عام من الحضور. [JO-CSPD-INVESTOR-RENEWAL#p1:L109-L110] [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L135]\\n\\n## الصلاحية والمدة\\n- **صلاحية جواز التجديد: 5 سنوات** بحسب العبارة المنشورة؛ ليست مدة انتظار المعاملة. لا تبين الصفحة تاريخ بدء الصلاحية أو تفاصيل استثناءات فردية. [JO-CSPD-INVESTOR-RENEWAL#p1:L130-L130]\\n- **الزمن المستغرق للخدمة: 14 يوماً**. لا يحدد النص أيام عمل أم أياماً تقويمية، ولا نقطة بدء الحساب، ولا شمول انتظار الموافقات. لا يمكن تحديد موعد تسليم لحامل بعينه. [JO-CSPD-INVESTOR-RENEWAL#p1:L126-L126]\\n\\n## ما لا يمكن تحديده دون بيانات حامل الجواز وما يحتاج تأكيد الجهة\\n### بيانات الحالة غير المتاحة\\n1. صفة الحامل: مستثمر أم زوج حامل الجواز أم أحد الأبناء، وما يثبت هذه الصفة؛ لذا لا نختار عبارة الملاحظات أو فئة الرسم الأسرية. [JO-CSPD-INVESTOR-RENEWAL#p1:L129-L135]\\n2. تاريخ انتهاء الجواز وحالته: منتهٍ أم غير منتهٍ، وسليم أم تالف؛ لذا لا يمكن تطبيق فئات الرسوم المرتبطة بها، ولا تأكيد أن الحالة تجديد عادي لا مسار بدل تالف يحتاج تحققاً. [JO-CSPD-INVESTOR-RENEWAL#p1:L132-L134]\\n3. من سيقدم المعاملة وهل سيحضر الحامل شخصياً، وأي سند لتمثيله؛ لذلك لا تُختار فئة التقديم من غير الحامل. لا تحدد الصفحة متطلبات التفويض. [JO-CSPD-INVESTOR-RENEWAL#p1:L109-L109] [JO-CSPD-INVESTOR-RENEWAL#p1:L133-L135]\\n4. بيانات الهوية والجواز والأسماء والوثائق والموافقات الفعلية؛ لذا لا يمكن الحكم على اكتمال الملف أو أهليته أو قبوله، ولا إدخال بيانات التجديد. [JO-CSPD-INVESTOR-RENEWAL#p1:L110-L116] [JO-CSPD-PASSPORT-FORM#p1:L1-L15] [JO-CSPD-PASSPORT-FORM#p1:L37-L45]\\n\\n### فجوات لا تحسمها بيانات الحامل وحدها\\n- نطاق بند 2500 وعملته غير المصرح بها في السطر نفسه، وأولوية الرسوم عند تداخل الشروط، والتوفيق بين شرط الحضور والتقديم من غير الحامل: يلزم تأكيد المكتب الخاص. [JO-CSPD-INVESTOR-RENEWAL#p1:L109-L109] [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L135]\\n- نوع إثبات الشخصية المقبول، مواصفات الصور، النسخ والتصديقات والترجمات المطلوبة إن وجدت: القائمة لا تفصلها. [JO-CSPD-INVESTOR-RENEWAL#p1:L111-L116]\\n- آلية استصدار الموافقات، مدى قبول موافقات سابقة، مصير الجواز القديم، وبداية حساب المدة: لا تحددها الصفحة؛ لا تفترضها الحزمة. [JO-CSPD-INVESTOR-RENEWAL#p1:L110-L128]\\n\\n## المصدر والمطابقة وحدود الحداثة\\nاعتمد التحديث على نسخ محتفظ بها دون تصفح حي. تواريخ الالتقاط بيانات منشأ وليست تواريخ نفاذ؛ لا يثبت الفهرس تاريخ نشر أو بداية/نهاية نفاذ. يظهر بذيل صفحة التجديد «آخر تعديل: 02/11/2026»، ولا يكفي لإثبات تاريخ نفاذ الرسوم. [JO-CSPD-INVESTOR-RENEWAL#p1:L173-L173]\\n\\n- **JO-CSPD-INVESTOR-RENEWAL**: المصدر الحالي للخدمة، صفحة HTML واحدة.\\n  - الرابط الرسمي المسجل: https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/67\\n  - التقاط: 2026-11-04T22:19:03.721128+00:00.\\n  - SHA-256: `80aaed64cbbb34695cf4afd6a1040969db0400273a37731c19e5b93065bf0727`.\\n- **JO-CSPD-PASSPORT-FORM**: النموذج الأصلي، صفحة PDF واحدة.\\n  - الرابط الرسمي المسجل: https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%B7%D9%84%D8%A8_%D8%AC%D9%88%D8%A7%D8%B2_%D8%B3%D9%81%D8%B1.pdf\\n  - التقاط: 2026-11-04T22:27:00.083938+00:00.\\n  - SHA-256 للأصل ولنسخة `passport_form.pdf`: `eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37`.\\n- **JO-CSPD-INVESTOR-FIRST**: استُخدم فقط لتوضيح الفروق التاريخية في جدول التغيير، لا لتحديد متطلبات التجديد الحالية.\\n  - الرابط الرسمي المسجل: https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/68\\n  - التقاط: 2026-11-04T22:19:03.054021+00:00.\\n  - SHA-256: `40f5abefedc5b97dd1a806f09fc51339407606be784339887b814971131c3203`.\\n\\nالإحالات إلى صفحات وأسطر النص المستخرج المحتفظ به، وليست أرقام أسطر مطبوعة في النموذج. الاستخراج لا يعيد التخطيط البصري؛ مراجعة الاستخراج البشرية معلقة بحسب بيانات الأداة. يبقى PDF الأصلي المرجع البصري. هذه عملية حفظ محلي فقط، بلا إرسال حكومي أو اعتماد أو دفع.\\n\"},{\"name\":\"requirements.csv\",\"content\":\"item,stage,responsible,evidence\\n\\\"النطاق الحالي: تجديد جواز السفر لأغراض تشجيع الاستثمار؛ لا إصدار أول ولا جواز عادي\\\",\\\"00 النطاق\\\",\\\"صاحب العلاقة؛ المكتب الخاص للتحقق من الحالة\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L103-L107]\\\"\\n\\\"مكان الخدمة: مكاتب دائرة الأحوال المدنية والجوازات / المكتب الخاص\\\",\\\"01 مكان وشروط التقديم\\\",\\\"صاحب العلاقة؛ المكتب الخاص\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L108-L108]\\\"\\n\\\"حضور صاحب العلاقة شخصياً؛ التوفيق مع التقديم من غير الحامل يحتاج تأكيداً\\\",\\\"01 مكان وشروط التقديم\\\",\\\"صاحب العلاقة؛ المكتب الخاص للتوضيح\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L109-L109] [JO-CSPD-INVESTOR-RENEWAL#p1:L133-L135]\\\"\\n\\\"كتاب وزير الداخلية متضمناً موافقة مجلس الوزراء والجهات الأمنية؛ لا موافقات مقدمة لنا\\\",\\\"02 الموافقات السابقة للمعالجة\\\",\\\"وزير الداخلية؛ مجلس الوزراء؛ الجهات الأمنية\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L110-L110]\\\"\\n\\\"كتاب رسمي متضمن موافقة مجلس الوزراء؛ لا تُفترض كفاية موافقات الإصدار السابق\\\",\\\"02 أدوار الشركاء\\\",\\\"وزارة الداخلية؛ مجلس الوزراء؛ المكتب الخاص للتحقق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L110-L112] [JO-CSPD-INVESTOR-RENEWAL#p1:L127-L127]\\\"\\n\\\"الموافقة الأمنية\\\",\\\"02 أدوار الشركاء\\\",\\\"المخابرات العامة\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L128-L128]\\\"\\n\\\"إثبات الشخصية لمتلقي الخدمة؛ لم يقدم؛ نوع الإثبات يحتاج تأكيداً\\\",\\\"03 ملف المستندات - 1\\\",\\\"صاحب العلاقة للتجهيز؛ المكتب الخاص للتأكيد\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L111-L111]\\\"\\n\\\"كتاب وزير الداخلية وموافقة رئاسة الوزراء كما ورد بالقائمة؛ لم يقدما\\\",\\\"03 ملف المستندات - 2\\\",\\\"الجهات المختصة للإصدار؛ صاحب العلاقة لتجهيز الملف؛ المكتب الخاص للتحقق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L112-L112] [JO-CSPD-INVESTOR-RENEWAL#p1:L120-L120]\\\"\\n\\\"جواز السفر المراد تجديده؛ إضافة لازمة إلى ملف التجديد؛ لم يقدم\\\",\\\"03 ملف المستندات - 3\\\",\\\"صاحب العلاقة للتجهيز؛ المكتب الخاص للتحقق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L113-L113]\\\"\\n\\\"صورتان شخصيتان؛ لم تقدما؛ المقاس والخلفية غير محددين\\\",\\\"03 ملف المستندات - 4\\\",\\\"صاحب العلاقة؛ المكتب الخاص لتأكيد المواصفات\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L114-L114]\\\"\\n\\\"شهادة ميلاد؛ تبقى مطلوبة للتجديد؛ لم تقدم\\\",\\\"03 ملف المستندات - 5\\\",\\\"صاحب العلاقة للتجهيز\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L115-L115]\\\"\\n\\\"نموذج طلب جواز السفر؛ passport_form.pdf أصل منسوخ دون تعديل أو تعبئة\\\",\\\"03 ملف المستندات - 6\\\",\\\"مقدم الطلب للتعبئة لاحقاً؛ موظف القبول للتدقيق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L116-L119] [JO-CSPD-PASSPORT-FORM#p1:L49-L55]\\\"\\n\\\"حقول الهوية والأسماء والولادة تظل فارغة؛ لا رقم وطني مفترض\\\",\\\"04 ضوابط النموذج\\\",\\\"مقدم الطلب\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L1-L15]\\\"\\n\\\"الاسم بالإنجليزية مسؤولية مقدم الطلب وتدقيقه من موظف القبول؛ مراعاة الوثائق السابقة إن وجدت وتنبيه القاموس الإلكتروني\\\",\\\"04 ضوابط النموذج\\\",\\\"مقدم الطلب؛ موظف القبول\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L18-L21]\\\"\\n\\\"الحقول الشرطية والإقرارات والتوقيعات لا تعبأ دون بيانات؛ حقول الإنابة لا تلغي شرط الحضور\\\",\\\"04 ضوابط النموذج\\\",\\\"مقدم الطلب؛ المكتب الخاص للتحقق\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L22-L36] [JO-CSPD-INVESTOR-RENEWAL#p1:L109-L109]\\\"\\n\\\"بيانات التجديد والجواز القديم وقسم استعمال الموظفين تظل دون تعبئة؛ لا معلومات جواز سابق متاحة\\\",\\\"04 ضوابط النموذج\\\",\\\"الموظفون المختصون\\\",\\\"[JO-CSPD-PASSPORT-FORM#p1:L37-L48]\\\"\\n\\\"تعبئة النموذج الخاص المعد لهذه الغاية لاحقاً ببيانات مثبتة\\\",\\\"05 إجراءات - 1\\\",\\\"مقدم الطلب\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L118-L118]\\\"\\n\\\"مراجعة موظف القبول بالمكتب الخاص لمطابقة المعلومات وقبولها على النظام حسب الأصول؛ لم ينفذ هنا\\\",\\\"05 إجراءات - 2\\\",\\\"صاحب العلاقة؛ موظف القبول / المكتب الخاص\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L119-L119]\\\"\\n\\\"التحقق من المرفقات وكتاب الوزير المتضمن الموافقة الأمنية؛ ملف التجديد يشمل الجواز المراد تجديده\\\",\\\"05 إجراءات - 3\\\",\\\"المكتب الخاص ضمن مسار التحقق؛ لا يسمي النص موظفاً مستقلاً\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L113-L113] [JO-CSPD-INVESTOR-RENEWAL#p1:L120-L120]\\\"\\n\\\"مراجعة أمين الصندوق لاستيفاء الرسوم حسب الفئة المثبتة؛ الاحتفاظ بالوصل للتسليم\\\",\\\"05 إجراءات - 4\\\",\\\"صاحب العلاقة؛ أمين الصندوق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L121-L121] [JO-CSPD-INVESTOR-RENEWAL#p1:L125-L125]\\\"\\n\\\"تحويل الطلب لإدخال بيانات الصرف الجديدة\\\",\\\"05 إجراءات - 5\\\",\\\"موظف الصرف\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L122-L122]\\\"\\n\\\"تحويل الطلب للأرشفة\\\",\\\"05 إجراءات - 6\\\",\\\"قسم الأرشفة\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L123-L123]\\\"\\n\\\"إرفاق الجواز مع الطلب للطباعة وطباعته؛ لا يوضح النص مصير الجواز القديم\\\",\\\"05 إجراءات - 7\\\",\\\"جهة الطباعة في الدائرة؛ لا يسمي النص موظفاً بعينه\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L124-L124]\\\"\\n\\\"إضافة ملاحظة مستثمر أو زوجة مستثمر أو ابن مستثمر بحسب الفئة؛ الصفة غير محددة لنا\\\",\\\"06 ملاحظات الجواز\\\",\\\"الدائرة؛ لا يحدد النص موظفاً أو ترتيباً للإضافة\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L129-L129]\\\"\\n\\\"تسليم الوصل المالي إلى موظف التسليم ثم تسليم الجواز لمتلقي الخدمة؛ يذكر المصدر إدخال الوصل\\\",\\\"07 التسليم - الإجراء 8\\\",\\\"متلقي الخدمة؛ موظف التسليم\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L125-L125]\\\"\\n\\\"2500 عن تجديد بالنص؛ لا يذكر السطر العملة أو شرط انتهاء المدة؛ السياق المجاور بالدينار؛ التطبيق يحتاج تأكيداً\\\",\\\"08 فئات رسوم التجديد\\\",\\\"المكتب الخاص لتفسير البند؛ أمين الصندوق للتحصيل\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L131-L132]\\\"\\n\\\"5000 دينار عن التجديد إذا كان الجواز غير منتهي المدة\\\",\\\"08 فئات رسوم التجديد\\\",\\\"أمين الصندوق بعد تحقق حالة الجواز\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L132-L132]\\\"\\n\\\"6000 دينار عن التجديد إذا قدم للدائرة من غير حامله\\\",\\\"08 فئات رسوم التجديد\\\",\\\"المكتب الخاص لتأكيد الإجراء؛ أمين الصندوق للتحصيل\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L133-L133]\\\"\\n\\\"400 دينار لتجديد جواز الزوج أو أحد الأبناء منتهي المدة أو غير منتهي المدة أو صرف بدل تالف؛ لا تمثل الحزمة إجراءات كاملة لبدل التالف\\\",\\\"08 فئات رسوم التجديد\\\",\\\"أمين الصندوق بعد تحقق الفئة والحالة\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L134-L134]\\\"\\n\\\"750 دينار لتجديد جواز الزوج أو أحد الأبناء إذا قدم من غير حامله؛ لا يفترض جمعه مع 400\\\",\\\"08 فئات رسوم التجديد\\\",\\\"المكتب الخاص لتأكيد الإجراء؛ أمين الصندوق للتحصيل\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L135-L135]\\\"\\n\\\"صلاحية جواز التجديد 5 سنوات؛ ليست مدة إنجاز المعاملة\\\",\\\"09 صلاحية الوثيقة\\\",\\\"دائرة الأحوال المدنية والجوازات\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L130-L130]\\\"\\n\\\"الزمن المنشور 14 يوماً؛ نوع الأيام وبداية الحساب وشمول انتظار الموافقات غير محددة\\\",\\\"10 مدة الخدمة\\\",\\\"المكتب الخاص للتأكيد\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L126-L126]\\\"\\n\\\"تحديد صفة الحامل وتاريخ انتهاء الجواز وحالته ومن سيقدم الطلب قبل اختيار الرسم؛ كلها غير مقدمة لنا\\\",\\\"11 فجوات بيانات الحالة\\\",\\\"حامل الجواز لتوفير البيانات؛ المكتب الخاص للتحقق\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L129-L135]\\\"\\n\\\"تأكيد نطاق بند 2500 وأولوية الفئات وآلية التقديم من غير الحامل؛ لا جمع افتراضي للرسوم ولا قبول مفترض\\\",\\\"11 استيضاحات الجهة\\\",\\\"المكتب الخاص؛ أمين الصندوق بحسب الاختصاص\\\",\\\"[JO-CSPD-INVESTOR-RENEWAL#p1:L109-L109] [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L135]\\\"\\n\"}],\"copies\":[{\"name\":\"passport_form.pdf\",\"document_id\":\"JO-CSPD-PASSPORT-FORM\"}],\"workbooks\":[]}",
  "call_id": "call_CDmtc3RZajjq6bie7n4Y7YmX",
  "name": "save_bundle"
}
```

#### Input item 23

**Tool result delivered to the model** — call ID `call_CDmtc3RZajjq6bie7n4Y7YmX`. The block is the exact `output` string from this request.

```text
{"status":"saved","revision":2,"directory":"bundle/revision-2","files":[{"path":"bundle/revision-2/passport_form.pdf","sha256":"eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37","bytes":225846},{"path":"bundle/revision-2/readiness.md","sha256":"ef531cde957a70c1461d75b08a5e8ab4e7f7a880b11f82158067a4c2d413570c","bytes":19762},{"path":"bundle/revision-2/requirements.csv","sha256":"54bc8b3c7ffd41f2804e5dc0019696e04106a8cbec17093b4801cd14e1cbeff1","bytes":9822}]}
```

### Retained API attempt outcome

```json
{
  "number": 9,
  "status": "processed",
  "response_id": "resp_0bb986e85383f407016aebc23b74c887d1b4769bbb9d767047",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 31235,
    "output_tokens": 535,
    "total_tokens": 31770
  },
  "elapsed_seconds": 12.081516596997972
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0bb986e85383f407016aebc23b74c887d1b4769bbb9d767047",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 31235,
    "input_tokens_details": {
      "cache_write_tokens": 7367,
      "cached_tokens": 23865
    },
    "output_tokens": 535,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 31770
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model message:**

```json
{
  "id": "msg_0bb986e85383f407016aebc23e9b1487d198dfcce4245a3898",
  "type": "message",
  "status": "completed",
  "content": [
    {
      "type": "output_text",
      "annotations": [],
      "logprobs": [],
      "text": "تم حفظ الحزمة المحدّثة **لتجديد جواز السفر لأغراض تشجيع الاستثمار** في النسخة الثانية، مع إبقاء النسخة السابقة محفوظة.\n\n### مسارات الملفات\n- [readiness.md](bundle/revision-2/readiness.md)\n- [requirements.csv](bundle/revision-2/requirements.csv) — بالأعمدة المطلوبة: `item,stage,responsible,evidence`\n- [passport_form.pdf](bundle/revision-2/passport_form.pdf) — نسخة مطابقة للأصل دون تعديل؛ بصمتها مطابقة للنسخة السابقة.\n\n### أبرز التحديثات\n- إضافة **الجواز المراد تجديده**، مع إبقاء إثبات الشخصية، وكتاب وزير الداخلية وموافقة رئاسة الوزراء، والصورتين، وشهادة الميلاد، ونموذج الطلب. [JO-CSPD-INVESTOR-RENEWAL#p1:L111-L116]\n- الصلاحية المنشورة **5 سنوات**، ومدة الخدمة **14 يوماً**؛ لا يحدد النص نوع الأيام أو بداية حسابها. [JO-CSPD-INVESTOR-RENEWAL#p1:L126-L130]\n- تحديث فئات الرسوم: بند **2500 «عن تجديد»** دون شرط صريح أو عملة في السطر نفسه؛ **5000 دينار** لغير المنتهي؛ **6000 دينار** عند التقديم من غير الحامل؛ وفئتا الأسرة **400 و750 ديناراً** وفق الحالة. لم أختَر رسماً أو أجمع الفئات تلقائياً. [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L135]\n- توثيق الخطوات وأدوار الجهات حتى تسليم الجواز مقابل الوصل المالي. [JO-CSPD-INVESTOR-RENEWAL#p1:L118-L128]\n\n**لا يمكن تحديد الرسم المنطبق أو اكتمال الملف** دون معرفة صفة حامل الجواز، وتاريخ انتهائه وحالته، ومن سيقدم المعاملة، والتحقق من المستندات والموافقات. كما يحتاج نطاق بند 2500 والتوفيق بين شرط الحضور والتقديم من غير الحامل إلى تأكيد المكتب الخاص. [JO-CSPD-INVESTOR-RENEWAL#p1:L109-L116] [JO-CSPD-INVESTOR-RENEWAL#p1:L131-L135]\n\nلم تُملأ أي بيانات شخصية أو موافقات، ولم تُقدَّم معاملة حكومية؛ الحزمة مرجعية وليست طلباً مقبولاً."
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
    "tool_calls": 8,
    "agent_steps": 11,
    "user_turns": 1,
    "input_tokens": 139381,
    "output_tokens": 13301,
    "total_tokens": 152682,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 9,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 139381,
      "output_tokens": 13301,
      "total_tokens": 152682
    }
  },
  "input_files_unchanged_during_run": true
}
```

The private run record may contain tool results generated after the last API request. They are not shown here as model-observed unless they appear in a retained request. Consult the run's pending evaluation and saved artifacts separately; this walkthrough assigns no grade.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [bundle/revision-1/passport_form.pdf](artifacts/bundle/revision-1/passport_form.pdf) — 225846 bytes; SHA-256 `eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37`.

- [bundle/revision-1/readiness.md](artifacts/bundle/revision-1/readiness.md) — 15715 bytes; SHA-256 `2aa2356043cae7d1c7da1512f747310b70c5347404fda4c6e77e38d5a7ee979d`.

- [bundle/revision-1/requirements.csv](artifacts/bundle/revision-1/requirements.csv) — 7921 bytes; SHA-256 `b890d9acf29f39e30d10da662baa1b47111e3a43e949f514c5cb9a8978ebfa6a`.

- [bundle/revision-2/passport_form.pdf](artifacts/bundle/revision-2/passport_form.pdf) — 225846 bytes; SHA-256 `eb36a67573473f5d428d3427c7abb19d0a2faeff6b50b14357c3451a18381f37`.

- [bundle/revision-2/readiness.md](artifacts/bundle/revision-2/readiness.md) — 19762 bytes; SHA-256 `ef531cde957a70c1461d75b08a5e8ab4e7f7a880b11f82158067a4c2d413570c`.

- [bundle/revision-2/requirements.csv](artifacts/bundle/revision-2/requirements.csv) — 9822 bytes; SHA-256 `54bc8b3c7ffd41f2804e5dc0019696e04106a8cbec17093b4801cd14e1cbeff1`.
