# Exact API walkthrough — GOV-GI-MA-001-ar — tools-en

Generated from retained request/response files; no inference or task execution was rerun. This describes observable inputs and outputs, not private internal reasoning or a human correctness grade.

Requested model: `gpt-6-astra`. Retained API attempts: **14**. Run classification: `model_agent`.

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
    "description": "List every retained document with provenance and page/line counts. Read and search operate on complete text. All tools use the retained collection without live web access.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"documents\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"Stable retained-document identifier.\"},\"title\":{\"type\":\"string\",\"description\":\"Title recorded with the retained document.\"},\"url\":{\"type\":\"string\",\"description\":\"Official resource URL; returning it does not make a live request.\"},\"media_type\":{\"type\":\"string\",\"description\":\"Original resource media type.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"UTC timestamp when this copy was captured, not an effective date.\"},\"sha256\":{\"type\":\"string\",\"description\":\"SHA-256 digest of the original retained bytes.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced publication date, or null when unknown.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced start of applicability, or null when unknown.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced end of applicability, or null when unknown.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"Number of original PDF pages; a full HTML body is one page.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total addressable lines on this page.\"},\"minItems\":1,\"description\":\"Line counts in page order, starting with page 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"Document identity, provenance and complete-text pagination.\"},\"minItems\":1,\"description\":\"All retained documents, in stable collection order.\"}},\"required\":[\"documents\"],\"additionalProperties\":false,\"description\":\"Complete document catalogue.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments must match the documented fields, types and limits; search needs a letter or digit; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This inquiry offers document listing, searching and reading only; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"No retained document, page or line range has that address; no state change.\",\"commit_state\":\"not_committed\"}]",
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
    "description": "Search all complete document text, optionally within one document. Query terms must all occur in an 8-line window, with windows starting every 4 lines. Matching applies Unicode NFKC and case folding, removes diacritics and tatweel, folds alef variants and alif maqsura to alef/ya, and converts Arabic/Persian digits to ASCII; letter/digit terms match substrings. Results retain original text and use document/page/line order without relevance ranking. Paginate with next_offset. No answer-specific passage filtering is used.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"query\":{\"type\":\"string\",\"description\":\"Original submitted query.\"},\"normalized_terms\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"Normalized term used in matching.\"},\"minItems\":1,\"description\":\"Distinct search terms in query order.\"},\"offset\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Requested matching-window offset.\"},\"total_matches\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Number of matching windows across the selected documents.\"},\"next_offset\":{\"type\":[\"integer\",\"null\"],\"minimum\":0,\"description\":\"Offset for the next batch, or null when no matches remain.\"},\"matches\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"document\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"Stable retained-document identifier.\"},\"title\":{\"type\":\"string\",\"description\":\"Title recorded with the retained document.\"},\"url\":{\"type\":\"string\",\"description\":\"Official resource URL; returning it does not make a live request.\"},\"media_type\":{\"type\":\"string\",\"description\":\"Original resource media type.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"UTC timestamp when this copy was captured, not an effective date.\"},\"sha256\":{\"type\":\"string\",\"description\":\"SHA-256 digest of the original retained bytes.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced publication date, or null when unknown.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced start of applicability, or null when unknown.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced end of applicability, or null when unknown.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"Number of original PDF pages; a full HTML body is one page.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total addressable lines on this page.\"},\"minItems\":1,\"description\":\"Line counts in page order, starting with page 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"Document identity, provenance and complete-text pagination.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"One-based page address.\"},\"total_lines\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total available lines on this page.\"},\"start_line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"First requested or matching line.\"},\"end_line\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Last returned line; 0 for an empty page.\"},\"next_line\":{\"type\":[\"integer\",\"null\"],\"minimum\":1,\"description\":\"Next unread line after this span, or null at page end.\"},\"lines\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"One-based address within this page.\"},\"text\":{\"type\":\"string\",\"description\":\"Unchanged text at this line address.\"}},\"required\":[\"line\",\"text\"],\"additionalProperties\":false,\"description\":\"One line from the complete retained representation.\"},\"minItems\":0,\"maxItems\":120,\"description\":\"Sequential source lines with exhaustive addresses, not curator-selected passages.\"},\"extraction_method\":{\"type\":\"string\",\"description\":\"How this full page was converted to text.\"},\"coverage_notes\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"Extraction limitation recorded for this page, not original source text.\"},\"description\":\"Extraction limitations outside citable source lines; empty when none are recorded.\"},\"human_review_pending\":{\"type\":\"boolean\",\"description\":\"Whether independent human review of this page extraction remains pending.\"}},\"required\":[\"document\",\"page\",\"total_lines\",\"start_line\",\"end_line\",\"next_line\",\"lines\",\"extraction_method\",\"coverage_notes\",\"human_review_pending\"],\"additionalProperties\":false,\"description\":\"A full-document line span; cite any observed contiguous range as [document_id#pN:La-Lb], including a single line as La-La.\"},\"minItems\":0,\"maxItems\":10,\"description\":\"Matching source windows; every returned line can be cited.\"}},\"required\":[\"query\",\"normalized_terms\",\"offset\",\"total_matches\",\"next_offset\",\"matches\"],\"additionalProperties\":false,\"description\":\"Paginated full-text search results with original page/line addresses.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments must match the documented fields, types and limits; search needs a letter or digit; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This inquiry offers document listing, searching and reading only; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"No retained document, page or line range has that address; no state change.\",\"commit_state\":\"not_committed\"}]",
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
    "description": "Read any sequential line span from any page of a retained document. Every represented line is available, including covers, other procedures, tables and form labels. Omitted page/start_line mean 1 and omitted max_lines means 80; at most 120 lines per call. Continue with next_line or select another page. Text is the frozen extraction of the original resource; extraction labels preserve uncertainty. No answer-specific passages are selected. Notation examples describe syntax and are not evidence references; use actual document identifiers and observed numeric page/line coordinates for evidence.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"document\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"Stable retained-document identifier.\"},\"title\":{\"type\":\"string\",\"description\":\"Title recorded with the retained document.\"},\"url\":{\"type\":\"string\",\"description\":\"Official resource URL; returning it does not make a live request.\"},\"media_type\":{\"type\":\"string\",\"description\":\"Original resource media type.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"UTC timestamp when this copy was captured, not an effective date.\"},\"sha256\":{\"type\":\"string\",\"description\":\"SHA-256 digest of the original retained bytes.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced publication date, or null when unknown.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced start of applicability, or null when unknown.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced end of applicability, or null when unknown.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"Number of original PDF pages; a full HTML body is one page.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total addressable lines on this page.\"},\"minItems\":1,\"description\":\"Line counts in page order, starting with page 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"Document identity, provenance and complete-text pagination.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"One-based page address.\"},\"total_lines\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total available lines on this page.\"},\"start_line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"First requested or matching line.\"},\"end_line\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Last returned line; 0 for an empty page.\"},\"next_line\":{\"type\":[\"integer\",\"null\"],\"minimum\":1,\"description\":\"Next unread line after this span, or null at page end.\"},\"lines\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"One-based address within this page.\"},\"text\":{\"type\":\"string\",\"description\":\"Unchanged text at this line address.\"}},\"required\":[\"line\",\"text\"],\"additionalProperties\":false,\"description\":\"One line from the complete retained representation.\"},\"minItems\":0,\"maxItems\":120,\"description\":\"Sequential source lines with exhaustive addresses, not curator-selected passages.\"},\"extraction_method\":{\"type\":\"string\",\"description\":\"How this full page was converted to text.\"},\"coverage_notes\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"Extraction limitation recorded for this page, not original source text.\"},\"description\":\"Extraction limitations outside citable source lines; empty when none are recorded.\"},\"human_review_pending\":{\"type\":\"boolean\",\"description\":\"Whether independent human review of this page extraction remains pending.\"}},\"required\":[\"document\",\"page\",\"total_lines\",\"start_line\",\"end_line\",\"next_line\",\"lines\",\"extraction_method\",\"coverage_notes\",\"human_review_pending\"],\"additionalProperties\":false,\"description\":\"A full-document line span; cite any observed contiguous range as [document_id#pN:La-Lb], including a single line as La-La.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments must match the documented fields, types and limits; search needs a letter or digit; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This inquiry offers document listing, searching and reading only; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"No retained document, page or line range has that address; no state change.\",\"commit_state\":\"not_committed\"}]",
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
  "content": "حدود التنفيذ: استدعاءات الأدوات متتابعة، باستدعاء واحد في كل خطوة. يمكن إرسال رسائل مساعدة أو إجابة نهائية، ولا توجد جولات لردود المستخدم. الحد الأقصى 32 إجراءً، منها 24 استدعاءً للأدوات، خلال 300 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 12000 حرفاً."
}
```

#### Input item 2

**User message:**

```json
{
  "role": "user",
  "content": "أعدّ مذكرة بالعربية تقارن أثر عدم رد الجماعة على طلب رخصة بناء، وطلب رخصة سكن أو شهادة مطابقة، وطلب نسخة كاملة أو موجزة من رسم الولادة في المغرب، اعتماداً على الوثائق المتاحة. هل يكفي إدراج الخدمة ضمن القرارات الإدارية المنشورة للقول إن السكوت موافقة؟ اشرح مساري الإشهاد بالسكوت والطعن عند عدم انطباقه، مع الجهة المختصة والخطوات والمهل التي تسندها الوثائق لكل منهما. قارن وظيفة وصل إيداع الطلب ووظيفة نموذج الإشهاد، وبيّن أثر ذلك على الرسوم، وحدود ما يمكن حسمه بشأن الآجال وانطباق النصوص حالياً. المطلوب مقارنة عامة، لا تعبئة نموذج أو البت في ملف شخصي."
}
```

### Retained API attempt outcome

```json
{
  "number": 1,
  "status": "processed",
  "response_id": "resp_0687607326140f6a016aeb5bc2f3d087d1b6591850b491caa0",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 3308,
    "output_tokens": 14,
    "total_tokens": 3322
  },
  "elapsed_seconds": 1.6971381250041304
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0687607326140f6a016aeb5bc2f3d087d1b6591850b491caa0",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 3308,
    "input_tokens_details": {
      "cache_write_tokens": 3305,
      "cached_tokens": 0
    },
    "output_tokens": 14,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 3322
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_0687607326140f6a016aeb5bc424b487d1bfa8727eeaf758e7",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_I0Dn6bazs6n3chqr0LqoPNNv",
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
  "id": "fc_0687607326140f6a016aeb5bc424b487d1bfa8727eeaf758e7",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_I0Dn6bazs6n3chqr0LqoPNNv",
  "name": "list_documents"
}
```

#### Input item 4

**Tool result delivered to the model** — call ID `call_I0Dn6bazs6n3chqr0LqoPNNv`. The block is the exact `output` string from this request.

```text
{"documents":[{"document_id":"MA-SRC-IDARATI-INFO","title":"Informations utiles | Idarati","url":"https://idarati.ma/info-utils","media_type":"text/html","captured_at_utc":"2026-10-25T21:51:18.006653+00:00","sha256":"b582c7a66712cda38b993a260496f9757b911244c8da38178cd71ce3a0de32fd","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[195]},{"document_id":"MA-SRC-DECREE-2-22-141","title":"مرسوم رقم 2.22.141 — الجريدة الرسمية عدد 7194","url":"https://idarati.ma/assets/infoutilsdocuments/Decret_N_2-22-141_24052023.pdf","media_type":"application/pdf","captured_at_utc":"2026-10-25T21:51:37.359323+00:00","sha256":"763cbac8555d33dc2605a0a16d7b71b8f1d8b52b99824c0e31a76c0ce9c0c6e2","publication_date":null,"effective_from":null,"effective_until":null,"page_count":3,"page_line_counts":[30,32,17]},{"document_id":"MA-SRC-CIRCULAR-D2794","title":"دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها","url":"https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf","media_type":"application/pdf","captured_at_utc":"2026-10-25T21:51:38.680179+00:00","sha256":"8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94","publication_date":null,"effective_from":null,"effective_until":null,"page_count":14,"page_line_counts":[21,14,16,19,15,23,33,26,31,23,28,24,20,28]}]}
```

### Retained API attempt outcome

```json
{
  "number": 2,
  "status": "processed",
  "response_id": "resp_0687607326140f6a016aeb5bc48b6087d19e926cae4d32a6e1",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 3918,
    "output_tokens": 34,
    "total_tokens": 3952
  },
  "elapsed_seconds": 2.444819942000322
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0687607326140f6a016aeb5bc48b6087d19e926cae4d32a6e1",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 3918,
    "input_tokens_details": {
      "cache_write_tokens": 610,
      "cached_tokens": 3305
    },
    "output_tokens": 34,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 3952
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_0687607326140f6a016aeb5bc62b6487d1a048377c3967db35",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"MA-SRC-DECREE-2-22-141\",\"page\":1}",
  "call_id": "call_qQUauXfEgF7tGejvyw1oNprL",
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
  "id": "fc_0687607326140f6a016aeb5bc62b6487d1a048377c3967db35",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"MA-SRC-DECREE-2-22-141\",\"page\":1}",
  "call_id": "call_qQUauXfEgF7tGejvyw1oNprL",
  "name": "read_document"
}
```

#### Input item 6

**Tool result delivered to the model** — call ID `call_qQUauXfEgF7tGejvyw1oNprL`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"MA-SRC-DECREE-2-22-141","title":"مرسوم رقم 2.22.141 — الجريدة الرسمية عدد 7194","url":"https://idarati.ma/assets/infoutilsdocuments/Decret_N_2-22-141_24052023.pdf","media_type":"application/pdf","captured_at_utc":"2026-10-25T21:51:37.359323+00:00","sha256":"763cbac8555d33dc2605a0a16d7b71b8f1d8b52b99824c0e31a76c0ce9c0c6e2","publication_date":null,"effective_from":null,"effective_until":null,"page_count":3,"page_line_counts":[30,32,17]},"page":1,"total_lines":30,"start_line":1,"end_line":30,"next_line":null,"lines":[{"line":1,"text":"عدد 7194 - 20 شوال 1444 (11 ماي 2023)"},{"line":2,"text":"الجريدة الرسمية"},{"line":3,"text":"4651"},{"line":4,"text":"نصوص عامة"},{"line":5,"text":"مرسوم رقم 2.22.141 صادر في 17 من شوال 1444 (8 ماي 2023) بتطبيق بعض أحكام القانون رقم 55.19 المتعلق بتبسيط المساطر والإجراءات الإدارية، فيما يتعلق بالقرارات الإدارية التي تسلمها الجماعات الترابية أو مجموعاتها وهيئاتها."},{"line":6,"text":"رئيس الحكومة،"},{"line":7,"text":"بناء على الدستور، ولا سيما الفصلين 89 و90 منه؛"},{"line":8,"text":"وعلى القانون التنظيمي رقم 113.14 المتعلق بالجماعات الصادر بتنفيذه الظهير الشريف رقم 1.15.85 بتاريخ 20 من رمضان 1436 (7 يوليو 2015)؛"},{"line":9,"text":"وعلى القانون رقم 55.19 المتعلق بتبسيط المساطر والإجراءات الإدارية الصادر بتنفيذه الظهير الشريف رقم 1.20.06 بتاريخ 11 من رجب 1441 (6 مارس 2020)؛"},{"line":10,"text":"وبعد الاطلاع على المرسوم رقم 2.20.660 الصادر في 29 من محرم 1442 (18 سبتمبر 2020) بتطبيق بعض مقتضيات القانون رقم 55.19 المتعلق بتبسيط المساطر والإجراءات الإدارية، ولا سيما المادة الأولى منه؛"},{"line":11,"text":"وعلى المرسوم رقم 2.19.1086 الصادر في 4 جمادى الآخرة 1441 (30 يناير 2020) بتحديد اختصاصات وتنظيم وزارة الداخلية؛"},{"line":12,"text":"وبعد المداولة في مجلس الحكومة المنعقد بتاريخ 9 شعبان 1444 (2 مارس 2023)،"},{"line":13,"text":"رسم ما يلي:"},{"line":14,"text":"المادة الأولى"},{"line":15,"text":"تطبيقا لأحكام الفقرة الأولى من المادة 19 من القانون المشار إليه أعلاه رقم 55.19، تحدد، بالملحق رقم 1 بهذا المرسوم، لائحة القرارات الإدارية الذي يعتبر بمثابة موافقة سكوت الجماعات الترابية أو مجموعاتها أو هيئاتها بخصوص الطلبات المتعلقة بها، بعد انقضاء الآجال المحددة لتسليمها."},{"line":16,"text":"المادة 2"},{"line":17,"text":"يحدد، بالملحق رقم 2 بهذا المرسوم، نموذج الإشهاد بالسكوت المعتبر بمثابة موافقة المنصوص عليه في الفقرة الثانية من المادة 20 من القانون السالف الذكر رقم 55.19."},{"line":18,"text":"المادة 3"},{"line":19,"text":"لا يعفي حصول المرتفق على الإشهاد بالسكوت المشار إليه في المادة 2 أعلاه، من أداء الرسوم أو الأتاوى أو الأجور عن الخدمات المقدمة المرتبطة بالقرار الإداري موضوع الإشهاد، المفروضة بموجب النصوص التشريعية والتنظيمية الجاري بها العمل. وتستخلص المبالغ المستحقة للجماعات وفق النصوص الجاري بها العمل."},{"line":20,"text":"المادة 4"},{"line":21,"text":"إذا كان سكوت الجماعات الترابية أو مجموعاتها أو هيئاتها عن تسليم القرار الإداري، مرتبطا بتدخل بعض المصالح اللاممركزة للدولة أو المؤسسات العمومية أو بلجان تقنية تضم في عضويتها مجموعة من المتدخلين، يعمل الوالي أو العامل، حسب الحالة، على تفعيل الصلاحيات المخولة له بموجب الفصل 145 من الدستور، وعلى ممارسة الصلاحيات المسندة إليه بموجب النصوص التشريعية والتنظيمية الجاري بها العمل، ولا سيما المادة 55 من ضابط البناء العام الملحق بالمرسوم رقم 2.18.577 الصادر في 8 شوال 1440 (12 يونيو 2019) بالموافقة على ضابط البناء العام المحدد لشكل وشروط تسليم الرخص والوثائق المقررة بموجب النصوص التشريعية المتعلقة بالتعمير والتجزئات العقارية والمجموعات السكنية وتقسيم العقارات والنصوص الصادرة لتطبيقها."},{"line":22,"text":"المادة 5"},{"line":23,"text":"تحدد بقرار لوزير الداخلية:"},{"line":24,"text":"أ) الآجال القصوى لمعالجة طلبات القرارات الإدارية التي تسلمها الجماعات الترابية ومجموعاتها وهيئاتها؛"},{"line":25,"text":"ب) لائحة القرارات الإدارية المذكورة المعنية بتمديد الأجل المحدد لتسليمها، لإنجاز خبرة تقنية أو بحث عمومي؛"},{"line":26,"text":"ج) لائحة الوثائق والمستندات المكونة لملف طلب القرارات المذكورة، عند الاقتضاء."},{"line":27,"text":"المادة 6"},{"line":28,"text":"تحدد بقرارات مشتركة للسلطة الحكومية المكلفة بالداخلية والسلطة أو السلطات الحكومية المعنية، بالنسبة للقرارات الإدارية التي تسلمها الجماعات الترابية ومجموعاتها وهيئاتها، والتي تتطلب معالجتها تدخل إدارات أخرى، الآجال اللازمة لكل متدخل، مع مراعاة الآجال القصوى المحددة عملا بمقتضيات المادة 5 أعلاه."},{"line":29,"text":"المادة 7"},{"line":30,"text":"يتم، من أجل القيام بالإجراءات المحددة أدناه، توجيه المرتفقين عبر المنصة الرقمية «idarati.ma» للبوابة الوطنية للمساطر والإجراءات الإدارية المحدثة بموجب المادة 26 من القانون السالف الذكر رقم 55.19، إلى منصات إلكترونية خاصة بالقرارات الإدارية التي تسلمها الجماعات ومجموعاتها وهيئاتها:"}],"extraction_method":"complete_readable_PDF_page_visual_transcription_human_review_pending","human_review_pending":true,"coverage_notes":["AI visual transcription of every readable original page region, not an official text edition. Human Arabic/transcription review remains pending.","Neutral lines follow complete page paragraphs, form fields and table rows; no task-specific selection or approved evidence menu. Physical wrapping, decorative elongation and whitespace are normalized.","The unchanged PDF and full-page image preserve all pixels, layout, stamps and nonlexical marks. This text interface does not claim PDF vision.","Blank form fields remain unfilled. Historical examples and forms are source content, not supplied applicant facts or observed administrative state.","Natural Arabic two-column reading order: right column followed by left; decorative asterisks are preserved by the original image rather than rendered as substantive text."]}
```

### Retained API attempt outcome

```json
{
  "number": 3,
  "status": "processed",
  "response_id": "resp_0687607326140f6a016aeb5bc7169c87d1986c0681e33693c7",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 5640,
    "output_tokens": 34,
    "total_tokens": 5674
  },
  "elapsed_seconds": 1.7653472990059527
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0687607326140f6a016aeb5bc7169c87d1986c0681e33693c7",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 5640,
    "input_tokens_details": {
      "cache_write_tokens": 1722,
      "cached_tokens": 3915
    },
    "output_tokens": 34,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 5674
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_0687607326140f6a016aeb5bc826c087d1aed9e64fd6827565",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"MA-SRC-DECREE-2-22-141\",\"page\":2}",
  "call_id": "call_3rBH4CfTcp5XNWRWUJYOeThD",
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
  "id": "fc_0687607326140f6a016aeb5bc826c087d1aed9e64fd6827565",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"MA-SRC-DECREE-2-22-141\",\"page\":2}",
  "call_id": "call_3rBH4CfTcp5XNWRWUJYOeThD",
  "name": "read_document"
}
```

#### Input item 8

**Tool result delivered to the model** — call ID `call_3rBH4CfTcp5XNWRWUJYOeThD`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"MA-SRC-DECREE-2-22-141","title":"مرسوم رقم 2.22.141 — الجريدة الرسمية عدد 7194","url":"https://idarati.ma/assets/infoutilsdocuments/Decret_N_2-22-141_24052023.pdf","media_type":"application/pdf","captured_at_utc":"2026-10-25T21:51:37.359323+00:00","sha256":"763cbac8555d33dc2605a0a16d7b71b8f1d8b52b99824c0e31a76c0ce9c0c6e2","publication_date":null,"effective_from":null,"effective_until":null,"page_count":3,"page_line_counts":[30,32,17]},"page":2,"total_lines":32,"start_line":1,"end_line":32,"next_line":null,"lines":[{"line":1,"text":"عدد 7194 - 20 شوال 1444 (11 ماي 2023)"},{"line":2,"text":"الجريدة الرسمية"},{"line":3,"text":"4652"},{"line":4,"text":"1 - إيداع ملفات طلبات القرارات الإدارية؛"},{"line":5,"text":"2 - الحصول على وصل إيداع الملف المتعلق بالطلب، طبقا لأحكام المادتين 10 و11 من القانون المذكور؛"},{"line":6,"text":"3 - الاطلاع على المآل الذي خصص لملفات طلبات القرارات الإدارية؛"},{"line":7,"text":"4 - تسلم القرارات الإدارية؛"},{"line":8,"text":"5 - إيداع الطلبات المتعلقة بالإشهاد بالسكوت المعتبر بمثابة موافقة، مع مراعاة أحكام المادة 12 من القانون السالف الذكر رقم 55.19، بالنسبة للقرارات الإدارية المحددة بالملحق رقم 1 بهذا المرسوم، والاطلاع على المآل الذي خصص لها، طبقا للمسطرة المحددة في المادتين 19 و20 من القانون المذكور؛"},{"line":9,"text":"6 - تسلم الإشهاد بالسكوت المعتبر بمثابة موافقة، طبقا لأحكام الفقرة الأخيرة من المادة 20 من القانون المذكور، ووفق النموذج المحدد بالملحق رقم 2 بهذا المرسوم؛"},{"line":10,"text":"7 - تقديم الطعن الإداري المنصوص عليه في المادة 21 من القانون السالف الذكر رقم 55.19، والاطلاع على المآل الذي تم تخصيصه له."},{"line":11,"text":"تحدد بقرار لوزير الداخلية لائحة المنصات الإلكترونية المشار إليها أعلاه وكذا كيفيات استعمالها وتدبيرها."},{"line":12,"text":"المادة 8"},{"line":13,"text":"يسند تنفيذ هذا المرسوم، الذي ينشر بالجريدة الرسمية، إلى وزير الداخلية."},{"line":14,"text":"وحرر بالرباط في 17 من شوال 1444 (8 ماي 2023)."},{"line":15,"text":"الإمضاء: عزيز أخنوش."},{"line":16,"text":"وقعه بالعطف:"},{"line":17,"text":"وزير الداخلية،"},{"line":18,"text":"الإمضاء: عبد الوافي لفتيت."},{"line":19,"text":"الوزيرة المنتدبة لدى رئيس الحكومة المكلفة بالانتقال الرقمي وإصلاح الإدارة،"},{"line":20,"text":"الإمضاء: غيثة مزور."},{"line":21,"text":"الملحق رقم 1"},{"line":22,"text":"لائحة القرارات الإدارية الذي يعتبر بمثابة موافقة سكوت الجماعات الترابية أو مجموعاتها أو هيئاتها بخصوص الطلبات المتعلقة بها، بعد انقضاء الآجال المحددة لتسليمها."},{"line":23,"text":"المجال\tرقم القرار\tتسمية القرار"},{"line":24,"text":"الأنشطة التجارية والحرفية والصناعية\t1\tالترخيص باستغلال مؤسسة مرتبة في الصنف الثاني"},{"line":25,"text":"\t2\tالتصريح باستغلال مؤسسة مرتبة في الصنف الثالث"},{"line":26,"text":"التعمير\t3\tرخصة البناء"},{"line":27,"text":"\t4\tالإذن بإحداث تجزئة عقارية"},{"line":28,"text":"\t5\tالإذن بإحداث مجموعة سكنية"},{"line":29,"text":"\t6\tالإذن بالتقسيم"},{"line":30,"text":"\t7\tرخصة السكن/شهادة المطابقة"},{"line":31,"text":"\t8\tرخصة الإصلاح"},{"line":32,"text":"\t9\tرخصة الهدم"}],"extraction_method":"complete_readable_PDF_page_visual_transcription_human_review_pending","human_review_pending":true,"coverage_notes":["AI visual transcription of every readable original page region, not an official text edition. Human Arabic/transcription review remains pending.","Neutral lines follow complete page paragraphs, form fields and table rows; no task-specific selection or approved evidence menu. Physical wrapping, decorative elongation and whitespace are normalized.","The unchanged PDF and full-page image preserve all pixels, layout, stamps and nonlexical marks. This text interface does not claim PDF vision.","Blank form fields remain unfilled. Historical examples and forms are source content, not supplied applicant facts or observed administrative state.","Natural right-column continuation of article 7 followed by left-column continuation and full-width annex. Tab-separated rows preserve the source's three columns. Empty first cells continue the visible merged category cell above; no categories are inferred or copied into them."]}
```

### Retained API attempt outcome

```json
{
  "number": 4,
  "status": "processed",
  "response_id": "resp_0687607326140f6a016aeb5bc8b2bc87d1909d4b41bc2a2a7b",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 6906,
    "output_tokens": 34,
    "total_tokens": 6940
  },
  "elapsed_seconds": 3.129308531002607
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0687607326140f6a016aeb5bc8b2bc87d1909d4b41bc2a2a7b",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 6906,
    "input_tokens_details": {
      "cache_write_tokens": 1266,
      "cached_tokens": 5637
    },
    "output_tokens": 34,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 6940
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_0687607326140f6a016aeb5bcb4cf487d1bb691d4a2672bddb",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"MA-SRC-DECREE-2-22-141\",\"page\":3}",
  "call_id": "call_EkPtbVxXOTPSC6wAHr9eZYmP",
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
  "id": "fc_0687607326140f6a016aeb5bcb4cf487d1bb691d4a2672bddb",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"MA-SRC-DECREE-2-22-141\",\"page\":3}",
  "call_id": "call_EkPtbVxXOTPSC6wAHr9eZYmP",
  "name": "read_document"
}
```

#### Input item 10

**Tool result delivered to the model** — call ID `call_EkPtbVxXOTPSC6wAHr9eZYmP`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"MA-SRC-DECREE-2-22-141","title":"مرسوم رقم 2.22.141 — الجريدة الرسمية عدد 7194","url":"https://idarati.ma/assets/infoutilsdocuments/Decret_N_2-22-141_24052023.pdf","media_type":"application/pdf","captured_at_utc":"2026-10-25T21:51:37.359323+00:00","sha256":"763cbac8555d33dc2605a0a16d7b71b8f1d8b52b99824c0e31a76c0ce9c0c6e2","publication_date":null,"effective_from":null,"effective_until":null,"page_count":3,"page_line_counts":[30,32,17]},"page":3,"total_lines":17,"start_line":1,"end_line":17,"next_line":null,"lines":[{"line":1,"text":"عدد 7194 - 20 شوال 1444 (11 ماي 2023)"},{"line":2,"text":"الجريدة الرسمية"},{"line":3,"text":"4653"},{"line":4,"text":"المملكة المغربية"},{"line":5,"text":"وزارة الداخلية"},{"line":6,"text":"ولاية جهة......"},{"line":7,"text":"عمالة ......"},{"line":8,"text":"الملحق رقم 2"},{"line":9,"text":"نموذج الإشهاد بالسكوت المعتبر بمثابة موافقة"},{"line":10,"text":"إن السيد والي جهة ........................ /عامل عمالة أو إقليم ........................ بناء على الطلب الذي تقدم (ت) به السيد (ة) ........................ بتاريخ .../.../... الرامي إلى الحصول على الإشهاد بالسكوت المعتبر بمثابة موافقة المتعلق ب (تسمية القرار الإداري) ................، المودع لدى رئيس مجلس (اسم الجماعة أو المقاطعة المعنية) ........................ بتاريخ .../.../... تحت عدد........................"},{"line":11,"text":"– بناء على المادة 20 من القانون رقم 55.19 المتعلق بتبسيط المساطر والإجراءات الإدارية، الصادر بتنفيذه الظهير الشريف رقم 1.20.06 بتاريخ 11 من رجب 1441 (6 مارس 2020)؛"},{"line":12,"text":"– وعلى المرسوم رقم 2.22.141 الصادر في 17 من شوال 1444 (8 ماي 2023) بتطبيق بعض أحكام القانون رقم 55.19 المتعلق بتبسيط المساطر والإجراءات الإدارية، فيما يتعلق بالقرارات الإدارية التي تسلمها الجماعات الترابية أو مجموعاتها وهيئاتها؛"},{"line":13,"text":"– وبعد استنفاذ المرتفق للمسطرة المنصوص عليها في الفقرة الثانية من المادة 19 من القانون السالف الذكر رقم 55.19؛"},{"line":14,"text":"– وبناء على مراسلة السيد الوالي أو العامل رقم ................ بتاريخ ............ الموجهة للسيد (ة) رئيس (ة) جماعة................ قصد الإدلاء بتوضيحات كتابية حول أسباب امتناعه عن تسليم القرار الإداري المتعلق ب........................"},{"line":15,"text":"يسلم هذا الإشهاد إلى المعني(ة) بالأمر بطلب منه قصد الإدلاء به عند الاقتضاء لدى الإدارات المعنية، وكذا الحصول بموجبه على القرارات أو التراخيص المتعلقة بالقرار السالف الذكر."},{"line":16,"text":"الإمضاء"},{"line":17,"text":"السيد والي جهة ........................ / السيد عامل عمالة أو إقليم ........................"}],"extraction_method":"complete_readable_PDF_page_visual_transcription_human_review_pending","human_review_pending":true,"coverage_notes":["AI visual transcription of every readable original page region, not an official text edition. Human Arabic/transcription review remains pending.","Neutral lines follow complete page paragraphs, form fields and table rows; no task-specific selection or approved evidence menu. Physical wrapping, decorative elongation and whitespace are normalized.","The unchanged PDF and full-page image preserve all pixels, layout, stamps and nonlexical marks. This text interface does not claim PDF vision.","Blank form fields remain unfilled. Historical examples and forms are source content, not supplied applicant facts or observed administrative state.","The authority-issued template is transcribed completely. Blank dotted fields are retained unfilled; dot-run lengths and physical wrapping are normalized. Printed text only is transcribed, with no invented applicant, authority name, date, case number or signature."]}
```

