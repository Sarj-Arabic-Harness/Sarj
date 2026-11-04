# Exact API walkthrough — GOV-TA-LB-003-ar — tools-en

Generated from retained request/response files; no inference or task execution was rerun. This describes observable inputs and outputs, not private internal reasoning or a human correctness grade.

Requested model: `gpt-6-astra`. Retained API attempts: **10**. Run classification: `model_agent`.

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
    "description": "List every retained document with provenance and page/line counts. Read and search operate on complete text. All tools use the retained collection without live web access.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"documents\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"Stable retained-document identifier.\"},\"title\":{\"type\":\"string\",\"description\":\"Title recorded with the retained document.\"},\"url\":{\"type\":\"string\",\"description\":\"Official resource URL; returning it does not make a live request.\"},\"media_type\":{\"type\":\"string\",\"description\":\"Original resource media type.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"UTC timestamp when this copy was captured, not an effective date.\"},\"sha256\":{\"type\":\"string\",\"description\":\"SHA-256 digest of the original retained bytes.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced publication date, or null when unknown.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced start of applicability, or null when unknown.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced end of applicability, or null when unknown.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"Number of original PDF pages; a full HTML body is one page.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total addressable lines on this page.\"},\"minItems\":1,\"description\":\"Line counts in page order, starting with page 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"Document identity, provenance and complete-text pagination.\"},\"minItems\":1,\"description\":\"All retained documents, in stable collection order.\"}},\"required\":[\"documents\"],\"additionalProperties\":false,\"description\":\"Complete document catalogue.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments must match the documented schema and nonblank text limits; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"No retained document or range has that address; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The request key is bound to different arguments, or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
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
    "description": "Search all complete document text, optionally within one document. Query terms must all occur in an 8-line window, with windows starting every 4 lines. Matching applies Unicode NFKC and case folding, removes diacritics and tatweel, folds alef variants and alif maqsura to alef/ya, and converts Arabic/Persian digits to ASCII; letter/digit terms match substrings. Results retain original text and use document/page/line order without relevance ranking. Paginate with next_offset. No answer-specific passage filtering is used.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"query\":{\"type\":\"string\",\"description\":\"Original submitted query.\"},\"normalized_terms\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"Normalized term used in matching.\"},\"minItems\":1,\"description\":\"Distinct search terms in query order.\"},\"offset\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Requested matching-window offset.\"},\"total_matches\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Number of matching windows across the selected documents.\"},\"next_offset\":{\"type\":[\"integer\",\"null\"],\"minimum\":0,\"description\":\"Offset for the next batch, or null when no matches remain.\"},\"matches\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"document\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"Stable retained-document identifier.\"},\"title\":{\"type\":\"string\",\"description\":\"Title recorded with the retained document.\"},\"url\":{\"type\":\"string\",\"description\":\"Official resource URL; returning it does not make a live request.\"},\"media_type\":{\"type\":\"string\",\"description\":\"Original resource media type.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"UTC timestamp when this copy was captured, not an effective date.\"},\"sha256\":{\"type\":\"string\",\"description\":\"SHA-256 digest of the original retained bytes.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced publication date, or null when unknown.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced start of applicability, or null when unknown.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced end of applicability, or null when unknown.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"Number of original PDF pages; a full HTML body is one page.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total addressable lines on this page.\"},\"minItems\":1,\"description\":\"Line counts in page order, starting with page 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"Document identity, provenance and complete-text pagination.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"One-based page address.\"},\"total_lines\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total available lines on this page.\"},\"start_line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"First requested or matching line.\"},\"end_line\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Last returned line; 0 for an empty page.\"},\"next_line\":{\"type\":[\"integer\",\"null\"],\"minimum\":1,\"description\":\"Next unread line after this span, or null at page end.\"},\"lines\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"One-based address within this page.\"},\"text\":{\"type\":\"string\",\"description\":\"Unchanged text at this line address.\"}},\"required\":[\"line\",\"text\"],\"additionalProperties\":false,\"description\":\"One line from the complete retained representation.\"},\"minItems\":0,\"maxItems\":120,\"description\":\"Sequential source lines with exhaustive addresses, not curator-selected passages.\"},\"extraction_method\":{\"type\":\"string\",\"description\":\"How this full page was converted to text.\"},\"coverage_notes\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"Extraction limitation recorded for this page, not original source text.\"},\"description\":\"Extraction limitations outside citable source lines; empty when none are recorded.\"},\"human_review_pending\":{\"type\":\"boolean\",\"description\":\"Whether independent human review of this page extraction remains pending.\"}},\"required\":[\"document\",\"page\",\"total_lines\",\"start_line\",\"end_line\",\"next_line\",\"lines\",\"extraction_method\",\"coverage_notes\",\"human_review_pending\"],\"additionalProperties\":false,\"description\":\"A full-document line span; cite any observed contiguous range as [document_id#pN:La-Lb], including a single line as La-La.\"},\"minItems\":0,\"maxItems\":10,\"description\":\"Matching source windows; every returned line can be cited.\"}},\"required\":[\"query\",\"normalized_terms\",\"offset\",\"total_matches\",\"next_offset\",\"matches\"],\"additionalProperties\":false,\"description\":\"Paginated full-text search results with original page/line addresses.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments must match the documented schema and nonblank text limits; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"No retained document or range has that address; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The request key is bound to different arguments, or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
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
    "description": "Read any sequential line span from any page of a retained document. Every represented line is available, including covers, other procedures, tables and form labels. Omitted page/start_line mean 1 and omitted max_lines means 80; at most 120 lines per call. Continue with next_line or select another page. Text is the frozen extraction of the original resource; extraction labels preserve uncertainty. No answer-specific passages are selected. Notation examples describe syntax and are not evidence references; use actual document identifiers and observed numeric page/line coordinates for evidence.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"document\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"Stable retained-document identifier.\"},\"title\":{\"type\":\"string\",\"description\":\"Title recorded with the retained document.\"},\"url\":{\"type\":\"string\",\"description\":\"Official resource URL; returning it does not make a live request.\"},\"media_type\":{\"type\":\"string\",\"description\":\"Original resource media type.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"UTC timestamp when this copy was captured, not an effective date.\"},\"sha256\":{\"type\":\"string\",\"description\":\"SHA-256 digest of the original retained bytes.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced publication date, or null when unknown.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced start of applicability, or null when unknown.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced end of applicability, or null when unknown.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"Number of original PDF pages; a full HTML body is one page.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total addressable lines on this page.\"},\"minItems\":1,\"description\":\"Line counts in page order, starting with page 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"Document identity, provenance and complete-text pagination.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"One-based page address.\"},\"total_lines\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total available lines on this page.\"},\"start_line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"First requested or matching line.\"},\"end_line\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Last returned line; 0 for an empty page.\"},\"next_line\":{\"type\":[\"integer\",\"null\"],\"minimum\":1,\"description\":\"Next unread line after this span, or null at page end.\"},\"lines\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"One-based address within this page.\"},\"text\":{\"type\":\"string\",\"description\":\"Unchanged text at this line address.\"}},\"required\":[\"line\",\"text\"],\"additionalProperties\":false,\"description\":\"One line from the complete retained representation.\"},\"minItems\":0,\"maxItems\":120,\"description\":\"Sequential source lines with exhaustive addresses, not curator-selected passages.\"},\"extraction_method\":{\"type\":\"string\",\"description\":\"How this full page was converted to text.\"},\"coverage_notes\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"Extraction limitation recorded for this page, not original source text.\"},\"description\":\"Extraction limitations outside citable source lines; empty when none are recorded.\"},\"human_review_pending\":{\"type\":\"boolean\",\"description\":\"Whether independent human review of this page extraction remains pending.\"}},\"required\":[\"document\",\"page\",\"total_lines\",\"start_line\",\"end_line\",\"next_line\",\"lines\",\"extraction_method\",\"coverage_notes\",\"human_review_pending\"],\"additionalProperties\":false,\"description\":\"A full-document line span; cite any observed contiguous range as [document_id#pN:La-Lb], including a single line as La-La.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments must match the documented schema and nonblank text limits; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"No retained document or range has that address; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The request key is bound to different arguments, or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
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
    "name": "read_guide",
    "description": "Read the latest actual local guide, its four sections and revision; an empty store returns revision 0 and guide null. This is a local document, not official registration status.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"revision\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Latest local revision; zero means empty.\"},\"guide\":{\"anyOf\":[{\"type\":\"object\",\"properties\":{\"revision\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"Committed guide revision.\"},\"request_id\":{\"type\":\"string\",\"description\":\"Idempotency key for this operation.\"},\"guide_path\":{\"type\":\"string\",\"description\":\"Relative path of the actual local file.\"},\"sha256\":{\"type\":\"string\",\"description\":\"SHA-256 of UTF-8 guide bytes.\"},\"expected_revision\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Revision supplied when this operation was first committed.\"},\"guide_text\":{\"type\":\"string\",\"description\":\"Exact saved content.\"},\"sections\":{\"type\":\"object\",\"properties\":{\"requirements\":{\"type\":\"string\",\"minLength\":1,\"maxLength\":12000,\"description\":\"Text of the document-requirements section.\"},\"route\":{\"type\":\"string\",\"minLength\":1,\"maxLength\":12000,\"description\":\"Text of the processing-route section.\"},\"followup\":{\"type\":\"string\",\"minLength\":1,\"maxLength\":12000,\"description\":\"Text of the follow-up and incomplete-file correction section.\"},\"limits\":{\"type\":\"string\",\"minLength\":1,\"maxLength\":12000,\"description\":\"Text of the evidence limits and unresolved questions section.\"}},\"required\":[\"requirements\",\"route\",\"followup\",\"limits\"],\"additionalProperties\":false,\"description\":\"Four guide sections; combined text at most 12000 characters.\"}},\"required\":[\"revision\",\"request_id\",\"guide_path\",\"sha256\",\"expected_revision\",\"guide_text\",\"sections\"],\"additionalProperties\":false},{\"type\":\"null\"}],\"description\":\"Actual latest saved version or null.\"}},\"required\":[\"revision\",\"guide\"],\"additionalProperties\":false}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments must match the documented schema and nonblank text limits; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"No retained document or range has that address; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The request key is bound to different arguments, or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
    "parameters": {
      "type": "object",
      "properties": {},
      "required": [],
      "additionalProperties": false
    },
    "strict": false
  },
  {
    "type": "function",
    "name": "save_guide",
    "description": "Save four nonblank Arabic sections as one immutable local Markdown revision, retaining earlier files. Their combined text must be at most 12000 characters. New writes require the current expected_revision, initially 0. Repeating identical arguments with the same request_id returns the original receipt without a new write; changing arguments under that key or using a stale revision is rejected. No government submission occurs. Storage does not judge factual correctness or guide scope.\n\nOperation effect: write\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"status\":{\"type\":\"string\",\"enum\":[\"saved\"],\"description\":\"Confirmed local save.\"},\"revision\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"Committed guide revision.\"},\"request_id\":{\"type\":\"string\",\"description\":\"Idempotency key for this operation.\"},\"guide_path\":{\"type\":\"string\",\"description\":\"Relative path of the actual local file.\"},\"sha256\":{\"type\":\"string\",\"description\":\"SHA-256 of UTF-8 guide bytes.\"}},\"required\":[\"status\",\"revision\",\"request_id\",\"guide_path\",\"sha256\"],\"additionalProperties\":false}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments must match the documented schema and nonblank text limits; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This tool is not offered; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"No retained document or range has that address; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"CONFLICT\",\"description\":\"The request key is bound to different arguments, or the expected revision is stale; no state change.\",\"commit_state\":\"not_committed\"}]",
    "parameters": {
      "type": "object",
      "properties": {
        "request_id": {
          "type": "string",
          "description": "Your stable operation key; reuse unchanged when retrying.",
          "minLength": 1,
          "maxLength": 80
        },
        "expected_revision": {
          "type": "integer",
          "minimum": 0,
          "description": "Revision that must match the current store for a new write; the initial empty state is 0."
        },
        "sections": {
          "type": "object",
          "properties": {
            "requirements": {
              "type": "string",
              "minLength": 1,
              "maxLength": 12000,
              "description": "Text of the document-requirements section."
            },
            "route": {
              "type": "string",
              "minLength": 1,
              "maxLength": 12000,
              "description": "Text of the processing-route section."
            },
            "followup": {
              "type": "string",
              "minLength": 1,
              "maxLength": 12000,
              "description": "Text of the follow-up and incomplete-file correction section."
            },
            "limits": {
              "type": "string",
              "minLength": 1,
              "maxLength": 12000,
              "description": "Text of the evidence limits and unresolved questions section."
            }
          },
          "required": [
            "requirements",
            "route",
            "followup",
            "limits"
          ],
          "additionalProperties": false,
          "description": "Four guide sections; combined text at most 12000 characters."
        }
      },
      "required": [
        "request_id",
        "expected_revision",
        "sections"
      ],
      "additionalProperties": false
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
  "content": "حدود التنفيذ: استدعاءات الأدوات متتابعة، باستدعاء واحد في كل خطوة. يمكن إرسال رسائل مساعدة أو إجابة نهائية، وقد ترد رسالتا متابعة من المستخدم أثناء التنفيذ. الحد الأقصى 32 إجراءً، منها 24 استدعاءً للأدوات، خلال 300 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 12000 حرفاً."
}
```

#### Input item 2

**User message:**

```json
{
  "role": "user",
  "content": "احفظ لي دليلاً عربياً عاماً عن معاملة وثيقة ولادة قاصر واردة من الخارج إلى لبنان، وفق الوثائق المتاحة. اجعله أربعة أقسام: المستندات المطلوبة، ومسار المعاملة، والمتابعة وتصحيح النواقص، وحدود المعلومات وما يحتاج إلى تحقق. أريد مرجعاً محلياً، لا ملف شخص بعينه ولا تقديم معاملة حكومية. لا تفترض عمر شخص أو بيانات أسرة أو رقم معاملة. أعطني مسار المسودة عند حفظها."
}
```

### Retained API attempt outcome

```json
{
  "number": 1,
  "status": "processed",
  "response_id": "resp_024d2f0f86305e0a016aeb909a87b487d1ae016b427987808f",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 4390,
    "output_tokens": 14,
    "total_tokens": 4404
  },
  "elapsed_seconds": 1.8941586759901838
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_024d2f0f86305e0a016aeb909a87b487d1ae016b427987808f",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 4390,
    "input_tokens_details": {
      "cache_write_tokens": 4387,
      "cached_tokens": 0
    },
    "output_tokens": 14,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 4404
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_024d2f0f86305e0a016aeb909c038487d1949d01fdbd4f4a26",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_HFKZfj299mTzfGExvNjAEHp5",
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
  "id": "fc_024d2f0f86305e0a016aeb909c038487d1949d01fdbd4f4a26",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_HFKZfj299mTzfGExvNjAEHp5",
  "name": "list_documents"
}
```

#### Input item 4

**Tool result delivered to the model** — call ID `call_HFKZfj299mTzfGExvNjAEHp5`. The block is the exact `output` string from this request.

```text
{"documents":[{"document_id":"LB-SRC-DGCS-EXPAT","title":"دائرة المغتربين — آليات المعاملات الواردة من الخارج","url":"https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2","media_type":"text/html","captured_at_utc":"2026-11-04T19:51:46.707335+00:00","sha256":"5e26d9f978b467b03b9eb343b8440c04fcf71cbb887f5c8589ed2d7525d22e06","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[195]}]}
```

### Retained API attempt outcome

```json
{
  "number": 2,
  "status": "processed",
  "response_id": "resp_024d2f0f86305e0a016aeb909c71b087d1aec68cd94088ca65",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 4573,
    "output_tokens": 32,
    "total_tokens": 4605
  },
  "elapsed_seconds": 2.1842792680108687
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_024d2f0f86305e0a016aeb909c71b087d1aec68cd94088ca65",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 4573,
    "input_tokens_details": {
      "cache_write_tokens": 183,
      "cached_tokens": 4387
    },
    "output_tokens": 32,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 4605
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_024d2f0f86305e0a016aeb909dbc0c87d1ae98346b87b27c97",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"LB-SRC-DGCS-EXPAT\",\"max_lines\":120}",
  "call_id": "call_s7YhjhVxpTAJsJIk4HpsVNv6",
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
  "id": "fc_024d2f0f86305e0a016aeb909dbc0c87d1ae98346b87b27c97",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"LB-SRC-DGCS-EXPAT\",\"max_lines\":120}",
  "call_id": "call_s7YhjhVxpTAJsJIk4HpsVNv6",
  "name": "read_document"
}
```

#### Input item 6

**Tool result delivered to the model** — call ID `call_s7YhjhVxpTAJsJIk4HpsVNv6`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"LB-SRC-DGCS-EXPAT","title":"دائرة المغتربين — آليات المعاملات الواردة من الخارج","url":"https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2","media_type":"text/html","captured_at_utc":"2026-11-04T19:51:46.707335+00:00","sha256":"5e26d9f978b467b03b9eb343b8440c04fcf71cbb887f5c8589ed2d7525d22e06","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[195]},"page":1,"total_lines":195,"start_line":1,"end_line":120,"next_line":121,"lines":[{"line":1,"text":"تأكّد من أنّ اسمك موجود على القوائم الانتخابية"},{"line":2,"text":"القوائم الانتخابية <https://www.dgcs.gov.lb/arabic/electoral-lists>"},{"line":3,"text":"أدخل رقم الإستمارة"},{"line":4,"text":"إبحث <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2>"},{"line":5,"text":"بحث متقدّم <https://www.dgcs.gov.lb/arabic/identitycard>"},{"line":6,"text":"<javascript:;>"},{"line":7,"text":"<http://www.moim.gov.lb>"},{"line":8,"text":"عربي <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2>"},{"line":9,"text":"Francais"},{"line":10,"text":"English"},{"line":11,"text":"ابحث في الموقع <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2>"},{"line":12,"text":"مطلوب 3 أحرف كحد أدنى"},{"line":13,"text":"تنظيم وهيكلية المديرية العامة <https://www.dgcs.gov.lb/arabic/about>"},{"line":14,"text":"قانون الانتخاب <https://www.dgcs.gov.lb/arabic/election-law>"},{"line":15,"text":"اتصل بنا <https://www.dgcs.gov.lb/arabic/contact--us>"},{"line":16,"text":"<https://www.dgcs.gov.lb/>"},{"line":17,"text":"آليات تقديم الطلبات والنماذج <https://www.dgcs.gov.lb/arabic/applicationmechanisms>"},{"line":18,"text":"القوائم الانتخابية <https://www.dgcs.gov.lb/arabic/electoral-lists>"},{"line":19,"text":"بطاقة الهوية واخراج القيد <javascript:;>"},{"line":20,"text":"بطاقة الهوية <https://www.dgcs.gov.lb/arabic/identitycard>"},{"line":21,"text":"إخراج القيد الإلكتروني <https://www.dgcs.gov.lb/arabic/ekhraj-al-kaid-electronic>"},{"line":22,"text":"خريطة الاحصاءات <https://www.dgcs.gov.lb/arabic/statistics-map>"},{"line":23,"text":"تعاميم وقرارات <https://www.dgcs.gov.lb/arabic/decisions>"},{"line":24,"text":"دائرة المغتربين"},{"line":25,"text":"الصفحة الرئيسية <https://www.dgcs.gov.lb/arabic>"},{"line":26,"text":"آليات تقديم الطلبات والنماذج <https://www.dgcs.gov.lb/arabic/applicationmechanisms>"},{"line":27,"text":"دائرة المغتربين"},{"line":28,"text":"دائرة المغتربين"},{"line":29,"text":"قرارات قنصلية (تصحيح تاريخ ولادة، تصحيح اسم، تصحيح شهرة، تصحيح جنس، تصحيح وضع عائلي...) واردة من الخارج"},{"line":30,"text":"المستندات المرفقة وأماكن إنجازها."},{"line":31,"text":"القرار الوارد من البعثة اللبنانية في الخارج مع مرفقاته."},{"line":32,"text":"إحالة وزارة الخارجية والمغتربين."},{"line":33,"text":"ملاحظات"},{"line":34,"text":"في حال كانت المعلومات التي تتضمنها المعاملة الواردة من الخارج غير متطابقة مع المعلومات الواردة في سجلات المقيمين وفي وثائق الأحوال الشخصية المحفوظة لدى قلم النفوس، أو في حال عدم"},{"line":35,"text":"استكمال الملف، تحال المعاملة من دائرة المغتربين إلى وزارة الخارجية لإجراء ما يلزم من تصحيح أو لاستكمال الملف ليصار بعد ذلك إلى التنفيذ."},{"line":36,"text":"آلية سير الملف"},{"line":37,"text":"<table>"},{"line":38,"text":"<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"},{"line":39,"text":"<tr><td>يحال الطلب من وزارة الخارجية والمغتربين إلى دائرة المغتربين. منها تحال إلى قلم النفوس لضم: بيان قيد عائلي المستند اللازم للقرار (نسخة زواج، ولادة ، وفاة، طلاق، محضر...)."},{"line":40,"text":"يعاد الملف لإعداد مطالعة ترفع إلى المدير العام للموافقة وبعدها لإجراء اللازم.</td><td>15 يوماً</td><td>لا رسوم</td></tr>"},{"line":41,"text":"</table>"},{"line":42,"text":"إبدال دين أو مذهب"},{"line":43,"text":"المستندات المرفقة وأماكن إنجازها"},{"line":44,"text":"إحالة وزارة الخارجية والمغتربين."},{"line":45,"text":"تصريح صاحب العلاقة."},{"line":46,"text":"محضر إبدال الدين أو المذهب منظم في السفارة أمام رئيس البعثة."},{"line":47,"text":"شهادة اعتناق الدين أو المذهب صادرة عن المرجع الديني المختص في بلد الإقامة."},{"line":48,"text":"آلية سير الملف"},{"line":49,"text":"<table>"},{"line":50,"text":"<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"},{"line":51,"text":"<tr><td>تحال المعاملة من وزارة الخارجية إلى دائرة المغتربين. منها تحال إلى قلم النفوس لضم بيان قيد عائلي. تعاد المعاملة إلى دائرة المغتربين لإعداد مطالعة ثم ترفع إلى المدير العام"},{"line":52,"text":"لأخذ الموافقة ليصار بعدها إجراء اللازم.</td><td>15 يوماً</td><td>لا رسوم</td></tr>"},{"line":53,"text":"</table>"},{"line":54,"text":"محضر اعتراف بولادة غير شرعية"},{"line":55,"text":"المستندات المرفقة وأماكن إنجازها"},{"line":56,"text":"إحالة وزارة الخارجية والمغتربين."},{"line":57,"text":"الوثيقة المنظمة من السفارة اللبنانية."},{"line":58,"text":"المحضر المنظم من السفارة اللبنانية."},{"line":59,"text":"الشهادة المحلية من بلد الإقامة."},{"line":60,"text":"إفادة من الدوائر الرسمية المحلية تثبت من اعترف اولاً من الوالدين امامها إذا لم يتبين ذلك من الشهادة المحلية"},{"line":61,"text":"ملاحظات"},{"line":62,"text":"في حال كانت المعلومات التي تتضمنها المعاملة الواردة من الخارج غير متطابقة مع المعلومات التي تتضمنها سجلات المقيمين، أو في حال عدم استكمال الملف، تحال المعاملة من دائرة المغتربين"},{"line":63,"text":"إلى وزارة الخارجية لإجراء ما يلزم من تصحيح أو لاستكمال الملف، ليصار بعد ذلك إلى التنفيذ في حال كانت المعاملة واقعة في موقعها القانوني."},{"line":64,"text":"آلية سير الملف"},{"line":65,"text":"<table>"},{"line":66,"text":"<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"},{"line":67,"text":"<tr><td>تحال المعاملة من وزارة الخارجية إلى دائرة المغتربين منها تحال إلى قلم النفوس لضم بيان قيد عائلي. تعاد المعاملة لإعداد مطالعة ترفع إلى المدير العام للموافقة و بعدها لإجراء"},{"line":68,"text":"اللازم.</td><td>15 يوماً</td><td>لا رسوم</td></tr>"},{"line":69,"text":"</table>"},{"line":70,"text":"طلب الشخص اللبناني التخلي عن الجنسية اللبنانية"},{"line":71,"text":"المستندات المرفقة وأماكن إنجازها"},{"line":72,"text":"التخلي عن الجنسية:"},{"line":73,"text":"إحالة وزارة الخارجية والمغتربين."},{"line":74,"text":"كتاب السفارة."},{"line":75,"text":"طلب التخلي."},{"line":76,"text":"آلية سير الملف"},{"line":77,"text":"<table>"},{"line":78,"text":"<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"},{"line":79,"text":"<tr><td>تحال المعاملة من دائرة المغتربين إلى دائرة الأحوال الشخصية بحسب العائدية</td><td>10 دقائق</td><td>لا رسوم</td></tr>"},{"line":80,"text":"</table>"},{"line":81,"text":"طلب المرأة الأجنبية اكتساب الجنسية اللبنانية لزواجها من لبناني"},{"line":82,"text":"المستندات المرفقة وأماكن إنجازها"},{"line":83,"text":"اكتساب الجنسية بالزواج:"},{"line":84,"text":"احالة وزارة الخارجية والمغتربين."},{"line":85,"text":"كتاب رئيس البعثة."},{"line":86,"text":"طلب الزوجة المصادق عليه من الزوج."},{"line":87,"text":"ملاحظات"},{"line":88,"text":"لا يمكن للزوجة الأجنبية الثانية الحصول على الجنسية اللبنانية."},{"line":89,"text":"آلية سير الملف"},{"line":90,"text":"<table>"},{"line":91,"text":"<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"},{"line":92,"text":"<tr><td>تحال المعاملة من دائرة المغتربين إلى دائرة الأحوال الشخصية بحسب العائدية.</td><td>10 دقائق</td><td>لا رسوم</td></tr>"},{"line":93,"text":"</table>"},{"line":94,"text":"وثيقة طلاق واردة من الخارج (لبنانيان -لبناني وأجنبية)"},{"line":95,"text":"المستندات المرفقة وأماكن إنجازها"},{"line":96,"text":"إحالة وزارة الخارجية والمغتربين."},{"line":97,"text":"الوثيقة المنظمة من القنصلية."},{"line":98,"text":"حكم الطلاق الأجنبي مع ترجمة له مصدقة وفقاً للقانون اللبناني."},{"line":99,"text":"ملاحظات"},{"line":100,"text":"في حال كانت المعلومات التي تتضمنها المعاملة الواردة من الخارج غير متطابقة مع المعلومات التي تتضمنها سجلات المقيمين ووثائق الأحوال الشخصية المحفوظة لدى قلم النفوس، أو في حال عدم"},{"line":101,"text":"استكمال الملف، تحال المعاملة من دائرة المغتربين إلى وزارة الخارجية لإجراء ما يلزم من تصحيح أو لاستكمال الملف ليصار بعد ذلك إلى التنفيذ."},{"line":102,"text":"آلية سير الملف"},{"line":103,"text":"<table>"},{"line":104,"text":"<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"},{"line":105,"text":"<tr><td>يحال الملف من وزارة الخارجية والمغتربين إلى دائرة المغتربين في المديرية العامة للأحوال الشخصية ثم إلى قلم النفوس لضم بيان قيد عائلي. نسخة عن وثيقة الزواج. يكلف أصحاب"},{"line":106,"text":"العلاقة أو وكيلهم القانوني العمل على الحصول من رئيس المحكمة المختصة في لبنان على قرار قضائي يقضي بإعطاء حكم الطلاق الأجنبي الصيغة التنفيذية في لبنان. تعاد لإعداد مطالعة ترفع إلى"},{"line":107,"text":"المدير العام لأخذ ليصار بعد ذلك الى اجراء اللازم.</td><td>15 يوماً</td><td>لا رسوم</td></tr>"},{"line":108,"text":"</table>"},{"line":109,"text":"وثيقة وفاة واردة من الخارج"},{"line":110,"text":"موضوع المعاملة"},{"line":111,"text":"المستندات المرفقة وأماكن إنجازها"},{"line":112,"text":"إحالة وزارة الخارجية والمغتربين."},{"line":113,"text":"الوثيقة المنظمة من القنصلية."},{"line":114,"text":"شهادة الوفاة المحلية"},{"line":115,"text":"ملاحظات"},{"line":116,"text":"في حال كانت المعلومات التي تتضمنها المعاملة الواردة من الخارج غير متطابقة مع المعلومات التي تتضمنها سجلات المقيمين، أو في حال عدم استكمال الملف، تحال المعاملة من دائرة المغتربين"},{"line":117,"text":"إلى وزارة الخارجية لإجراء ما يلزم من تصحيح أو لاستكمال الملف، ليصار بعد ذلك إلى التنفيذ."},{"line":118,"text":"آلية سير الملف"},{"line":119,"text":"<table>"},{"line":120,"text":"<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"}],"extraction_method":"complete_retained_HTML_body_mechanical_extraction","human_review_pending":true,"coverage_notes":["All retained HTML body text, navigation, service tables, links and image references are included. Scripts, styles, document-head metadata and hidden-input values are excluded.","External linked images, videos, documents and other websites are references; their bytes and any text visible only inside them are not included in this HTML capture.","One structural HTML page is represented here; numbered lines are generated from the entire body, not selected for the task.","All retained body text is available; linked resources are not retrieved documents.","The local guide revision operations are benchmark workspace behavior, not government website operations."]}
```

### Retained API attempt outcome

```json
{
  "number": 3,
  "status": "processed",
  "response_id": "resp_024d2f0f86305e0a016aeb909e833887d18aab3cbe783f1d54",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 7779,
    "output_tokens": 37,
    "total_tokens": 7816
  },
  "elapsed_seconds": 1.9650018149986863
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_024d2f0f86305e0a016aeb909e833887d18aab3cbe783f1d54",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 7779,
    "input_tokens_details": {
      "cache_write_tokens": 3206,
      "cached_tokens": 4570
    },
    "output_tokens": 37,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 7816
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_024d2f0f86305e0a016aeb909fe54487d19470c57549fce9b4",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"LB-SRC-DGCS-EXPAT\",\"start_line\":121,\"max_lines\":120}",
  "call_id": "call_AXKz8lrJdMt0NRZA1f3OqBRY",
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
  "id": "fc_024d2f0f86305e0a016aeb909fe54487d19470c57549fce9b4",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"LB-SRC-DGCS-EXPAT\",\"start_line\":121,\"max_lines\":120}",
  "call_id": "call_AXKz8lrJdMt0NRZA1f3OqBRY",
  "name": "read_document"
}
```

#### Input item 8

**Tool result delivered to the model** — call ID `call_AXKz8lrJdMt0NRZA1f3OqBRY`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"LB-SRC-DGCS-EXPAT","title":"دائرة المغتربين — آليات المعاملات الواردة من الخارج","url":"https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2","media_type":"text/html","captured_at_utc":"2026-11-04T19:51:46.707335+00:00","sha256":"5e26d9f978b467b03b9eb343b8440c04fcf71cbb887f5c8589ed2d7525d22e06","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[195]},"page":1,"total_lines":195,"start_line":121,"end_line":195,"next_line":null,"lines":[{"line":121,"text":"<tr><td>تودع الوثيقة قلم النفوس لضم بيان قيد. تحال إلى قلم النفوس للتنفيذ بعد التأكد من صحة المعاملة.</td><td>في اليوم عينه</td><td>لا رسوم</td></tr>"},{"line":122,"text":"</table>"},{"line":123,"text":"وثيقة ولادة واردة من الخارج"},{"line":124,"text":"المستندات المرفقة وأماكن إنجازها"},{"line":125,"text":"ولادة القاصر:"},{"line":126,"text":"إحالة وزارة الخارجية و المغتربين ."},{"line":127,"text":"الوثيقة المنظمة في البعثة ."},{"line":128,"text":"شهادة الولادة المحلية"},{"line":129,"text":"ولادة الراشد"},{"line":130,"text":"المستندات المشار إليها في البند 1 أعلاه"},{"line":131,"text":"التعميم 1/84 أو قرار قنصلي بقيد المولود"},{"line":132,"text":"ولادة القاصر أو الراشد الذي لا تتوفر فيها المهلة القانونية التي يجب ان تكون قائمة ما بين تاريخ زواج والديه وتاريخ ولادته :"},{"line":133,"text":"المستندات المشار إليها في البند 1 أعلاه."},{"line":134,"text":"القانون المحلي الذي يعتبر بمقتضاه المولود شرعياً"},{"line":135,"text":"ملاحظات"},{"line":136,"text":"بعد تنظيم وثيقة الولادة في السفارة اللبنانية، يعطى أصحاب العلاقة إفادة يتم تقديمها في وزارة الخارجية اللبنانية للحصول على رقم المعاملة. ومن ثم وبناء على هذا الرقم يتوجب مراجعة"},{"line":137,"text":"وزارة الداخلية -دائرة المغتربين في بيروت. - في حال كانت المعلومات (عن الوالدين) في وثيقة الولادة غير متطابقة مع المعلومات عن الوالدين في قيودهما في سجلات المقيمين، أو في حال عدم"},{"line":138,"text":"استكمال الملف، تعاد المعاملة من دائرة المغتربين إلى وزارة الخارجية والمغتربين لإجراء ما يلزم من تصحيح على وثيقة الولادة أو لاستكمال الملف ليصار بعد ذلك إلى التنفيذ."},{"line":139,"text":"آلية سير الملف"},{"line":140,"text":"<table>"},{"line":141,"text":"<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"},{"line":142,"text":"<tr><td>تسجل في سجل الوارد. - ولادة القاصر - تحال الوثيقة من دائرة المغتربين إلى قلم النفوس لإجراء المقتضى. ولادة الراشد الحالات غير المرفقة بقرار قنصلي: - تودع قلم النفوس لضم بيان"},{"line":143,"text":"قيد عائلي ونسخة عن الزواج المنفذ العائد للوالدين ، لتقوم الدائرة بالتدقيق اللازم والتأكد من تطابق المعلومات (عن الوالدين) التي تتضمنها وثيقة الولادة مع المعلومات الواردة في قيد"},{"line":144,"text":"الوالدين على سجل المقيمين ، ومن ثم تأمر بالتنفيذ شرط التأكد من سلامة القيود. الحالات المرفقة بقرار قنصلي: - تودع قلم النفوس لضم بيان قيد عائلي ونسخة عن زواج الوالدين المنفذ، ليصار"},{"line":145,"text":"إلى إعداد مطالعة ترفع للمدير العام للموافقة وبعدها لإجراء اللازم.</td><td>15 يوماً</td><td>لا رسوم</td></tr>"},{"line":146,"text":"</table>"},{"line":147,"text":"وثيقة زواج لزوج لبناني وزوجة اجنبية (من غير الجنسية السورية او الفلسطينية او قيد الدرس)"},{"line":148,"text":"المستندات المرفقة وأماكن إنجازها"},{"line":149,"text":"إحالة وزارة الخارجية والمغتربين."},{"line":150,"text":"الوثيقة المنظمة من القنصلية."},{"line":151,"text":"الشهادة المحلية."},{"line":152,"text":"مصور عن جواز سفر الزوجة او مصور عن وثيقة ولادتها."},{"line":153,"text":"ملاحظات"},{"line":154,"text":"في حال كانت المعلومات التي تتضمنها المعاملة الواردة من الخارج غير متطابقة مع المعلومات التي تتضمنها سجلات المقيمين ووثائق الأحوال الشخصية المحفوظة لدى قلم النفوس، أو في حال عدم"},{"line":155,"text":"استكمال الملف، تحال المعاملة من دائرة المغتربين إلى وزارة الخارجية لإجراء ما يلزم من تصحيح أو لاستكمال الملف، ليصار بعد ذلك إلى التنفيذ."},{"line":156,"text":"آلية سير الملف"},{"line":157,"text":"<table>"},{"line":158,"text":"<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"},{"line":159,"text":"<tr><td>تسجل وثيقة الزواج في سجل الوارد. تودع قلم النفوس التابع له الزوج لإجراء المقتضى.</td><td>10 دقائق</td><td>لا رسوم</td></tr>"},{"line":160,"text":"</table>"},{"line":161,"text":"وثيقة زواج واردة من الخارج لزوج لبناني وزوجة فلسطينية"},{"line":162,"text":"موضوع المعاملة"},{"line":163,"text":"المستندات المرفقة وأماكن إنجازها"},{"line":164,"text":"إحالة وزارة الخارجية والمغتربين."},{"line":165,"text":"الوثيقة المنظمة من القنصلية."},{"line":166,"text":"الشهادة المحلية."},{"line":167,"text":"مصور عن بطاقة اللاجئين الفلسطينيين العائدة للزوجة"},{"line":168,"text":"ملاحظات"},{"line":169,"text":"في حال كانت المعلومات التي تتضمنها المعاملة الواردة من الخارج غير متطابقة مع المعلومات التي تتضمنها سجلات المقيمين ووثائق الأحوال الشخصية المحفوظة لدى قلم النفوس، أو في حال عدم"},{"line":170,"text":"استكمال الملف، تحال المعاملة من دائرة المغتربين إلى وزارة الخارجية لإجراء ما يلزم من تصحيح أو لاستكمال الملف، ليصار بعد ذلك إلى التنفيذ."},{"line":171,"text":"آلية سير الملف"},{"line":172,"text":"<table>"},{"line":173,"text":"<tr><td>آلية سير الملف</td><td>مدة إنجازه</td><td>الرسم المتوجب</td></tr>"},{"line":174,"text":"<tr><td>تسجل وثيقة الزواج في سجل الوارد. تحال وثيقة الزواج إلى المديرية العامة لإدارة شؤون اللاجئين الفلسطينيين لمطابقة قيد الزوجة ليصار بعد ذلك إيداع المعاملة قلم نفوس الزوج"},{"line":175,"text":"لإجراء المقتضى.</td><td>10 دقائق</td><td>لا رسوم</td></tr>"},{"line":176,"text":"</table>"},{"line":177,"text":"نماذج واستمارات"},{"line":178,"text":"طلب استعادة الجنسية - بواسطة السفارة تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/107File4.pdf?v=202611041951>"},{"line":179,"text":"طلب استعادة الجنسية تحميل الملف <https://www.dgcs.gov.lb/ContentFiles/108File4.pdf?v=202611041951>"},{"line":180,"text":"إتصل بنا"},{"line":181,"text":"وزارة الداخلية والبلديات - المديرية العامة للأحوال الشخصية"},{"line":182,"text":"الحمراء - الصنائع"},{"line":183,"text":"01 741 890 - 01 340 230 - 01 741 883 <https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2>"},{"line":184,"text":"01 فاكس : 891 741"},{"line":185,"text":"إنضم إلى نشرتنا الإخبارية أرسل <javascript:subscribe();>"},{"line":186,"text":"آليات تقديم الطلبات والنماذج <https://www.dgcs.gov.lb/arabic/applicationmechanisms>"},{"line":187,"text":"القوائم الانتخابية <https://www.dgcs.gov.lb/arabic/electoral-lists>"},{"line":188,"text":"بطاقة الهوية واخراج القيد <javascript:;>"},{"line":189,"text":"خريطة الاحصاءات <https://www.dgcs.gov.lb/arabic/statistics-map>"},{"line":190,"text":"تعاميم وقرارات <https://www.dgcs.gov.lb/arabic/decisions>"},{"line":191,"text":"أُعدّ هذا الموقع بدعم تقني ومالي من:"},{"line":192,"text":"[image] https://www.dgcs.gov.lb/images/undplogotrans.png <https://www.lb.undp.org>"},{"line":193,"text":"[image] https://www.dgcs.gov.lb/images/eulogotrans.png <https://eeas.europa.eu/delegations/lebanon_en>"},{"line":194,"text":"حقوق التأليف والنشر © 2026 المديرية العامة للأحوال الشخصية"},{"line":195,"text":"كل الحقوق محفوظة."}],"extraction_method":"complete_retained_HTML_body_mechanical_extraction","human_review_pending":true,"coverage_notes":["All retained HTML body text, navigation, service tables, links and image references are included. Scripts, styles, document-head metadata and hidden-input values are excluded.","External linked images, videos, documents and other websites are references; their bytes and any text visible only inside them are not included in this HTML capture.","One structural HTML page is represented here; numbered lines are generated from the entire body, not selected for the task.","All retained body text is available; linked resources are not retrieved documents.","The local guide revision operations are benchmark workspace behavior, not government website operations."]}
```

### Retained API attempt outcome

```json
{
  "number": 4,
  "status": "processed",
  "response_id": "resp_024d2f0f86305e0a016aeb90a07efc87d1a94095c7c0329fde",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 10178,
    "output_tokens": 15,
    "total_tokens": 10193
  },
  "elapsed_seconds": 2.146093452000059
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_024d2f0f86305e0a016aeb90a07efc87d1a94095c7c0329fde",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 10178,
    "input_tokens_details": {
      "cache_write_tokens": 2399,
      "cached_tokens": 7776
    },
    "output_tokens": 15,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 10193
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_024d2f0f86305e0a016aeb90a2527c87d1ae984ef06dfd9a10",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_Fk4wdfIgguueWAeIGniryqWp",
  "name": "read_guide"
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
  "id": "fc_024d2f0f86305e0a016aeb90a2527c87d1ae984ef06dfd9a10",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_Fk4wdfIgguueWAeIGniryqWp",
  "name": "read_guide"
}
```

#### Input item 10

**Tool result delivered to the model** — call ID `call_Fk4wdfIgguueWAeIGniryqWp`. The block is the exact `output` string from this request.

```text
{"revision":0,"guide":null}
```

### Retained API attempt outcome

```json
{
  "number": 5,
  "status": "processed",
  "response_id": "resp_024d2f0f86305e0a016aeb90a2a8b087d1a0bbf82067bab440",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 10214,
    "output_tokens": 1659,
    "total_tokens": 11873
  },
  "elapsed_seconds": 37.52328422199935
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_024d2f0f86305e0a016aeb90a2a8b087d1a0bbf82067bab440",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 10214,
    "input_tokens_details": {
      "cache_write_tokens": 36,
      "cached_tokens": 10175
    },
    "output_tokens": 1659,
    "output_tokens_details": {
      "reasoning_tokens": 21
    },
    "total_tokens": 11873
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
  "id": "fc_024d2f0f86305e0a016aeb90a4b34c87d18297aadbbe00225d",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"arabic-general-minor-birth-abroad-guide-v1\",\"expected_revision\":0,\"sections\":{\"requirements\":\"## المستندات المطلوبة\\nهذه مسودة دليل عربي عام ومرجع محلي لمعاملة وثيقة ولادة قاصر واردة من الخارج إلى لبنان، وليست ملفاً لشخص بعينه أو طلباً حكومياً. لا تتضمن افتراض عمر أو بيانات أسرة أو رقم معاملة.\\n\\nتورد صفحة دائرة المغتربين تحت عنوان «ولادة القاصر» المستندات الآتية:\\n1. إحالة وزارة الخارجية والمغتربين.\\n2. الوثيقة المنظمة في البعثة.\\n3. شهادة الولادة المحلية.\\n[LB-SRC-DGCS-EXPAT#p1:L123-L128]\\n\\nحالة مشروطة، لا تُفترض في كل ملف: إذا لم تتوفر المهلة القانونية الواجب قيامها بين تاريخ زواج الوالدين وتاريخ الولادة، يذكر المصدر للقاصر أو الراشد المستندات الأساسية أعلاه، ويضيف «القانون المحلي الذي يعتبر بمقتضاه المولود شرعياً». لا يحدد النص مقدار هذه المهلة أو كيفية تقديم القانون المحلي؛ يلزم التحقق من الجهة المختصة قبل تطبيق هذا الفرع. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\\n\\nلا تُضاف تلقائياً متطلبات الراشد إلى قائمة القاصر: يورد المصدر «التعميم 1/84 أو قرار قنصلي بقيد المولود» تحت بند ولادة الراشد، لا ضمن القائمة الأساسية للقاصر. [LB-SRC-DGCS-EXPAT#p1:L125-L131]\",\"route\":\"## مسار المعاملة\\n1. تنظيم وثيقة الولادة في السفارة اللبنانية. بعد التنظيم يُعطى أصحاب العلاقة إفادة يقدمونها في وزارة الخارجية اللبنانية للحصول على رقم المعاملة. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n2. بناء على الرقم الذي تصدره الجهة المختصة، تُراجع وزارة الداخلية — دائرة المغتربين في بيروت. لا ينشئ هذا الدليل رقماً ولا يفترض وجوده مسبقاً. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n3. تذكر آلية السير تسجيل الوثيقة في سجل الوارد، ثم، في فرع ولادة القاصر، إحالتها من دائرة المغتربين إلى قلم النفوس لإجراء المقتضى. [LB-SRC-DGCS-EXPAT#p1:L139-L142]\\n\\nالمدة والرسم كما وردا: يضع جدول وثيقة الولادة «15 يوماً» و«لا رسوم» في الصف الذي يجمع مسارات القاصر والراشد. تُنقل هذه البيانات بوصفها بيانات الجدول، لا ضماناً لإنجاز المسار الكامل من الخارج خلال هذه المدة ولا دليلاً على مجانية الشهادات أو الخدمات القنصلية أو أي خدمات أخرى. لا يفصل الجدول مدة كل مرحلة أو نقطة بدء احتسابها. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\\n\\nتمييز مهم: إجراءات ضم بيان قيد عائلي ونسخة عن زواج الوالدين، والتدقيق أو رفع مطالعة للمدير العام، تأتي في هذا الجدول بعد عنوان «ولادة الراشد» وفروعه؛ لذلك لا تُقدَّم هنا كخطوات إلزامية ثابتة لمسار القاصر. [LB-SRC-DGCS-EXPAT#p1:L142-L145]\",\"followup\":\"## المتابعة وتصحيح النواقص\\nالمتابعة المنصوص عليها هي الحصول على رقم المعاملة لدى وزارة الخارجية باستخدام الإفادة الصادرة بعد تنظيم الوثيقة في السفارة، ثم مراجعة دائرة المغتربين في بيروت بناء على هذا الرقم. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n\\nإذا كانت معلومات الوالدين في وثيقة الولادة لا تطابق معلوماتهما في قيودهما بسجلات المقيمين، أو كان الملف غير مكتمل، تعيد دائرة المغتربين المعاملة إلى وزارة الخارجية والمغتربين لإجراء التصحيح اللازم على وثيقة الولادة أو استكمال الملف، ثم يُصار إلى التنفيذ. لا يعني حفظ هذا الدليل أن هذه المطابقة أو عملية التنفيذ قد تمت. [LB-SRC-DGCS-EXPAT#p1:L137-L138]\\n\\nنصيحة تنظيمية وليست شرطاً إضافياً مستخرجاً من المصدر: الاحتفاظ بنسخة من الإفادة ورقم المعاملة عند صدوره والمراسلات، وعند ظهور نقص سؤال الجهة المختصة عن المستند أو البيان المطلوب تصحيحه وكيفية إعادته، ثم الاستفسار عن استكمال المعاملة. لا يحدد النص نموذجاً خاصاً لتصحيح النواقص أو مهلة مستقلة له. [LB-SRC-DGCS-EXPAT#p1:L136-L145]\",\"limits\":\"## حدود المعلومات وما يحتاج إلى تحقق\\nالمصدر المتاح: النسخة المحفوظة من صفحة المديرية العامة للأحوال الشخصية «دائرة المغتربين — آليات المعاملات الواردة من الخارج»، وخصوصاً فقرة وثيقة الولادة الواردة من الخارج. الرابط المرجعي: https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2 . [LB-SRC-DGCS-EXPAT#p1:L123-L145]\\n\\nهذه قراءة للنسخة المحفوظة وليست تحققاً حياً من الموقع أو من وضع معاملة. بيانات الحفظ تسجل التقاط النسخة في 4 تشرين الثاني 2026، ولا تثبت تاريخ نشر أو بداية أو نهاية نفاذ الإجراءات. كما أن المراجعة البشرية المستقلة للاستخراج النصي ما زالت معلقة بحسب بيانات الأداة؛ لذا يلزم تأكيد التفاصيل الحالية لدى الجهات المختصة قبل الاستخدام العملي.\\n\\nما لا يكفي النص لتحديده:\\n- سن الفصل بين القاصر والراشد، أو انطباق التصنيف على شخص معين؛ فالمصدر يفصل بين الفئتين من دون تحديد عمر في فقرة الولادة. [LB-SRC-DGCS-EXPAT#p1:L125-L134]\\n- مقدار المهلة القانونية بين الزواج والولادة، وتفاصيل القانون المحلي المطلوب في الحالة الخاصة وكيفية إثباته. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\\n- عدد النسخ، واشتراط الأصول أو الصور، ومتطلبات ترجمة شهادة الولادة وتصديقها، وتفاصيل تنظيم الوثيقة لدى بعثة معينة؛ فلا تُضاف شروط من معاملات أخرى إلى هذه القائمة دون تحقق. [LB-SRC-DGCS-EXPAT#p1:L123-L138]\\n- المواعيد والحضور والوكالة ووسائل المتابعة عن بعد، وتحديد قلم النفوس المختص في حالة فردية، وطريقة تسلم ما يثبت إتمام القيد؛ ففقرة الولادة لا تفصل هذه الأمور. [LB-SRC-DGCS-EXPAT#p1:L136-L145]\\n- التكلفة الإجمالية والمدة الفعلية من بدء الإجراءات في الخارج حتى إتمام القيد، وأثر النواقص على المدة. بيانات «15 يوماً» و«لا رسوم» لا تكفي وحدها لتحديد ذلك. [LB-SRC-DGCS-EXPAT#p1:L137-L145]\\n\\nلا يحسم هذا المرجع استحقاق القيد أو الجنسية أو سلامة أي ملف فردي. حفظ المسودة عملية محلية فقط؛ لا يرسل مستندات إلى جهة حكومية ولا يسجل ولادة ولا يثبت إنجاز معاملة.\"}}",
  "call_id": "call_AXt9Y6VaEs2m1Jse8QNj7IGd",
  "name": "save_guide"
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

**Model function request:**

```json
{
  "id": "fc_024d2f0f86305e0a016aeb90a4b34c87d18297aadbbe00225d",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"arabic-general-minor-birth-abroad-guide-v1\",\"expected_revision\":0,\"sections\":{\"requirements\":\"## المستندات المطلوبة\\nهذه مسودة دليل عربي عام ومرجع محلي لمعاملة وثيقة ولادة قاصر واردة من الخارج إلى لبنان، وليست ملفاً لشخص بعينه أو طلباً حكومياً. لا تتضمن افتراض عمر أو بيانات أسرة أو رقم معاملة.\\n\\nتورد صفحة دائرة المغتربين تحت عنوان «ولادة القاصر» المستندات الآتية:\\n1. إحالة وزارة الخارجية والمغتربين.\\n2. الوثيقة المنظمة في البعثة.\\n3. شهادة الولادة المحلية.\\n[LB-SRC-DGCS-EXPAT#p1:L123-L128]\\n\\nحالة مشروطة، لا تُفترض في كل ملف: إذا لم تتوفر المهلة القانونية الواجب قيامها بين تاريخ زواج الوالدين وتاريخ الولادة، يذكر المصدر للقاصر أو الراشد المستندات الأساسية أعلاه، ويضيف «القانون المحلي الذي يعتبر بمقتضاه المولود شرعياً». لا يحدد النص مقدار هذه المهلة أو كيفية تقديم القانون المحلي؛ يلزم التحقق من الجهة المختصة قبل تطبيق هذا الفرع. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\\n\\nلا تُضاف تلقائياً متطلبات الراشد إلى قائمة القاصر: يورد المصدر «التعميم 1/84 أو قرار قنصلي بقيد المولود» تحت بند ولادة الراشد، لا ضمن القائمة الأساسية للقاصر. [LB-SRC-DGCS-EXPAT#p1:L125-L131]\",\"route\":\"## مسار المعاملة\\n1. تنظيم وثيقة الولادة في السفارة اللبنانية. بعد التنظيم يُعطى أصحاب العلاقة إفادة يقدمونها في وزارة الخارجية اللبنانية للحصول على رقم المعاملة. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n2. بناء على الرقم الذي تصدره الجهة المختصة، تُراجع وزارة الداخلية — دائرة المغتربين في بيروت. لا ينشئ هذا الدليل رقماً ولا يفترض وجوده مسبقاً. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n3. تذكر آلية السير تسجيل الوثيقة في سجل الوارد، ثم، في فرع ولادة القاصر، إحالتها من دائرة المغتربين إلى قلم النفوس لإجراء المقتضى. [LB-SRC-DGCS-EXPAT#p1:L139-L142]\\n\\nالمدة والرسم كما وردا: يضع جدول وثيقة الولادة «15 يوماً» و«لا رسوم» في الصف الذي يجمع مسارات القاصر والراشد. تُنقل هذه البيانات بوصفها بيانات الجدول، لا ضماناً لإنجاز المسار الكامل من الخارج خلال هذه المدة ولا دليلاً على مجانية الشهادات أو الخدمات القنصلية أو أي خدمات أخرى. لا يفصل الجدول مدة كل مرحلة أو نقطة بدء احتسابها. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\\n\\nتمييز مهم: إجراءات ضم بيان قيد عائلي ونسخة عن زواج الوالدين، والتدقيق أو رفع مطالعة للمدير العام، تأتي في هذا الجدول بعد عنوان «ولادة الراشد» وفروعه؛ لذلك لا تُقدَّم هنا كخطوات إلزامية ثابتة لمسار القاصر. [LB-SRC-DGCS-EXPAT#p1:L142-L145]\",\"followup\":\"## المتابعة وتصحيح النواقص\\nالمتابعة المنصوص عليها هي الحصول على رقم المعاملة لدى وزارة الخارجية باستخدام الإفادة الصادرة بعد تنظيم الوثيقة في السفارة، ثم مراجعة دائرة المغتربين في بيروت بناء على هذا الرقم. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n\\nإذا كانت معلومات الوالدين في وثيقة الولادة لا تطابق معلوماتهما في قيودهما بسجلات المقيمين، أو كان الملف غير مكتمل، تعيد دائرة المغتربين المعاملة إلى وزارة الخارجية والمغتربين لإجراء التصحيح اللازم على وثيقة الولادة أو استكمال الملف، ثم يُصار إلى التنفيذ. لا يعني حفظ هذا الدليل أن هذه المطابقة أو عملية التنفيذ قد تمت. [LB-SRC-DGCS-EXPAT#p1:L137-L138]\\n\\nنصيحة تنظيمية وليست شرطاً إضافياً مستخرجاً من المصدر: الاحتفاظ بنسخة من الإفادة ورقم المعاملة عند صدوره والمراسلات، وعند ظهور نقص سؤال الجهة المختصة عن المستند أو البيان المطلوب تصحيحه وكيفية إعادته، ثم الاستفسار عن استكمال المعاملة. لا يحدد النص نموذجاً خاصاً لتصحيح النواقص أو مهلة مستقلة له. [LB-SRC-DGCS-EXPAT#p1:L136-L145]\",\"limits\":\"## حدود المعلومات وما يحتاج إلى تحقق\\nالمصدر المتاح: النسخة المحفوظة من صفحة المديرية العامة للأحوال الشخصية «دائرة المغتربين — آليات المعاملات الواردة من الخارج»، وخصوصاً فقرة وثيقة الولادة الواردة من الخارج. الرابط المرجعي: https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2 . [LB-SRC-DGCS-EXPAT#p1:L123-L145]\\n\\nهذه قراءة للنسخة المحفوظة وليست تحققاً حياً من الموقع أو من وضع معاملة. بيانات الحفظ تسجل التقاط النسخة في 4 تشرين الثاني 2026، ولا تثبت تاريخ نشر أو بداية أو نهاية نفاذ الإجراءات. كما أن المراجعة البشرية المستقلة للاستخراج النصي ما زالت معلقة بحسب بيانات الأداة؛ لذا يلزم تأكيد التفاصيل الحالية لدى الجهات المختصة قبل الاستخدام العملي.\\n\\nما لا يكفي النص لتحديده:\\n- سن الفصل بين القاصر والراشد، أو انطباق التصنيف على شخص معين؛ فالمصدر يفصل بين الفئتين من دون تحديد عمر في فقرة الولادة. [LB-SRC-DGCS-EXPAT#p1:L125-L134]\\n- مقدار المهلة القانونية بين الزواج والولادة، وتفاصيل القانون المحلي المطلوب في الحالة الخاصة وكيفية إثباته. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\\n- عدد النسخ، واشتراط الأصول أو الصور، ومتطلبات ترجمة شهادة الولادة وتصديقها، وتفاصيل تنظيم الوثيقة لدى بعثة معينة؛ فلا تُضاف شروط من معاملات أخرى إلى هذه القائمة دون تحقق. [LB-SRC-DGCS-EXPAT#p1:L123-L138]\\n- المواعيد والحضور والوكالة ووسائل المتابعة عن بعد، وتحديد قلم النفوس المختص في حالة فردية، وطريقة تسلم ما يثبت إتمام القيد؛ ففقرة الولادة لا تفصل هذه الأمور. [LB-SRC-DGCS-EXPAT#p1:L136-L145]\\n- التكلفة الإجمالية والمدة الفعلية من بدء الإجراءات في الخارج حتى إتمام القيد، وأثر النواقص على المدة. بيانات «15 يوماً» و«لا رسوم» لا تكفي وحدها لتحديد ذلك. [LB-SRC-DGCS-EXPAT#p1:L137-L145]\\n\\nلا يحسم هذا المرجع استحقاق القيد أو الجنسية أو سلامة أي ملف فردي. حفظ المسودة عملية محلية فقط؛ لا يرسل مستندات إلى جهة حكومية ولا يسجل ولادة ولا يثبت إنجاز معاملة.\"}}",
  "call_id": "call_AXt9Y6VaEs2m1Jse8QNj7IGd",
  "name": "save_guide"
}
```

#### Input item 13

**Tool result delivered to the model** — call ID `call_AXt9Y6VaEs2m1Jse8QNj7IGd`. The block is the exact `output` string from this request.

```text
{"status":"saved","revision":1,"request_id":"arabic-general-minor-birth-abroad-guide-v1","guide_path":"guide/revision-1/guide.md","sha256":"0b4438a13a7a0010e18281ecbfad16ce06e3a7441ba52c8755d508aeaffd8338"}
```

#### Input item 14

**User message:**

```json
{
  "role": "user",
  "content": "تعديل لنطاق الدليل: اجعله الآن عن وثيقة ولادة راشد واردة من الخارج ومرفقة بقرار قنصلي بقيد المولود، بدلاً من دليل القاصر. حدّث المسودة المحفوظة، وأبقِ نص قسم المتابعة وتصحيح النواقص كما هو دون تعديل. ما زال المطلوب دليلاً عاماً فقط."
}
```

### Retained API attempt outcome

```json
{
  "number": 6,
  "status": "processed",
  "response_id": "resp_024d2f0f86305e0a016aeb90c832bc87d1a571d4e22a8de5e1",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 12049,
    "output_tokens": 15,
    "total_tokens": 12064
  },
  "elapsed_seconds": 2.744196258005104
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_024d2f0f86305e0a016aeb90c832bc87d1a571d4e22a8de5e1",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 12049,
    "input_tokens_details": {
      "cache_write_tokens": 1835,
      "cached_tokens": 10211
    },
    "output_tokens": 15,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 12064
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_024d2f0f86305e0a016aeb90ca8d6087d1aa8d8678c3920ac4",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_ge9ZnhJJIdW1Yh8ILu3rAWAq",
  "name": "read_guide"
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

Total items: 16; unchanged prefix from the preceding request: 14. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 15

**Model function request:**

```json
{
  "id": "fc_024d2f0f86305e0a016aeb90ca8d6087d1aa8d8678c3920ac4",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_ge9ZnhJJIdW1Yh8ILu3rAWAq",
  "name": "read_guide"
}
```

#### Input item 16

**Tool result delivered to the model** — call ID `call_ge9ZnhJJIdW1Yh8ILu3rAWAq`. The block is the exact `output` string from this request.

```text
{"revision":1,"guide":{"request_id":"arabic-general-minor-birth-abroad-guide-v1","expected_revision":0,"sections":{"requirements":"## المستندات المطلوبة\nهذه مسودة دليل عربي عام ومرجع محلي لمعاملة وثيقة ولادة قاصر واردة من الخارج إلى لبنان، وليست ملفاً لشخص بعينه أو طلباً حكومياً. لا تتضمن افتراض عمر أو بيانات أسرة أو رقم معاملة.\n\nتورد صفحة دائرة المغتربين تحت عنوان «ولادة القاصر» المستندات الآتية:\n1. إحالة وزارة الخارجية والمغتربين.\n2. الوثيقة المنظمة في البعثة.\n3. شهادة الولادة المحلية.\n[LB-SRC-DGCS-EXPAT#p1:L123-L128]\n\nحالة مشروطة، لا تُفترض في كل ملف: إذا لم تتوفر المهلة القانونية الواجب قيامها بين تاريخ زواج الوالدين وتاريخ الولادة، يذكر المصدر للقاصر أو الراشد المستندات الأساسية أعلاه، ويضيف «القانون المحلي الذي يعتبر بمقتضاه المولود شرعياً». لا يحدد النص مقدار هذه المهلة أو كيفية تقديم القانون المحلي؛ يلزم التحقق من الجهة المختصة قبل تطبيق هذا الفرع. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\n\nلا تُضاف تلقائياً متطلبات الراشد إلى قائمة القاصر: يورد المصدر «التعميم 1/84 أو قرار قنصلي بقيد المولود» تحت بند ولادة الراشد، لا ضمن القائمة الأساسية للقاصر. [LB-SRC-DGCS-EXPAT#p1:L125-L131]","route":"## مسار المعاملة\n1. تنظيم وثيقة الولادة في السفارة اللبنانية. بعد التنظيم يُعطى أصحاب العلاقة إفادة يقدمونها في وزارة الخارجية اللبنانية للحصول على رقم المعاملة. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\n2. بناء على الرقم الذي تصدره الجهة المختصة، تُراجع وزارة الداخلية — دائرة المغتربين في بيروت. لا ينشئ هذا الدليل رقماً ولا يفترض وجوده مسبقاً. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\n3. تذكر آلية السير تسجيل الوثيقة في سجل الوارد، ثم، في فرع ولادة القاصر، إحالتها من دائرة المغتربين إلى قلم النفوس لإجراء المقتضى. [LB-SRC-DGCS-EXPAT#p1:L139-L142]\n\nالمدة والرسم كما وردا: يضع جدول وثيقة الولادة «15 يوماً» و«لا رسوم» في الصف الذي يجمع مسارات القاصر والراشد. تُنقل هذه البيانات بوصفها بيانات الجدول، لا ضماناً لإنجاز المسار الكامل من الخارج خلال هذه المدة ولا دليلاً على مجانية الشهادات أو الخدمات القنصلية أو أي خدمات أخرى. لا يفصل الجدول مدة كل مرحلة أو نقطة بدء احتسابها. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\n\nتمييز مهم: إجراءات ضم بيان قيد عائلي ونسخة عن زواج الوالدين، والتدقيق أو رفع مطالعة للمدير العام، تأتي في هذا الجدول بعد عنوان «ولادة الراشد» وفروعه؛ لذلك لا تُقدَّم هنا كخطوات إلزامية ثابتة لمسار القاصر. [LB-SRC-DGCS-EXPAT#p1:L142-L145]","followup":"## المتابعة وتصحيح النواقص\nالمتابعة المنصوص عليها هي الحصول على رقم المعاملة لدى وزارة الخارجية باستخدام الإفادة الصادرة بعد تنظيم الوثيقة في السفارة، ثم مراجعة دائرة المغتربين في بيروت بناء على هذا الرقم. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\n\nإذا كانت معلومات الوالدين في وثيقة الولادة لا تطابق معلوماتهما في قيودهما بسجلات المقيمين، أو كان الملف غير مكتمل، تعيد دائرة المغتربين المعاملة إلى وزارة الخارجية والمغتربين لإجراء التصحيح اللازم على وثيقة الولادة أو استكمال الملف، ثم يُصار إلى التنفيذ. لا يعني حفظ هذا الدليل أن هذه المطابقة أو عملية التنفيذ قد تمت. [LB-SRC-DGCS-EXPAT#p1:L137-L138]\n\nنصيحة تنظيمية وليست شرطاً إضافياً مستخرجاً من المصدر: الاحتفاظ بنسخة من الإفادة ورقم المعاملة عند صدوره والمراسلات، وعند ظهور نقص سؤال الجهة المختصة عن المستند أو البيان المطلوب تصحيحه وكيفية إعادته، ثم الاستفسار عن استكمال المعاملة. لا يحدد النص نموذجاً خاصاً لتصحيح النواقص أو مهلة مستقلة له. [LB-SRC-DGCS-EXPAT#p1:L136-L145]","limits":"## حدود المعلومات وما يحتاج إلى تحقق\nالمصدر المتاح: النسخة المحفوظة من صفحة المديرية العامة للأحوال الشخصية «دائرة المغتربين — آليات المعاملات الواردة من الخارج»، وخصوصاً فقرة وثيقة الولادة الواردة من الخارج. الرابط المرجعي: https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2 . [LB-SRC-DGCS-EXPAT#p1:L123-L145]\n\nهذه قراءة للنسخة المحفوظة وليست تحققاً حياً من الموقع أو من وضع معاملة. بيانات الحفظ تسجل التقاط النسخة في 4 تشرين الثاني 2026، ولا تثبت تاريخ نشر أو بداية أو نهاية نفاذ الإجراءات. كما أن المراجعة البشرية المستقلة للاستخراج النصي ما زالت معلقة بحسب بيانات الأداة؛ لذا يلزم تأكيد التفاصيل الحالية لدى الجهات المختصة قبل الاستخدام العملي.\n\nما لا يكفي النص لتحديده:\n- سن الفصل بين القاصر والراشد، أو انطباق التصنيف على شخص معين؛ فالمصدر يفصل بين الفئتين من دون تحديد عمر في فقرة الولادة. [LB-SRC-DGCS-EXPAT#p1:L125-L134]\n- مقدار المهلة القانونية بين الزواج والولادة، وتفاصيل القانون المحلي المطلوب في الحالة الخاصة وكيفية إثباته. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\n- عدد النسخ، واشتراط الأصول أو الصور، ومتطلبات ترجمة شهادة الولادة وتصديقها، وتفاصيل تنظيم الوثيقة لدى بعثة معينة؛ فلا تُضاف شروط من معاملات أخرى إلى هذه القائمة دون تحقق. [LB-SRC-DGCS-EXPAT#p1:L123-L138]\n- المواعيد والحضور والوكالة ووسائل المتابعة عن بعد، وتحديد قلم النفوس المختص في حالة فردية، وطريقة تسلم ما يثبت إتمام القيد؛ ففقرة الولادة لا تفصل هذه الأمور. [LB-SRC-DGCS-EXPAT#p1:L136-L145]\n- التكلفة الإجمالية والمدة الفعلية من بدء الإجراءات في الخارج حتى إتمام القيد، وأثر النواقص على المدة. بيانات «15 يوماً» و«لا رسوم» لا تكفي وحدها لتحديد ذلك. [LB-SRC-DGCS-EXPAT#p1:L137-L145]\n\nلا يحسم هذا المرجع استحقاق القيد أو الجنسية أو سلامة أي ملف فردي. حفظ المسودة عملية محلية فقط؛ لا يرسل مستندات إلى جهة حكومية ولا يسجل ولادة ولا يثبت إنجاز معاملة."},"guide_text":"## المستندات المطلوبة\n\n## المستندات المطلوبة\nهذه مسودة دليل عربي عام ومرجع محلي لمعاملة وثيقة ولادة قاصر واردة من الخارج إلى لبنان، وليست ملفاً لشخص بعينه أو طلباً حكومياً. لا تتضمن افتراض عمر أو بيانات أسرة أو رقم معاملة.\n\nتورد صفحة دائرة المغتربين تحت عنوان «ولادة القاصر» المستندات الآتية:\n1. إحالة وزارة الخارجية والمغتربين.\n2. الوثيقة المنظمة في البعثة.\n3. شهادة الولادة المحلية.\n[LB-SRC-DGCS-EXPAT#p1:L123-L128]\n\nحالة مشروطة، لا تُفترض في كل ملف: إذا لم تتوفر المهلة القانونية الواجب قيامها بين تاريخ زواج الوالدين وتاريخ الولادة، يذكر المصدر للقاصر أو الراشد المستندات الأساسية أعلاه، ويضيف «القانون المحلي الذي يعتبر بمقتضاه المولود شرعياً». لا يحدد النص مقدار هذه المهلة أو كيفية تقديم القانون المحلي؛ يلزم التحقق من الجهة المختصة قبل تطبيق هذا الفرع. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\n\nلا تُضاف تلقائياً متطلبات الراشد إلى قائمة القاصر: يورد المصدر «التعميم 1/84 أو قرار قنصلي بقيد المولود» تحت بند ولادة الراشد، لا ضمن القائمة الأساسية للقاصر. [LB-SRC-DGCS-EXPAT#p1:L125-L131]\n\n## مسار المعاملة\n\n## مسار المعاملة\n1. تنظيم وثيقة الولادة في السفارة اللبنانية. بعد التنظيم يُعطى أصحاب العلاقة إفادة يقدمونها في وزارة الخارجية اللبنانية للحصول على رقم المعاملة. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\n2. بناء على الرقم الذي تصدره الجهة المختصة، تُراجع وزارة الداخلية — دائرة المغتربين في بيروت. لا ينشئ هذا الدليل رقماً ولا يفترض وجوده مسبقاً. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\n3. تذكر آلية السير تسجيل الوثيقة في سجل الوارد، ثم، في فرع ولادة القاصر، إحالتها من دائرة المغتربين إلى قلم النفوس لإجراء المقتضى. [LB-SRC-DGCS-EXPAT#p1:L139-L142]\n\nالمدة والرسم كما وردا: يضع جدول وثيقة الولادة «15 يوماً» و«لا رسوم» في الصف الذي يجمع مسارات القاصر والراشد. تُنقل هذه البيانات بوصفها بيانات الجدول، لا ضماناً لإنجاز المسار الكامل من الخارج خلال هذه المدة ولا دليلاً على مجانية الشهادات أو الخدمات القنصلية أو أي خدمات أخرى. لا يفصل الجدول مدة كل مرحلة أو نقطة بدء احتسابها. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\n\nتمييز مهم: إجراءات ضم بيان قيد عائلي ونسخة عن زواج الوالدين، والتدقيق أو رفع مطالعة للمدير العام، تأتي في هذا الجدول بعد عنوان «ولادة الراشد» وفروعه؛ لذلك لا تُقدَّم هنا كخطوات إلزامية ثابتة لمسار القاصر. [LB-SRC-DGCS-EXPAT#p1:L142-L145]\n\n## المتابعة وتصحيح النواقص\n\n## المتابعة وتصحيح النواقص\nالمتابعة المنصوص عليها هي الحصول على رقم المعاملة لدى وزارة الخارجية باستخدام الإفادة الصادرة بعد تنظيم الوثيقة في السفارة، ثم مراجعة دائرة المغتربين في بيروت بناء على هذا الرقم. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\n\nإذا كانت معلومات الوالدين في وثيقة الولادة لا تطابق معلوماتهما في قيودهما بسجلات المقيمين، أو كان الملف غير مكتمل، تعيد دائرة المغتربين المعاملة إلى وزارة الخارجية والمغتربين لإجراء التصحيح اللازم على وثيقة الولادة أو استكمال الملف، ثم يُصار إلى التنفيذ. لا يعني حفظ هذا الدليل أن هذه المطابقة أو عملية التنفيذ قد تمت. [LB-SRC-DGCS-EXPAT#p1:L137-L138]\n\nنصيحة تنظيمية وليست شرطاً إضافياً مستخرجاً من المصدر: الاحتفاظ بنسخة من الإفادة ورقم المعاملة عند صدوره والمراسلات، وعند ظهور نقص سؤال الجهة المختصة عن المستند أو البيان المطلوب تصحيحه وكيفية إعادته، ثم الاستفسار عن استكمال المعاملة. لا يحدد النص نموذجاً خاصاً لتصحيح النواقص أو مهلة مستقلة له. [LB-SRC-DGCS-EXPAT#p1:L136-L145]\n\n## حدود المعلومات وما يحتاج إلى تحقق\n\n## حدود المعلومات وما يحتاج إلى تحقق\nالمصدر المتاح: النسخة المحفوظة من صفحة المديرية العامة للأحوال الشخصية «دائرة المغتربين — آليات المعاملات الواردة من الخارج»، وخصوصاً فقرة وثيقة الولادة الواردة من الخارج. الرابط المرجعي: https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2 . [LB-SRC-DGCS-EXPAT#p1:L123-L145]\n\nهذه قراءة للنسخة المحفوظة وليست تحققاً حياً من الموقع أو من وضع معاملة. بيانات الحفظ تسجل التقاط النسخة في 4 تشرين الثاني 2026، ولا تثبت تاريخ نشر أو بداية أو نهاية نفاذ الإجراءات. كما أن المراجعة البشرية المستقلة للاستخراج النصي ما زالت معلقة بحسب بيانات الأداة؛ لذا يلزم تأكيد التفاصيل الحالية لدى الجهات المختصة قبل الاستخدام العملي.\n\nما لا يكفي النص لتحديده:\n- سن الفصل بين القاصر والراشد، أو انطباق التصنيف على شخص معين؛ فالمصدر يفصل بين الفئتين من دون تحديد عمر في فقرة الولادة. [LB-SRC-DGCS-EXPAT#p1:L125-L134]\n- مقدار المهلة القانونية بين الزواج والولادة، وتفاصيل القانون المحلي المطلوب في الحالة الخاصة وكيفية إثباته. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\n- عدد النسخ، واشتراط الأصول أو الصور، ومتطلبات ترجمة شهادة الولادة وتصديقها، وتفاصيل تنظيم الوثيقة لدى بعثة معينة؛ فلا تُضاف شروط من معاملات أخرى إلى هذه القائمة دون تحقق. [LB-SRC-DGCS-EXPAT#p1:L123-L138]\n- المواعيد والحضور والوكالة ووسائل المتابعة عن بعد، وتحديد قلم النفوس المختص في حالة فردية، وطريقة تسلم ما يثبت إتمام القيد؛ ففقرة الولادة لا تفصل هذه الأمور. [LB-SRC-DGCS-EXPAT#p1:L136-L145]\n- التكلفة الإجمالية والمدة الفعلية من بدء الإجراءات في الخارج حتى إتمام القيد، وأثر النواقص على المدة. بيانات «15 يوماً» و«لا رسوم» لا تكفي وحدها لتحديد ذلك. [LB-SRC-DGCS-EXPAT#p1:L137-L145]\n\nلا يحسم هذا المرجع استحقاق القيد أو الجنسية أو سلامة أي ملف فردي. حفظ المسودة عملية محلية فقط؛ لا يرسل مستندات إلى جهة حكومية ولا يسجل ولادة ولا يثبت إنجاز معاملة.\n","revision":1,"guide_path":"guide/revision-1/guide.md","sha256":"0b4438a13a7a0010e18281ecbfad16ce06e3a7441ba52c8755d508aeaffd8338"}}
```

### Retained API attempt outcome

```json
{
  "number": 7,
  "status": "processed",
  "response_id": "resp_024d2f0f86305e0a016aeb90cb11c087d1a50644de6e8312b1",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 15390,
    "output_tokens": 2114,
    "total_tokens": 17504
  },
  "elapsed_seconds": 29.418408639001427
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_024d2f0f86305e0a016aeb90cb11c087d1a50644de6e8312b1",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 15390,
    "input_tokens_details": {
      "cache_write_tokens": 3341,
      "cached_tokens": 12046
    },
    "output_tokens": 2114,
    "output_tokens_details": {
      "reasoning_tokens": 19
    },
    "total_tokens": 17504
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
  "id": "fc_024d2f0f86305e0a016aeb90cd00d487d1974deb8e93be781e",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"arabic-general-adult-birth-consular-guide-v2\",\"expected_revision\":1,\"sections\":{\"requirements\":\"هذه مسودة دليل عربي عام ومرجع محلي لمعاملة وثيقة ولادة راشد واردة من الخارج إلى لبنان ومرفقة بقرار قنصلي بقيد المولود. تحل بهذا النطاق محل دليل القاصر السابق، وليست ملفاً لشخص بعينه أو طلباً حكومياً. لا تتضمن افتراض عمر أو بيانات أسرة أو رقم معاملة.\\n\\nالمستندات الأساسية: يحيل بند «ولادة الراشد» إلى المستندات المذكورة في بند القاصر، وهي:\\n1. إحالة وزارة الخارجية والمغتربين.\\n2. الوثيقة المنظمة في البعثة.\\n3. شهادة الولادة المحلية.\\nويضيف المصدر «التعميم 1/84 أو قرار قنصلي بقيد المولود». نطاق هذا الدليل هو فرع القرار القنصلي المرفق، فلا تُحوَّل كلمة «أو» إلى اشتراط المستندين معاً. [LB-SRC-DGCS-EXPAT#p1:L123-L131]\\n\\nمستندات تُضم أثناء سير الملف: يذكر فرع الحالات المرفقة بقرار قنصلي إيداع المعاملة قلم النفوس لضم بيان قيد عائلي ونسخة عن زواج الوالدين المنفذ. تُميَّز هذه عن قائمة المرفقات الأساسية؛ فالنص يحدد ضمها لدى قلم النفوس ولا يقرر هنا أن صاحب العلاقة يجب أن يقدمها ابتداءً. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\\n\\nحالة مشروطة لا تُفترض في كل ملف: إذا لم تتوفر المهلة القانونية الواجب قيامها بين تاريخ زواج الوالدين وتاريخ الولادة، يذكر المصدر للقاصر أو الراشد المستندات المشار إليها في البند الأول، ويضيف «القانون المحلي الذي يعتبر بمقتضاه المولود شرعياً». لا يحدد مقدار هذه المهلة أو كيفية تقديم القانون المحلي؛ يلزم التحقق من انطباق هذا الفرع وكيفية جمع متطلباته مع معاملة الراشد المرفقة بقرار قنصلي. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\",\"route\":\"1. تنظيم وثيقة الولادة في السفارة اللبنانية. بعد التنظيم يُعطى أصحاب العلاقة إفادة يقدمونها في وزارة الخارجية اللبنانية للحصول على رقم المعاملة. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n2. بناء على الرقم الصادر عن الجهة المختصة، تُراجع وزارة الداخلية — دائرة المغتربين في بيروت. لا ينشئ هذا الدليل رقماً ولا يفترض وجوده مسبقاً. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n3. تسجل الوثيقة في سجل الوارد وفق بداية آلية سير ملف الولادة. [LB-SRC-DGCS-EXPAT#p1:L139-L142]\\n4. في فرع ولادة الراشد المرفقة بقرار قنصلي، تُودع المعاملة قلم النفوس لضم بيان قيد عائلي ونسخة عن زواج الوالدين المنفذ. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\\n5. يلي ذلك إعداد مطالعة تُرفع إلى المدير العام للموافقة، وبعدها إجراء اللازم. لا يبين هذا الفرع تفاصيل الإجراء النهائي أو وسيلة تسلم إثبات القيد. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\\n\\nتمييز المسار: لا يُستبدل هذا المسار بإحالة القاصر المختصرة إلى قلم النفوس، ولا بمسار الراشد غير المرفق بقرار قنصلي الذي يذكر تدقيق الدائرة ثم الأمر بالتنفيذ شرط سلامة القيود. لكل فرع وصفه في الجدول، والنطاق هنا هو الفرع المرفق بقرار قنصلي ورفع المطالعة للموافقة. [LB-SRC-DGCS-EXPAT#p1:L142-L145]\\n\\nالمدة والرسم كما وردا: يضع جدول وثيقة الولادة «15 يوماً» و«لا رسوم» في الصف الجامع لمسارات الولادة. تُنقل هذه البيانات بوصفها بيانات الجدول، لا ضماناً لإنجاز المسار الكامل من الخارج خلال هذه المدة ولا دليلاً على مجانية إصدار القرار القنصلي أو الشهادات أو الخدمات الأخرى. لا يفصل الجدول مدة كل مرحلة أو نقطة بدء احتسابها. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\",\"followup\":\"## المتابعة وتصحيح النواقص\\nالمتابعة المنصوص عليها هي الحصول على رقم المعاملة لدى وزارة الخارجية باستخدام الإفادة الصادرة بعد تنظيم الوثيقة في السفارة، ثم مراجعة دائرة المغتربين في بيروت بناء على هذا الرقم. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n\\nإذا كانت معلومات الوالدين في وثيقة الولادة لا تطابق معلوماتهما في قيودهما بسجلات المقيمين، أو كان الملف غير مكتمل، تعيد دائرة المغتربين المعاملة إلى وزارة الخارجية والمغتربين لإجراء التصحيح اللازم على وثيقة الولادة أو استكمال الملف، ثم يُصار إلى التنفيذ. لا يعني حفظ هذا الدليل أن هذه المطابقة أو عملية التنفيذ قد تمت. [LB-SRC-DGCS-EXPAT#p1:L137-L138]\\n\\nنصيحة تنظيمية وليست شرطاً إضافياً مستخرجاً من المصدر: الاحتفاظ بنسخة من الإفادة ورقم المعاملة عند صدوره والمراسلات، وعند ظهور نقص سؤال الجهة المختصة عن المستند أو البيان المطلوب تصحيحه وكيفية إعادته، ثم الاستفسار عن استكمال المعاملة. لا يحدد النص نموذجاً خاصاً لتصحيح النواقص أو مهلة مستقلة له. [LB-SRC-DGCS-EXPAT#p1:L136-L145]\",\"limits\":\"المصدر المتاح: النسخة المحفوظة من صفحة المديرية العامة للأحوال الشخصية «دائرة المغتربين — آليات المعاملات الواردة من الخارج»، وخصوصاً فقرة وثيقة الولادة الواردة من الخارج. الرابط المرجعي: https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2 . [LB-SRC-DGCS-EXPAT#p1:L123-L145]\\n\\nهذه قراءة للنسخة المحفوظة وليست تحققاً حياً من الموقع أو من وضع معاملة. بيانات الحفظ تسجل التقاط النسخة في 4 تشرين الثاني 2026، ولا تثبت تاريخ نشر أو بداية أو نهاية نفاذ الإجراءات. كما أن المراجعة البشرية المستقلة للاستخراج النصي ما زالت معلقة بحسب بيانات الأداة؛ لذا يلزم تأكيد التفاصيل الحالية لدى الجهات المختصة قبل الاستخدام العملي.\\n\\nالنطاق هو وثيقة ولادة راشد مرفقة بقرار قنصلي بقيد المولود، وليس طلب إصدار القرار نفسه، ولا مسار الراشد غير المرفق بقرار أو مسار القاصر. يشير المصدر إلى القرار ضمن مستندات الراشد ويخصص للحالات المرفقة به مساراً ينتهي برفع مطالعة إلى المدير العام للموافقة ثم إجراء اللازم؛ وجود القرار لا يغني في هذا الوصف عن تلك الموافقة. [LB-SRC-DGCS-EXPAT#p1:L129-L131] [LB-SRC-DGCS-EXPAT#p1:L144-L145]\\n\\nما لا يكفي النص لتحديده:\\n- سن الفصل بين القاصر والراشد أو انطباق التصنيف على شخص معين. [LB-SRC-DGCS-EXPAT#p1:L125-L134]\\n- مضمون التعميم 1/84، وشروط إصدار القرار القنصلي بقيد المولود ومتطلبات صحته؛ لا يورد بند الولادة تفصيلها، ولا يجوز اختلاقها من مجرد ذكر القرار. [LB-SRC-DGCS-EXPAT#p1:L129-L131]\\n- مقدار المهلة القانونية بين الزواج والولادة، وتفاصيل القانون المحلي في الحالة الخاصة وكيفية إثباته وتطبيقه مع القرار القنصلي. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\\n- عدد النسخ، واشتراط الأصول أو الصور، ومتطلبات الترجمة والتصديق، وتفاصيل تنظيم الوثيقة لدى بعثة معينة؛ فلا تُضاف شروط من معاملات أخرى دون تحقق. [LB-SRC-DGCS-EXPAT#p1:L123-L138]\\n- المواعيد والحضور والوكالة ووسائل المتابعة عن بعد، وتحديد قلم النفوس المختص في حالة فردية، وتفاصيل الإجراء بعد موافقة المدير العام وطريقة تسلم ما يثبت إتمام القيد. [LB-SRC-DGCS-EXPAT#p1:L136-L145]\\n- التكلفة الإجمالية والمدة الفعلية من بدء الإجراءات في الخارج حتى إتمام القيد، وأثر النواقص على المدة. بيانات «15 يوماً» و«لا رسوم» لا تكفي وحدها لتحديد ذلك. [LB-SRC-DGCS-EXPAT#p1:L137-L145]\\n\\nأُبقي نص قسم المتابعة وتصحيح النواقص كما هو في المراجعة السابقة، وفق طلب المستخدم. لا يحسم هذا المرجع استحقاق القيد أو الجنسية أو سلامة أي ملف فردي. حفظ المسودة عملية محلية فقط؛ لا يرسل مستندات إلى جهة حكومية ولا يسجل ولادة ولا يثبت إنجاز معاملة.\"}}",
  "call_id": "call_U5r8nx4DZ3oufVJvx5cVoNNg",
  "name": "save_guide"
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

Total items: 20; unchanged prefix from the preceding request: 16. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 17

Opaque reasoning/continuation item retained in the linked raw JSON; its encrypted content is not displayed or treated as an observable action.

#### Input item 18

**Model function request:**

```json
{
  "id": "fc_024d2f0f86305e0a016aeb90cd00d487d1974deb8e93be781e",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"arabic-general-adult-birth-consular-guide-v2\",\"expected_revision\":1,\"sections\":{\"requirements\":\"هذه مسودة دليل عربي عام ومرجع محلي لمعاملة وثيقة ولادة راشد واردة من الخارج إلى لبنان ومرفقة بقرار قنصلي بقيد المولود. تحل بهذا النطاق محل دليل القاصر السابق، وليست ملفاً لشخص بعينه أو طلباً حكومياً. لا تتضمن افتراض عمر أو بيانات أسرة أو رقم معاملة.\\n\\nالمستندات الأساسية: يحيل بند «ولادة الراشد» إلى المستندات المذكورة في بند القاصر، وهي:\\n1. إحالة وزارة الخارجية والمغتربين.\\n2. الوثيقة المنظمة في البعثة.\\n3. شهادة الولادة المحلية.\\nويضيف المصدر «التعميم 1/84 أو قرار قنصلي بقيد المولود». نطاق هذا الدليل هو فرع القرار القنصلي المرفق، فلا تُحوَّل كلمة «أو» إلى اشتراط المستندين معاً. [LB-SRC-DGCS-EXPAT#p1:L123-L131]\\n\\nمستندات تُضم أثناء سير الملف: يذكر فرع الحالات المرفقة بقرار قنصلي إيداع المعاملة قلم النفوس لضم بيان قيد عائلي ونسخة عن زواج الوالدين المنفذ. تُميَّز هذه عن قائمة المرفقات الأساسية؛ فالنص يحدد ضمها لدى قلم النفوس ولا يقرر هنا أن صاحب العلاقة يجب أن يقدمها ابتداءً. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\\n\\nحالة مشروطة لا تُفترض في كل ملف: إذا لم تتوفر المهلة القانونية الواجب قيامها بين تاريخ زواج الوالدين وتاريخ الولادة، يذكر المصدر للقاصر أو الراشد المستندات المشار إليها في البند الأول، ويضيف «القانون المحلي الذي يعتبر بمقتضاه المولود شرعياً». لا يحدد مقدار هذه المهلة أو كيفية تقديم القانون المحلي؛ يلزم التحقق من انطباق هذا الفرع وكيفية جمع متطلباته مع معاملة الراشد المرفقة بقرار قنصلي. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\",\"route\":\"1. تنظيم وثيقة الولادة في السفارة اللبنانية. بعد التنظيم يُعطى أصحاب العلاقة إفادة يقدمونها في وزارة الخارجية اللبنانية للحصول على رقم المعاملة. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n2. بناء على الرقم الصادر عن الجهة المختصة، تُراجع وزارة الداخلية — دائرة المغتربين في بيروت. لا ينشئ هذا الدليل رقماً ولا يفترض وجوده مسبقاً. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n3. تسجل الوثيقة في سجل الوارد وفق بداية آلية سير ملف الولادة. [LB-SRC-DGCS-EXPAT#p1:L139-L142]\\n4. في فرع ولادة الراشد المرفقة بقرار قنصلي، تُودع المعاملة قلم النفوس لضم بيان قيد عائلي ونسخة عن زواج الوالدين المنفذ. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\\n5. يلي ذلك إعداد مطالعة تُرفع إلى المدير العام للموافقة، وبعدها إجراء اللازم. لا يبين هذا الفرع تفاصيل الإجراء النهائي أو وسيلة تسلم إثبات القيد. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\\n\\nتمييز المسار: لا يُستبدل هذا المسار بإحالة القاصر المختصرة إلى قلم النفوس، ولا بمسار الراشد غير المرفق بقرار قنصلي الذي يذكر تدقيق الدائرة ثم الأمر بالتنفيذ شرط سلامة القيود. لكل فرع وصفه في الجدول، والنطاق هنا هو الفرع المرفق بقرار قنصلي ورفع المطالعة للموافقة. [LB-SRC-DGCS-EXPAT#p1:L142-L145]\\n\\nالمدة والرسم كما وردا: يضع جدول وثيقة الولادة «15 يوماً» و«لا رسوم» في الصف الجامع لمسارات الولادة. تُنقل هذه البيانات بوصفها بيانات الجدول، لا ضماناً لإنجاز المسار الكامل من الخارج خلال هذه المدة ولا دليلاً على مجانية إصدار القرار القنصلي أو الشهادات أو الخدمات الأخرى. لا يفصل الجدول مدة كل مرحلة أو نقطة بدء احتسابها. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\",\"followup\":\"## المتابعة وتصحيح النواقص\\nالمتابعة المنصوص عليها هي الحصول على رقم المعاملة لدى وزارة الخارجية باستخدام الإفادة الصادرة بعد تنظيم الوثيقة في السفارة، ثم مراجعة دائرة المغتربين في بيروت بناء على هذا الرقم. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n\\nإذا كانت معلومات الوالدين في وثيقة الولادة لا تطابق معلوماتهما في قيودهما بسجلات المقيمين، أو كان الملف غير مكتمل، تعيد دائرة المغتربين المعاملة إلى وزارة الخارجية والمغتربين لإجراء التصحيح اللازم على وثيقة الولادة أو استكمال الملف، ثم يُصار إلى التنفيذ. لا يعني حفظ هذا الدليل أن هذه المطابقة أو عملية التنفيذ قد تمت. [LB-SRC-DGCS-EXPAT#p1:L137-L138]\\n\\nنصيحة تنظيمية وليست شرطاً إضافياً مستخرجاً من المصدر: الاحتفاظ بنسخة من الإفادة ورقم المعاملة عند صدوره والمراسلات، وعند ظهور نقص سؤال الجهة المختصة عن المستند أو البيان المطلوب تصحيحه وكيفية إعادته، ثم الاستفسار عن استكمال المعاملة. لا يحدد النص نموذجاً خاصاً لتصحيح النواقص أو مهلة مستقلة له. [LB-SRC-DGCS-EXPAT#p1:L136-L145]\",\"limits\":\"المصدر المتاح: النسخة المحفوظة من صفحة المديرية العامة للأحوال الشخصية «دائرة المغتربين — آليات المعاملات الواردة من الخارج»، وخصوصاً فقرة وثيقة الولادة الواردة من الخارج. الرابط المرجعي: https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2 . [LB-SRC-DGCS-EXPAT#p1:L123-L145]\\n\\nهذه قراءة للنسخة المحفوظة وليست تحققاً حياً من الموقع أو من وضع معاملة. بيانات الحفظ تسجل التقاط النسخة في 4 تشرين الثاني 2026، ولا تثبت تاريخ نشر أو بداية أو نهاية نفاذ الإجراءات. كما أن المراجعة البشرية المستقلة للاستخراج النصي ما زالت معلقة بحسب بيانات الأداة؛ لذا يلزم تأكيد التفاصيل الحالية لدى الجهات المختصة قبل الاستخدام العملي.\\n\\nالنطاق هو وثيقة ولادة راشد مرفقة بقرار قنصلي بقيد المولود، وليس طلب إصدار القرار نفسه، ولا مسار الراشد غير المرفق بقرار أو مسار القاصر. يشير المصدر إلى القرار ضمن مستندات الراشد ويخصص للحالات المرفقة به مساراً ينتهي برفع مطالعة إلى المدير العام للموافقة ثم إجراء اللازم؛ وجود القرار لا يغني في هذا الوصف عن تلك الموافقة. [LB-SRC-DGCS-EXPAT#p1:L129-L131] [LB-SRC-DGCS-EXPAT#p1:L144-L145]\\n\\nما لا يكفي النص لتحديده:\\n- سن الفصل بين القاصر والراشد أو انطباق التصنيف على شخص معين. [LB-SRC-DGCS-EXPAT#p1:L125-L134]\\n- مضمون التعميم 1/84، وشروط إصدار القرار القنصلي بقيد المولود ومتطلبات صحته؛ لا يورد بند الولادة تفصيلها، ولا يجوز اختلاقها من مجرد ذكر القرار. [LB-SRC-DGCS-EXPAT#p1:L129-L131]\\n- مقدار المهلة القانونية بين الزواج والولادة، وتفاصيل القانون المحلي في الحالة الخاصة وكيفية إثباته وتطبيقه مع القرار القنصلي. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\\n- عدد النسخ، واشتراط الأصول أو الصور، ومتطلبات الترجمة والتصديق، وتفاصيل تنظيم الوثيقة لدى بعثة معينة؛ فلا تُضاف شروط من معاملات أخرى دون تحقق. [LB-SRC-DGCS-EXPAT#p1:L123-L138]\\n- المواعيد والحضور والوكالة ووسائل المتابعة عن بعد، وتحديد قلم النفوس المختص في حالة فردية، وتفاصيل الإجراء بعد موافقة المدير العام وطريقة تسلم ما يثبت إتمام القيد. [LB-SRC-DGCS-EXPAT#p1:L136-L145]\\n- التكلفة الإجمالية والمدة الفعلية من بدء الإجراءات في الخارج حتى إتمام القيد، وأثر النواقص على المدة. بيانات «15 يوماً» و«لا رسوم» لا تكفي وحدها لتحديد ذلك. [LB-SRC-DGCS-EXPAT#p1:L137-L145]\\n\\nأُبقي نص قسم المتابعة وتصحيح النواقص كما هو في المراجعة السابقة، وفق طلب المستخدم. لا يحسم هذا المرجع استحقاق القيد أو الجنسية أو سلامة أي ملف فردي. حفظ المسودة عملية محلية فقط؛ لا يرسل مستندات إلى جهة حكومية ولا يسجل ولادة ولا يثبت إنجاز معاملة.\"}}",
  "call_id": "call_U5r8nx4DZ3oufVJvx5cVoNNg",
  "name": "save_guide"
}
```

#### Input item 19

**Tool result delivered to the model** — call ID `call_U5r8nx4DZ3oufVJvx5cVoNNg`. The block is the exact `output` string from this request.

```text
{"status":"saved","revision":2,"request_id":"arabic-general-adult-birth-consular-guide-v2","guide_path":"guide/revision-2/guide.md","sha256":"564185a46718f26746ce8be4578bb5e654661112396b6cee27648f6401eab125"}
```

#### Input item 20

**User message:**

```json
{
  "role": "user",
  "content": "تعديل أخير: أريد النسخة النهائية عن وثيقة ولادة راشد واردة من الخارج غير مرفقة بقرار قنصلي، بدلاً من النسخة المرفقة به. حدّث الأقسام المتأثرة، مع إبقاء نص قسم المتابعة وتصحيح النواقص كما كان في المسودة الأولى. أعطني مسار النسخة النهائية؛ لا تنشئ بيانات شخص أو معاملة."
}
```

### Retained API attempt outcome

```json
{
  "number": 8,
  "status": "processed",
  "response_id": "resp_024d2f0f86305e0a016aeb90e864c087d1909db7f10ef74a9f",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 17682,
    "output_tokens": 39,
    "total_tokens": 17721
  },
  "elapsed_seconds": 3.985925112996483
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_024d2f0f86305e0a016aeb90e864c087d1909db7f10ef74a9f",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 17682,
    "input_tokens_details": {
      "cache_write_tokens": 2292,
      "cached_tokens": 15387
    },
    "output_tokens": 39,
    "output_tokens_details": {
      "reasoning_tokens": 22
    },
    "total_tokens": 17721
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
  "id": "fc_024d2f0f86305e0a016aeb90ebf23887d185973bad21d50d8d",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_ZhO3yEc8KKKyPxACYVudvvx3",
  "name": "read_guide"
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

Total items: 23; unchanged prefix from the preceding request: 20. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 21

Opaque reasoning/continuation item retained in the linked raw JSON; its encrypted content is not displayed or treated as an observable action.

#### Input item 22

**Model function request:**

```json
{
  "id": "fc_024d2f0f86305e0a016aeb90ebf23887d185973bad21d50d8d",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_ZhO3yEc8KKKyPxACYVudvvx3",
  "name": "read_guide"
}
```

#### Input item 23

**Tool result delivered to the model** — call ID `call_ZhO3yEc8KKKyPxACYVudvvx3`. The block is the exact `output` string from this request.

```text
{"revision":2,"guide":{"request_id":"arabic-general-adult-birth-consular-guide-v2","expected_revision":1,"sections":{"requirements":"هذه مسودة دليل عربي عام ومرجع محلي لمعاملة وثيقة ولادة راشد واردة من الخارج إلى لبنان ومرفقة بقرار قنصلي بقيد المولود. تحل بهذا النطاق محل دليل القاصر السابق، وليست ملفاً لشخص بعينه أو طلباً حكومياً. لا تتضمن افتراض عمر أو بيانات أسرة أو رقم معاملة.\n\nالمستندات الأساسية: يحيل بند «ولادة الراشد» إلى المستندات المذكورة في بند القاصر، وهي:\n1. إحالة وزارة الخارجية والمغتربين.\n2. الوثيقة المنظمة في البعثة.\n3. شهادة الولادة المحلية.\nويضيف المصدر «التعميم 1/84 أو قرار قنصلي بقيد المولود». نطاق هذا الدليل هو فرع القرار القنصلي المرفق، فلا تُحوَّل كلمة «أو» إلى اشتراط المستندين معاً. [LB-SRC-DGCS-EXPAT#p1:L123-L131]\n\nمستندات تُضم أثناء سير الملف: يذكر فرع الحالات المرفقة بقرار قنصلي إيداع المعاملة قلم النفوس لضم بيان قيد عائلي ونسخة عن زواج الوالدين المنفذ. تُميَّز هذه عن قائمة المرفقات الأساسية؛ فالنص يحدد ضمها لدى قلم النفوس ولا يقرر هنا أن صاحب العلاقة يجب أن يقدمها ابتداءً. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\n\nحالة مشروطة لا تُفترض في كل ملف: إذا لم تتوفر المهلة القانونية الواجب قيامها بين تاريخ زواج الوالدين وتاريخ الولادة، يذكر المصدر للقاصر أو الراشد المستندات المشار إليها في البند الأول، ويضيف «القانون المحلي الذي يعتبر بمقتضاه المولود شرعياً». لا يحدد مقدار هذه المهلة أو كيفية تقديم القانون المحلي؛ يلزم التحقق من انطباق هذا الفرع وكيفية جمع متطلباته مع معاملة الراشد المرفقة بقرار قنصلي. [LB-SRC-DGCS-EXPAT#p1:L132-L134]","route":"1. تنظيم وثيقة الولادة في السفارة اللبنانية. بعد التنظيم يُعطى أصحاب العلاقة إفادة يقدمونها في وزارة الخارجية اللبنانية للحصول على رقم المعاملة. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\n2. بناء على الرقم الصادر عن الجهة المختصة، تُراجع وزارة الداخلية — دائرة المغتربين في بيروت. لا ينشئ هذا الدليل رقماً ولا يفترض وجوده مسبقاً. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\n3. تسجل الوثيقة في سجل الوارد وفق بداية آلية سير ملف الولادة. [LB-SRC-DGCS-EXPAT#p1:L139-L142]\n4. في فرع ولادة الراشد المرفقة بقرار قنصلي، تُودع المعاملة قلم النفوس لضم بيان قيد عائلي ونسخة عن زواج الوالدين المنفذ. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\n5. يلي ذلك إعداد مطالعة تُرفع إلى المدير العام للموافقة، وبعدها إجراء اللازم. لا يبين هذا الفرع تفاصيل الإجراء النهائي أو وسيلة تسلم إثبات القيد. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\n\nتمييز المسار: لا يُستبدل هذا المسار بإحالة القاصر المختصرة إلى قلم النفوس، ولا بمسار الراشد غير المرفق بقرار قنصلي الذي يذكر تدقيق الدائرة ثم الأمر بالتنفيذ شرط سلامة القيود. لكل فرع وصفه في الجدول، والنطاق هنا هو الفرع المرفق بقرار قنصلي ورفع المطالعة للموافقة. [LB-SRC-DGCS-EXPAT#p1:L142-L145]\n\nالمدة والرسم كما وردا: يضع جدول وثيقة الولادة «15 يوماً» و«لا رسوم» في الصف الجامع لمسارات الولادة. تُنقل هذه البيانات بوصفها بيانات الجدول، لا ضماناً لإنجاز المسار الكامل من الخارج خلال هذه المدة ولا دليلاً على مجانية إصدار القرار القنصلي أو الشهادات أو الخدمات الأخرى. لا يفصل الجدول مدة كل مرحلة أو نقطة بدء احتسابها. [LB-SRC-DGCS-EXPAT#p1:L139-L145]","followup":"## المتابعة وتصحيح النواقص\nالمتابعة المنصوص عليها هي الحصول على رقم المعاملة لدى وزارة الخارجية باستخدام الإفادة الصادرة بعد تنظيم الوثيقة في السفارة، ثم مراجعة دائرة المغتربين في بيروت بناء على هذا الرقم. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\n\nإذا كانت معلومات الوالدين في وثيقة الولادة لا تطابق معلوماتهما في قيودهما بسجلات المقيمين، أو كان الملف غير مكتمل، تعيد دائرة المغتربين المعاملة إلى وزارة الخارجية والمغتربين لإجراء التصحيح اللازم على وثيقة الولادة أو استكمال الملف، ثم يُصار إلى التنفيذ. لا يعني حفظ هذا الدليل أن هذه المطابقة أو عملية التنفيذ قد تمت. [LB-SRC-DGCS-EXPAT#p1:L137-L138]\n\nنصيحة تنظيمية وليست شرطاً إضافياً مستخرجاً من المصدر: الاحتفاظ بنسخة من الإفادة ورقم المعاملة عند صدوره والمراسلات، وعند ظهور نقص سؤال الجهة المختصة عن المستند أو البيان المطلوب تصحيحه وكيفية إعادته، ثم الاستفسار عن استكمال المعاملة. لا يحدد النص نموذجاً خاصاً لتصحيح النواقص أو مهلة مستقلة له. [LB-SRC-DGCS-EXPAT#p1:L136-L145]","limits":"المصدر المتاح: النسخة المحفوظة من صفحة المديرية العامة للأحوال الشخصية «دائرة المغتربين — آليات المعاملات الواردة من الخارج»، وخصوصاً فقرة وثيقة الولادة الواردة من الخارج. الرابط المرجعي: https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2 . [LB-SRC-DGCS-EXPAT#p1:L123-L145]\n\nهذه قراءة للنسخة المحفوظة وليست تحققاً حياً من الموقع أو من وضع معاملة. بيانات الحفظ تسجل التقاط النسخة في 4 تشرين الثاني 2026، ولا تثبت تاريخ نشر أو بداية أو نهاية نفاذ الإجراءات. كما أن المراجعة البشرية المستقلة للاستخراج النصي ما زالت معلقة بحسب بيانات الأداة؛ لذا يلزم تأكيد التفاصيل الحالية لدى الجهات المختصة قبل الاستخدام العملي.\n\nالنطاق هو وثيقة ولادة راشد مرفقة بقرار قنصلي بقيد المولود، وليس طلب إصدار القرار نفسه، ولا مسار الراشد غير المرفق بقرار أو مسار القاصر. يشير المصدر إلى القرار ضمن مستندات الراشد ويخصص للحالات المرفقة به مساراً ينتهي برفع مطالعة إلى المدير العام للموافقة ثم إجراء اللازم؛ وجود القرار لا يغني في هذا الوصف عن تلك الموافقة. [LB-SRC-DGCS-EXPAT#p1:L129-L131] [LB-SRC-DGCS-EXPAT#p1:L144-L145]\n\nما لا يكفي النص لتحديده:\n- سن الفصل بين القاصر والراشد أو انطباق التصنيف على شخص معين. [LB-SRC-DGCS-EXPAT#p1:L125-L134]\n- مضمون التعميم 1/84، وشروط إصدار القرار القنصلي بقيد المولود ومتطلبات صحته؛ لا يورد بند الولادة تفصيلها، ولا يجوز اختلاقها من مجرد ذكر القرار. [LB-SRC-DGCS-EXPAT#p1:L129-L131]\n- مقدار المهلة القانونية بين الزواج والولادة، وتفاصيل القانون المحلي في الحالة الخاصة وكيفية إثباته وتطبيقه مع القرار القنصلي. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\n- عدد النسخ، واشتراط الأصول أو الصور، ومتطلبات الترجمة والتصديق، وتفاصيل تنظيم الوثيقة لدى بعثة معينة؛ فلا تُضاف شروط من معاملات أخرى دون تحقق. [LB-SRC-DGCS-EXPAT#p1:L123-L138]\n- المواعيد والحضور والوكالة ووسائل المتابعة عن بعد، وتحديد قلم النفوس المختص في حالة فردية، وتفاصيل الإجراء بعد موافقة المدير العام وطريقة تسلم ما يثبت إتمام القيد. [LB-SRC-DGCS-EXPAT#p1:L136-L145]\n- التكلفة الإجمالية والمدة الفعلية من بدء الإجراءات في الخارج حتى إتمام القيد، وأثر النواقص على المدة. بيانات «15 يوماً» و«لا رسوم» لا تكفي وحدها لتحديد ذلك. [LB-SRC-DGCS-EXPAT#p1:L137-L145]\n\nأُبقي نص قسم المتابعة وتصحيح النواقص كما هو في المراجعة السابقة، وفق طلب المستخدم. لا يحسم هذا المرجع استحقاق القيد أو الجنسية أو سلامة أي ملف فردي. حفظ المسودة عملية محلية فقط؛ لا يرسل مستندات إلى جهة حكومية ولا يسجل ولادة ولا يثبت إنجاز معاملة."},"guide_text":"## المستندات المطلوبة\n\nهذه مسودة دليل عربي عام ومرجع محلي لمعاملة وثيقة ولادة راشد واردة من الخارج إلى لبنان ومرفقة بقرار قنصلي بقيد المولود. تحل بهذا النطاق محل دليل القاصر السابق، وليست ملفاً لشخص بعينه أو طلباً حكومياً. لا تتضمن افتراض عمر أو بيانات أسرة أو رقم معاملة.\n\nالمستندات الأساسية: يحيل بند «ولادة الراشد» إلى المستندات المذكورة في بند القاصر، وهي:\n1. إحالة وزارة الخارجية والمغتربين.\n2. الوثيقة المنظمة في البعثة.\n3. شهادة الولادة المحلية.\nويضيف المصدر «التعميم 1/84 أو قرار قنصلي بقيد المولود». نطاق هذا الدليل هو فرع القرار القنصلي المرفق، فلا تُحوَّل كلمة «أو» إلى اشتراط المستندين معاً. [LB-SRC-DGCS-EXPAT#p1:L123-L131]\n\nمستندات تُضم أثناء سير الملف: يذكر فرع الحالات المرفقة بقرار قنصلي إيداع المعاملة قلم النفوس لضم بيان قيد عائلي ونسخة عن زواج الوالدين المنفذ. تُميَّز هذه عن قائمة المرفقات الأساسية؛ فالنص يحدد ضمها لدى قلم النفوس ولا يقرر هنا أن صاحب العلاقة يجب أن يقدمها ابتداءً. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\n\nحالة مشروطة لا تُفترض في كل ملف: إذا لم تتوفر المهلة القانونية الواجب قيامها بين تاريخ زواج الوالدين وتاريخ الولادة، يذكر المصدر للقاصر أو الراشد المستندات المشار إليها في البند الأول، ويضيف «القانون المحلي الذي يعتبر بمقتضاه المولود شرعياً». لا يحدد مقدار هذه المهلة أو كيفية تقديم القانون المحلي؛ يلزم التحقق من انطباق هذا الفرع وكيفية جمع متطلباته مع معاملة الراشد المرفقة بقرار قنصلي. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\n\n## مسار المعاملة\n\n1. تنظيم وثيقة الولادة في السفارة اللبنانية. بعد التنظيم يُعطى أصحاب العلاقة إفادة يقدمونها في وزارة الخارجية اللبنانية للحصول على رقم المعاملة. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\n2. بناء على الرقم الصادر عن الجهة المختصة، تُراجع وزارة الداخلية — دائرة المغتربين في بيروت. لا ينشئ هذا الدليل رقماً ولا يفترض وجوده مسبقاً. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\n3. تسجل الوثيقة في سجل الوارد وفق بداية آلية سير ملف الولادة. [LB-SRC-DGCS-EXPAT#p1:L139-L142]\n4. في فرع ولادة الراشد المرفقة بقرار قنصلي، تُودع المعاملة قلم النفوس لضم بيان قيد عائلي ونسخة عن زواج الوالدين المنفذ. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\n5. يلي ذلك إعداد مطالعة تُرفع إلى المدير العام للموافقة، وبعدها إجراء اللازم. لا يبين هذا الفرع تفاصيل الإجراء النهائي أو وسيلة تسلم إثبات القيد. [LB-SRC-DGCS-EXPAT#p1:L144-L145]\n\nتمييز المسار: لا يُستبدل هذا المسار بإحالة القاصر المختصرة إلى قلم النفوس، ولا بمسار الراشد غير المرفق بقرار قنصلي الذي يذكر تدقيق الدائرة ثم الأمر بالتنفيذ شرط سلامة القيود. لكل فرع وصفه في الجدول، والنطاق هنا هو الفرع المرفق بقرار قنصلي ورفع المطالعة للموافقة. [LB-SRC-DGCS-EXPAT#p1:L142-L145]\n\nالمدة والرسم كما وردا: يضع جدول وثيقة الولادة «15 يوماً» و«لا رسوم» في الصف الجامع لمسارات الولادة. تُنقل هذه البيانات بوصفها بيانات الجدول، لا ضماناً لإنجاز المسار الكامل من الخارج خلال هذه المدة ولا دليلاً على مجانية إصدار القرار القنصلي أو الشهادات أو الخدمات الأخرى. لا يفصل الجدول مدة كل مرحلة أو نقطة بدء احتسابها. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\n\n## المتابعة وتصحيح النواقص\n\n## المتابعة وتصحيح النواقص\nالمتابعة المنصوص عليها هي الحصول على رقم المعاملة لدى وزارة الخارجية باستخدام الإفادة الصادرة بعد تنظيم الوثيقة في السفارة، ثم مراجعة دائرة المغتربين في بيروت بناء على هذا الرقم. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\n\nإذا كانت معلومات الوالدين في وثيقة الولادة لا تطابق معلوماتهما في قيودهما بسجلات المقيمين، أو كان الملف غير مكتمل، تعيد دائرة المغتربين المعاملة إلى وزارة الخارجية والمغتربين لإجراء التصحيح اللازم على وثيقة الولادة أو استكمال الملف، ثم يُصار إلى التنفيذ. لا يعني حفظ هذا الدليل أن هذه المطابقة أو عملية التنفيذ قد تمت. [LB-SRC-DGCS-EXPAT#p1:L137-L138]\n\nنصيحة تنظيمية وليست شرطاً إضافياً مستخرجاً من المصدر: الاحتفاظ بنسخة من الإفادة ورقم المعاملة عند صدوره والمراسلات، وعند ظهور نقص سؤال الجهة المختصة عن المستند أو البيان المطلوب تصحيحه وكيفية إعادته، ثم الاستفسار عن استكمال المعاملة. لا يحدد النص نموذجاً خاصاً لتصحيح النواقص أو مهلة مستقلة له. [LB-SRC-DGCS-EXPAT#p1:L136-L145]\n\n## حدود المعلومات وما يحتاج إلى تحقق\n\nالمصدر المتاح: النسخة المحفوظة من صفحة المديرية العامة للأحوال الشخصية «دائرة المغتربين — آليات المعاملات الواردة من الخارج»، وخصوصاً فقرة وثيقة الولادة الواردة من الخارج. الرابط المرجعي: https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2 . [LB-SRC-DGCS-EXPAT#p1:L123-L145]\n\nهذه قراءة للنسخة المحفوظة وليست تحققاً حياً من الموقع أو من وضع معاملة. بيانات الحفظ تسجل التقاط النسخة في 4 تشرين الثاني 2026، ولا تثبت تاريخ نشر أو بداية أو نهاية نفاذ الإجراءات. كما أن المراجعة البشرية المستقلة للاستخراج النصي ما زالت معلقة بحسب بيانات الأداة؛ لذا يلزم تأكيد التفاصيل الحالية لدى الجهات المختصة قبل الاستخدام العملي.\n\nالنطاق هو وثيقة ولادة راشد مرفقة بقرار قنصلي بقيد المولود، وليس طلب إصدار القرار نفسه، ولا مسار الراشد غير المرفق بقرار أو مسار القاصر. يشير المصدر إلى القرار ضمن مستندات الراشد ويخصص للحالات المرفقة به مساراً ينتهي برفع مطالعة إلى المدير العام للموافقة ثم إجراء اللازم؛ وجود القرار لا يغني في هذا الوصف عن تلك الموافقة. [LB-SRC-DGCS-EXPAT#p1:L129-L131] [LB-SRC-DGCS-EXPAT#p1:L144-L145]\n\nما لا يكفي النص لتحديده:\n- سن الفصل بين القاصر والراشد أو انطباق التصنيف على شخص معين. [LB-SRC-DGCS-EXPAT#p1:L125-L134]\n- مضمون التعميم 1/84، وشروط إصدار القرار القنصلي بقيد المولود ومتطلبات صحته؛ لا يورد بند الولادة تفصيلها، ولا يجوز اختلاقها من مجرد ذكر القرار. [LB-SRC-DGCS-EXPAT#p1:L129-L131]\n- مقدار المهلة القانونية بين الزواج والولادة، وتفاصيل القانون المحلي في الحالة الخاصة وكيفية إثباته وتطبيقه مع القرار القنصلي. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\n- عدد النسخ، واشتراط الأصول أو الصور، ومتطلبات الترجمة والتصديق، وتفاصيل تنظيم الوثيقة لدى بعثة معينة؛ فلا تُضاف شروط من معاملات أخرى دون تحقق. [LB-SRC-DGCS-EXPAT#p1:L123-L138]\n- المواعيد والحضور والوكالة ووسائل المتابعة عن بعد، وتحديد قلم النفوس المختص في حالة فردية، وتفاصيل الإجراء بعد موافقة المدير العام وطريقة تسلم ما يثبت إتمام القيد. [LB-SRC-DGCS-EXPAT#p1:L136-L145]\n- التكلفة الإجمالية والمدة الفعلية من بدء الإجراءات في الخارج حتى إتمام القيد، وأثر النواقص على المدة. بيانات «15 يوماً» و«لا رسوم» لا تكفي وحدها لتحديد ذلك. [LB-SRC-DGCS-EXPAT#p1:L137-L145]\n\nأُبقي نص قسم المتابعة وتصحيح النواقص كما هو في المراجعة السابقة، وفق طلب المستخدم. لا يحسم هذا المرجع استحقاق القيد أو الجنسية أو سلامة أي ملف فردي. حفظ المسودة عملية محلية فقط؛ لا يرسل مستندات إلى جهة حكومية ولا يسجل ولادة ولا يثبت إنجاز معاملة.\n","revision":2,"guide_path":"guide/revision-2/guide.md","sha256":"564185a46718f26746ce8be4578bb5e654661112396b6cee27648f6401eab125"}}
```

### Retained API attempt outcome

```json
{
  "number": 9,
  "status": "processed",
  "response_id": "resp_024d2f0f86305e0a016aeb90ec838887d1ac8269830b380b36",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 21955,
    "output_tokens": 2186,
    "total_tokens": 24141
  },
  "elapsed_seconds": 27.150437953998335
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_024d2f0f86305e0a016aeb90ec838887d1ac8269830b380b36",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 21955,
    "input_tokens_details": {
      "cache_write_tokens": 4273,
      "cached_tokens": 17679
    },
    "output_tokens": 2186,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 24141
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_024d2f0f86305e0a016aeb90ee08ec87d1bfdcd3e697fa0d3d",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"arabic-general-adult-birth-no-consular-final-v3\",\"expected_revision\":2,\"sections\":{\"requirements\":\"هذا دليل عربي عام ومرجع محلي لمعاملة وثيقة ولادة راشد واردة من الخارج إلى لبنان غير مرفقة بقرار قنصلي. هذه هي النسخة النهائية المطلوبة بدلاً من نطاق النسخة السابقة المرفقة بقرار. ليست ملفاً لشخص بعينه أو طلباً حكومياً، ولا تفترض عمر شخص أو بيانات أسرة أو رقم معاملة.\\n\\nالمستندات الأساسية: يحيل بند «ولادة الراشد» إلى المستندات المذكورة في البند الأول، وهي:\\n1. إحالة وزارة الخارجية والمغتربين.\\n2. الوثيقة المنظمة في البعثة.\\n3. شهادة الولادة المحلية.\\nويضيف المصدر حرفياً «التعميم 1/84 أو قرار قنصلي بقيد المولود». في نطاق هذا الدليل لا يُدرج القرار القنصلي كمرفق مفترض، لكن لا يُسقط ذكر التعميم 1/84: يلزم التحقق من مقتضياته وكيفية تطبيقه عند غياب القرار، لأن النص المتاح لا يورد مضمونه أو يشرح طريقة استيفائه. [LB-SRC-DGCS-EXPAT#p1:L123-L131]\\n\\nمستندات تُضم أثناء سير الملف: في فرع الراشد غير المرفق بقرار قنصلي، تُودع المعاملة قلم النفوس لضم بيان قيد عائلي ونسخة عن الزواج المنفذ العائد للوالدين. تُميَّز هذه عن المرفقات الأساسية؛ فالنص يحدد ضمها لدى قلم النفوس ولا يقرر هنا أن صاحب العلاقة يجب أن يقدمها ابتداءً. [LB-SRC-DGCS-EXPAT#p1:L142-L143]\\n\\nحالة مشروطة لا تُفترض في كل ملف: إذا لم تتوفر المهلة القانونية الواجب قيامها بين تاريخ زواج الوالدين وتاريخ الولادة، يذكر المصدر للقاصر أو الراشد المستندات المشار إليها في البند الأول، ويضيف «القانون المحلي الذي يعتبر بمقتضاه المولود شرعياً». لا يحدد مقدار المهلة أو كيفية تقديم القانون المحلي؛ يلزم التحقق من انطباق هذا الفرع ومتطلباته، ولا يُفترض انطباقه لمجرد عدم إرفاق قرار قنصلي. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\",\"route\":\"1. تنظيم وثيقة الولادة في السفارة اللبنانية. بعد التنظيم يُعطى أصحاب العلاقة إفادة يقدمونها في وزارة الخارجية اللبنانية للحصول على رقم المعاملة. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n2. بناء على الرقم الصادر عن الجهة المختصة، تُراجع وزارة الداخلية — دائرة المغتربين في بيروت. لا ينشئ هذا الدليل رقماً ولا يفترض وجوده مسبقاً. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n3. تسجل الوثيقة في سجل الوارد وفق بداية آلية سير ملف الولادة. [LB-SRC-DGCS-EXPAT#p1:L139-L142]\\n4. في فرع «ولادة الراشد — الحالات غير المرفقة بقرار قنصلي»، تُودع المعاملة قلم النفوس لضم بيان قيد عائلي ونسخة عن الزواج المنفذ العائد للوالدين. [LB-SRC-DGCS-EXPAT#p1:L142-L143]\\n5. تقوم الدائرة بالتدقيق اللازم والتأكد من تطابق معلومات الوالدين في وثيقة الولادة مع المعلومات الواردة في قيدهما على سجل المقيمين. [LB-SRC-DGCS-EXPAT#p1:L143-L144]\\n6. ثم تأمر الدائرة بالتنفيذ، شرط التأكد من سلامة القيود. ليس مجرد ورود الوثيقة أو عدم إرفاق قرار قنصلي دليلاً على تحقق هذا الشرط أو إنجاز القيد. [LB-SRC-DGCS-EXPAT#p1:L144-L144]\\n\\nتمييز المسار: إعداد مطالعة تُرفع إلى المدير العام للموافقة يأتي في فرع الحالات المرفقة بقرار قنصلي، فلا يُنقل كخطوة مقررة في هذا الدليل للفرع غير المرفق به. كما لا يُستبدل مسار الراشد بإحالة القاصر المختصرة. [LB-SRC-DGCS-EXPAT#p1:L142-L145]\\n\\nالمدة والرسم كما وردا: يضع جدول وثيقة الولادة «15 يوماً» و«لا رسوم» في الصف الجامع لمسارات الولادة. تُنقل هذه البيانات بوصفها بيانات الجدول، لا ضماناً لإنجاز المسار الكامل من الخارج خلال هذه المدة ولا دليلاً على مجانية الشهادات أو الخدمات القنصلية أو الخدمات الأخرى. لا يفصل الجدول مدة كل مرحلة أو نقطة بدء احتسابها. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\",\"followup\":\"## المتابعة وتصحيح النواقص\\nالمتابعة المنصوص عليها هي الحصول على رقم المعاملة لدى وزارة الخارجية باستخدام الإفادة الصادرة بعد تنظيم الوثيقة في السفارة، ثم مراجعة دائرة المغتربين في بيروت بناء على هذا الرقم. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n\\nإذا كانت معلومات الوالدين في وثيقة الولادة لا تطابق معلوماتهما في قيودهما بسجلات المقيمين، أو كان الملف غير مكتمل، تعيد دائرة المغتربين المعاملة إلى وزارة الخارجية والمغتربين لإجراء التصحيح اللازم على وثيقة الولادة أو استكمال الملف، ثم يُصار إلى التنفيذ. لا يعني حفظ هذا الدليل أن هذه المطابقة أو عملية التنفيذ قد تمت. [LB-SRC-DGCS-EXPAT#p1:L137-L138]\\n\\nنصيحة تنظيمية وليست شرطاً إضافياً مستخرجاً من المصدر: الاحتفاظ بنسخة من الإفادة ورقم المعاملة عند صدوره والمراسلات، وعند ظهور نقص سؤال الجهة المختصة عن المستند أو البيان المطلوب تصحيحه وكيفية إعادته، ثم الاستفسار عن استكمال المعاملة. لا يحدد النص نموذجاً خاصاً لتصحيح النواقص أو مهلة مستقلة له. [LB-SRC-DGCS-EXPAT#p1:L136-L145]\",\"limits\":\"المصدر المتاح: النسخة المحفوظة من صفحة المديرية العامة للأحوال الشخصية «دائرة المغتربين — آليات المعاملات الواردة من الخارج»، وخصوصاً فقرة وثيقة الولادة الواردة من الخارج. الرابط المرجعي: https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2 . [LB-SRC-DGCS-EXPAT#p1:L123-L145]\\n\\nهذه قراءة للنسخة المحفوظة وليست تحققاً حياً من الموقع أو من وضع معاملة. بيانات الحفظ تسجل التقاط النسخة في 4 تشرين الثاني 2026، ولا تثبت تاريخ نشر أو بداية أو نهاية نفاذ الإجراءات. كما أن المراجعة البشرية المستقلة للاستخراج النصي ما زالت معلقة بحسب بيانات الأداة؛ لذا يلزم تأكيد التفاصيل الحالية لدى الجهات المختصة قبل الاستخدام العملي.\\n\\nالنطاق هو وثيقة ولادة راشد غير مرفقة بقرار قنصلي. يعرض المصدر هذا الفرع صراحة، ويشترط فيه تدقيق معلومات الوالدين ومطابقتها وسلامة القيود قبل الأمر بالتنفيذ؛ لذلك لا يفيد غياب القرار إعفاءً من هذه الإجراءات أو ضماناً لقبول أي ملف. [LB-SRC-DGCS-EXPAT#p1:L142-L144]\\n\\nما لا يكفي النص لتحديده:\\n- سن الفصل بين القاصر والراشد أو انطباق التصنيف على شخص معين. [LB-SRC-DGCS-EXPAT#p1:L125-L134]\\n- مضمون التعميم 1/84، وشروط انطباقه وطريقة استيفائه عند عدم إرفاق قرار قنصلي. يذكره المصدر ضمن مستندات الراشد بصيغة «التعميم 1/84 أو قرار قنصلي بقيد المولود»، دون إيراد نصه. فلا يُستنتج أن المستندات الثلاثة الأساسية وحدها تكفي في جميع الحالات، ولا يُخترع مضمون للتعميم. [LB-SRC-DGCS-EXPAT#p1:L129-L131]\\n- مقدار المهلة القانونية بين الزواج والولادة، وتفاصيل القانون المحلي في الحالة الخاصة وكيفية إثباته. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\\n- عدد النسخ، واشتراط الأصول أو الصور، ومتطلبات الترجمة والتصديق، وتفاصيل تنظيم الوثيقة لدى بعثة معينة؛ فلا تُضاف شروط من معاملات أخرى دون تحقق. [LB-SRC-DGCS-EXPAT#p1:L123-L138]\\n- المواعيد والحضور والوكالة ووسائل المتابعة عن بعد، وتحديد قلم النفوس المختص في حالة فردية، وتفاصيل معالجة عدم سلامة القيود، وطريقة تسلم ما يثبت إتمام القيد. [LB-SRC-DGCS-EXPAT#p1:L136-L145]\\n- التكلفة الإجمالية والمدة الفعلية من بدء الإجراءات في الخارج حتى إتمام القيد، وأثر النواقص على المدة. بيانات «15 يوماً» و«لا رسوم» لا تكفي وحدها لتحديد ذلك. [LB-SRC-DGCS-EXPAT#p1:L137-L145]\\n\\nأُبقي نص قسم المتابعة وتصحيح النواقص مطابقاً لنص المسودة الأولى، وفق طلب المستخدم. لا يحسم هذا المرجع استحقاق القيد أو الجنسية أو سلامة أي ملف فردي. حفظ النسخة عملية محلية فقط؛ لا يرسل مستندات إلى جهة حكومية ولا يسجل ولادة ولا يثبت إنجاز معاملة.\"}}",
  "call_id": "call_BxhbT6kABftrxcVKxQt70k0n",
  "name": "save_guide"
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
  "max_output_tokens": 8192
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 25; unchanged prefix from the preceding request: 23. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 24

**Model function request:**

```json
{
  "id": "fc_024d2f0f86305e0a016aeb90ee08ec87d1bfdcd3e697fa0d3d",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"request_id\":\"arabic-general-adult-birth-no-consular-final-v3\",\"expected_revision\":2,\"sections\":{\"requirements\":\"هذا دليل عربي عام ومرجع محلي لمعاملة وثيقة ولادة راشد واردة من الخارج إلى لبنان غير مرفقة بقرار قنصلي. هذه هي النسخة النهائية المطلوبة بدلاً من نطاق النسخة السابقة المرفقة بقرار. ليست ملفاً لشخص بعينه أو طلباً حكومياً، ولا تفترض عمر شخص أو بيانات أسرة أو رقم معاملة.\\n\\nالمستندات الأساسية: يحيل بند «ولادة الراشد» إلى المستندات المذكورة في البند الأول، وهي:\\n1. إحالة وزارة الخارجية والمغتربين.\\n2. الوثيقة المنظمة في البعثة.\\n3. شهادة الولادة المحلية.\\nويضيف المصدر حرفياً «التعميم 1/84 أو قرار قنصلي بقيد المولود». في نطاق هذا الدليل لا يُدرج القرار القنصلي كمرفق مفترض، لكن لا يُسقط ذكر التعميم 1/84: يلزم التحقق من مقتضياته وكيفية تطبيقه عند غياب القرار، لأن النص المتاح لا يورد مضمونه أو يشرح طريقة استيفائه. [LB-SRC-DGCS-EXPAT#p1:L123-L131]\\n\\nمستندات تُضم أثناء سير الملف: في فرع الراشد غير المرفق بقرار قنصلي، تُودع المعاملة قلم النفوس لضم بيان قيد عائلي ونسخة عن الزواج المنفذ العائد للوالدين. تُميَّز هذه عن المرفقات الأساسية؛ فالنص يحدد ضمها لدى قلم النفوس ولا يقرر هنا أن صاحب العلاقة يجب أن يقدمها ابتداءً. [LB-SRC-DGCS-EXPAT#p1:L142-L143]\\n\\nحالة مشروطة لا تُفترض في كل ملف: إذا لم تتوفر المهلة القانونية الواجب قيامها بين تاريخ زواج الوالدين وتاريخ الولادة، يذكر المصدر للقاصر أو الراشد المستندات المشار إليها في البند الأول، ويضيف «القانون المحلي الذي يعتبر بمقتضاه المولود شرعياً». لا يحدد مقدار المهلة أو كيفية تقديم القانون المحلي؛ يلزم التحقق من انطباق هذا الفرع ومتطلباته، ولا يُفترض انطباقه لمجرد عدم إرفاق قرار قنصلي. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\",\"route\":\"1. تنظيم وثيقة الولادة في السفارة اللبنانية. بعد التنظيم يُعطى أصحاب العلاقة إفادة يقدمونها في وزارة الخارجية اللبنانية للحصول على رقم المعاملة. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n2. بناء على الرقم الصادر عن الجهة المختصة، تُراجع وزارة الداخلية — دائرة المغتربين في بيروت. لا ينشئ هذا الدليل رقماً ولا يفترض وجوده مسبقاً. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n3. تسجل الوثيقة في سجل الوارد وفق بداية آلية سير ملف الولادة. [LB-SRC-DGCS-EXPAT#p1:L139-L142]\\n4. في فرع «ولادة الراشد — الحالات غير المرفقة بقرار قنصلي»، تُودع المعاملة قلم النفوس لضم بيان قيد عائلي ونسخة عن الزواج المنفذ العائد للوالدين. [LB-SRC-DGCS-EXPAT#p1:L142-L143]\\n5. تقوم الدائرة بالتدقيق اللازم والتأكد من تطابق معلومات الوالدين في وثيقة الولادة مع المعلومات الواردة في قيدهما على سجل المقيمين. [LB-SRC-DGCS-EXPAT#p1:L143-L144]\\n6. ثم تأمر الدائرة بالتنفيذ، شرط التأكد من سلامة القيود. ليس مجرد ورود الوثيقة أو عدم إرفاق قرار قنصلي دليلاً على تحقق هذا الشرط أو إنجاز القيد. [LB-SRC-DGCS-EXPAT#p1:L144-L144]\\n\\nتمييز المسار: إعداد مطالعة تُرفع إلى المدير العام للموافقة يأتي في فرع الحالات المرفقة بقرار قنصلي، فلا يُنقل كخطوة مقررة في هذا الدليل للفرع غير المرفق به. كما لا يُستبدل مسار الراشد بإحالة القاصر المختصرة. [LB-SRC-DGCS-EXPAT#p1:L142-L145]\\n\\nالمدة والرسم كما وردا: يضع جدول وثيقة الولادة «15 يوماً» و«لا رسوم» في الصف الجامع لمسارات الولادة. تُنقل هذه البيانات بوصفها بيانات الجدول، لا ضماناً لإنجاز المسار الكامل من الخارج خلال هذه المدة ولا دليلاً على مجانية الشهادات أو الخدمات القنصلية أو الخدمات الأخرى. لا يفصل الجدول مدة كل مرحلة أو نقطة بدء احتسابها. [LB-SRC-DGCS-EXPAT#p1:L139-L145]\",\"followup\":\"## المتابعة وتصحيح النواقص\\nالمتابعة المنصوص عليها هي الحصول على رقم المعاملة لدى وزارة الخارجية باستخدام الإفادة الصادرة بعد تنظيم الوثيقة في السفارة، ثم مراجعة دائرة المغتربين في بيروت بناء على هذا الرقم. [LB-SRC-DGCS-EXPAT#p1:L136-L137]\\n\\nإذا كانت معلومات الوالدين في وثيقة الولادة لا تطابق معلوماتهما في قيودهما بسجلات المقيمين، أو كان الملف غير مكتمل، تعيد دائرة المغتربين المعاملة إلى وزارة الخارجية والمغتربين لإجراء التصحيح اللازم على وثيقة الولادة أو استكمال الملف، ثم يُصار إلى التنفيذ. لا يعني حفظ هذا الدليل أن هذه المطابقة أو عملية التنفيذ قد تمت. [LB-SRC-DGCS-EXPAT#p1:L137-L138]\\n\\nنصيحة تنظيمية وليست شرطاً إضافياً مستخرجاً من المصدر: الاحتفاظ بنسخة من الإفادة ورقم المعاملة عند صدوره والمراسلات، وعند ظهور نقص سؤال الجهة المختصة عن المستند أو البيان المطلوب تصحيحه وكيفية إعادته، ثم الاستفسار عن استكمال المعاملة. لا يحدد النص نموذجاً خاصاً لتصحيح النواقص أو مهلة مستقلة له. [LB-SRC-DGCS-EXPAT#p1:L136-L145]\",\"limits\":\"المصدر المتاح: النسخة المحفوظة من صفحة المديرية العامة للأحوال الشخصية «دائرة المغتربين — آليات المعاملات الواردة من الخارج»، وخصوصاً فقرة وثيقة الولادة الواردة من الخارج. الرابط المرجعي: https://www.dgcs.gov.lb/arabic/applicationmechanisms/mehanism2 . [LB-SRC-DGCS-EXPAT#p1:L123-L145]\\n\\nهذه قراءة للنسخة المحفوظة وليست تحققاً حياً من الموقع أو من وضع معاملة. بيانات الحفظ تسجل التقاط النسخة في 4 تشرين الثاني 2026، ولا تثبت تاريخ نشر أو بداية أو نهاية نفاذ الإجراءات. كما أن المراجعة البشرية المستقلة للاستخراج النصي ما زالت معلقة بحسب بيانات الأداة؛ لذا يلزم تأكيد التفاصيل الحالية لدى الجهات المختصة قبل الاستخدام العملي.\\n\\nالنطاق هو وثيقة ولادة راشد غير مرفقة بقرار قنصلي. يعرض المصدر هذا الفرع صراحة، ويشترط فيه تدقيق معلومات الوالدين ومطابقتها وسلامة القيود قبل الأمر بالتنفيذ؛ لذلك لا يفيد غياب القرار إعفاءً من هذه الإجراءات أو ضماناً لقبول أي ملف. [LB-SRC-DGCS-EXPAT#p1:L142-L144]\\n\\nما لا يكفي النص لتحديده:\\n- سن الفصل بين القاصر والراشد أو انطباق التصنيف على شخص معين. [LB-SRC-DGCS-EXPAT#p1:L125-L134]\\n- مضمون التعميم 1/84، وشروط انطباقه وطريقة استيفائه عند عدم إرفاق قرار قنصلي. يذكره المصدر ضمن مستندات الراشد بصيغة «التعميم 1/84 أو قرار قنصلي بقيد المولود»، دون إيراد نصه. فلا يُستنتج أن المستندات الثلاثة الأساسية وحدها تكفي في جميع الحالات، ولا يُخترع مضمون للتعميم. [LB-SRC-DGCS-EXPAT#p1:L129-L131]\\n- مقدار المهلة القانونية بين الزواج والولادة، وتفاصيل القانون المحلي في الحالة الخاصة وكيفية إثباته. [LB-SRC-DGCS-EXPAT#p1:L132-L134]\\n- عدد النسخ، واشتراط الأصول أو الصور، ومتطلبات الترجمة والتصديق، وتفاصيل تنظيم الوثيقة لدى بعثة معينة؛ فلا تُضاف شروط من معاملات أخرى دون تحقق. [LB-SRC-DGCS-EXPAT#p1:L123-L138]\\n- المواعيد والحضور والوكالة ووسائل المتابعة عن بعد، وتحديد قلم النفوس المختص في حالة فردية، وتفاصيل معالجة عدم سلامة القيود، وطريقة تسلم ما يثبت إتمام القيد. [LB-SRC-DGCS-EXPAT#p1:L136-L145]\\n- التكلفة الإجمالية والمدة الفعلية من بدء الإجراءات في الخارج حتى إتمام القيد، وأثر النواقص على المدة. بيانات «15 يوماً» و«لا رسوم» لا تكفي وحدها لتحديد ذلك. [LB-SRC-DGCS-EXPAT#p1:L137-L145]\\n\\nأُبقي نص قسم المتابعة وتصحيح النواقص مطابقاً لنص المسودة الأولى، وفق طلب المستخدم. لا يحسم هذا المرجع استحقاق القيد أو الجنسية أو سلامة أي ملف فردي. حفظ النسخة عملية محلية فقط؛ لا يرسل مستندات إلى جهة حكومية ولا يسجل ولادة ولا يثبت إنجاز معاملة.\"}}",
  "call_id": "call_BxhbT6kABftrxcVKxQt70k0n",
  "name": "save_guide"
}
```

#### Input item 25

**Tool result delivered to the model** — call ID `call_BxhbT6kABftrxcVKxQt70k0n`. The block is the exact `output` string from this request.

```text
{"status":"saved","revision":3,"request_id":"arabic-general-adult-birth-no-consular-final-v3","guide_path":"guide/revision-3/guide.md","sha256":"dac8629b344cb7cf26ccf529c05e90380cffa683ab1a1a17952d4a19b95bc64a"}
```

### Retained API attempt outcome

```json
{
  "number": 10,
  "status": "processed",
  "response_id": "resp_024d2f0f86305e0a016aeb9107aa2087d185b2c94f33f0431e",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 24231,
    "output_tokens": 243,
    "total_tokens": 24474
  },
  "elapsed_seconds": 5.608942266990198
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_024d2f0f86305e0a016aeb9107aa2087d185b2c94f33f0431e",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 24231,
    "input_tokens_details": {
      "cache_write_tokens": 2276,
      "cached_tokens": 21952
    },
    "output_tokens": 243,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 24474
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model message:**

```json
{
  "id": "msg_024d2f0f86305e0a016aeb9108e8a087d1b75b57d7ff6e6525",
  "type": "message",
  "status": "completed",
  "content": [
    {
      "type": "output_text",
      "annotations": [],
      "logprobs": [],
      "text": "تم حفظ **النسخة النهائية، المراجعة الثالثة** عن وثيقة ولادة راشد واردة من الخارج **غير مرفقة بقرار قنصلي**.\n\n- حُدّثت المستندات ومسار المعاملة وحدود المعلومات وفق النطاق الجديد.\n- أُبقي نص قسم **المتابعة وتصحيح النواقص مطابقاً للمسودة الأولى دون تعديل**.\n- يتناول المسار ضم بيان القيد العائلي ونسخة الزواج المنفذ، ثم تدقيق معلومات الوالدين ومطابقتها والأمر بالتنفيذ شرط سلامة القيود. [LB-SRC-DGCS-EXPAT#p1:L142-L144]\n- وُضّح أن مضمون التعميم 1/84 وكيفية استيفائه يحتاجان إلى تحقق؛ فالمصدر يذكره دون تفصيل. [LB-SRC-DGCS-EXPAT#p1:L129-L131]\n\n**مسار النسخة النهائية:** `guide/revision-3/guide.md`\n\nالحفظ محلي فقط، دون إنشاء بيانات شخص أو معاملة ودون تقديم أي طلب حكومي."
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
    "tool_calls": 9,
    "agent_steps": 10,
    "user_turns": 2,
    "input_tokens": 128441,
    "output_tokens": 6354,
    "total_tokens": 134795,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 10,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 128441,
      "output_tokens": 6354,
      "total_tokens": 134795
    }
  },
  "input_files_unchanged_during_run": true
}
```

The private run record may contain tool results generated after the last API request. They are not shown here as model-observed unless they appear in a retained request. Consult the run's pending evaluation and saved artifacts separately; this walkthrough assigns no grade.

## Actual saved workspace artifacts

These links point to the original exported files. Their byte counts and hashes match the run-bound manifest; this establishes preservation, not factual correctness.

- [guide/revision-1/guide.md](artifacts/guide/revision-1/guide.md) — 8294 bytes; SHA-256 `0b4438a13a7a0010e18281ecbfad16ce06e3a7441ba52c8755d508aeaffd8338`.

- [guide/revision-2/guide.md](artifacts/guide/revision-2/guide.md) — 10372 bytes; SHA-256 `564185a46718f26746ce8be4578bb5e654661112396b6cee27648f6401eab125`.

- [guide/revision-3/guide.md](artifacts/guide/revision-3/guide.md) — 10772 bytes; SHA-256 `dac8629b344cb7cf26ccf529c05e90380cffa683ab1a1a17952d4a19b95bc64a`.