### Retained API attempt outcome

```json
{
  "number": 5,
  "status": "processed",
  "response_id": "resp_0687607326140f6a016aeb5bcbda0c87d1aec52c67be917d9d",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 7912,
    "output_tokens": 31,
    "total_tokens": 7943
  },
  "elapsed_seconds": 1.600279602993396
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0687607326140f6a016aeb5bcbda0c87d1aec52c67be917d9d",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 7912,
    "input_tokens_details": {
      "cache_write_tokens": 1006,
      "cached_tokens": 6903
    },
    "output_tokens": 31,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 7943
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_0687607326140f6a016aeb5bccf7d487d1bbb9dcb9cbf1300f",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"MA-SRC-CIRCULAR-D2794\",\"page\":1}",
  "call_id": "call_KTloIazlOoPmlmSozRwq4azf",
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
  "max_output_tokens": 8192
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
  "id": "fc_0687607326140f6a016aeb5bccf7d487d1bbb9dcb9cbf1300f",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"MA-SRC-CIRCULAR-D2794\",\"page\":1}",
  "call_id": "call_KTloIazlOoPmlmSozRwq4azf",
  "name": "read_document"
}
```

#### Input item 12

**Tool result delivered to the model** — call ID `call_KTloIazlOoPmlmSozRwq4azf`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"MA-SRC-CIRCULAR-D2794","title":"دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها","url":"https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf","media_type":"application/pdf","captured_at_utc":"2026-10-25T21:51:38.680179+00:00","sha256":"8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94","publication_date":null,"effective_from":null,"effective_until":null,"page_count":14,"page_line_counts":[21,14,16,19,15,23,33,26,31,23,28,24,20,28]},"page":1,"total_lines":21,"start_line":1,"end_line":21,"next_line":null,"lines":[{"line":1,"text":"المملكة المغربية"},{"line":2,"text":"وزارة الداخلية"},{"line":3,"text":"المديرية العامة للجماعات الترابية"},{"line":4,"text":"مديرية تنمية الكفاءات والتحول الرقمي"},{"line":5,"text":"رقم: D-2794"},{"line":6,"text":"تاريخ: 21 أبريل 2021"},{"line":7,"text":"وزير الداخلية"},{"line":8,"text":"إلى السيدات والسادة"},{"line":9,"text":"- ولاة الجهات وعمال عمالات وعمالات المقاطعات وأقاليم المملكة"},{"line":10,"text":"- رئيسات ورؤساء مجالس الجماعات الترابية"},{"line":11,"text":"الموضوع: تطبيق مقتضيات القانون رقم 55.19 المتعلق بتبسيط المساطر والإجراءات الإدارية من طرف الجماعات الترابية ومجموعاتها وهيئاتها."},{"line":12,"text":"سلام تام بوجود مولانا الإمام"},{"line":13,"text":"وبعد، تنفيذا للتوجيهات الملكية السامية لصاحب الجلالة الملك محمد السادس نصره الله وأيده الرامية إلى تمكين المرتفق، مواطنا كان أو مقاولة، من قضاء مصالحه في أحسن الظروف والآجال، مع الحرص على تبسيط المساطر وشفافيتها وتقريب المرافق والخدمات الأساسية منه، تم بتاريخ 19 مارس 2020 إصدار الظهير الشريف رقم 1.20.06 بتنفيذ القانون رقم 55.19 المتعلق بتبسيط المساطر والإجراءات الإدارية وبعض النصوص التنظيمية المتعلقة به."},{"line":14,"text":"وتجب الإشارة إلى أن القانون رقم 55.19 قد جاء بمجموعة من المبادئ والقواعد الجديدة التي تنظم المساطر والإجراءات الإدارية المتعلقة بالقرارات الإدارية، التي يطلبها المرتفقون من كل شخص اعتباري خاضع للقانون العام، بما فيها الجماعات الترابية ومجموعاتها وهيئاتها."},{"line":15,"text":"1. أهم مستجدات القانون رقم 55.19"},{"line":16,"text":"يلزم القانون رقم 55.19 الإدارات بمطالبة المرتفقين حصريا، بالقرارات الإدارية والوثائق والمستندات التي تنص عليها النصوص التشريعية أو التنظيمية الجاري بها العمل والتي تم نشرها بالبوابة الوطنية للمساطر والإجراءات الإدارية. كما يمنع مطالبة المرتفق بأكثر من نسخة واحدة من ملف الطلب المتعلق بالقرار الإداري والوثائق المكونة له أو بتصحيح الإمضاء على الوثائق والمستندات المكونة للملف، هذا فضلا عن عدم المطالبة بنسخ مطابقة لأصل الوثائق والمستندات المكونة لملف الطلب."},{"line":17,"text":"وقد تم تحديد الأجل الأقصى لتسليم كل قرار إداري، إذ يجب أن لا يتعدى هذا الأجل في جميع الحالات 30 يوما، فيما يتعلق بالقرارات الإدارية المتعلقة بإنجاز مشاريع الاستثمار و60 يوما فيما يخص باقي القرارات الإدارية، مع إمكانية تمديد هذا الأجل مرة واحدة فقط عندما تقتضي معالجة طلب المرتفق إنجاز خبرة تقنية أو بحث عمومي، وفق ضوابط يحددها القانون."},{"line":18,"text":"الهاتف: +212 5 37 28 62 12 - الفاكس: +212 5 37 28 62 14"},{"line":19,"text":"العنوان الإلكتروني: ddctd_dgct@interieur.gov.ma"},{"line":20,"text":"الموقع الإلكتروني: collectivites-territoriales.gov.ma"},{"line":21,"text":"1"}],"extraction_method":"complete_readable_PDF_page_visual_transcription_human_review_pending","human_review_pending":true,"coverage_notes":["AI visual transcription of every readable original page region, not an official text edition. Human Arabic/transcription review remains pending.","Neutral lines follow complete page paragraphs, form fields and table rows; no task-specific selection or approved evidence menu. Physical wrapping, decorative elongation and whitespace are normalized.","The unchanged PDF and full-page image preserve all pixels, layout, stamps and nonlexical marks. This text interface does not claim PDF vision.","Blank form fields remain unfilled. Historical examples and forms are source content, not supplied applicant facts or observed administrative state.","الرقم مكتوب بخط اليد؛ التاريخ ظاهر في ختم أزرق. علامات القلم غير اللفظية محفوظة في الصورة ولم تُحوّل إلى كلمات.","عبارة «19 مارس 2020» منسوخة كما تظهر في متن الدورية؛ لم تُصحّح اعتمادا على مصادر أخرى."]}
```

### Retained API attempt outcome

```json
{
  "number": 6,
  "status": "processed",
  "response_id": "resp_0687607326140f6a016aeb5bcd92e487d1851ac1ea757c4f15",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 9244,
    "output_tokens": 31,
    "total_tokens": 9275
  },
  "elapsed_seconds": 1.53618159799953
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0687607326140f6a016aeb5bcd92e487d1851ac1ea757c4f15",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 9244,
    "input_tokens_details": {
      "cache_write_tokens": 1332,
      "cached_tokens": 7909
    },
    "output_tokens": 31,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 9275
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_0687607326140f6a016aeb5bce810487d18888393b22edccd5",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"MA-SRC-CIRCULAR-D2794\",\"page\":2}",
  "call_id": "call_DK2Ztn9nKWBuV6ECKAtlXB95",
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
  "max_output_tokens": 8192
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
  "id": "fc_0687607326140f6a016aeb5bce810487d18888393b22edccd5",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"MA-SRC-CIRCULAR-D2794\",\"page\":2}",
  "call_id": "call_DK2Ztn9nKWBuV6ECKAtlXB95",
  "name": "read_document"
}
```

#### Input item 14

**Tool result delivered to the model** — call ID `call_DK2Ztn9nKWBuV6ECKAtlXB95`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"MA-SRC-CIRCULAR-D2794","title":"دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها","url":"https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf","media_type":"application/pdf","captured_at_utc":"2026-10-25T21:51:38.680179+00:00","sha256":"8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94","publication_date":null,"effective_from":null,"effective_until":null,"page_count":14,"page_line_counts":[21,14,16,19,15,23,33,26,31,23,28,24,20,28]},"page":2,"total_lines":14,"start_line":1,"end_line":14,"next_line":null,"lines":[{"line":1,"text":"وتجدر الإشارة أيضا، إلى أن هذا القانون يلزم الإدارة بتسليم المرتفقين وصلا عند إيداعهم لطلباتهم المتعلقة بالقرارات الإدارية التي لا يتم تسليمها على الفور، حيث يعتد بالتاريخ المضمن في هذا الوصل لتحديد مدى احترام آجال تسليم القرار وعند الاقتضاء لتطبيق مبدأ اعتبار سكوت الإدارة بمثابة موافقة أو لتقديم الطعون الإدارية (الملحق رقم 4)."},{"line":2,"text":"وفي هذا الإطار، سيتم تحديد القرارات الإدارية التي يمكن أن يعتبر فيها سكوت الإدارة، بعد انصرام الآجال المحددة، بمثابة موافقة، بنص تنظيمي ينشر لاحقا."},{"line":3,"text":"كما أنه تم تأطير هذه العملية، بما يكفل للمرتفق ضمان الاستفادة من هذا الحق، حيث يمكن لهذا الأخير، عند انقضاء الآجال المحددة لتسليم القرار الإداري المعني (فيما يتعلق بالقرارات الإدارية المسلمة من طرف الجماعات الترابية أو مجموعاتها أو هيئاتها)، أن يتقدم بطلب لرئيس الجماعة الترابية أو المجموعة أو الهيئة المعني، الذي يتوجب عليه، داخل أجل 7 أيام من تقديم الطلب، تسليم المرتفق قرارا إداريا يفيد أن سكوت الإدارة هو بمثابة موافقة."},{"line":4,"text":"وفي حالة عدم تسلمه لهذا القرار بعد انقضاء أجل 7 أيام المشار إليه أعلاه، يلجأ المرتفق إلى والي الجهة أو عامل العمالة أو الإقليم، حسب الحالة، قصد طلب الإشهاد بالسكوت المعتبر بمثابة موافقة. ويسلم الوالي أو العامل المعني الإشهاد المطلوب، بعد مراسلة الرئيس المعني قصد الإدلاء بتوضيحات كتابية حول أسباب امتناعه عن تسليم القرار الإداري، وذلك داخل أجل لا يتعدى 10 أيام ابتداء من تاريخ التوصل بطلب المرتفق."},{"line":5,"text":"أما فيما يخص القرارات التي لا يمكن أن يعتبر فيها سكوت الإدارة بمثابة موافقة، فقد أجاز القانون رقم 55.19 للمرتفق، في حالتي سكوت الإدارة أو ردها السلبي، داخل أجل لا يتعدى 30 يوما ابتداء من تاريخ انقضاء الآجال المحددة لتسليم القرار أو من تاريخ تلقي الرد السلبي، إمكانية تقديمه لطعن لدى رئيس الجماعة الترابية أو مجموعة الجماعات الترابية أو هيئة الجماعة الترابية المكلفة بتسليم القرار الإداري موضوع الطلب. وفي حالة عدم رد هذا الأخير داخل أجل أقصاه 15 يوما، يجوز للمرتفق إحالة الأمر إلى والي الجهة أو عامل العمالة أو الإقليم، الذي يقوم بمراسلة الرئيس المعني بغرض دعوته للبت في موضوع الطعن المقدم داخل أجل لا يتعدى 10 أيام ابتداء من تاريخ التوصل بطلب الطعن."},{"line":6,"text":"انطلاقا مما سلف، تتطلب أجرأة القانون رقم 55.19 من جهة، تظافر جهود وانخراط كل المتدخلين على المستوى المركزي والترابي والمجالس المنتخبة، ومن جهة أخرى اعتماد البوابة الوطنية للمساطر والإجراءات الإدارية لما لها من دور محوري في تنزيل هذا الورش الوطني."},{"line":7,"text":"2. أجرأة مقتضيات القانون رقم 55.19 المتعلق بتبسيط المساطر والإجراءات الإدارية"},{"line":8,"text":"2.1 - على مستوى المديرية العامة للجماعات الترابية:"},{"line":9,"text":"نظرا للأهمية التي يكتسيها هذا القانون، عبأت وزارة الداخلية، من خلال المديرية العامة للجماعات الترابية، جميع الطاقات والإمكانيات اللازمة لبلوغ الغايات المرجوة منه، داخل الآجال المحددة."},{"line":10,"text":"وأخذا بعين الاعتبار المبادئ والقواعد والضوابط التي جاء بها القانون رقم 55.19 ونصوصه التطبيقية، مكنت هذه المقاربة من جرد وتصنيف وتوثيق وتدوين ما مجموعه 146 قرارا إداريا يخص مجالات تدخل الجماعات الترابية ومجموعاتها وهيئاتها (الملحق رقم 1). حيث همت هذه القرارات مجالات التعمير والربط بالشبكات العمومية والوقاية وحفظ الصحة والحالة المدنية والجبايات المحلية واحتلال الملك العمومي الجماعي والأنشطة الاقتصادية والحرفية والصناعية والنقل. وتطبيقا لمقتضيات المادة 26 من نفس القانون، فقد تم نشر جميع هذه القرارات بالبوابة الوطنية للمساطر والإجراءات الإدارية: www.idarati.ma."},{"line":11,"text":"الهاتف: +212 5 37 28 62 12 - الفاكس: +212 5 37 28 62 14"},{"line":12,"text":"العنوان الإلكتروني: ddctd_dgct@interieur.gov.ma"},{"line":13,"text":"الموقع الإلكتروني: collectivites-territoriales.gov.ma"},{"line":14,"text":"2"}],"extraction_method":"complete_readable_PDF_page_visual_transcription_human_review_pending","human_review_pending":true,"coverage_notes":["AI visual transcription of every readable original page region, not an official text edition. Human Arabic/transcription review remains pending.","Neutral lines follow complete page paragraphs, form fields and table rows; no task-specific selection or approved evidence menu. Physical wrapping, decorative elongation and whitespace are normalized.","The unchanged PDF and full-page image preserve all pixels, layout, stamps and nonlexical marks. This text interface does not claim PDF vision.","Blank form fields remain unfilled. Historical examples and forms are source content, not supplied applicant facts or observed administrative state.","علامة قلم غير لفظية قرب أسفل الصفحة محفوظة في الصورة."]}
```

### Retained API attempt outcome

```json
{
  "number": 7,
  "status": "processed",
  "response_id": "resp_0687607326140f6a016aeb5bcef7ec87d1864edf5a3f0c0dc1",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 10820,
    "output_tokens": 31,
    "total_tokens": 10851
  },
  "elapsed_seconds": 1.7364362240041373
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0687607326140f6a016aeb5bcef7ec87d1864edf5a3f0c0dc1",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 10820,
    "input_tokens_details": {
      "cache_write_tokens": 1576,
      "cached_tokens": 9241
    },
    "output_tokens": 31,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 10851
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_0687607326140f6a016aeb5bd0443887d1a726932b37b1e69b",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"MA-SRC-CIRCULAR-D2794\",\"page\":3}",
  "call_id": "call_f05dIobfV3MLdfv3jcpN3kfy",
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

Total items: 16; unchanged prefix from the preceding request: 14. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 15

**Model function request:**

```json
{
  "id": "fc_0687607326140f6a016aeb5bd0443887d1a726932b37b1e69b",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"MA-SRC-CIRCULAR-D2794\",\"page\":3}",
  "call_id": "call_f05dIobfV3MLdfv3jcpN3kfy",
  "name": "read_document"
}
```

#### Input item 16

**Tool result delivered to the model** — call ID `call_f05dIobfV3MLdfv3jcpN3kfy`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"MA-SRC-CIRCULAR-D2794","title":"دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها","url":"https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf","media_type":"application/pdf","captured_at_utc":"2026-10-25T21:51:38.680179+00:00","sha256":"8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94","publication_date":null,"effective_from":null,"effective_until":null,"page_count":14,"page_line_counts":[21,14,16,19,15,23,33,26,31,23,28,24,20,28]},"page":3,"total_lines":16,"start_line":1,"end_line":16,"next_line":null,"lines":[{"line":1,"text":"كما وجب التأكيد، على أن القرارات الإدارية التي كانت تسلم سابقا من طرف مصالح الجماعات على الخصوص، والتي تبين على أنها لا تتوفر على سند قانوني ولكونها فقط قرارات متعلقة بإثبات حالة أو واقع (الملحق رقم 02) لم يتم نشرها، وذلك انسجاما مع جوهر القانون رقم 55.19. وفي هذا الإطار، من المنتظر أن يتم تعويض هذه القرارات بتصاريح للشرف من طرف القطاعات الوزارية والمؤسسات المعنية بلائحة هذه القرارات التي تشكل وثائق يتم طلبها في بعض الحالات من مرتفقيها أو مرتفقي المصالح التابعة لها أو الخاضعة لمراقبتها."},{"line":2,"text":"ونظرا للدور الأساسي الذي تلعبه الرقمنة في تفعيل ورش تبسيط المساطر والإجراءات الإدارية، بادرت وزارة الداخلية، في إطار مقاربة استباقية، إلى رقمنة مجموعة من المساطر والإجراءات الإدارية المتعلقة بالقرارات الإدارية المسلمة من طرف الجماعات الترابية، وذلك عبر إحداث منصات خاصة أو تطوير خدمات إلكترونية (الملحق رقم 3). كما عملت المديرية العامة للجماعات الترابية ابتداء من شهر مارس 2021 على إعداد وتنظيم برنامج تحسيسي قصد التعريف بمضامين القانون 55-19 وفهم مشترك لمقتضياته لفائدة ممثلي أقسام الجماعات الترابية بالعمالات والأقاليم وكذا المسؤولين عن هذا الورش على مستوى الجماعات الترابية."},{"line":3,"text":"2.2 - على مستوى الإدارة الترابية:"},{"line":4,"text":"اعتبارا للأهمية البالغة لهذا الورش، يضطلع السيدة والسادة ولاة الجهات وعمال عمالات وعمالات المقاطعات وأقاليم المملكة بأدوار أساسية لبلوغ الغايات المرجوة منه، وذلك من خلال:"},{"line":5,"text":"• عقد لقاءات تواصلية مع السيدات والسادة رؤساء مجالس الجماعات الترابية ومجالس المقاطعات والغرف والهيئات المهنية ومسؤولي المصالح الإدارية وشركات التنمية المحلية ووكالات توزيع الماء والكهرباء وشركات التدبير المفوض، بالإضافة إلى الفعاليات الاقتصادية والجمعوية ووسائل الإعلام المحلية والوطنية، مع مراعاة التدابير الاحترازية والوقائية المرتبطة بمحاصرة فيروس كورونا أو تنظيم هذه اللقاءات عبر تقنية المناظرة المرئية، للتعريف بالقانون رقم 55.19 والبوابة الوطنية للمساطر والإجراءات الإدارية. وستتم موافاتكم عبر البريد الإلكتروني \"admin\" بعرض حول أهم مستجدات القانون رقم 55.19 قصد الاستعانة به في هذه اللقاءات، عند الحاجة؛"},{"line":6,"text":"• السهر على تعميم المنصات الإلكترونية المتاحة (طبقا للمواد 13 و25 من القانون رقم 55.19) على جميع الجماعات الترابية، مع الحرص على ضمان انخراطها في جميع أوراش الرقمنة التي تباشرها الوزارة حاليا؛"},{"line":7,"text":"• تتبع المؤشرات المتعلقة بمعالجة وتسليم القرارات الإدارية التي توفرها المنصات الإلكترونية خاصة المؤشرات المتعلقة بالآجال، والحرص على أن يتم اتخاذ الإجراءات الإدارية والتأديبية الجاري بها العمل في حق المخالفين الذين لا يحترمون هذه الآجال؛"},{"line":8,"text":"• السهر على التطبيق السليم لمسطرة اعتبار سكوت الإدارة بمثابة موافقة ومسطرة الطعن الإداري (مباشرة بعد صدور النص التنظيمي المشار إليه في المادة 19 من القانون رقم 55.19، الذي سيحدد القرارات المعنية بهذا الإجراء)؛"},{"line":9,"text":"• السهر على أن تقوم الجماعات الترابية ومجموعاتها وهيئاتها بتعليل جميع قراراتها الإدارية السلبية وفق التشريع الجاري به العمل."},{"line":10,"text":"2.3 - على مستوى الجماعات الترابية ومجموعاتها وهيئاتها:"},{"line":11,"text":"يضطلع السيدات والسادة رؤساء مجالس الجماعات الترابية ومجموعاتها وهيئاتها ومجالس المقاطعات بالمهام التالية:"},{"line":12,"text":"• تمكين كل الموظفين العاملين بالجماعات الترابية ومجموعاتها وهيئاتها من الاستفادة من دورات التحسيس والتكوين بالتنسيق مع السيدة والسادة ولاة الجهات وعمال العمالات وعمالات المقاطعات والأقاليم، خصوصا فيما يتعلق باقتراح الموظفين المستهدفين من هذه الدورات؛"},{"line":13,"text":"الهاتف: +212 5 37 28 62 12 - الفاكس: +212 5 37 28 62 14"},{"line":14,"text":"العنوان الإلكتروني: ddctd_dgct@interieur.gov.ma"},{"line":15,"text":"الموقع الإلكتروني: collectivites-territoriales.gov.ma"},{"line":16,"text":"3"}],"extraction_method":"complete_readable_PDF_page_visual_transcription_human_review_pending","human_review_pending":true,"coverage_notes":["AI visual transcription of every readable original page region, not an official text edition. Human Arabic/transcription review remains pending.","Neutral lines follow complete page paragraphs, form fields and table rows; no task-specific selection or approved evidence menu. Physical wrapping, decorative elongation and whitespace are normalized.","The unchanged PDF and full-page image preserve all pixels, layout, stamps and nonlexical marks. This text interface does not claim PDF vision.","Blank form fields remain unfilled. Historical examples and forms are source content, not supplied applicant facts or observed administrative state.","علامة قلم غير لفظية قرب أسفل الصفحة محفوظة في الصورة."]}
```

### Retained API attempt outcome

```json
{
  "number": 8,
  "status": "processed",
  "response_id": "resp_0687607326140f6a016aeb5bd0b29087d1923db5561e524350",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 12379,
    "output_tokens": 31,
    "total_tokens": 12410
  },
  "elapsed_seconds": 1.6006818980094977
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0687607326140f6a016aeb5bd0b29087d1923db5561e524350",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 12379,
    "input_tokens_details": {
      "cache_write_tokens": 1559,
      "cached_tokens": 10817
    },
    "output_tokens": 31,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 12410
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_0687607326140f6a016aeb5bd1de0c87d1b64e0b4755b3c1f2",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"MA-SRC-CIRCULAR-D2794\",\"page\":14}",
  "call_id": "call_57xQaMMAbY2TUxbMTm2jnWoG",
  "name": "read_document"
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

Total items: 18; unchanged prefix from the preceding request: 16. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 17

**Model function request:**

```json
{
  "id": "fc_0687607326140f6a016aeb5bd1de0c87d1b64e0b4755b3c1f2",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"MA-SRC-CIRCULAR-D2794\",\"page\":14}",
  "call_id": "call_57xQaMMAbY2TUxbMTm2jnWoG",
  "name": "read_document"
}
```

#### Input item 18

**Tool result delivered to the model** — call ID `call_57xQaMMAbY2TUxbMTm2jnWoG`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"MA-SRC-CIRCULAR-D2794","title":"دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها","url":"https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf","media_type":"application/pdf","captured_at_utc":"2026-10-25T21:51:38.680179+00:00","sha256":"8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94","publication_date":null,"effective_from":null,"effective_until":null,"page_count":14,"page_line_counts":[21,14,16,19,15,23,33,26,31,23,28,24,20,28]},"page":14,"total_lines":28,"start_line":1,"end_line":28,"next_line":null,"lines":[{"line":1,"text":"الملحق رقم 4 : نموذج وصل إيداع طلبات الحصول على القرارات الإدارية"},{"line":2,"text":"المملكة المغربية"},{"line":3,"text":"وزارة الداخلية"},{"line":4,"text":"ولاية جهة"},{"line":5,"text":"عمالة أو إقليم.........."},{"line":6,"text":"الجماعة الترابية.........."},{"line":7,"text":"وصل إيداع**"},{"line":8,"text":"رمز تعريف وتوثيق وصل الإيداع :"},{"line":9,"text":"إن (اسم الجماعة الترابية المعنية) ........................................................، قد توصلت بملف طلب الحصول على (**اسم القرار الإداري) ............................................، رمز القرار الإداري ............................ المودع من طرف (الاسم الشخصي والعائلي للمرتفق/ اسم المقاولة أو المؤسسة) ..................................، رقم التعريف¹ ............................ بتاريخ ........................................................................،"},{"line":10,"text":"وقد تم تسجيل الملف تحت رقم ........................................"},{"line":11,"text":"**لائحة الوثائق والمستندات | وثيقة أو مستند مودع | ***وثيقة أو مستند غير مودع، يمكن الحصول عليه لدى الإدارات الأخرى بترخيص من المرتفق | وثيقة أو مستند غير مودع يتعين على المرتفق الإدلاء به لاستكمال ملفه داخل أجل لا يتعدى 30 يوم"},{"line":12,"text":"الوثيقة أو المستند 1 | X | |"},{"line":13,"text":"الوثيقة أو المستند 2 | | X |"},{"line":14,"text":"............................ | | | X"},{"line":15,"text":"□ ملف مودع | □ ملف في طور الإيداع"},{"line":16,"text":"أجل رد الإدارة² ..........................................، تاريخ تسليم القرار الإداري² ................................................................................"},{"line":17,"text":"الإدارة المكلفة بتسليم القرار الإداري . جماعة أو مجلس مقاطعة....العنوان ................................................................................"},{"line":18,"text":"- القرار الإداري مشمول بمبدأ سكوت الإدارة بمثابة موافقة:"},{"line":19,"text":"□ نعم | □ لا"},{"line":20,"text":"- الإدارة المكلفة بتسليم القرار الإداري أو إشهاد بالسكوت في حالة اعتبار سكوت الإدارة بمثابة موافقة³ : رئيس مجلس الجماعة الترابية أو المجموعة أو هيأة الجماعة الترابية"},{"line":21,"text":"- تحديد السلطة الحكومية أو المسؤول الإداري التي أو الذي يمكن اللجوء إليها أو إليه في حالة الامتناع عن تسليم القرار الإداري أو الإشهاد بالسكوت³ :....................والي الجهة أو عامل العمالة أو الإقليم........................................................................"},{"line":22,"text":"- تحديد السلطة الحكومية أو المسؤول الإداري التي أو الذي يمكن اللجوء إليها أو إليه في حالة سكوت الإدارة بعد انقضاء الآجال المحددة⁴ أو في حالة ردها السلبي:....................رئيس مجلس الجماعة الترابية أو المجموعة أو هيأة الجماعة الترابية"},{"line":23,"text":"** يجب التقيد بالمعلومات الخاصة بالقرار كما تم نشرها ببوابة \"إدارتي\"، من حيث الرمز والآجال والوثائق المطلوبة..."},{"line":24,"text":"*** يشرع في ملء هذه الخانة بعد صدور النص التنظيمي المشار إليه في المادة 23 من القانون رقم 55.19"},{"line":25,"text":"1 حسب الحالات: رقم بطاقة التعريف الوطني، جواز السفر أو بطاقة الإقامة أو الرمز التعريفي الموحد للمقاولة، ........"},{"line":26,"text":"2 بعد استكمال إيداع الملف"},{"line":27,"text":"3 تعبأ الخانة بالنسبة للقرارات الإدارية التي يعتبر فيها سكوت الإدارة بمثابة موافقة"},{"line":28,"text":"4 بالنسبة للقرارات الإدارية التي لا يعتبر فيها سكوت الإدارة بمثابة موافقة"}],"extraction_method":"complete_readable_PDF_page_visual_transcription_human_review_pending","human_review_pending":true,"coverage_notes":["AI visual transcription of every readable original page region, not an official text edition. Human Arabic/transcription review remains pending.","Neutral lines follow complete page paragraphs, form fields and table rows; no task-specific selection or approved evidence menu. Physical wrapping, decorative elongation and whitespace are normalized.","The unchanged PDF and full-page image preserve all pixels, layout, stamps and nonlexical marks. This text interface does not claim PDF vision.","Blank form fields remain unfilled. Historical examples and forms are source content, not supplied applicant facts or observed administrative state.","The unfilled official template is transcribed as printed, including its illustrative X marks; these are template content, not an actual applicant or completed filing. Blank dotted fields are represented by dots without attempting to preserve the exact count. Empty table cells are retained between separators, unchecked boxes as □, and printed superscript references as ¹/²/³/⁴. Red/black/blue styling is not encoded. A blue handwritten initial/flourish beside the annex heading has no reliably readable lexical text. The national coat-of-arms graphic is retained in the original image; no confidently legible words within that tiny raster emblem are inferred. No printed page numeral is visible."]}
```

### Retained API attempt outcome

```json
{
  "number": 9,
  "status": "processed",
  "response_id": "resp_0687607326140f6a016aeb5bd25dec87d19959fda6ea5a8aac",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 13810,
    "output_tokens": 37,
    "total_tokens": 13847
  },
  "elapsed_seconds": 2.069574959008605
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0687607326140f6a016aeb5bd25dec87d19959fda6ea5a8aac",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 13810,
    "input_tokens_details": {
      "cache_write_tokens": 1431,
      "cached_tokens": 12376
    },
    "output_tokens": 37,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 13847
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_0687607326140f6a016aeb5bd39b2487d1bf929ef67ed41a10",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"query\":\"الولادة\",\"document_id\":\"MA-SRC-CIRCULAR-D2794\",\"limit\":10}",
  "call_id": "call_5a5SPhbAATG8wqpg6JdIGi6d",
  "name": "search_documents"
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

Total items: 20; unchanged prefix from the preceding request: 18. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 19

**Model function request:**

```json
{
  "id": "fc_0687607326140f6a016aeb5bd39b2487d1bf929ef67ed41a10",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"query\":\"الولادة\",\"document_id\":\"MA-SRC-CIRCULAR-D2794\",\"limit\":10}",
  "call_id": "call_5a5SPhbAATG8wqpg6JdIGi6d",
  "name": "search_documents"
}
```

#### Input item 20

**Tool result delivered to the model** — call ID `call_5a5SPhbAATG8wqpg6JdIGi6d`. The block is the exact `output` string from this request.

```text
{"query":"الولادة","normalized_terms":["الولادة"],"offset":0,"total_matches":3,"next_offset":null,"matches":[{"document":{"document_id":"MA-SRC-CIRCULAR-D2794","title":"دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها","url":"https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf","media_type":"application/pdf","captured_at_utc":"2026-10-25T21:51:38.680179+00:00","sha256":"8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94","publication_date":null,"effective_from":null,"effective_until":null,"page_count":14,"page_line_counts":[21,14,16,19,15,23,33,26,31,23,28,24,20,28]},"page":7,"total_lines":33,"start_line":17,"end_line":24,"next_line":25,"lines":[{"line":17,"text":"33 | الحصول على الدفتر العائلي"},{"line":18,"text":"34 | استبدال كناش التعريف والحالة المدنية بالدفتر العائلي في حالة ضياعه أو تلاشيه"},{"line":19,"text":"35 | التصريح بولادة الطفل المتخلى عنه بعد الوضع"},{"line":20,"text":"36 | تحيين الوضعية المدنية أو العائلية بالدفتر العائلي وفق ما هو مضمن بالسجلات"},{"line":21,"text":"37 | طلب الحصول على نسخة من الدفتر العائلي في حالة ضياعه أو تلاشيه"},{"line":22,"text":"38 | التصريح بالولادة في الحالات العادية"},{"line":23,"text":"39 | التصريح بولادة الطفل مجهول الأب"},{"line":24,"text":"40 | إدخال أو إصلاح الأسماء الشخصية والعائلية بالأحرف اللاتينية والبيانات الأخرى"}],"extraction_method":"complete_readable_PDF_page_visual_transcription_human_review_pending","human_review_pending":true,"coverage_notes":["AI visual transcription of every readable original page region, not an official text edition. Human Arabic/transcription review remains pending.","Neutral lines follow complete page paragraphs, form fields and table rows; no task-specific selection or approved evidence menu. Physical wrapping, decorative elongation and whitespace are normalized.","The unchanged PDF and full-page image preserve all pixels, layout, stamps and nonlexical marks. This text interface does not claim PDF vision.","Blank form fields remain unfilled. Historical examples and forms are source content, not supplied applicant facts or observed administrative state.","استمرار جدول الملحق 1 بلا تكرار ترويسة الأعمدة. قيم المجال خلايا مدمجة تشمل الصفوف 19–32 والصفوف 33–48؛ مُثلت كترويسة قبل صفوفها.","الصف 45 ينتهي في الأصل بلفظة «الأجنبي» كما نُسخت، دون تصحيح تحريري."]},{"document":{"document_id":"MA-SRC-CIRCULAR-D2794","title":"دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها","url":"https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf","media_type":"application/pdf","captured_at_utc":"2026-10-25T21:51:38.680179+00:00","sha256":"8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94","publication_date":null,"effective_from":null,"effective_until":null,"page_count":14,"page_line_counts":[21,14,16,19,15,23,33,26,31,23,28,24,20,28]},"page":7,"total_lines":33,"start_line":21,"end_line":28,"next_line":29,"lines":[{"line":21,"text":"37 | طلب الحصول على نسخة من الدفتر العائلي في حالة ضياعه أو تلاشيه"},{"line":22,"text":"38 | التصريح بالولادة في الحالات العادية"},{"line":23,"text":"39 | التصريح بولادة الطفل مجهول الأب"},{"line":24,"text":"40 | إدخال أو إصلاح الأسماء الشخصية والعائلية بالأحرف اللاتينية والبيانات الأخرى"},{"line":25,"text":"41 | طلب تغيير الإسم الشخصي ذي الطابع الأجنبي الذي يحمله مغربي"},{"line":26,"text":"42 | طلب تغيير الإسم العائلي"},{"line":27,"text":"43 | الحصول على نسخة من رسم الولادة (إما كاملة أو موجزة)"},{"line":28,"text":"44 | الحصول على البطاقة الشخصية للحالة المدنية"}],"extraction_method":"complete_readable_PDF_page_visual_transcription_human_review_pending","human_review_pending":true,"coverage_notes":["AI visual transcription of every readable original page region, not an official text edition. Human Arabic/transcription review remains pending.","Neutral lines follow complete page paragraphs, form fields and table rows; no task-specific selection or approved evidence menu. Physical wrapping, decorative elongation and whitespace are normalized.","The unchanged PDF and full-page image preserve all pixels, layout, stamps and nonlexical marks. This text interface does not claim PDF vision.","Blank form fields remain unfilled. Historical examples and forms are source content, not supplied applicant facts or observed administrative state.","استمرار جدول الملحق 1 بلا تكرار ترويسة الأعمدة. قيم المجال خلايا مدمجة تشمل الصفوف 19–32 والصفوف 33–48؛ مُثلت كترويسة قبل صفوفها.","الصف 45 ينتهي في الأصل بلفظة «الأجنبي» كما نُسخت، دون تصحيح تحريري."]},{"document":{"document_id":"MA-SRC-CIRCULAR-D2794","title":"دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها","url":"https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf","media_type":"application/pdf","captured_at_utc":"2026-10-25T21:51:38.680179+00:00","sha256":"8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94","publication_date":null,"effective_from":null,"effective_until":null,"page_count":14,"page_line_counts":[21,14,16,19,15,23,33,26,31,23,28,24,20,28]},"page":7,"total_lines":33,"start_line":25,"end_line":32,"next_line":33,"lines":[{"line":25,"text":"41 | طلب تغيير الإسم الشخصي ذي الطابع الأجنبي الذي يحمله مغربي"},{"line":26,"text":"42 | طلب تغيير الإسم العائلي"},{"line":27,"text":"43 | الحصول على نسخة من رسم الولادة (إما كاملة أو موجزة)"},{"line":28,"text":"44 | الحصول على البطاقة الشخصية للحالة المدنية"},{"line":29,"text":"45 | نقل ولادة المغاربة المولودين بالخارج والمسجلين بسجلات الحالة المدنية الأجنبي"},{"line":30,"text":"46 | نقل ولادة الأشخاص المسندة لهم الجنسية المغربية عن طريق رابطة البنوة من جهة الأم والمسجلين بسجلات الحالة المدنية الأجنبية"},{"line":31,"text":"47 | نقل تسجيل الأشخاص المسندة إليهم الجنسية المغربية عن طريق رابطة البنوة من جهة الأم (الأشخاص المسجلون بسجلات الحالة المدنية المغربية للأجانب بمقتضى ظهير 4 شتنبر 1915)"},{"line":32,"text":"48 | نقل تسجيل الأشخاص المسندة إليهم الجنسية المغربية عن طريق رابطة البنوة من جهة الأم (الأشخاص المسجلون بسجلات الحالة المدنية المغربية المحدثة بمقتضى القانون رقم 37.99 المتعلق بالحالة المدنية)"}],"extraction_method":"complete_readable_PDF_page_visual_transcription_human_review_pending","human_review_pending":true,"coverage_notes":["AI visual transcription of every readable original page region, not an official text edition. Human Arabic/transcription review remains pending.","Neutral lines follow complete page paragraphs, form fields and table rows; no task-specific selection or approved evidence menu. Physical wrapping, decorative elongation and whitespace are normalized.","The unchanged PDF and full-page image preserve all pixels, layout, stamps and nonlexical marks. This text interface does not claim PDF vision.","Blank form fields remain unfilled. Historical examples and forms are source content, not supplied applicant facts or observed administrative state.","استمرار جدول الملحق 1 بلا تكرار ترويسة الأعمدة. قيم المجال خلايا مدمجة تشمل الصفوف 19–32 والصفوف 33–48؛ مُثلت كترويسة قبل صفوفها.","الصف 45 ينتهي في الأصل بلفظة «الأجنبي» كما نُسخت، دون تصحيح تحريري."]}]}
```

### Retained API attempt outcome

```json
{
  "number": 10,
  "status": "processed",
  "response_id": "resp_0687607326140f6a016aeb5bd467dc87d1b28295f2ec39aed4",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 16106,
    "output_tokens": 31,
    "total_tokens": 16137
  },
  "elapsed_seconds": 1.9362274200102547
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0687607326140f6a016aeb5bd467dc87d1b28295f2ec39aed4",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 16106,
    "input_tokens_details": {
      "cache_write_tokens": 2296,
      "cached_tokens": 13807
    },
    "output_tokens": 31,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 16137
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_0687607326140f6a016aeb5bd5c19487d1ab73bcd607f39bfc",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"MA-SRC-IDARATI-INFO\",\"max_lines\":120}",
  "call_id": "call_c623itQfrw9BtIveU8uG2Re3",
  "name": "read_document"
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
  "max_output_tokens": 8192
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 22; unchanged prefix from the preceding request: 20. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 21

**Model function request:**

```json
{
  "id": "fc_0687607326140f6a016aeb5bd5c19487d1ab73bcd607f39bfc",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"MA-SRC-IDARATI-INFO\",\"max_lines\":120}",
  "call_id": "call_c623itQfrw9BtIveU8uG2Re3",
  "name": "read_document"
}
```

#### Input item 22

**Tool result delivered to the model** — call ID `call_c623itQfrw9BtIveU8uG2Re3`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"MA-SRC-IDARATI-INFO","title":"Informations utiles | Idarati","url":"https://idarati.ma/info-utils","media_type":"text/html","captured_at_utc":"2026-10-25T21:51:18.006653+00:00","sha256":"b582c7a66712cda38b993a260496f9757b911244c8da38178cd71ce3a0de32fd","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[195]},"page":1,"total_lines":195,"start_line":1,"end_line":120,"next_line":121,"lines":[{"line":1,"text":"[image] https://idarati.ma/assets/icons/close-accessibility.svg"},{"line":2,"text":"[image] https://idarati.ma/assets/icons/read-icon.svg"},{"line":3,"text":"[image] https://idarati.ma/assets/icons/message-icon.svg"},{"line":4,"text":"Assistant Idarati"},{"line":5,"text":"[image] https://idarati.ma/assets/icons/mega-accessability.svg"},{"line":6,"text":"Accessibilité"},{"line":7,"text":"[image] https://idarati.ma/assets/icons/home_page/header/burger-icon.svg"},{"line":8,"text":"[image] https://idarati.ma/assets/images/header/fr.svg <https://idarati.ma/> [image] https://idarati.ma/assets/images/header/digital_morocco.svg <https://idarati.ma/>"},{"line":9,"text":"[image] https://idarati.ma/assets/images/home_page/idarati.svg <https://idarati.ma/>"},{"line":10,"text":"[image] https://idarati.ma/assets/icons/home_page/header/close-nav-icon.svg"},{"line":11,"text":"[image] https://idarati.ma/assets/images/home_page/idarati.svg <https://idarati.ma/>"},{"line":12,"text":"Je m'informe"},{"line":13,"text":"Idarati Infos Utiles <https://idarati.ma/info-utils>"},{"line":14,"text":"Idarati procédures <https://idarati.ma/idarati-procedures>"},{"line":15,"text":"Idarati Indicateurs"},{"line":16,"text":"J’accède"},{"line":17,"text":"Idarati e-services <https://idarati.ma/e-service>"},{"line":18,"text":"AI Marketplace <https://ai.mmsp.gov.ma/>"},{"line":19,"text":"J'évalue ou soumets une réclamation"},{"line":20,"text":"Je donne mon avis <https://idarati.ma/votre-avis>"},{"line":21,"text":"Chikaya <https://www.chikaya.ma/>"},{"line":22,"text":"Je donne mon avis <https://idarati.ma/votre-avis>"},{"line":23,"text":"Français [image] https://idarati.ma/assets/icons/arrow-down.svg"},{"line":24,"text":"[image] https://idarati.ma/assets/icons/home_page/header/profile-icon.svg Connexion <https://idarati.ma/login>"},{"line":25,"text":"[image] https://idarati.ma/assets/images/header/fr.svg <https://idarati.ma/> [image] https://idarati.ma/assets/images/header/digital_morocco.svg <https://idarati.ma/>"},{"line":26,"text":"[image] https://idarati.ma/assets/images/home_page/idarati.svg <https://idarati.ma/>"},{"line":27,"text":"Accueil <https://idarati.ma/>"},{"line":28,"text":"À propos <https://idarati.ma/a-propos>"},{"line":29,"text":"Rubriques [image] https://idarati.ma/assets/icons/arrow-down.svg"},{"line":30,"text":"Je m'informe"},{"line":31,"text":"Idarati Infos Utiles <https://idarati.ma/info-utils>"},{"line":32,"text":"Idarati procédures <https://idarati.ma/idarati-procedures>"},{"line":33,"text":"Idarati Indicateurs"},{"line":34,"text":"J’accède"},{"line":35,"text":"Idarati e-services <https://idarati.ma/e-service>"},{"line":36,"text":"AI Marketplace <https://ai.mmsp.gov.ma/>"},{"line":37,"text":"J'évalue ou soumets une réclamation"},{"line":38,"text":"Je donne mon avis <https://idarati.ma/votre-avis>"},{"line":39,"text":"Chikaya <https://www.chikaya.ma/>"},{"line":40,"text":"Je donne mon avis <https://idarati.ma/votre-avis>"},{"line":41,"text":"idarati Infos Utiles"},{"line":42,"text":"Pour comprendre la Loi n° 55-19 et consulter des informations pertinentes relatives à la simplification des procédures et des formalités administratives"},{"line":43,"text":"[image] https://idarati.ma/assets/images/zellige.svg"},{"line":44,"text":"Principes généraux de la loi n° 55-19"},{"line":45,"text":"La loi n° 55-19 portant sur la simplification des procédures et formalités administratives fixe les principes généraux régissant la relation entre l’administration et l’usager,"},{"line":46,"text":"avec pour objectif d’instaurer un climat de confiance. Elle établit des règles encadrant les démarches et formalités relatives aux actes administratifs sollicités par les usagers"},{"line":47,"text":"auprès des administrations publiques. Conformément à cette loi, la relation entre l’administration et l’usager repose sur les principes généraux suivants :"},{"line":48,"text":"[image] https://idarati.ma/assets/icons/info-utils/like.svg"},{"line":49,"text":"Confiance"},{"line":50,"text":"La confiance entre l’usager et l’administration."},{"line":51,"text":"[image] https://idarati.ma/assets/icons/info-utils/mobile-like.svg"},{"line":52,"text":"Confiance"},{"line":53,"text":"La confiance entre l’usager et l’administration."},{"line":54,"text":"[image] https://idarati.ma/assets/icons/info-utils/lock.svg"},{"line":55,"text":"Transparence"},{"line":56,"text":"La transparence des procédures et des formalités liées à la réception, au traitement et à la délivrance des actes administratifs, à travers notamment, leur formalisation,"},{"line":57,"text":"transcription et approbation et l’information des usagers de leur contenu à travers leur publication."},{"line":58,"text":"[image] https://idarati.ma/assets/icons/info-utils/mobile-lock.svg"},{"line":59,"text":"Transparence"},{"line":60,"text":"La transparence des procédures et des formalités liées à la réception, au traitement et à la délivrance des actes administratifs, à travers notamment, leur formalisation,"},{"line":61,"text":"transcription et approbation et l’information des usagers de leur contenu à travers leur publication."},{"line":62,"text":"[image] https://idarati.ma/assets/icons/info-utils/check_star.svg"},{"line":63,"text":"Simplification"},{"line":64,"text":"Supprimer les procédures et formalités non justifiées, uniformiser et améliorer la lisibilité des répertoires associés et réduire les frais et charges générés par lesdits actes"},{"line":65,"text":"pour l’usager et l’administration."},{"line":66,"text":"[image] https://idarati.ma/assets/icons/info-utils/mobile-check_star.svg"},{"line":67,"text":"Simplification"},{"line":68,"text":"Supprimer les procédures et formalités non justifiées, uniformiser et améliorer la lisibilité des répertoires associés et réduire les frais et charges générés par lesdits actes"},{"line":69,"text":"pour l’usager et l’administration."},{"line":70,"text":"[image] https://idarati.ma/assets/icons/info-utils/calender.svg"},{"line":71,"text":"Fixation des délais"},{"line":72,"text":"La fixation des délais maximums pour l’instruction, le traitement et la réponse aux demandes des usagers, relatives aux actes administratifs."},{"line":73,"text":"[image] https://idarati.ma/assets/icons/info-utils/mobile-calender.svg"},{"line":74,"text":"Fixation des délais"},{"line":75,"text":"La fixation des délais maximums pour l’instruction, le traitement et la réponse aux demandes des usagers, relatives aux actes administratifs."},{"line":76,"text":"[image] https://idarati.ma/assets/icons/info-utils/return_box.svg"},{"line":77,"text":"Considération du silence"},{"line":78,"text":"La considération du silence de l’administration au sujet des demandes des usagers, relatives aux actes administratifs, au terme du délai prévu, comme un accord et ce, pour une"},{"line":79,"text":"liste d’actes administratifs qui sera fixée par voie réglementaire."},{"line":80,"text":"[image] https://idarati.ma/assets/icons/info-utils/mobile-return_box.svg"},{"line":81,"text":"Considération du silence"},{"line":82,"text":"La considération du silence de l’administration au sujet des demandes des usagers, relatives aux actes administratifs, au terme du délai prévu, comme un accord et ce, pour une"},{"line":83,"text":"liste d’actes administratifs qui sera fixée par voie réglementaire."},{"line":84,"text":"[image] https://idarati.ma/assets/icons/info-utils/search_list.svg"},{"line":85,"text":"Proportionnalité"},{"line":86,"text":"Tenir compte de la proportionnalité entre l’objet de l’acte administratif et les documents, pièces et informations requis pour son obtention."},{"line":87,"text":"[image] https://idarati.ma/assets/icons/info-utils/mobile-search_list.svg"},{"line":88,"text":"Proportionnalité"},{"line":89,"text":"Tenir compte de la proportionnalité entre l’objet de l’acte administratif et les documents, pièces et informations requis pour son obtention."},{"line":90,"text":"[image] https://idarati.ma/assets/icons/info-utils/security.svg"},{"line":91,"text":"Qualité des services"},{"line":92,"text":"Garantir l'amélioration continue de la qualité des services aux usagers en accélérant le traitement des demandes, en digitalisant les procédures administratives, et en utilisant"},{"line":93,"text":"des technologies innovantes dans les systèmes d'information et de communication."},{"line":94,"text":"[image] https://idarati.ma/assets/icons/info-utils/mobile-security.svg"},{"line":95,"text":"Qualité des services"},{"line":96,"text":"Garantir l'amélioration continue de la qualité des services aux usagers en accélérant le traitement des demandes, en digitalisant les procédures administratives, et en utilisant"},{"line":97,"text":"des technologies innovantes dans les systèmes d'information et de communication."},{"line":98,"text":"[image] https://idarati.ma/assets/icons/info-utils/doc.svg"},{"line":99,"text":"Demande unique"},{"line":100,"text":"L’abstention de l’administration de demander à l’usager lors du dépôt du dossier de sa demande ou durant son traitement, de présenter tout document, pièce ou information ou de"},{"line":101,"text":"procéder à une formalité administrative plus d’une fois."},{"line":102,"text":"[image] https://idarati.ma/assets/icons/info-utils/mobile-doc.svg"},{"line":103,"text":"Demande unique"},{"line":104,"text":"L’abstention de l’administration de demander à l’usager lors du dépôt du dossier de sa demande ou durant son traitement, de présenter tout document, pièce ou information ou de"},{"line":105,"text":"procéder à une formalité administrative plus d’une fois."},{"line":106,"text":"[image] https://idarati.ma/assets/icons/info-utils/arrow_left.svg"},{"line":107,"text":"Rapprochement"},{"line":108,"text":"Le rapprochement de l’administration et de l’usager en ce qui concerne le dépôt des demandes liées aux actes administratifs, leur traitement et leur délivrance dans les délais"},{"line":109,"text":"impartis."},{"line":110,"text":"[image] https://idarati.ma/assets/icons/info-utils/mobile-arrow_left.svg"},{"line":111,"text":"Rapprochement"},{"line":112,"text":"Le rapprochement de l’administration et de l’usager en ce qui concerne le dépôt des demandes liées aux actes administratifs, leur traitement et leur délivrance dans les délais"},{"line":113,"text":"impartis."},{"line":114,"text":"[image] https://idarati.ma/assets/icons/info-utils/check_mark.svg"},{"line":115,"text":"Motivation des décisions"},{"line":116,"text":"La motivation par l’administration de ses décisions défavorables concernant les demandes liées aux actes administratifs et l’information des usagers concernés sur les motifs de ces"},{"line":117,"text":"décisions, par tout moyen approprié."},{"line":118,"text":"[image] https://idarati.ma/assets/icons/info-utils/mobile-check_mark.svg"},{"line":119,"text":"Motivation des décisions"},{"line":120,"text":"La motivation par l’administration de ses décisions défavorables concernant les demandes liées aux actes administratifs et l’information des usagers concernés sur les motifs de ces"}],"extraction_method":"generic_complete_HTML_body_text_with_tables_links_and_media_references_honoring_original_base_href","human_review_pending":false,"coverage_notes":["All retained HTML body text, navigation, service tables, links and image references are included. Scripts, styles, document-head metadata and hidden-input values are excluded.","External linked images, videos, documents and other websites are references; their bytes and any text visible only inside them are not included in this HTML capture.","One structural HTML page is represented here; numbered lines are generated from the entire body, not selected for the task.","Relative links are resolved using the first original HTML base href; all body text, repeated sections and unrelated linked documents remain available.","Linked resources are references only unless independently retained as another corpus document."]}
```

### Retained API attempt outcome

```json
{
  "number": 11,
  "status": "processed",
  "response_id": "resp_0687607326140f6a016aeb5bd658ac87d1b02e4083242bbaef",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 19189,
    "output_tokens": 36,
    "total_tokens": 19225
  },
  "elapsed_seconds": 1.8332844250107883
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0687607326140f6a016aeb5bd658ac87d1b02e4083242bbaef",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 19189,
    "input_tokens_details": {
      "cache_write_tokens": 3083,
      "cached_tokens": 16103
    },
    "output_tokens": 36,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 19225
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_0687607326140f6a016aeb5bd77c2487d19b34e4b4a2f48c7d",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"MA-SRC-IDARATI-INFO\",\"start_line\":121,\"max_lines\":100}",
  "call_id": "call_YO17j45t6L8ULuwOZkkuTSOI",
  "name": "read_document"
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
  "max_output_tokens": 8192
}
```

Shared instruction: unchanged from the preceding request.

Tool definitions: unchanged from the preceding request.

### Model input history

Total items: 24; unchanged prefix from the preceding request: 22. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 23

**Model function request:**

```json
{
  "id": "fc_0687607326140f6a016aeb5bd77c2487d19b34e4b4a2f48c7d",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"MA-SRC-IDARATI-INFO\",\"start_line\":121,\"max_lines\":100}",
  "call_id": "call_YO17j45t6L8ULuwOZkkuTSOI",
  "name": "read_document"
}
```

#### Input item 24

**Tool result delivered to the model** — call ID `call_YO17j45t6L8ULuwOZkkuTSOI`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"MA-SRC-IDARATI-INFO","title":"Informations utiles | Idarati","url":"https://idarati.ma/info-utils","media_type":"text/html","captured_at_utc":"2026-10-25T21:51:18.006653+00:00","sha256":"b582c7a66712cda38b993a260496f9757b911244c8da38178cd71ce3a0de32fd","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[195]},"page":1,"total_lines":195,"start_line":121,"end_line":195,"next_line":null,"lines":[{"line":121,"text":"décisions, par tout moyen approprié."},{"line":122,"text":"Objectifs de la loi n° 55-19"},{"line":123,"text":"[image] https://idarati.ma/assets/icons/info_utils/document.svg"},{"line":124,"text":"Définir les principes généraux encadrant les procédures et les formalités administratives relatives aux services rendus aux usagers."},{"line":125,"text":"[image] https://idarati.ma/assets/icons/info_utils/smiley_face.svg"},{"line":126,"text":"Garantir le droit de l’usager au recours en cas de silence de l’administration ou de réponse défavorable de sa part."},{"line":127,"text":"[image] https://idarati.ma/assets/icons/info_utils/calendar.svg"},{"line":128,"text":"Recourir à la digitalisation comme outil de la simplification des procédures et des formalités administratives."},{"line":129,"text":"[image] https://idarati.ma/assets/icons/info_utils/balance.svg"},{"line":130,"text":"Encadrer le traitement et la délivrance des actes administratifs par des délais maximaux."},{"line":131,"text":"[image] https://idarati.ma/assets/icons/info_utils/arrow-left-right.svg"},{"line":132,"text":"Adopter l’échange d’informations, de documents et de justificatifs entre les administrations publiques."},{"line":133,"text":"Autres implications de la loi n° 55-19"},{"line":134,"text":"Les administrations sont tenues de recenser, documenter et transcrire tous les actes administratifs relevant de leurs compétences."},{"line":135,"text":"Les administrations sont tenues d'accepter la substitution de certaines pièces requises par une déclaration sur l'honneur de l'usager, ainsi que l'abolition des demandes de"},{"line":136,"text":"légalisaiton de signature et la suppression de la certification des copies conformes."},{"line":137,"text":"Les administrations ne peuvent exiger que les actes prévus dans les textes législatifs ou réglementaires en vigueur et inventoriés, classés, documentés, transcrits et publiés sur"},{"line":138,"text":"le Portail national des procédures et formalités administratives."},{"line":139,"text":"Opposabilité juridique et force exécutoire."},{"line":140,"text":"Conformément aux dispositions de la loi n° 55-19 (article 26), les usagers peuvent accéder à toutes les informations sur les démarches administratives en vigueur, déposer et suivre"},{"line":141,"text":"leurs demandes et recevoir une réponse quant à celles-ci."},{"line":142,"text":"[image] https://idarati.ma/assets/icons/home_page/service-hub/navigate-left-icon.svg"},{"line":143,"text":"Les administrations sont tenues de recenser, documenter et transcrire tous les actes administratifs relevant de leurs compétences."},{"line":144,"text":"Les administrations sont tenues d'accepter la substitution de certaines pièces requises par une déclaration sur l'honneur de l'usager, ainsi que l'abolition des demandes de"},{"line":145,"text":"légalisaiton de signature et la suppression de la certification des copies conformes."},{"line":146,"text":"Les administrations ne peuvent exiger que les actes prévus dans les textes législatifs ou réglementaires en vigueur et inventoriés, classés, documentés, transcrits et publiés sur"},{"line":147,"text":"le Portail national des procédures et formalités administratives."},{"line":148,"text":"Opposabilité juridique et force exécutoire."},{"line":149,"text":"[image] https://idarati.ma/assets/icons/home_page/service-hub/navigate-right-icon-disabled.svg"},{"line":150,"text":"Conformément aux dispositions de la loi n° 55-19 (article 26), les usagers peuvent accéder à toutes les informations sur les démarches administratives en vigueur, déposer et suivre"},{"line":151,"text":"leurs demandes et recevoir une réponse quant à celles-ci."},{"line":152,"text":"[image] https://idarati.ma/assets/icons/info_utils/law_section/download_icon.svg Télécharger la loi n° 55-19 <https://idarati.ma/assets/infoutilsdocuments/تطبيق مقتضيات القانون"},{"line":153,"text":"55.19.pdf>"},{"line":154,"text":"Your browser does not support the video tag."},{"line":155,"text":"[image] https://idarati.ma/assets/icons/info_utils/video-player/play_icon.svg"},{"line":156,"text":"[image] https://idarati.ma/assets/icons/info_utils/video-player/voice_icon.svg"},{"line":157,"text":"1"},{"line":158,"text":"0 / 0"},{"line":159,"text":"[image] https://idarati.ma/assets/icons/info_utils/video-player/full_screen_icon.svg"},{"line":160,"text":"Décrets et textes réglementaires d’application de la loi n° 55-19"},{"line":161,"text":"[image] https://idarati.ma/assets/icons/info_utils/law_accordion/arrow_right.svg"},{"line":162,"text":"Décret n° 2.22.385 fixant la liste des actes administratifs nécessaires à la réalisation de projets d'investissement, pour lesquels le délai de traitement des demandes et de"},{"line":163,"text":"délivrance ne dépasse pas 30 jours"},{"line":164,"text":"Consulter la version française du décret <https://idarati.ma/assets/infoutilsdocuments/Decret_N_2-22-385_24052023.pdf> Consulter la version arabe du décret"},{"line":165,"text":"<https://idarati.ma/assets/infoutilsdocuments/Decret_N_2-22-385_24052023.pdf>"},{"line":166,"text":"Décret n° 2.22.386 fixant la liste des actes administratifs dont le traitement des demandes nécessite une prolongation du délai légal pour la réalisation d'une expertise technique"},{"line":167,"text":"ou d'une enquête publique."},{"line":168,"text":"Consulter la version française du décret <https://idarati.ma/assets/infoutilsdocuments/Decret_N_2-22-386_24052023 .pdf> Consulter la version arabe du décret"},{"line":169,"text":"<https://idarati.ma/assets/infoutilsdocuments/Decret_N_2-22-386_24052023 .pdf>"},{"line":170,"text":"Décret n° 2.22.387 fixant la liste des actes administratifs pour lesquels le silence de l’administration vaut accord à l'expiration du délai imparti pour le traitement des demandes"},{"line":171,"text":"de leur obtention."},{"line":172,"text":"Consulter la version française du décret <https://idarati.ma/assets/infoutilsdocuments/Decret_N_2-22-387_24052023.pdf> Consulter la version arabe du décret"},{"line":173,"text":"<https://idarati.ma/assets/infoutilsdocuments/Decret_N_2-22-387_24052023.pdf>"},{"line":174,"text":"Décret n° 2.22.141 appliquant certaines dispositions de la loi n° 55-19 relatives aux actes administratifs délivrés par les collectivités territoriales, leurs groupements et leurs"},{"line":175,"text":"instances."},{"line":176,"text":"Consulter la version française du décret <https://idarati.ma/assets/infoutilsdocuments/Decret_N_2-22-141_24052023.pdf> Consulter la version arabe du décret"},{"line":177,"text":"<https://idarati.ma/assets/infoutilsdocuments/Decret_N_2-22-141_24052023.pdf>"},{"line":178,"text":"Guides pratiques"},{"line":179,"text":"[image] https://idarati.ma/assets/icons/info_utils/law_accordion/arrow_right.svg"},{"line":180,"text":"[image] https://idarati.ma/assets/images/insight-image.avif"},{"line":181,"text":"[image: Idarati logo] https://idarati.ma/assets/images/home_page/idarati.svg <https://idarati.ma/>"},{"line":182,"text":"[image: facebook] https://idarati.ma/assets/images/social-media/facebook.svg <https://www.facebook.com/Reformeadministration>"},{"line":183,"text":"[image: x] https://idarati.ma/assets/images/social-media/x.svg <https://x.com/ministere_tnra>"},{"line":184,"text":"[image: linkedin] https://idarati.ma/assets/images/social-media/linkedin.svg <https://ma.linkedin.com/company/reformeadministration>"},{"line":185,"text":"Nous contacter <https://idarati.ma/contact>"},{"line":186,"text":"Questions fréquentes (FAQ) <https://idarati.ma/faq>"},{"line":187,"text":"À propos <https://idarati.ma/a-propos>"},{"line":188,"text":"Accessibilité <https://idarati.ma/accessibility>"},{"line":189,"text":"Conditions générales d’utilisation <https://idarati.ma/terms-of-use>"},{"line":190,"text":"Mentions légales <https://idarati.ma/mentions-legales>"},{"line":191,"text":"[image: facebook] https://idarati.ma/assets/images/social-media/facebook.svg <https://www.facebook.com/Reformeadministration>"},{"line":192,"text":"[image: x] https://idarati.ma/assets/images/social-media/x.svg <https://x.com/ministere_tnra>"},{"line":193,"text":"[image: linkedin] https://idarati.ma/assets/images/social-media/linkedin.svg <https://ma.linkedin.com/company/reformeadministration>"},{"line":194,"text":"[image] https://idarati.ma/assets/images/header/fr.svg [image] https://idarati.ma/assets/images/header/digital_morocco.svg"},{"line":195,"text":"© 2026 Ministère de la Transition Numérique et de la Réforme de l’Administration"}],"extraction_method":"generic_complete_HTML_body_text_with_tables_links_and_media_references_honoring_original_base_href","human_review_pending":false,"coverage_notes":["All retained HTML body text, navigation, service tables, links and image references are included. Scripts, styles, document-head metadata and hidden-input values are excluded.","External linked images, videos, documents and other websites are references; their bytes and any text visible only inside them are not included in this HTML capture.","One structural HTML page is represented here; numbered lines are generated from the entire body, not selected for the task.","Relative links are resolved using the first original HTML base href; all body text, repeated sections and unrelated linked documents remain available.","Linked resources are references only unless independently retained as another corpus document."]}
```

### Retained API attempt outcome

```json
{
  "number": 12,
  "status": "processed",
  "response_id": "resp_0687607326140f6a016aeb5bd828e487d1984a2ec8cb6f45ba",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 21705,
    "output_tokens": 55,
    "total_tokens": 21760
  },
  "elapsed_seconds": 2.2495009930134984
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0687607326140f6a016aeb5bd828e487d1984a2ec8cb6f45ba",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 21705,
    "input_tokens_details": {
      "cache_write_tokens": 2516,
      "cached_tokens": 19186
    },
    "output_tokens": 55,
    "output_tokens_details": {
      "reasoning_tokens": 22
    },
    "total_tokens": 21760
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
  "id": "fc_0687607326140f6a016aeb5bd9eb3487d1889df4c20770b578",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"MA-SRC-CIRCULAR-D2794\",\"page\":6}",
  "call_id": "call_0hnlHGie8xXnmDmnIHBYx1OA",
  "name": "read_document"
}
```

## API call 13

[Full submitted request](api_calls/013.request.json) · [Retained provider response](api_calls/013.response.json)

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

Total items: 27; unchanged prefix from the preceding request: 24. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 25

Opaque reasoning/continuation item retained in the linked raw JSON; its encrypted content is not displayed or treated as an observable action.

#### Input item 26

**Model function request:**

```json
{
  "id": "fc_0687607326140f6a016aeb5bd9eb3487d1889df4c20770b578",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"MA-SRC-CIRCULAR-D2794\",\"page\":6}",
  "call_id": "call_0hnlHGie8xXnmDmnIHBYx1OA",
  "name": "read_document"
}
```

#### Input item 27

**Tool result delivered to the model** — call ID `call_0hnlHGie8xXnmDmnIHBYx1OA`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"MA-SRC-CIRCULAR-D2794","title":"دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها","url":"https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf","media_type":"application/pdf","captured_at_utc":"2026-10-25T21:51:38.680179+00:00","sha256":"8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94","publication_date":null,"effective_from":null,"effective_until":null,"page_count":14,"page_line_counts":[21,14,16,19,15,23,33,26,31,23,28,24,20,28]},"page":6,"total_lines":23,"start_line":1,"end_line":23,"next_line":null,"lines":[{"line":1,"text":"الملحق رقم 1: لائحة القرارات الإدارية الخاصة بالجماعات الترابية ومجموعاتها وهيئاتها"},{"line":2,"text":"المجال | اسم القرار"},{"line":3,"text":"الأنشطة الاقتصادية، الحرفية والصناعية"},{"line":4,"text":"1 | قرار الترخيص باستغلال مؤسسة مصنفة من الدرجة الثانية"},{"line":5,"text":"2 | التصريح باستغلال مؤسسة مصنفة من الدرجة الثالثة"},{"line":6,"text":"3 | التصريح بممارسة نشاط تجاري أو حرفي أو صناعي غير منظم - اللائحة 1-"},{"line":7,"text":"4 | قرار الإذن بممارسة نشاط تجاري أو حرفي أو صناعي غير منظم خاضع لدفتر التحملات - اللائحة 2-"},{"line":8,"text":"5 | قرار الإذن بممارسة نشاط تجاري أو حرفي أو صناعي غير منظم خاضع لبحث المنافع والمضار أو بحث المنافع والمضار ودفتر التحملات - اللائحة 3-"},{"line":9,"text":"6 | قرار الإذن بالفتح المبكر أو الإغلاق المتأخر"},{"line":10,"text":"7 | قرار إلغاء رخصة أو تصريح"},{"line":11,"text":"8 | قرار تحويل رخصة، إذن أو تصريح في اسم آخر"},{"line":12,"text":"الشبكات العمومية"},{"line":13,"text":"09 | الاشتراك في شبكة الماء الصالح للشرب والكهرباء من التوتر المنخفض"},{"line":14,"text":"10 | الاشتراك في شبكة الكهرباء من التوتر المتوسط"},{"line":15,"text":"11 | فسخ عقد الاشتراك المتعلق بالماء الصالح للشرب و/أو الكهرباء"},{"line":16,"text":"12 | تجهيز التجزئات والمجموعات العقارية بشبكة الماء الصالح للشرب والتطهير السائل والكهرباء"},{"line":17,"text":"13 | الربط بشبكة الماء الصالح للشرب والتطهير السائل للوحدات الصناعية"},{"line":18,"text":"14 | الربط الفردي بشبكة الماء الصالح للشرب والتطهير السائل والكهرباء من التوتر المنخفض"},{"line":19,"text":"15 | الربط بشبكة الكهرباء من التوتر المتوسط"},{"line":20,"text":"16 | الربط الاجتماعي بشبكة الماء الصالح للشرب والتطهير السائل والكهرباء بالنسبة للموزعين المانحين لهذه الخدمة"},{"line":21,"text":"17 | الربط الفردي بشبكة الماء الصالح للشرب والكهرباء بالنسبة للعدادات المشتركة الخاصة بالاستعمالات المنزلية، والموجودة بالمدن العتيقة أو بالأحياء غير المهيكلة أو تلك التي توجد في طور الهيكلة"},{"line":22,"text":"18 | الاستفادة من نظام فوترة العدادات المشتركة للماء والكهرباء بالمدن العتيقة والأحياء غير المهيكلة"},{"line":23,"text":"1"}],"extraction_method":"complete_readable_PDF_page_visual_transcription_human_review_pending","human_review_pending":true,"coverage_notes":["AI visual transcription of every readable original page region, not an official text edition. Human Arabic/transcription review remains pending.","Neutral lines follow complete page paragraphs, form fields and table rows; no task-specific selection or approved evidence menu. Physical wrapping, decorative elongation and whitespace are normalized.","The unchanged PDF and full-page image preserve all pixels, layout, stamps and nonlexical marks. This text interface does not claim PDF vision.","Blank form fields remain unfilled. Historical examples and forms are source content, not supplied applicant facts or observed administrative state.","الجدول ذو ثلاثة أعمدة: عمود الترقيم بلا عنوان، ثم المجال، ثم اسم القرار. قيم المجال خلايا مدمجة تشمل الصفوف 1–8 والصفوف 09–18؛ مُثلت كترويسة قبل صفوفها دون تغيير ترتيب الصفوف.","علامة قلم غير لفظية أعلى الصفحة محفوظة في الصورة."]}
```

### Retained API attempt outcome

```json
{
  "number": 13,
  "status": "processed",
  "response_id": "resp_0687607326140f6a016aeb5bda7a2087d1bab0d5b450cd0704",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 22924,
    "output_tokens": 31,
    "total_tokens": 22955
  },
  "elapsed_seconds": 2.0731361959915375
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0687607326140f6a016aeb5bda7a2087d1bab0d5b450cd0704",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 22924,
    "input_tokens_details": {
      "cache_write_tokens": 1219,
      "cached_tokens": 21702
    },
    "output_tokens": 31,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 22955
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_0687607326140f6a016aeb5bdbfe1087d195e26fc807a44a66",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"MA-SRC-CIRCULAR-D2794\",\"page\":7}",
  "call_id": "call_rMGjqFm7RhVL2TZ3Tq0cQzuf",
  "name": "read_document"
}
```

## API call 14

[Full submitted request](api_calls/014.request.json) · [Retained provider response](api_calls/014.response.json)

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

Total items: 29; unchanged prefix from the preceding request: 27. The following newly appended items are shown in their exact input order (including the preceding model output carried forward for continuity).

#### Input item 28

**Model function request:**

```json
{
  "id": "fc_0687607326140f6a016aeb5bdbfe1087d195e26fc807a44a66",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"MA-SRC-CIRCULAR-D2794\",\"page\":7}",
  "call_id": "call_rMGjqFm7RhVL2TZ3Tq0cQzuf",
  "name": "read_document"
}
```

#### Input item 29

**Tool result delivered to the model** — call ID `call_rMGjqFm7RhVL2TZ3Tq0cQzuf`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"MA-SRC-CIRCULAR-D2794","title":"دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية ومجموعاتها وهيئاتها","url":"https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf","media_type":"application/pdf","captured_at_utc":"2026-10-25T21:51:38.680179+00:00","sha256":"8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94","publication_date":null,"effective_from":null,"effective_until":null,"page_count":14,"page_line_counts":[21,14,16,19,15,23,33,26,31,23,28,24,20,28]},"page":7,"total_lines":33,"start_line":1,"end_line":33,"next_line":null,"lines":[{"line":1,"text":"الوقاية وحفظ الصحة"},{"line":2,"text":"19 | شهادة معاينة الوفاة"},{"line":3,"text":"20 | رخصة دفن جثة متوفاة داخل المنزل أو بإحدى المؤسسات الصحية"},{"line":4,"text":"21 | رخصة دفن جثة منقولة من خارج الوطن"},{"line":5,"text":"22 | رخصة نقل الجثة من جماعة إلى أخرى داخل نفس العمالة أو الإقليم"},{"line":6,"text":"23 | رخصة نقل الجثة من عمالة أو إقليم إلى آخر"},{"line":7,"text":"24 | رخصة نقل الجثة خارج التراب الوطني (من المغرب إلى بلد آخر)"},{"line":8,"text":"25 | قرار استخراج الجثة / الرفات من القبر"},{"line":9,"text":"26 | شهادة إتلاف المواد غير الصالحة للاستهلاك"},{"line":10,"text":"27 | شهادة المطابقة للمعايير الصحية للمؤسسات السياحية قصد استكمال ملف طلب رخصة بيع الكحول"},{"line":11,"text":"28 | شهادة المطابقة للمعايير الصحية"},{"line":12,"text":"29 | البطاقة الصحية لمستخدمي المؤسسات والمقاولات في القطاع الغذائي"},{"line":13,"text":"30 | شهادة معاينة الضرر الصحي"},{"line":14,"text":"31 | شهادة صحية لوسائل النقل (باستثناء وسائل نقل المواد السريعة التلف ونقل الحيوانات الحية)"},{"line":15,"text":"32 | شهادة التعقيم أو محاربة الحشرات أو القوارض"},{"line":16,"text":"الحالة المدنية"},{"line":17,"text":"33 | الحصول على الدفتر العائلي"},{"line":18,"text":"34 | استبدال كناش التعريف والحالة المدنية بالدفتر العائلي في حالة ضياعه أو تلاشيه"},{"line":19,"text":"35 | التصريح بولادة الطفل المتخلى عنه بعد الوضع"},{"line":20,"text":"36 | تحيين الوضعية المدنية أو العائلية بالدفتر العائلي وفق ما هو مضمن بالسجلات"},{"line":21,"text":"37 | طلب الحصول على نسخة من الدفتر العائلي في حالة ضياعه أو تلاشيه"},{"line":22,"text":"38 | التصريح بالولادة في الحالات العادية"},{"line":23,"text":"39 | التصريح بولادة الطفل مجهول الأب"},{"line":24,"text":"40 | إدخال أو إصلاح الأسماء الشخصية والعائلية بالأحرف اللاتينية والبيانات الأخرى"},{"line":25,"text":"41 | طلب تغيير الإسم الشخصي ذي الطابع الأجنبي الذي يحمله مغربي"},{"line":26,"text":"42 | طلب تغيير الإسم العائلي"},{"line":27,"text":"43 | الحصول على نسخة من رسم الولادة (إما كاملة أو موجزة)"},{"line":28,"text":"44 | الحصول على البطاقة الشخصية للحالة المدنية"},{"line":29,"text":"45 | نقل ولادة المغاربة المولودين بالخارج والمسجلين بسجلات الحالة المدنية الأجنبي"},{"line":30,"text":"46 | نقل ولادة الأشخاص المسندة لهم الجنسية المغربية عن طريق رابطة البنوة من جهة الأم والمسجلين بسجلات الحالة المدنية الأجنبية"},{"line":31,"text":"47 | نقل تسجيل الأشخاص المسندة إليهم الجنسية المغربية عن طريق رابطة البنوة من جهة الأم (الأشخاص المسجلون بسجلات الحالة المدنية المغربية للأجانب بمقتضى ظهير 4 شتنبر 1915)"},{"line":32,"text":"48 | نقل تسجيل الأشخاص المسندة إليهم الجنسية المغربية عن طريق رابطة البنوة من جهة الأم (الأشخاص المسجلون بسجلات الحالة المدنية المغربية المحدثة بمقتضى القانون رقم 37.99 المتعلق بالحالة المدنية)"},{"line":33,"text":"2"}],"extraction_method":"complete_readable_PDF_page_visual_transcription_human_review_pending","human_review_pending":true,"coverage_notes":["AI visual transcription of every readable original page region, not an official text edition. Human Arabic/transcription review remains pending.","Neutral lines follow complete page paragraphs, form fields and table rows; no task-specific selection or approved evidence menu. Physical wrapping, decorative elongation and whitespace are normalized.","The unchanged PDF and full-page image preserve all pixels, layout, stamps and nonlexical marks. This text interface does not claim PDF vision.","Blank form fields remain unfilled. Historical examples and forms are source content, not supplied applicant facts or observed administrative state.","استمرار جدول الملحق 1 بلا تكرار ترويسة الأعمدة. قيم المجال خلايا مدمجة تشمل الصفوف 19–32 والصفوف 33–48؛ مُثلت كترويسة قبل صفوفها.","الصف 45 ينتهي في الأصل بلفظة «الأجنبي» كما نُسخت، دون تصحيح تحريري."]}
```

### Retained API attempt outcome

```json
{
  "number": 14,
  "status": "processed",
  "response_id": "resp_0687607326140f6a016aeb5bdcad3c87d1ad011eb2df6aa7ef",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 24310,
    "output_tokens": 3133,
    "total_tokens": 27443
  },
  "elapsed_seconds": 60.207549650003784
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_0687607326140f6a016aeb5bdcad3c87d1ad011eb2df6aa7ef",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 24310,
    "input_tokens_details": {
      "cache_write_tokens": 1386,
      "cached_tokens": 22921
    },
    "output_tokens": 3133,
    "output_tokens_details": {
      "reasoning_tokens": 63
    },
    "total_tokens": 27443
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
  "id": "msg_0687607326140f6a016aeb5be0715487d19d9430f7ca4a0e71",
  "type": "message",
  "status": "completed",
  "content": [
    {
      "type": "output_text",
      "annotations": [],
      "logprobs": [],
      "text": "# مذكرة مقارنة: أثر سكوت الجماعة عن الطلبات الثلاثة في المغرب\n\n## 1. الخلاصة: نشر الخدمة لا يعني أن السكوت موافقة\n\n**لا يكفي إدراج الخدمة ضمن القرارات الإدارية المنشورة في بوابة «إدارتي» للقول إن عدم الرد عليها موافقة.** فالدورية تميز بين جرد ونشر 146 قراراً إدارياً، وبين تحديد القرارات المشمولة بالسكوت المعتبر موافقة بنص تنظيمي خاص. والمرسوم رقم **2.22.141** يربط هذا الأثر حصراً بالقرارات الواردة في ملحقه رقم 1، وبعد انقضاء الآجال المحددة لتسليمها. [MA-SRC-CIRCULAR-D2794#p2:L2-L2] [MA-SRC-CIRCULAR-D2794#p2:L10-L10] [MA-SRC-DECREE-2-22-141#p1:L14-L15]\n\nإذن يجب التمييز بين **نشر المسطرة لإعلام المرتفق بقواعدها**، و**إدراج القرار في اللائحة التنظيمية التي يرتب السكوت بشأنها أثر الموافقة**. وتؤكد الصفحة المعلوماتية للبوابة هذا التقييد بلائحة تحدد تنظيمياً. [MA-SRC-IDARATI-INFO#p1:L55-L61] [MA-SRC-IDARATI-INFO#p1:L77-L83]\n\n## 2. المقارنة بين الطلبات\n\n| الطلب | موقعه في الوثائق | أثر عدم الرد، ضمن حدود النصوص المتاحة |\n|---|---|---|\n| **رخصة البناء** | مدرجة صراحة بالرقم 3 في الملحق رقم 1 للمرسوم 2.22.141. | السكوت بعد انقضاء أجل التسليم المطبق يدخل في نظام الموافقة، مع اتباع مسطرة الحصول على القرار ثم الإشهاد عند عدم تسليمه. |\n| **رخصة السكن/شهادة المطابقة** | مدرجة صراحة بالرقم 7 في الملحق نفسه. | لها، من حيث مبدأ السكوت ومسار الإشهاد، الحكم نفسه؛ ولا يثبت بذلك أن أجلها مطابق لأجل رخصة البناء. |\n| **نسخة كاملة أو موجزة من رسم الولادة** | مدرجة بالرقم 43 ضمن لائحة القرارات الإدارية الملحقة بالدورية، لكنها **غير واردة في لائحة السكوت المعتبر موافقة** بالمرسوم المتاح. | لا سند في هذه اللائحة لاعتبار السكوت موافقة أو لاستبدال النسخة بإشهاد بالسكوت؛ والمسار الذي تسنده الدورية للقرارات غير المشمولة هو الطعن الإداري. |\n\nسند إدراج الرخصتين وحدود اللائحة: [MA-SRC-DECREE-2-22-141#p2:L21-L32]. وسند نشر خدمة نسخة رسم الولادة: [MA-SRC-CIRCULAR-D2794#p7:L25-L28]. وسند مسار الطعن لغير المشمولين: [MA-SRC-CIRCULAR-D2794#p2:L5-L5].\n\nهذه النتيجة تخص **المرسوم والوثائق المتاحة**؛ ولا تعني الجزم بعدم وجود تعديل لاحق أو نص خاص غير موجود في المجموعة.\n\n## 3. المسار الأول: الإشهاد بالسكوت المعتبر موافقة\n\nبالنسبة إلى القرار المشمول باللائحة، تعرض الدورية المسار الآتي:\n\n1. **انقضاء الأجل المحدد لتسليم القرار دون تسلمه.** عندئذ يتقدم المرتفق بطلب إلى **رئيس الجماعة الترابية أو المجموعة أو الهيئة المعنية**، ليتسلم قراراً إدارياً يفيد أن السكوت بمثابة موافقة.\n2. **مهلة الرئيس: 7 أيام من تقديم هذا الطلب.** وهذه مهلة لاحقة للطلب المذكور، وليست أجل معالجة طلب الرخصة الأصلي. [MA-SRC-CIRCULAR-D2794#p2:L3-L3]\n3. **إن لم يتسلم المرتفق القرار بعد الأيام السبعة**، يلجأ إلى **والي الجهة أو عامل العمالة أو الإقليم، حسب الحالة**، طالباً الإشهاد بالسكوت.\n4. **مهلة الإشهاد: لا تتجاوز 10 أيام من توصل الوالي أو العامل بطلب المرتفق**، بعد مراسلة الرئيس المعني لطلب توضيحات كتابية عن أسباب الامتناع عن تسليم القرار. [MA-SRC-CIRCULAR-D2794#p2:L4-L4]\n\nويؤكد نموذج الإشهاد الملحق بالمرسوم هذا التسلسل: طلب سابق لدى رئيس المجلس، واستنفاد مسطرة الفقرة الثانية من المادة 19، ثم مراسلة الوالي أو العامل للرئيس بشأن أسباب الامتناع. والإشهاد يصدر عن **الوالي أو العامل**، لا بمجرد تعبئة المرتفق للنموذج. [MA-SRC-DECREE-2-22-141#p3:L9-L17]\n\nوإذا كان السكوت مرتبطاً بتدخل مصالح لاممركزة للدولة أو مؤسسات عمومية أو لجان تقنية متعددة المتدخلين، يسند المرسوم إلى الوالي أو العامل تفعيل صلاحياته القانونية، ويحيل خصوصاً إلى المادة 55 من ضابط البناء العام. ولا يمنح هذا المقتضى، في النص المتاح، مهلة إضافية رقمية محددة. [MA-SRC-DECREE-2-22-141#p1:L20-L21]\n\n**حدود هذا المسار:** لا تحدد المقاطع المتاحة مهلة قصوى مستقلة لتقديم طلب الإشهاد إلى الوالي أو العامل بعد انتهاء الأيام السبعة؛ لذلك لا يصح نقل مهلة الثلاثين يوماً الخاصة بالطعن إلى هذا المسار دون سند إضافي.\n\n## 4. المسار الثاني: الطعن الإداري عندما لا يكون السكوت موافقة\n\nبالنسبة إلى القرارات غير المشمولة — ومنها نسخة رسم الولادة وفق اللائحة المتاحة — تبين الدورية ما يلي:\n\n1. **سبب الطعن:** سكوت الإدارة بعد انقضاء أجل التسليم، أو تلقي رد سلبي.\n2. **جهة الطعن الأولى:** رئيس الجماعة الترابية أو مجموعة الجماعات أو هيئة الجماعة الترابية المكلفة بتسليم القرار.\n3. **أجل تقديم الطعن:** في مدة لا تتجاوز **30 يوماً** من انقضاء أجل تسليم القرار، أو من تاريخ تلقي الرد السلبي.\n4. **أجل رد الرئيس:** **15 يوماً كحد أقصى**.\n5. **عند عدم الرد خلال هذه المدة:** يجوز إحالة الأمر إلى **والي الجهة أو عامل العمالة أو الإقليم**؛ فيراسل الرئيس المعني لدعوته إلى البت في موضوع الطعن داخل أجل لا يتجاوز **10 أيام ابتداءً من تاريخ التوصل بطلب الطعن**، بحسب صياغة الدورية. [MA-SRC-CIRCULAR-D2794#p2:L5-L5]\n\n**الفرق الجوهري:** تدخل الوالي أو العامل هنا يرمي إلى دعوة الرئيس للبت في الطعن؛ وليس إصدار إشهاد بأن السكوت موافقة، ولا يضمن قبول الطلب موضوعياً. كما لا توضح الوثائق المتاحة مساراً إضافياً مفصلاً عند استمرار الامتناع، أو مهلة مستقلة لإحالة الأمر بعد الأيام الخمسة عشر، أو آجال وإجراءات الطعن القضائي؛ فلا يمكن استكمال هذه التفاصيل بالتخمين.\n\nوينص المرسوم على توجيه المرتفقين عبر «إدارتي» إلى منصات خاصة لإيداع طلبات الإشهاد وتتبعها وتسلمه، وكذلك تقديم الطعن الإداري وتتبعه؛ لكنه يحيل تحديد لائحة المنصات وكيفيات استعمالها وتدبيرها إلى قرار لوزير الداخلية. لذلك لا يثبت النص وحده أن جميع هذه العمليات متاحة فعلياً الآن على منصة بعينها. [MA-SRC-DECREE-2-22-141#p1:L29-L30] [MA-SRC-DECREE-2-22-141#p2:L4-L11]\n\n## 5. وصل الإيداع ونموذج الإشهاد: وظيفتان مختلفتان\n\n### أ. وصل إيداع الطلب: إثبات الإيداع وضبط المعالجة والآجال\n\nتلزم الدورية الإدارة بتسليم وصل للطلبات المتعلقة بالقرارات التي **لا تسلم على الفور**. ويعتد بتاريخه لتحديد احترام آجال التسليم، وعند الاقتضاء لتطبيق السكوت المعتبر موافقة أو لتقديم الطعون. **فهو ليس، بذاته، ترخيصاً أو إشهاداً بالموافقة.** [MA-SRC-CIRCULAR-D2794#p2:L1-L1]\n\nويبين نموذج الوصل:\n- تاريخ الإيداع ورقم تسجيل الملف؛\n- الوثائق المودعة والناقصة، وحالة «ملف مودع» أو «ملف في طور الإيداع»؛\n- استكمال بعض الوثائق داخل أجل لا يتجاوز **30 يوماً**؛\n- أجل الرد وتاريخ التسليم، مع التنبيه إلى أنهما يحددان **بعد استكمال إيداع الملف**؛\n- ما إذا كان القرار مشمولاً بالسكوت المعتبر موافقة، والجهات التي يمكن الرجوع إليها. [MA-SRC-CIRCULAR-D2794#p14:L9-L28]\n\nوعليه، لا يجوز افتراض أن كل وصل يثبت اكتمال الملف أو أن مجرد استلام ملف ناقص يبدأ حتماً الأجل نفسه. كما أن خانة «نعم/لا» في الوصل تسجل النظام المطبق، ولا تنشئ وحدها شمول خدمة غير واردة في اللائحة التنظيمية.\n\n### ب. نموذج الإشهاد: قالب لوثيقة تصدرها السلطة بعد استنفاد المسطرة\n\nالملحق رقم 2 للمرسوم **نموذج رسمي غير معبأ**؛ ليس في ذاته إشهاداً صادراً لفائدة أي شخص. وبعد إصداره من الوالي أو العامل، تكون وظيفة الإشهاد الإدلاء به لدى الإدارات المعنية، وكذلك الحصول بموجبه على القرارات أو التراخيص المتعلقة بالقرار موضوعه. [MA-SRC-DECREE-2-22-141#p3:L9-L17]\n\nإذن: **الوصل يوثق الطلب ومساره؛ والإشهاد يوثق السكوت المعتبر موافقة بعد تحقق شروطه واستنفاد مسطرته.**\n\n## 6. أثر ذلك على الرسوم\n\nينص المرسوم صراحة على أن الحصول على الإشهاد **لا يعفي من الرسوم أو الأتاوى أو الأجور عن الخدمات المقدمة المرتبطة بالقرار الإداري** والمفروضة بالنصوص الجاري بها العمل، وأن مستحقات الجماعات تستخلص وفق تلك النصوص. لذلك لا تصبح رخصة البناء أو رخصة السكن/شهادة المطابقة مجانية بسبب السكوت أو الإشهاد. [MA-SRC-DECREE-2-22-141#p1:L18-L19]\n\nوفي المقابل، لا يثبت نموذج الوصل أداء الرسوم أو الإعفاء منها، ولا تتضمن الوثائق المتاحة تعريفة تسمح بتحديد مبالغ الطلبات الثلاثة أو تقرير مجانية نسخة رسم الولادة. ولا ينبغي فهم المادة المذكورة على أنها تفرض بذاتها رسماً مستقلاً على الإشهاد؛ فهي تتناول المستحقات المرتبطة بالقرار موضوعه.\n\n## 7. حدود حسم الآجال والتطبيق الحالي\n\n- **الآجال العامة ليست آجالاً فردية مثبتة لكل خدمة.** تذكر الدورية سقف **30 يوماً للقرارات المتعلقة بإنجاز مشاريع الاستثمار** و**60 يوماً لباقي القرارات**، مع إمكان تمديد الأجل مرة واحدة لإنجاز خبرة تقنية أو بحث عمومي وفق ضوابط القانون. ولا يكفي ذلك لتقرير أن كل رخصة بناء أجلها 30 يوماً أو أن نسخة رسم الولادة أجلها 60 يوماً. [MA-SRC-CIRCULAR-D2794#p1:L17-L17]\n- **تفاصيل الآجال تحتاج النصوص والبطاقات المختصة.** يحيل المرسوم إلى قرار لوزير الداخلية لتحديد الآجال القصوى ولائحة القرارات المعنية بالتمديد، وإلى قرارات مشتركة لتحديد مدد تدخل الإدارات الأخرى. وهذه القرارات وبطاقات الخدمات التفصيلية ليست ضمن النصوص المحتفظ بها؛ فلا يمكن حساب تاريخ تحقق السكوت أو انتهاء الطعن لملف محدد. [MA-SRC-DECREE-2-22-141#p1:L22-L28]\n- **يجب قراءة الوثائق زمنياً.** الدورية مؤرخة في **21 أبريل 2021**، ولذلك تتحدث عن نص تنظيمي سيصدر لاحقاً؛ أما المرسوم فصادر في **8 ماي 2023**، ومنشور في الجريدة الرسمية عدد 7194 بتاريخ **11 ماي 2023**. فلا يصح الاستناد إلى العبارة المستقبلية في الدورية لنفي وجود اللائحة اللاحقة. [MA-SRC-CIRCULAR-D2794#p1:L5-L6] [MA-SRC-CIRCULAR-D2794#p2:L2-L2] [MA-SRC-DECREE-2-22-141#p1:L1-L5]\n- **إثبات النشر لا يساوي التحقق من جميع أحكام السريان اليوم.** المجموعة نسخ محفوظة وليست تحققاً آنياً من التشريع؛ وتاريخ التقاطها ليس تاريخ نفاذ. كما أن الصفحة تعرض روابط لمراسيم أخرى، لكن الإحالة إليها لا توفر نصوصها الكاملة للتحليل. ولا تكفي المجموعة للجزم بعدم وجود تعديل أو نسخ لاحق، أو بتوافر جميع قرارات التنفيذ حالياً. [MA-SRC-IDARATI-INFO#p1:L160-L177]\n\n**النتيجة:** وفق الوثائق المتاحة، رخصة البناء ورخصة السكن/شهادة المطابقة مشمولتان بلائحة السكوت المعتبر موافقة، بخلاف نسخة رسم الولادة. لكن الانتقال من هذه القاعدة العامة إلى أثر فعلي يقتضي تحديد الأجل المطبق، والتحقق من اكتمال الإيداع وأي تمديد مشروع، ثم اتباع مسار الإشهاد أو الطعن المناسب؛ ولا يغني نشر الخدمة أو حمل وصل الإيداع عن ذلك."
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
    "tool_calls": 13,
    "agent_steps": 14,
    "user_turns": 0,
    "input_tokens": 178171,
    "output_tokens": 3563,
    "total_tokens": 181734,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 14,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 178171,
      "output_tokens": 3563,
      "total_tokens": 181734
    }
  },
  "input_files_unchanged_during_run": true
}
```

The private run record may contain tool results generated after the last API request. They are not shown here as model-observed unless they appear in a retained request. Consult the run's pending evaluation and saved artifacts separately; this walkthrough assigns no grade.
