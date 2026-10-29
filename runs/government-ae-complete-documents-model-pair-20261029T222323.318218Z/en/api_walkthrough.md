# Exact API walkthrough — GOV-GI-AE-001-ar — tools-en

Generated from retained request/response files; no inference or task execution was rerun. This describes observable inputs and outputs, not private internal reasoning or a human correctness grade.

Task revision: `2.0`. Requested model: `gpt-6-astra`. Retained API attempts: **6**. Run classification: `model_agent`.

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
  "max_output_tokens": 4096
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
    "description": "Read any sequential line span from any page of a retained document. Every represented line is available, including covers, other procedures, tables and form labels. Omitted page/start_line mean 1 and omitted max_lines means 80; at most 120 lines per call. Continue with next_line or select another page. Text is the frozen extraction of the original resource; extraction labels preserve uncertainty. No answer-specific passages are selected.\n\nOperation effect: read\n\nResult schema (JSON Schema):\n{\"type\":\"object\",\"properties\":{\"document\":{\"type\":\"object\",\"properties\":{\"document_id\":{\"type\":\"string\",\"description\":\"Stable retained-document identifier.\"},\"title\":{\"type\":\"string\",\"description\":\"Title recorded with the retained document.\"},\"url\":{\"type\":\"string\",\"description\":\"Official resource URL; returning it does not make a live request.\"},\"media_type\":{\"type\":\"string\",\"description\":\"Original resource media type.\"},\"captured_at_utc\":{\"type\":\"string\",\"description\":\"UTC timestamp when this copy was captured, not an effective date.\"},\"sha256\":{\"type\":\"string\",\"description\":\"SHA-256 digest of the original retained bytes.\"},\"publication_date\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced publication date, or null when unknown.\"},\"effective_from\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced start of applicability, or null when unknown.\"},\"effective_until\":{\"type\":[\"string\",\"null\"],\"description\":\"Evidenced end of applicability, or null when unknown.\"},\"page_count\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"Number of original PDF pages; a full HTML body is one page.\"},\"page_line_counts\":{\"type\":\"array\",\"items\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total addressable lines on this page.\"},\"minItems\":1,\"description\":\"Line counts in page order, starting with page 1.\"}},\"required\":[\"document_id\",\"title\",\"url\",\"media_type\",\"captured_at_utc\",\"sha256\",\"publication_date\",\"effective_from\",\"effective_until\",\"page_count\",\"page_line_counts\"],\"additionalProperties\":false,\"description\":\"Document identity, provenance and complete-text pagination.\"},\"page\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"One-based page address.\"},\"total_lines\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Total available lines on this page.\"},\"start_line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"First requested or matching line.\"},\"end_line\":{\"type\":\"integer\",\"minimum\":0,\"description\":\"Last returned line; 0 for an empty page.\"},\"next_line\":{\"type\":[\"integer\",\"null\"],\"minimum\":1,\"description\":\"Next unread line after this span, or null at page end.\"},\"lines\":{\"type\":\"array\",\"items\":{\"type\":\"object\",\"properties\":{\"line\":{\"type\":\"integer\",\"minimum\":1,\"description\":\"One-based address within this page.\"},\"text\":{\"type\":\"string\",\"description\":\"Unchanged text at this line address.\"}},\"required\":[\"line\",\"text\"],\"additionalProperties\":false,\"description\":\"One line from the complete retained representation.\"},\"minItems\":0,\"maxItems\":120,\"description\":\"Sequential source lines with exhaustive addresses, not curator-selected passages.\"},\"extraction_method\":{\"type\":\"string\",\"description\":\"How this full page was converted to text.\"},\"coverage_notes\":{\"type\":\"array\",\"items\":{\"type\":\"string\",\"description\":\"Extraction limitation recorded for this page, not original source text.\"},\"description\":\"Extraction limitations outside citable source lines; empty when none are recorded.\"},\"human_review_pending\":{\"type\":\"boolean\",\"description\":\"Whether independent human review of this page extraction remains pending.\"}},\"required\":[\"document\",\"page\",\"total_lines\",\"start_line\",\"end_line\",\"next_line\",\"lines\",\"extraction_method\",\"coverage_notes\",\"human_review_pending\"],\"additionalProperties\":false,\"description\":\"A full-document line span; cite any observed contiguous range as [document_id#pN:La-Lb], including a single line as La-La.\"}\n\nErrors:\n[{\"code\":\"INVALID_ARGUMENTS\",\"description\":\"Arguments must match the documented fields, types and limits; search needs a letter or digit; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"UNKNOWN_TOOL\",\"description\":\"This inquiry offers document listing, searching and reading only; no state change.\",\"commit_state\":\"not_committed\"},{\"code\":\"NOT_FOUND\",\"description\":\"No retained document, page or line range has that address; no state change.\",\"commit_state\":\"not_committed\"}]",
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
  "content": "حدود التنفيذ: استدعاءات الأدوات متتابعة، باستدعاء واحد في كل خطوة. يمكن إرسال رسائل مساعدة أو إجابة نهائية، ولا توجد جولات لردود المستخدم. الحد الأقصى 20 إجراءً، منها 12 استدعاءً للأدوات، خلال 180 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 6000 حرفاً."
}
```

#### Input item 2

**User message:**

```json
{
  "role": "user",
  "content": "أعد مقارنة بالعربية للمقيمين في الإمارات من غير مواطني دول مجلس التعاون بين تجديد بطاقة الهوية وإصدار بدل فاقد أو تالف. أريد أن تساعد المقارنة على اختيار الخدمة المناسبة من حيث صلاحية البطاقة وإمكان إنجازها عاجلاً وطريقة بدء المسار. وضّح أيضاً علاقة طلب تجديد الهوية بطلب الإقامة في أبوظبي ودبي، وما يحتاج إلى تحقق قبل العمل بهذه المعلومات. هذه مقارنة عامة، وليست طلباً لشخص بعينه."
}
```

### Retained API attempt outcome

```json
{
  "number": 1,
  "status": "processed",
  "response_id": "resp_09fc656886fa982b016ae3c7eab04487d1a549b613b6d9dcb5",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 3211,
    "output_tokens": 14,
    "total_tokens": 3225
  },
  "elapsed_seconds": 1.536692130001029
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_09fc656886fa982b016ae3c7eab04487d1a549b613b6d9dcb5",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 3211,
    "input_tokens_details": {
      "cache_write_tokens": 3208,
      "cached_tokens": 0
    },
    "output_tokens": 14,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 3225
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_09fc656886fa982b016ae3c7ebcd5887d192097178809a1eea",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_xeKd7y0U4rtShEkgv1O61zye",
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
  "max_output_tokens": 4096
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
  "id": "fc_09fc656886fa982b016ae3c7ebcd5887d192097178809a1eea",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_xeKd7y0U4rtShEkgv1O61zye",
  "name": "list_documents"
}
```

#### Input item 4

**Tool result delivered to the model** — call ID `call_xeKd7y0U4rtShEkgv1O61zye`. The block is the exact `output` string from this request.

```text
{"documents":[{"document_id":"AE-SRC-UAE-IDENTITY","title":"بطاقة الهوية الإماراتية | المنصة الرسمية لحكومة الإمارات العربية المتحدة","url":"https://u.ae/ar/information-and-services/visa-and-emirates-id/emirates-id","media_type":"text/html","captured_at_utc":"2026-10-25T21:51:30.626725+00:00","sha256":"22b855862e7492e234a294805341680fdf24d5befb68f85fde6e0da9d5a6ae17","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[188]},{"document_id":"AE-SRC-ICP-ID-REPLACEMENT","title":"إصدار بطاقة هوية بدل فاقد / بدل تالف","url":"https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5b","media_type":"text/html","captured_at_utc":"2026-10-25T21:51:30.628567+00:00","sha256":"83102e702164144ef90186669ce8604200fba5c85e8164985699dd3e0f1c8fef","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[317]},{"document_id":"AE-SRC-ICP-ID-RENEWAL","title":"تجديد بطاقة الهوية","url":"https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5d","media_type":"text/html","captured_at_utc":"2026-10-25T21:51:30.629073+00:00","sha256":"93c5d607c538e1c31b69efba4377a3cc9219230c4312950c8f9b1931ff8609ef","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[361]}]}
```

### Retained API attempt outcome

```json
{
  "number": 2,
  "status": "processed",
  "response_id": "resp_09fc656886fa982b016ae3c7ec39c087d187b05d2cdd6bb9ca",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 3702,
    "output_tokens": 31,
    "total_tokens": 3733
  },
  "elapsed_seconds": 1.5436997640063055
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_09fc656886fa982b016ae3c7ec39c087d187b05d2cdd6bb9ca",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 3702,
    "input_tokens_details": {
      "cache_write_tokens": 491,
      "cached_tokens": 3208
    },
    "output_tokens": 31,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 3733
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_09fc656886fa982b016ae3c7ed143087d1a5b110220fb6f2d2",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"AE-SRC-UAE-IDENTITY\",\"max_lines\":120}",
  "call_id": "call_qqvSNuwVLnDpD3XOEa0dLaq1",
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
  "max_output_tokens": 4096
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
  "id": "fc_09fc656886fa982b016ae3c7ed143087d1a5b110220fb6f2d2",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"AE-SRC-UAE-IDENTITY\",\"max_lines\":120}",
  "call_id": "call_qqvSNuwVLnDpD3XOEa0dLaq1",
  "name": "read_document"
}
```

#### Input item 6

**Tool result delivered to the model** — call ID `call_qqvSNuwVLnDpD3XOEa0dLaq1`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"AE-SRC-UAE-IDENTITY","title":"بطاقة الهوية الإماراتية | المنصة الرسمية لحكومة الإمارات العربية المتحدة","url":"https://u.ae/ar/information-and-services/visa-and-emirates-id/emirates-id","media_type":"text/html","captured_at_utc":"2026-10-25T21:51:30.626725+00:00","sha256":"22b855862e7492e234a294805341680fdf24d5befb68f85fde6e0da9d5a6ae17","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[188]},"page":1,"total_lines":188,"start_line":1,"end_line":120,"next_line":121,"lines":[{"line":1,"text":"[image: loader] https://u.ae/image/loader.gif"},{"line":2,"text":"[image: home_logo.svg] https://assets.u.ae/api/public/content/26041d41d29a465784cd8a5eee10f3a5?v=6ffcae4f <https://u.ae/ar/>"},{"line":3,"text":"English <https://u.ae/en/information-and-services/visa-and-emirates-id/emirates-id>"},{"line":4,"text":"[image: Google Translate] https://u.ae/image/icons/google-logo.svg Google Translate"},{"line":5,"text":"[image: Close] https://u.ae/image/icons/XCircle-grey.svg"},{"line":6,"text":"[image: Information] https://u.ae/image/icons/Info.svg"},{"line":7,"text":"Disclaimer: You are using Google Translate. The UAE mGovernment is not responsible for the accuracy of information in the translated language."},{"line":8,"text":"Powered by Google"},{"line":9,"text":"< javascript:void(0)> <https://u.ae/ar/Help> [image: UAE PASS Logo] https://u.ae/image/uae-pass-ar.svg"},{"line":10,"text":"<https://id.uaepass.ae/idshub/authorize?redirect_uri=https://u.ae/Authentication/uae-pass-authentication&client_id=tra_gov_web_prod&response_type=code&state=/ar/information-and-services/visa-and-emirates-id/emirates-id&scope=urn:uae:digitalid:profile:general&acr_values=urn:safelayer:tws:policies:authentication:level:low&ui_locales=ar>"},{"line":11,"text":"[image: U.Ask] https://u.ae/image/icons/mobile-icons/u-ask.svg <https://ask.u.ae/ar/uask> [image: Search] https://u.ae/image/icons/mobile-icons/search.svg"},{"line":12,"text":"<https://u.ae/ar/search-result> [image: UAE PASS Logo] https://u.ae/image/uae-pass-ar.svg"},{"line":13,"text":"<https://id.uaepass.ae/idshub/authorize?redirect_uri=https://u.ae/Authentication/uae-pass-authentication&client_id=tra_gov_web_prod&response_type=code&state=/ar/information-and-services/visa-and-emirates-id/emirates-id&scope=urn:uae:digitalid:profile:general&acr_values=urn:safelayer:tws:policies:authentication:level:low&ui_locales=ar>"},{"line":14,"text":"[image: Menu icon] https://u.ae/image/icons/mobile-icons/menu.svg"},{"line":15,"text":"[image: logo] https://u.ae/image/logo.svg <https://u.ae/ar/>"},{"line":16,"text":"[image: Close] https://u.ae/image/icons/XCircle-grey.svg"},{"line":17,"text":"الرئيسة <https://u.ae/ar/> الخدمات <https://u.ae/ar/Services-Directory> الحياة في دولة الإمارات <https://u.ae/ar/information-and-services> عن دولة الإمارات"},{"line":18,"text":"<https://u.ae/ar/about-the-uae> الإعلام <https://u.ae/ar/Media> عام الأسرة <https://u.ae/ar/Year-of-family> [image: UAE PASS Logo] https://u.ae/image/uae-pass-ar.svg"},{"line":19,"text":"<https://id.uaepass.ae/idshub/authorize?redirect_uri=https://u.ae/Authentication/uae-pass-authentication&client_id=tra_gov_web_prod&response_type=code&state=/ar/information-and-services/visa-and-emirates-id/emirates-id&scope=urn:uae:digitalid:profile:general&acr_values=urn:safelayer:tws:policies:authentication:level:low&ui_locales=ar>"},{"line":20,"text":"English <https://u.ae/en/information-and-services/visa-and-emirates-id/emirates-id>"},{"line":21,"text":"[image: Google Translate] https://u.ae/image/icons/google-logo.svg Google Translate"},{"line":22,"text":"[image: Close] https://u.ae/image/icons/XCircle-grey.svg"},{"line":23,"text":"<javascript:void(0)> <https://u.ae/ar/Help>"},{"line":24,"text":"الرئيسة <https://u.ae/ar/> الخدمات <https://u.ae/ar/Services-Directory> الحياة في دولة الإمارات <https://u.ae/ar/information-and-services> عن دولة الإمارات"},{"line":25,"text":"<https://u.ae/ar/about-the-uae> الإعلام <https://u.ae/ar/Media> عام الأسرة <https://u.ae/ar/Year-of-family>"},{"line":26,"text":"[image: Search icon] https://u.ae/image/icons/MagnifyingGlass.svg"},{"line":27,"text":"Search site بحث..."},{"line":28,"text":"[image: Close search] https://u.ae/image/icons/XCircle-fill.svg"},{"line":29,"text":"نتائج البحث"},{"line":30,"text":"[image: Close search results] https://u.ae/image/icons/XCircle-grey.svg"},{"line":31,"text":"عرض كل النتائج <javascript:void(0)>"},{"line":32,"text":"الحياة في دولة الإمارات <https://u.ae/ar/information-and-services>"},{"line":33,"text":"التأشيرات وبطاقة الهوية <https://u.ae/ar/information-and-services/visa-and-emirates-id>"},{"line":34,"text":"بطاقة الهوية الإماراتية"},{"line":35,"text":"بطاقة الهوية الإماراتية"},{"line":36,"text":"اطلع على كيفية الحصول على بطاقة الهوية من دولة الإمارات، وتجديدها أو إلغائها."},{"line":37,"text":"U.Ask <https://ask.u.ae/ar/uask>"},{"line":38,"text":"<option value=\"related-eservices\">الخدمات الإلكترونية ذات الصلة</option>"},{"line":39,"text":"<option value=\"what-is-emirates-id\">ما هي بطاقة الهوية الإماراتية؟</option>"},{"line":40,"text":"<option value=\"id-card-features\">خصائص بطاقة الهوية</option>"},{"line":41,"text":"<option value=\"getting-emirates-id\">استخراج بطاقة الهوية لأول مرة</option>"},{"line":42,"text":"<option value=\"emirates-id-within--hours\">احصل على بطاقة الهوية خلال 24 ساعة</option>"},{"line":43,"text":"<option value=\"renewing-emirates-id-\">تجديد بطاقة الهوية الإماراتية </option>"},{"line":44,"text":"<option value=\"replacing-a-lost-or-damaged-emirates-id-card\">احصل على بدل فاقد أو تالف لبطاقة الهوية الإماراتية</option>"},{"line":45,"text":"<option value=\"updating-details-on-emirates-id\">تحديث وتعديل بيانات بطاقة الهوية</option>"},{"line":46,"text":"<option value=\"cancelling-emirates-id-\">إلغاء بطاقة الهوية </option>"},{"line":47,"text":"الخدمات الإلكترونية ذات الصلة"},{"line":48,"text":"تقديم طلب للحصول على بطاقة هوية جديدة <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5a>"},{"line":49,"text":"تجديد بطاقة هوية <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5d>"},{"line":50,"text":"إصدار بطاقة هوية بدل فاقد أو تالف <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5b>"},{"line":51,"text":"تحديث البيانات <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5c>"},{"line":52,"text":"ما هي بطاقة الهوية الإماراتية؟"},{"line":53,"text":"يعتبر الحصول على بطاقة الهوية الإماراتية <https://icp.gov.ae/service/apply-for-a-new-id-card-2/> إلزامياً لكافة سكان دولة الإمارات بما في ذلك المواطنين الإماراتيين، ومواطني دول"},{"line":54,"text":"مجلس التعاون الخليجي، والوافدين المقيمين في الدولة. ويُطلب من أي شخص مشمول في نطاق إحدى هذه الفئات التقدم بطلب للحصول على بطاقة الهوية من الهيئة الاتحادية للهوية والجنسية والجمارك"},{"line":55,"text":"وأمن المنافذ <https://icp.gov.ae/>، وتجديدها عند انتهاء صلاحيتها."},{"line":56,"text":"ووفقاً للهيئة، فإن من واجبات حامل بطاقة الهوية مراعاة حملها في جميع الأوقات، وأن يبرزها في حال طلبت منه <https://icp.gov.ae/id-card-benefits/id-card-holders-duties/>طبقاً للقانون."},{"line":57,"text":"لبطاقة الهوية استخدامات متعددة تشمل:"},{"line":58,"text":"الحصول على الخدمات الحكومية في دولة الإمارات"},{"line":59,"text":"المشاركة في التصويت في انتخابات المجلس الوطني الاتحادي"},{"line":60,"text":"وثيقة سفر للمواطنين الإماراتيين المسافرين إلى دول مجلس التعاون الخليجي"},{"line":61,"text":"العبور عبر البوابات الإلكترونية (eGates) في مطارات الدولة"},{"line":62,"text":"تنويه: لا يجوز للمؤسسات أو الشركات حجز بطاقات الهوية الإماراتية الخاصة بموظفيها أو متعامليها أو زوارها، ولا يجوز رهن بطاقة الهوية أو حجزها لدى أي جهة كانت إلا بناء على قرار أو حكم"},{"line":63,"text":"قضائي صادر عن محكمة مختصة. وفي حال حجز بطاقة الهوية بطرق مخالفة للقانون، على المتضرر الرجوع للجهات القضائية."},{"line":64,"text":"اقرأ المزيد عن واجبات صاحب بطاقة الهوية <https://icp.gov.ae/id-card-benefits/id-card-holders-duties/>"},{"line":65,"text":"خصائص بطاقة الهوية"},{"line":66,"text":"تتكون التركيبة التكنولوجية للبطاقة والتي تضمن أعلى مستويات الدقة والأمان من ثلاث خصائص:"},{"line":67,"text":"البطاقة الذكية"},{"line":68,"text":"مفاتيح التوقيع الإلكتروني للتحقق من الهوية."},{"line":69,"text":"البصمات."},{"line":70,"text":"رقم الهوية"},{"line":71,"text":"تتميز بطاقة الهوية برقم تعريفي يُعرف برقم الهوية ويرتبط بحامله مدى الحياة ويمكّنه من الاستفادة من جميع الخدمات الحكومية وبعض الخدمات غير الحكومية والتجارية التي تتطلب إثبات الهوية."},{"line":72,"text":"ويتميز رقم الهوية بكونه رقماً وحيداً لا يتكرر وهو يضم 15 خانة."},{"line":73,"text":"الرقاقة الإلكترونية"},{"line":74,"text":"وهي شريحة إلكترونية داخل البطاقة تضم البيانات الشخصية لصاحبها لتتم قراءتها آليا في الاستخدامات التي تتطلب إثبات الهوية وتأكيدها. ويكون بعض هذه البيانات مشفراً بحيث لا يُسمح إلاّ"},{"line":75,"text":"للجهات ذات العلاقة بقراءتها وذلك لحماية سرية وخصوصية البيانات. ويمكن لهذه الرقاقة أن تخزن معلومات تصل إلى 144 ألف حرف."},{"line":76,"text":"تقنيات أخرى"},{"line":77,"text":"تضم بطاقة الهوية أحدث تقنيات البطاقات الذكية بما في ذلك الأحرف الدقيقة والحبر فوق البنفسجي والرسم الخطي، وتتمتع بتسع خصائص أمنية تجعل من تزييفها أمراً صعبا جدا، حيث أن هذه الخصائص"},{"line":78,"text":"تتفوق على المعايير المستخدمة حالياً في العديد من البطاقات كبطاقات الائتمان البنكية."},{"line":79,"text":"الخصائص الأمنية لبطاقة الهوية"},{"line":80,"text":"التحقق من صحة البيانات باستخدام خاصية التحقق السلبي وهي آلية تمكّن من التحقق من صحة محتويات الشريحة ومجموعة البيانات المشفرة بما يسمح بتأكيد صحة البيانات وسلامتها ويتم استخدام"},{"line":81,"text":"التوقيع الرقمي لهذا الغرض."},{"line":82,"text":"التحقق من دقّة البيانات عبر خاصية التحقق الإيجابي وهي خاصية تمنع الاستنساخ الدقيق لمحتويات الشريحة أو استبدال الشريحة الاصلية بشريحة أخرى مقلدة."},{"line":83,"text":"خاصية مراقبة قناة الاتصال وتستخدم لحماية خاصية اللاتلامسية للشريحة الذكية ومنع اختلاس أو سرقة البيانات منها أو التنصت على قناة الاتصال التي تقرأ البيانات إلكترونياً."},{"line":84,"text":"وتفرض هذه الخاصيّة التشفير على قناة الاتصال بين القارئ والبطاقة وتوفر السرية وحماية البيانات من السرقة دون علم صاحبها بذلك باستخدام مراقبة الوصول البسيط."},{"line":85,"text":"آلية حماية الخواص البيولوجية مثل البصمة الشخصية المخزنة في الشريحة من السرقة باستخدام مراقبة الوصول الموسع الذي يستخدم للتحكم في الوصول الموسع للبيانات الحساسة من أجل منع وصول غير"},{"line":86,"text":"المصرح لهم إلى البيانات الحيوية (بصمات الأصابع والصور)."},{"line":87,"text":"حماية التخزين السري (المفاتيح، أرقام التعريف الشخصي)."},{"line":88,"text":"تأمين آلية لتشفير الرسائل بين البطاقة وجهاز القارئ الإلكتروني لضمان عملية المضاهاة على البطاقة بطريقة آمنة. كما أن الشريحة محمية ضد الهندسة العكسية."},{"line":89,"text":"المصادقة المتبادلة بين البطاقة وجهاز القارئ لمنع قراءتها من قبل قارئ غير حقيقي."},{"line":90,"text":"استخراج بطاقة الهوية لأول مرة"},{"line":91,"text":"يمكن التقديم على بطاقة الهوية من خلال الهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ، عبر الخدمة الإلكترونية على موقع الهيئة"},{"line":92,"text":"<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5a>، أو من خلال مراكز الطباعة المعتمدة في الدولة. قد تحتاج إلى زيارة أحد مراكز سعادة المتعاملين"},{"line":93,"text":"<https://icp.gov.ae/customer-happiness-centers/> لتقديم بياناتك البيومترية."},{"line":94,"text":"يمكن للمتعاملين متابعة حالة الطلب <https://icp.gov.ae/> الخاص ببطاقة الهوية إلكترونياً على موقع الهيئة سواء كانت معاملة للتجديد أو الاستبدال أو إصدار بطاقة جديدة لأول مرة."},{"line":95,"text":"احصل على بطاقة الهوية خلال 24 ساعة"},{"line":96,"text":"توفرالهيئة الاتحاديّة للهويّة والجنسيّة والجمارك وأمن المنافذ خدمة عاجلة لإصدار بطاقة الهوية، وتسليمها خلال 24 ساعة كحد أقصى، وذلك مقابل تحصيل رسم الخدمة المطلوبة، بالإضافة إلى رسم"},{"line":97,"text":"الخدمة الفورية."},{"line":98,"text":"تتوفر هذه الخدمة للمواطنين والمقيمين من دولة مجلس التعاون من كافة الفئات العمرية وذلك:"},{"line":99,"text":"عند التسجيل لأول مرة"},{"line":100,"text":"تجديد البطاقات المنتهية"},{"line":101,"text":"إصدار بدل فاقد أو تالف."},{"line":102,"text":"بالنسبة للمقيمين في دولة الإمارات - عدا عن أبناء دول مجلس التعاون الخليجي - فتقتصر الخدمة العاجلة \"فوري\" على حالة استخراج بدل فاقد أو تالف عن بطاقة الهويّة فقط، ويتطلّب الحصول"},{"line":103,"text":"عليها زيارة مركز سعادة المتعاملين للهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ، وتوفير المستندات المطلوبة."},{"line":104,"text":"تجديد بطاقة الهوية الإماراتية"},{"line":105,"text":"يمكن تجديد بطاقة الهوية الإماراتية في حال انتهاء صلاحيتها أو تبقّي أقل من ستة أشهر على انتهائها. تُحتسب غرامة تأخير قدرها 20 درهماً عن كل يوم بعد مرور شهر من تاريخ انتهاء الصلاحية،"},{"line":106,"text":"وبحد أقصى 1000 درهم."},{"line":107,"text":"يتعين على من أكمل 15 عاماً استكمال إجراءات البصمات والتوقيع من خلال مراكز الخدمة التابعة للهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ، يتم تقديم الطلب من خلال رب الأسرة،"},{"line":108,"text":"أو من يفوضه قانوناً، أو الوصي."},{"line":109,"text":"يتم تجديد بطاقة الهوية عن طريق الهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ، وذلك عبر مراكز سعادة المتعاملين <https://icp.gov.ae/customer-happiness-centers/> أو نظام"},{"line":110,"text":"الخدمات الذكية (الموقع الإلكتروني <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5d> والتطبيق الذكي على منصتي آبل"},{"line":111,"text":"<https://apps.apple.com/ae/app/uaeicp/id1374301965>وغوغل <https://play.google.com/store/apps/details?id=com.echannels.moismartservices&hl=en&pli=1>)."},{"line":112,"text":"للمزيد من التفاصيل حول خدمة تجديد بطاقة الهوية الإماراتية، اطلع على بطاقة الخدمة <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5d>."},{"line":113,"text":"[iframe] https://www.youtube.com/embed/5TPjkdLdwpg"},{"line":114,"text":"احصل على بدل فاقد أو تالف لبطاقة الهوية الإماراتية"},{"line":115,"text":"في حال فقدان، أو سرقة، أو تلف بطاقة الهوية الإماراتية الخاصة بك، عليك الرجوع مباشرة إلى الهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ وطلب إصدار بدل فاقد/ أو تالف"},{"line":116,"text":"<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5b>."},{"line":117,"text":"في هذه الحالة، يجب إبلاغ الهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ بذلك خلال سبعة أيام من تاريخ الفقدان <https://icp.gov.ae/id-card-benefits/id-card-holders-duties/>."},{"line":118,"text":"تحديث وتعديل بيانات بطاقة الهوية"},{"line":119,"text":"وفقاً للهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ، على حامل بطاقة الهوية أن يخطر الإدارة المختصة بالهيئة بأي تغيير في البيانات التي تتضمنها بطاقة الهوية خلال شهر من"},{"line":120,"text":"تاريخ حدوث التغيير <https://icp.gov.ae/id-card-benefits/id-card-holders-duties/>."}],"extraction_method":"generic_complete_HTML_body_text_with_tables_links_and_media_references_with_neutral_dropdown_class_scope_markers","human_review_pending":false,"coverage_notes":["All retained HTML body text, navigation, service tables, links and image references are included. Scripts, styles, document-head metadata and hidden-input values are excluded.","External linked images, videos, documents and other websites are references; their bytes and any text visible only inside them are not included in this HTML capture.","One structural HTML page is represented here; numbered lines are generated from the entire body, not selected for the task.","Dropdown option values and original opening/closing tag/class markers preserve every matching DOM scope; these are mechanical source-structure annotations, not authored service labels or selected answer passages.","All category branches are retained, including branches hidden by the live page's selector. External scripts are not executed."]}
```

### Retained API attempt outcome

```json
{
  "number": 3,
  "status": "processed",
  "response_id": "resp_09fc656886fa982b016ae3c7edc4d487d1b3a446b872b19391",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 8351,
    "output_tokens": 38,
    "total_tokens": 8389
  },
  "elapsed_seconds": 2.2849561359907966
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_09fc656886fa982b016ae3c7edc4d487d1b3a446b872b19391",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 8351,
    "input_tokens_details": {
      "cache_write_tokens": 4649,
      "cached_tokens": 3699
    },
    "output_tokens": 38,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 8389
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_09fc656886fa982b016ae3c7ef443487d1a0f55414339f4a6f",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"AE-SRC-ICP-ID-RENEWAL\",\"start_line\":65,\"max_lines\":120}",
  "call_id": "call_vF1pYoFDSZPjqKMCZpjnEeMp",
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
  "max_output_tokens": 4096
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
  "id": "fc_09fc656886fa982b016ae3c7ef443487d1a0f55414339f4a6f",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"AE-SRC-ICP-ID-RENEWAL\",\"start_line\":65,\"max_lines\":120}",
  "call_id": "call_vF1pYoFDSZPjqKMCZpjnEeMp",
  "name": "read_document"
}
```

#### Input item 8

**Tool result delivered to the model** — call ID `call_vF1pYoFDSZPjqKMCZpjnEeMp`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"AE-SRC-ICP-ID-RENEWAL","title":"تجديد بطاقة الهوية","url":"https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5d","media_type":"text/html","captured_at_utc":"2026-10-25T21:51:30.629073+00:00","sha256":"93c5d607c538e1c31b69efba4377a3cc9219230c4312950c8f9b1931ff8609ef","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[361]},"page":1,"total_lines":361,"start_line":65,"end_line":184,"next_line":185,"lines":[{"line":65,"text":"لغات اخرى"},{"line":66,"text":"[image: Flag of Spain] https://icp.gov.ae/wp-content/uploads/2026/02/Flag_of_Spain.webp [image: Flag of Spain]"},{"line":67,"text":"data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E Spanish"},{"line":68,"text":"<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5d>"},{"line":69,"text":"[image: Flag of Germany] https://icp.gov.ae/wp-content/uploads/2026/02/Flag_of_Germany.webp [image: Flag of Germany]"},{"line":70,"text":"data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E German"},{"line":71,"text":"<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5d>"},{"line":72,"text":"[image: Flag of Portuguese] https://icp.gov.ae/wp-content/uploads/2026/02/Flag_of_Portugal_official.webp [image: Flag of Portuguese]"},{"line":73,"text":"data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E Portuguese"},{"line":74,"text":"<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5d>"},{"line":75,"text":"[image: Flag of France] https://icp.gov.ae/wp-content/uploads/2026/02/Flag_of_France.webp [image: Flag of France]"},{"line":76,"text":"data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E French"},{"line":77,"text":"<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5d>"},{"line":78,"text":"[image: Flag of Russian] https://icp.gov.ae/wp-content/uploads/2026/02/Flag_of_Russia.webp [image: Flag of Russian]"},{"line":79,"text":"data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E Russian"},{"line":80,"text":"<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5d>"},{"line":81,"text":"[image: Flag of China] https://icp.gov.ae/wp-content/uploads/2026/02/Flag_of_the_Peoples_Republic_of_China.webp [image: Flag of China]"},{"line":82,"text":"data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E Chinese"},{"line":83,"text":"<https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5d>"},{"line":84,"text":"إخلاء مسؤولية: يعتمد عرض محتوى الموقع الإلكتروني للهيئة بلغات أخرى على خدمة الترجمة الآلية المقدمة من Google، وعليه فإن الهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ لا"},{"line":85,"text":"تتحمل أي مسؤولية عن دقة المحتوى المترجم."},{"line":86,"text":"الرئيسة <https://icp.gov.ae/>"},{"line":87,"text":"الخدمات <https://icp.gov.ae/services/>"},{"line":88,"text":"دليل الخدمات التفاعلي <https://icp.gov.ae/interactive-services/>"},{"line":89,"text":"تجديد بطاقة الهوية"},{"line":90,"text":"تجديد بطاقة الهوية"},{"line":91,"text":"<javascript:;>"},{"line":92,"text":"حول هذه الخدمة"},{"line":93,"text":"خدمة تتيح تجديد بطاقة الهوية في حال انتهاء صلاحيتها أو تبقّي أقل من سنة على انتهائها لفئة المواطنين واقل من ستة أشهر على انتهائها لفئة غير المواطنين ."},{"line":94,"text":"خطوات الخدمة"},{"line":95,"text":"خطوات رقمية"},{"line":96,"text":"1 تقديم الطلب عبر القنوات المعتمدة للحصول على الخدمة."},{"line":97,"text":"تقديم الطلب عبر القنوات المعتمدة للحصول على الخدمة."},{"line":98,"text":"2 مراجعة بيانات الطلب وتحديثها عند الحاجة."},{"line":99,"text":"مراجعة بيانات الطلب وتحديثها عند الحاجة."},{"line":100,"text":"3 إرفاق المستندات المطلوبة في حال عدم توفرها من خلال الربط المؤسسي."},{"line":101,"text":"إرفاق المستندات المطلوبة في حال عدم توفرها من خلال الربط المؤسسي."},{"line":102,"text":"4 سداد الرسوم المقررة عن الخدمة."},{"line":103,"text":"سداد الرسوم المقررة عن الخدمة."},{"line":104,"text":"5 استكمال إجراء التقاط البصمات والتوقيع من خلال مراكز الخدمة عند الحاجة وبحسب متطلبات الخدمة"},{"line":105,"text":"استكمال إجراء التقاط البصمات والتوقيع من خلال مراكز الخدمة عند الحاجة وبحسب متطلبات الخدمة"},{"line":106,"text":"6 يتم استلام بطاقة الهوية الجديدة عبر شركة التوصيل المعتمدة في الخدمة العادية، ومن مراكز الهيئة في الخدمة العاجلة"},{"line":107,"text":"يتم استلام بطاقة الهوية الجديدة عبر شركة التوصيل المعتمدة في الخدمة العادية، ومن مراكز الهيئة في الخدمة العاجلة"},{"line":108,"text":"قنوات الخدمة"},{"line":109,"text":"مركز سعادة المتعاملين - خليفة - مراكز خدمة"},{"line":110,"text":"مركز سعادة المتعاملين - عجمان - مراكز خدمة"},{"line":111,"text":"مركز سعادة المتعاملين - الشارقة - مراكز خدمة"},{"line":112,"text":"مركز سعادة المتعاملين - الغزال - مراكز خدمة"},{"line":113,"text":"مركز سعادة المتعاملين - الراشدية - مراكز خدمة"},{"line":114,"text":"مركز سعادة المتعاملين - رأس الخيمة - مراكز خدمة"},{"line":115,"text":"مركز سعادة المتعاملين - البرشاء - مراكز خدمة"},{"line":116,"text":"مركز سعادة المتعاملين - الجزيرة - مراكز خدمة"},{"line":117,"text":"مركز سعادة المتعاملين - العين - مراكز خدمة"},{"line":118,"text":"مركز سعادة المتعاملين - الفجيرة - مراكز خدمة"},{"line":119,"text":"موقع الهيئة للخدمات الذكية - المواقع الالكترونية"},{"line":120,"text":"تطبيق الهيئة الذكي - التطبيقات الذكية"},{"line":121,"text":"الإدارة العامة للهوية وشؤون الأجانب - أم القيوين - مراكز خدمة"},{"line":122,"text":"إدارة الإقامة وشؤون الأجانب - الظفرة - مراكز خدمة"},{"line":123,"text":"الاعتماد على خدمات أخرى"},{"line":124,"text":"إصدار بطاقة هوية جديدة"},{"line":125,"text":"إصدار تصريح إقامة"},{"line":126,"text":"تجديد تصاريح الإقامة"},{"line":127,"text":"يرجى اختيار الفئة المناسبة لك من القائمة أدناه لعرض الشروط والأحكام، الرسوم، بالإضافة إلى قائمة المستندات المطلوبة."},{"line":128,"text":"<option value=\"UAECitizen\"> المواطن</option>"},{"line":129,"text":"<option value=\"Resident\"> المقيم</option>"},{"line":130,"text":"<option value=\"GCCCitizen\"> مواطنو دول مجلس التعاون الخليجي</option>"},{"line":131,"text":"الأحكام والشروط"},{"line":132,"text":"<div class=\"info-table terms-info UAECitizen \">"},{"line":133,"text":"يشترط لتجديد بطاقة الهوية أن يكون جواز السفر ساري المفعول لمدة لا تقل عن 3 أشهر. وفي حال كانت بطاقة الهوية وجواز السفر كلاهما مستحقين للتجديد، يتم استخدام خدمة تجديد الهوية والجواز"},{"line":134,"text":"يتعين على من أكمل 15 عامًا استكمال إجراءات البصمات والتوقيع من خلال مراكز الخدمة التابعة للهيئة"},{"line":135,"text":"يشترط إرفاق صورة شخصية حديثة عند تقديم الطلب، وألا تكون مطابقة للصورة الحالية المطبوعة على بطاقة الهوية الإماراتية."},{"line":136,"text":"استكمال الإجراءات المطلوبة لاستيفاء الطلب (في حال إرجاع الطلب للتعديل)."},{"line":137,"text":"يُلغى الطلب في حال عدم استكمال الإجراءات أو عدم إجراء التعديلات المطلوبة على الطلبات المرجعة للتعديل خلال المدة المحددة"},{"line":138,"text":"يتم تقديم الطلب من خلال رب الأسرة، أو من يفوضه قانونًا، أو الوصي، أو من صاحب العلاقة في حال بلوغه السن القانوني"},{"line":139,"text":"في حال رغبة المتعامل بالتقدّم على الخدمة العاجلة، يتعيّن عليه زيارة مركز الخدمة التابع للهيئة مباشرة لبدء الإجراءات من خلال موظف الخدمة"},{"line":140,"text":"</div>"},{"line":141,"text":"<div class=\"info-table terms-info GCCCitizen \">"},{"line":142,"text":"يشترط إرفاق صورة شخصية حديثة عند تقديم الطلب، وألا تكون مطابقة للصورة الحالية المطبوعة على بطاقة الهوية الإماراتية."},{"line":143,"text":"لتسجيل اقارب من الدرجة الاولى : وثيقة من الوثائق المذكورة أعلاه باسم الأبناء أو أحد الوالدين لإثبات الإقامة المشتركة"},{"line":144,"text":"يتعين على من أكمل 15 عامًا استكمال إجراءات البصمات والتوقيع من خلال مراكز الخدمة التابعة للهيئة"},{"line":145,"text":"استكمال الإجراءات المطلوبة لاستيفاء الطلب (في حال إرجاع الطلب للتعديل)."},{"line":146,"text":"يُلغى الطلب في حال عدم استكمال الإجراءات أو عدم إجراء التعديلات المطلوبة على الطلبات المرجعة للتعديل خلال المدة المحددة"},{"line":147,"text":"في حال رغبة المتعامل بالتقدّم على الخدمة العاجلة، يتعيّن عليه زيارة مركز الخدمة التابع للهيئة مباشرة لبدء الإجراءات من خلال موظف الخدمة"},{"line":148,"text":"</div>"},{"line":149,"text":"<div class=\"info-table terms-info Resident \">"},{"line":150,"text":"يشترط إرفاق صورة شخصية حديثة عند تقديم الطلب، وألا تكون مطابقة للصورة الحالية المطبوعة على بطاقة الهوية الإماراتية."},{"line":151,"text":"يُقدَّم طلب تجديد بطاقة الهوية بالتزامن مع طلب الإقامة عبر الاستمارة الموحدة لطلبات الإقامة والهوية، وذلك في جميع إمارات الدولة باستثناء إمارة دبي"},{"line":152,"text":"يتطلب استكمال الخدمة الحصول على الموافقات اللازمة، واجتياز الفحص الطبي بنتيجة لائق"},{"line":153,"text":"استكمال الإجراءات المطلوبة لاستيفاء الطلب (في حال إرجاع الطلب للتعديل)."},{"line":154,"text":"يُلغى الطلب في حال عدم استكمال الإجراءات أو عدم إجراء التعديلات المطلوبة على الطلبات المرجعة للتعديل خلال المدة المحددة"},{"line":155,"text":"يتعين على من أكمل 15 عامًا استكمال إجراءات البصمات والتوقيع من خلال مراكز الخدمة التابعة للهيئة"},{"line":156,"text":"</div>"},{"line":157,"text":"رسوم الخدمة"},{"line":158,"text":"<div class=\"info-table fees-info UAECitizen \">"},{"line":159,"text":"رسوم تجديد بطاقة هوية للمواطن لمدة صلاحية خمس سنوات لمن هم أقل من عمر 21 - 100 درهم إماراتي"},{"line":160,"text":"رسوم تجديد بطاقة هوية للمواطن لمدة صلاحية عشر سنوات لمن هم أكبر من عمر 21 سنة - 200 درهم إماراتي"},{"line":161,"text":"رسوم الخدمة العاجلة (متاحة فقط في مراكز الخدمة التابعة للهيئة) - 150 درهم إماراتي"},{"line":162,"text":"</div>"},{"line":163,"text":"<div class=\"info-table fees-info Resident \">"},{"line":164,"text":"رسوم تجديد بطاقة الهوية للمقيمين عن كل سنة من سنوات الإقامة - 100 درهم إماراتي"},{"line":165,"text":"رسوم الخدمات الذكية - 100 درهم إماراتي"},{"line":166,"text":"</div>"},{"line":167,"text":"<div class=\"info-table fees-info GCCCitizen \">"},{"line":168,"text":"رسوم تجديد بطاقة الهوية لمواطني دول مجلس التعاون لمدة صلاحية خمس سنوات - 100 درهم إماراتي"},{"line":169,"text":"رسوم الخدمات الذكية - 100 درهم إماراتي"},{"line":170,"text":"رسوم الخدمة العاجلة (متاحة فقط في مراكز الخدمة التابعة للهيئة) - 150 درهم إماراتي"},{"line":171,"text":"</div>"},{"line":172,"text":"قائمة المستندات المطلوبة للخدمة"},{"line":173,"text":"<div class=\"info-table doc-info UAECitizen \">"},{"line":174,"text":"الصورة الشخصية"},{"line":175,"text":"</div>"},{"line":176,"text":"<div class=\"info-table doc-info GCCCitizen \">"},{"line":177,"text":"جواز السفر"},{"line":178,"text":"الصورة الشخصية"},{"line":179,"text":"بطاقة الهويّة الخليجية سارية لمن هم أكبر من21 عامًا أو لأحد الوالدين لمن هم دون 21 عامًا."},{"line":180,"text":"للدارسين : شهادة صادرة من جهة مختصة تثبت القبول أو استمرارية الدراسة في مؤسسة تعليمية أو مركز أصحاب الهمم حكومي أو خاص داخل الدولة."},{"line":181,"text":"فئة العاملون: إثبات عمل بعقد أو شهادة صادرة من جهة مختصة (وزارة، جهة حكومية/شبه حكومية، مناطق حرة، مكاتب الشيوخ، النوادي الرياضية، أو كتاب راتب تقاعدي للمتقاعدين)."},{"line":182,"text":"فئة المستثمرين: رخصة تجارية/صناعية/زراعية سارية من جهة مختصة أو عقد شراء عقار من مطور معتمد."},{"line":183,"text":"فئة أصحاب العقارات: ملكية عقار أو شهادة سكن حكومي من الجهة المختصة أو حكم وراثة نهائي لورثة العقار."},{"line":184,"text":"فئة المبتعثون/المنتدبون: شهادة من جهة حكومية/شبه حكومية أو مصرف بالدولة تؤكد الابتعاث أو الانتداب لمهمة أو دورة تدريبية."}],"extraction_method":"generic_complete_HTML_body_text_with_tables_links_and_media_references_with_neutral_dropdown_class_scope_markers","human_review_pending":false,"coverage_notes":["All retained HTML body text, navigation, service tables, links and image references are included. Scripts, styles, document-head metadata and hidden-input values are excluded.","External linked images, videos, documents and other websites are references; their bytes and any text visible only inside them are not included in this HTML capture.","One structural HTML page is represented here; numbered lines are generated from the entire body, not selected for the task.","Dropdown option values and original opening/closing tag/class markers preserve every matching DOM scope; these are mechanical source-structure annotations, not authored service labels or selected answer passages.","All category branches are retained, including branches hidden by the live page's selector. External scripts are not executed."]}
```

### Retained API attempt outcome

```json
{
  "number": 4,
  "status": "processed",
  "response_id": "resp_09fc656886fa982b016ae3c7f00fdc87d197bc9eff814c0996",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 12148,
    "output_tokens": 38,
    "total_tokens": 12186
  },
  "elapsed_seconds": 1.6960379860247485
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_09fc656886fa982b016ae3c7f00fdc87d197bc9eff814c0996",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 12148,
    "input_tokens_details": {
      "cache_write_tokens": 3797,
      "cached_tokens": 8348
    },
    "output_tokens": 38,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 12186
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_09fc656886fa982b016ae3c7f1151c87d198473f1b072c9c28",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"AE-SRC-ICP-ID-RENEWAL\",\"start_line\":185,\"max_lines\":120}",
  "call_id": "call_OzsFjv5rFyV0mZ22DceNT5bx",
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
  "max_output_tokens": 4096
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
  "id": "fc_09fc656886fa982b016ae3c7f1151c87d198473f1b072c9c28",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"AE-SRC-ICP-ID-RENEWAL\",\"start_line\":185,\"max_lines\":120}",
  "call_id": "call_OzsFjv5rFyV0mZ22DceNT5bx",
  "name": "read_document"
}
```

#### Input item 10

**Tool result delivered to the model** — call ID `call_OzsFjv5rFyV0mZ22DceNT5bx`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"AE-SRC-ICP-ID-RENEWAL","title":"تجديد بطاقة الهوية","url":"https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5d","media_type":"text/html","captured_at_utc":"2026-10-25T21:51:30.629073+00:00","sha256":"93c5d607c538e1c31b69efba4377a3cc9219230c4312950c8f9b1931ff8609ef","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[361]},"page":1,"total_lines":361,"start_line":185,"end_line":304,"next_line":305,"lines":[{"line":185,"text":"فئة نزلاء المنشآت الإصلاحية والعقابية: شهادة من جهة قضائية أو إصلاحية تثبت قضاء عقوبة بحكم قضائي"},{"line":186,"text":"فئة القرابة بخليجي منتظم بالدراسة: هوية سارية للطالب الخليجي، شهادة قبول/استمرارية دراسة، وإثبات صلة قرابة (ميلاد، زواج، نسب) مصدق حسب الأصول."},{"line":187,"text":"فئة القرابة بخليجي يعمل في الدولة: هوية سارية للعامل الخليجي، ومستند يثبت عمله (عقد أو شهادة عمل)، إضافةً إلى مستند يثبت صلة القرابة (ميلاد، زواج، نسب) مصدق حسب الأصول."},{"line":188,"text":"قرابة بخليجي مستثمر: هوية سارية للمستثمر، رخصة أو عقد عقار، ووثيقة قرابة مصدقة (ميلاد، زواج، نسب)."},{"line":189,"text":"قرابة بخليجي صاحب عقار: هوية سارية للمالك، ملكية عقار/شهادة سكن/حكم وراثة، ووثيقة قرابة مصدقة (ميلاد، زواج، نسب)."},{"line":190,"text":"قرابة بمواطن متوفي: هوية/جواز أو شهادة وفاة للمتوفي، مع إثبات قرابة من الدرجة الأولى (أب، أم، زوج/زوجة، أبناء) مصدق حسب الأصول."},{"line":191,"text":"قرابة بمواطن: هوية سارية للمواطن، إثبات قرابة حتى الدرجة الثالثة (ميلاد، زواج، نسب). للدرجة الثالثة يلزم شهادة إعالة من المحكمة، مع تصديق الوثائق الخارجية."},{"line":192,"text":"قرابة بأجنبي مقيم: جواز سفر وهوية سارية للمقيم، مع إثبات قرابة من الدرجة الأولى (أب، أم، زوج/زوجة، أبناء) مصدق حسب الأصول."},{"line":193,"text":"الخليجي الوصي/القيم/الحاضن/المحضون: هوية سارية، مع إثبات من المحكمة يوضح الصفة، ووثيقة حضانة للمحضون مصدقة إذا كانت صادرة من خارج الدولة."},{"line":194,"text":"</div>"},{"line":195,"text":"<div class=\"info-table doc-info Resident \">"},{"line":196,"text":"جواز السفر"},{"line":197,"text":"الصورة الشخصية"},{"line":198,"text":"</div>"},{"line":199,"text":"غرامة الخدمة"},{"line":200,"text":"<div class=\"info-table fines-info UAECitizen Resident GCCCitizen \">"},{"line":201,"text":"انقضاء المهلة المقررة لتجديد بطاقة الهوية في الحالات التي يجوز فيها ذلك، وتُفرض غرامة عن كل يوم تأخير، بما لا يتجاوز 1000 درهم - 20 درهم إماراتي"},{"line":202,"text":"التأخر في الإبلاغ عن أي تغيير أو تعديل في البيانات أو الوقائع المدنية المقررة لجميع الفئات والأعمار خلال مدة 30 يومًا من تاريخ حدوث التغيير، وتُفرض غرامة عن كل يوم تأخير، بما لا"},{"line":203,"text":"يتجاوز 1000 درهم. - 20 درهم إماراتي"},{"line":204,"text":"</div>"},{"line":205,"text":"ابدأ الخدمة <https://smartservices.icp.gov.ae/echannels/web/client/default.html#/login> [image: Service QR Code]"},{"line":206,"text":"https://icp.gov.ae/wp-content/themes/icp_v4/assets/img/Services-QR-Code.png [image: Service QR Code]"},{"line":207,"text":"data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"},{"line":208,"text":"الجهة الحكومية المسؤولة"},{"line":209,"text":"الهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ"},{"line":210,"text":"الخدمة الرئيسية"},{"line":211,"text":"خدمات بطاقة الهوية"},{"line":212,"text":"رمز الخدمة"},{"line":213,"text":"377-004-001-009"},{"line":214,"text":"إجمالي المعاملات"},{"line":215,"text":"3617731"},{"line":216,"text":"هيكلية ونوع الخدمة"},{"line":217,"text":"خدمة تكميلية / إجرائية"},{"line":218,"text":"مدة إتمام الخدمة"},{"line":219,"text":"5 أيام"},{"line":220,"text":"أوقات تقديم الخدمة"},{"line":221,"text":"مراكز سعادة المتعاملين : حسب ساعات العمل المعلنة نظام الخدمات الذكية (الموقع والتطبيق الذكي) : 24/7"},{"line":222,"text":"التحكم في الوصول"},{"line":223,"text":"هذه الخدمة تتطلب تسجيل الدخول باستخدام الهوية الرقمية (UAE Pass) ما هو UAE Pass؟ <https://uaepass.ae/>"},{"line":224,"text":"الأسئلة المتكررة"},{"line":225,"text":"لعرض الاسئلة المتكررةانقر هنا <https://icp.gov.ae/faq/>"},{"line":226,"text":"الدعم"},{"line":227,"text":"مركز الاتصال : 600522222 <tel:600522222> بوابة التصديق الرقمي: أنقر هنا <https://cc.icp.gov.ae/Web/landing>"},{"line":228,"text":"جهود الهيئة في الاستدامة"},{"line":229,"text":"[image: الهدف السابع عشر: عقد الشراكات لتحقيق الأهداف] https://icp.gov.ae/wp-content/uploads/2024/08/goal_17_ar.png [image: الهدف السابع عشر: عقد الشراكات لتحقيق الأهداف]"},{"line":230,"text":"data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"},{"line":231,"text":"[image: الهدف الخامس: المساواة بين الجنسين] https://icp.gov.ae/wp-content/uploads/2023/12/goal_5_ar-150x150-1.png [image: الهدف الخامس: المساواة بين الجنسين]"},{"line":232,"text":"data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"},{"line":233,"text":"[image: الهدف السادس عشر: السلام والعدل والمؤسسات] https://icp.gov.ae/wp-content/uploads/2024/12/goal_16_ar.png [image: الهدف السادس عشر: السلام والعدل والمؤسسات]"},{"line":234,"text":"data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"},{"line":235,"text":"[image: الهدف الثامن: العمل اللائق ونمو الاقتصاد] https://icp.gov.ae/wp-content/uploads/2024/12/goal_8_ar.png [image: الهدف الثامن: العمل اللائق ونمو الاقتصاد]"},{"line":236,"text":"data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"},{"line":237,"text":"معلومات مفيدة أخرى"},{"line":238,"text":"دليل بطاقة الخدمة"},{"line":239,"text":"تنزيل <https://icp.gov.ae/wp-content/themes/icp_v4/assets/attachments/user-manual-ar.pdf> PDF | 3.69 MB"},{"line":240,"text":"يمكنك أيضًا زيارة أحد مراكز الخدمات في دولة الإمارات العربية المتحدة للحصول على الخدمات قائمة مراكز الخدمة <https://icp.gov.ae/customer-happiness-centers/>"},{"line":241,"text":"الخدمات ذات الصلة"},{"line":242,"text":"إصدار بطاقة هوية جديدة <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5a>"},{"line":243,"text":"هي خدمة تُتيح للمتعامل إصدار بطاقة هوية جديدة لأول مرة"},{"line":244,"text":"ابدأ الخدمة <https://smartservices.icp.gov.ae/echannels/web/client/default.html#/login>"},{"line":245,"text":"إصدار بطاقة هوية بدل فاقد / بدل تالف <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5b>"},{"line":246,"text":"خدمة تتيح للمتعامل التقدّم بطلب إصدار بطاقة هوية جديدة بدلاً عن البطاقة المفقودة أو التالفة، على أن تصدر البطاقة الجديدة بنفس مدة صلاحية البطاقة الأصلية."},{"line":247,"text":"ابدأ الخدمة <https://smartservices.icp.gov.ae/echannels/web/client/default.html#/login>"},{"line":248,"text":"تحديث البيانات <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5c>"},{"line":249,"text":"خدمة يتم موجبها تحديث البيانات غير الأساسية وهي رقم الهاتف والبريد الإلكتروني والعنوان."},{"line":250,"text":"ابدأ الخدمة <https://smartservices.icp.gov.ae/echannels/web/client/default.html#/login>"},{"line":251,"text":"هل وجدت هذا المحتوى مفيدًا؟"},{"line":252,"text":"يمكنك مساعدتنا على التحسين من خلال تقديم تعليقاتك حول تجربتك."},{"line":253,"text":"[image] https://icp.gov.ae/wp-content/uploads/2022/08/thumbs-up.svg [image]"},{"line":254,"text":"data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"},{"line":255,"text":"14"},{"line":256,"text":"[image] https://icp.gov.ae/wp-content/uploads/2022/08/thumbs-down.svg [image]"},{"line":257,"text":"data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"},{"line":258,"text":"0"},{"line":259,"text":"Like"},{"line":260,"text":"disLike"},{"line":261,"text":"ماهي ملاحظاتك؟"},{"line":262,"text":"تصفح الصفحة مريح وسهلتصفح الصفحة مريح وسهل"},{"line":263,"text":"وجدت الصفحة مريحة وواضحةوجدت الصفحة مريحة وواضحة"},{"line":264,"text":"تمكنت من الوصول للمعلومات بسهولةتمكنت من الوصول للمعلومات بسهولة"},{"line":265,"text":"سبب آخرسبب آخر"},{"line":266,"text":"اذكر السبب الاخر"},{"line":267,"text":"اذكره..."},{"line":268,"text":"أرسل"},{"line":269,"text":"تخطي"},{"line":270,"text":"شكرا لرسالتك. لقد تم إرسالها."},{"line":271,"text":"Close"},{"line":272,"text":"ماهي ملاحظاتك؟"},{"line":273,"text":"واجهتني مشكلة تقنيةواجهتني مشكلة تقنية"},{"line":274,"text":"لم أتمكن من إيجاد المعلومات المراد الحصول عليهالم أتمكن من إيجاد المعلومات المراد الحصول عليها"},{"line":275,"text":"المحتوى غير مفهومالمحتوى غير مفهوم"},{"line":276,"text":"سبب آخرسبب آخر"},{"line":277,"text":"اذكر السبب الاخر"},{"line":278,"text":"اذكره..."},{"line":279,"text":"أرسل"},{"line":280,"text":"تخطي"},{"line":281,"text":"شكرا لرسالتك. لقد تم إرسالها."},{"line":282,"text":"Close"},{"line":283,"text":"هل استخدمت خدماتنا مؤخرًا في أحد مراكز الخدمة أو عبر منصاتنا الرقمية؟"},{"line":284,"text":"قيم تجربتك"},{"line":285,"text":"Close modal"},{"line":286,"text":"يهدف نموذج قيم تجربتك معنا إلى الاستماع لآرائكم وملاحظاتكم حول تجربتكم في استخدام خدماتنا، سواء عبر مراكز سعادة المتعاملين أو من خلال منصاتنا الرقمية."},{"line":287,"text":"ملاحظة: جميع الحقول مطلوبة باستثناء تلك التي تم تحديدها على أنها اختيارية."},{"line":288,"text":"قيم تجربتك"},{"line":289,"text":"الاسم"},{"line":290,"text":"ادخل اسمك"},{"line":291,"text":"هذا الحقل مطلوب"},{"line":292,"text":"البريد الإلكتروني"},{"line":293,"text":"ادخل البريد الإلكتروني"},{"line":294,"text":"يرجى التحقق من البريد الإلكتروني"},{"line":295,"text":"رقم الهاتف"},{"line":296,"text":"ادخل رقم الهاتف"},{"line":297,"text":"من فضلك تحقق رقم الهاتف"},{"line":298,"text":"الرسالة"},{"line":299,"text":"هذا الحقل مطلوب"},{"line":300,"text":"تقديم"},{"line":301,"text":"انتظر لحظة..."},{"line":302,"text":"نشكرك علي مشاركه تقييمك"},{"line":303,"text":"آخر تحديث في: ديسمبر 11, 2024 /"},{"line":304,"text":"المعلومات والدعم"}],"extraction_method":"generic_complete_HTML_body_text_with_tables_links_and_media_references_with_neutral_dropdown_class_scope_markers","human_review_pending":false,"coverage_notes":["All retained HTML body text, navigation, service tables, links and image references are included. Scripts, styles, document-head metadata and hidden-input values are excluded.","External linked images, videos, documents and other websites are references; their bytes and any text visible only inside them are not included in this HTML capture.","One structural HTML page is represented here; numbered lines are generated from the entire body, not selected for the task.","Dropdown option values and original opening/closing tag/class markers preserve every matching DOM scope; these are mechanical source-structure annotations, not authored service labels or selected answer passages.","All category branches are retained, including branches hidden by the live page's selector. External scripts are not executed."]}
```

### Retained API attempt outcome

```json
{
  "number": 5,
  "status": "processed",
  "response_id": "resp_09fc656886fa982b016ae3c7f1e7f887d1bd8ba377d6ce6481",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 15576,
    "output_tokens": 38,
    "total_tokens": 15614
  },
  "elapsed_seconds": 3.3256543500174303
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_09fc656886fa982b016ae3c7f1e7f887d1bd8ba377d6ce6481",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 15576,
    "input_tokens_details": {
      "cache_write_tokens": 3428,
      "cached_tokens": 12145
    },
    "output_tokens": 38,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 15614
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_09fc656886fa982b016ae3c7f4131487d1b39638e0268aed87",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"AE-SRC-ICP-ID-REPLACEMENT\",\"start_line\":86,\"max_lines\":120}",
  "call_id": "call_PvWVYSCnT5kt8yxMvPtQSNue",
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
  "max_output_tokens": 4096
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
  "id": "fc_09fc656886fa982b016ae3c7f4131487d1b39638e0268aed87",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"AE-SRC-ICP-ID-REPLACEMENT\",\"start_line\":86,\"max_lines\":120}",
  "call_id": "call_PvWVYSCnT5kt8yxMvPtQSNue",
  "name": "read_document"
}
```

#### Input item 12

**Tool result delivered to the model** — call ID `call_PvWVYSCnT5kt8yxMvPtQSNue`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"AE-SRC-ICP-ID-REPLACEMENT","title":"إصدار بطاقة هوية بدل فاقد / بدل تالف","url":"https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5b","media_type":"text/html","captured_at_utc":"2026-10-25T21:51:30.628567+00:00","sha256":"83102e702164144ef90186669ce8604200fba5c85e8164985699dd3e0f1c8fef","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[317]},"page":1,"total_lines":317,"start_line":86,"end_line":205,"next_line":206,"lines":[{"line":86,"text":"الرئيسة <https://icp.gov.ae/>"},{"line":87,"text":"الخدمات <https://icp.gov.ae/services/>"},{"line":88,"text":"دليل الخدمات التفاعلي <https://icp.gov.ae/interactive-services/>"},{"line":89,"text":"إصدار بطاقة هوية بدل فاقد / بدل تالف"},{"line":90,"text":"إصدار بطاقة هوية بدل فاقد / بدل تالف"},{"line":91,"text":"<javascript:;>"},{"line":92,"text":"حول هذه الخدمة"},{"line":93,"text":"خدمة تتيح للمتعامل التقدّم بطلب إصدار بطاقة هوية جديدة بدلاً عن البطاقة المفقودة أو التالفة، على أن تصدر البطاقة الجديدة بنفس مدة صلاحية البطاقة الأصلية."},{"line":94,"text":"خطوات الخدمة"},{"line":95,"text":"خطوات رقمية"},{"line":96,"text":"1 تقديم الطلب عبر القنوات المعتمدة للحصول على الخدمة."},{"line":97,"text":"تقديم الطلب عبر القنوات المعتمدة للحصول على الخدمة."},{"line":98,"text":"2 مراجعة بيانات الطلب وتحديثها عند الحاجة."},{"line":99,"text":"مراجعة بيانات الطلب وتحديثها عند الحاجة."},{"line":100,"text":"3 إرفاق المستندات المطلوبة في حال عدم توفرها من خلال الربط المؤسسي."},{"line":101,"text":"إرفاق المستندات المطلوبة في حال عدم توفرها من خلال الربط المؤسسي."},{"line":102,"text":"4 سداد الرسوم المقررة عن الخدمة."},{"line":103,"text":"سداد الرسوم المقررة عن الخدمة."},{"line":104,"text":"5 استكمال الإجراءات المطلوبة لاستيفاء الطلب"},{"line":105,"text":"استكمال الإجراءات المطلوبة لاستيفاء الطلب"},{"line":106,"text":"6 يتم استلام بطاقة الهوية الجديدة عبر شركة التوصيل المعتمدة في الخدمة العادية، ومن مراكز الهيئة في الخدمة العاجلة"},{"line":107,"text":"يتم استلام بطاقة الهوية الجديدة عبر شركة التوصيل المعتمدة في الخدمة العادية، ومن مراكز الهيئة في الخدمة العاجلة"},{"line":108,"text":"قنوات الخدمة"},{"line":109,"text":"موقع الهيئة للخدمات الذكية - المواقع الالكترونية"},{"line":110,"text":"تطبيق الهيئة الذكي - التطبيقات الذكية"},{"line":111,"text":"مركز سعادة المتعاملين - خليفة - مراكز خدمة"},{"line":112,"text":"مركز سعادة المتعاملين - عجمان - مراكز خدمة"},{"line":113,"text":"مركز سعادة المتعاملين - الشارقة - مراكز خدمة"},{"line":114,"text":"مركز سعادة المتعاملين - الغزال - مراكز خدمة"},{"line":115,"text":"مركز سعادة المتعاملين - الراشدية - مراكز خدمة"},{"line":116,"text":"مركز سعادة المتعاملين - رأس الخيمة - مراكز خدمة"},{"line":117,"text":"مركز سعادة المتعاملين - البرشاء - مراكز خدمة"},{"line":118,"text":"مركز سعادة المتعاملين - الجزيرة - مراكز خدمة"},{"line":119,"text":"مركز سعادة المتعاملين - العين - مراكز خدمة"},{"line":120,"text":"مركز سعادة المتعاملين - الفجيرة - مراكز خدمة"},{"line":121,"text":"إدارة الإقامة وشؤون الأجانب - الظفرة - مراكز خدمة"},{"line":122,"text":"الإدارة العامة للهوية وشؤون الأجانب - أم القيوين - مراكز خدمة"},{"line":123,"text":"الاعتماد على خدمات أخرى"},{"line":124,"text":"إصدار بطاقة هوية جديدة"},{"line":125,"text":"يرجى اختيار الفئة المناسبة لك من القائمة أدناه لعرض الشروط والأحكام، الرسوم، بالإضافة إلى قائمة المستندات المطلوبة."},{"line":126,"text":"<option value=\"UAECitizen\"> المواطن</option>"},{"line":127,"text":"<option value=\"Resident\"> المقيم</option>"},{"line":128,"text":"<option value=\"GCCcitizens\"> مواطنو دول مجلس التعاون الخليجي</option>"},{"line":129,"text":"الأحكام والشروط"},{"line":130,"text":"<div class=\"info-table terms-info UAECitizen Resident GCCcitizens \">"},{"line":131,"text":"تُصدر بطاقة الهوية الجديدة بذات مدة صلاحية البطاقة التالفة أو المفقودة."},{"line":132,"text":"في حال رغبة المتعامل بالتقدّم على الخدمة العاجلة، يتعيّن عليه زيارة مركز الخدمة التابع للهيئة مباشرة لبدء الإجراءات من خلال موظف الخدمة"},{"line":133,"text":"يُلغى الطلب في حال عدم استكمال الإجراءات أو عدم إجراء التعديلات المطلوبة على الطلبات المرجعة للتعديل خلال المدة المحددة"},{"line":134,"text":"يتعين على من أكمل 15 عامًا استكمال إجراءات البصمات والتوقيع من خلال مراكز الخدمة التابعة للهيئة"},{"line":135,"text":"يشترط أن تكون الصورة الشخصية مطابقة للمعايير المعتمدة من منظمة الطيران المدني الدولي (الإيكاو)"},{"line":136,"text":"يتم تقديم الطلب من خلال رب الأسرة، أو من يفوضه قانونًا، أو الوصي، أو من صاحب العلاقة في حال بلوغه السن القانوني"},{"line":137,"text":"</div>"},{"line":138,"text":"رسوم الخدمة"},{"line":139,"text":"<div class=\"info-table fees-info UAECitizen Resident GCCcitizens \">"},{"line":140,"text":"رسوم إصدار بطاقة الهوية بدل فاقد / تالف - 300 درهم إماراتي"},{"line":141,"text":"رسوم الخدمة العاجلة (متاحة فقط في مراكز الخدمة التابعة للهيئة). - 150 درهم إماراتي"},{"line":142,"text":"رسوم الخدمات الذكية - 100 درهم إماراتي"},{"line":143,"text":"إستبدال بطاقة هوية تحديث بيانات ( متاحة في مراكز الخدمة التابعة للهيئة) - 150 درهم إماراتي"},{"line":144,"text":"</div>"},{"line":145,"text":"قائمة المستندات المطلوبة للخدمة"},{"line":146,"text":"<div class=\"info-table doc-info UAECitizen \">"},{"line":147,"text":"الصورة الشخصية"},{"line":148,"text":"</div>"},{"line":149,"text":"<div class=\"info-table doc-info Resident \">"},{"line":150,"text":"جواز السفر"},{"line":151,"text":"الصورة الشخصية"},{"line":152,"text":"</div>"},{"line":153,"text":"<div class=\"info-table doc-info GCCcitizens \">"},{"line":154,"text":"جواز السفر"},{"line":155,"text":"الصورة الشخصية"},{"line":156,"text":"مستند اثبات الاقامة في دولة الإمارات المقدم عند اصدار/تجديد بطاقة الهوية"},{"line":157,"text":"</div>"},{"line":158,"text":"غرامة الخدمة"},{"line":159,"text":"<div class=\"info-table fines-info UAECitizen Resident GCCcitizens \">"},{"line":160,"text":"التأخر في الإبلاغ عن أي تغيير أو تعديل في البيانات أو الوقائع المدنية المقررة لجميع الفئات والأعمار خلال مدة 30 يومًا من تاريخ حدوث التغيير، وتُفرض غرامة عن كل يوم تأخير، بما لا"},{"line":161,"text":"يتجاوز 1000 درهم. - 20 درهم إماراتي"},{"line":162,"text":"</div>"},{"line":163,"text":"ابدأ الخدمة <https://smartservices.icp.gov.ae/echannels/web/client/default.html#/login> [image: Service QR Code]"},{"line":164,"text":"https://icp.gov.ae/wp-content/themes/icp_v4/assets/img/Services-QR-Code.png [image: Service QR Code]"},{"line":165,"text":"data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"},{"line":166,"text":"الجهة الحكومية المسؤولة"},{"line":167,"text":"الهيئة الاتحادية للهوية والجنسية والجمارك وأمن المنافذ"},{"line":168,"text":"الخدمة الرئيسية"},{"line":169,"text":"خدمات بطاقة الهوية"},{"line":170,"text":"رمز الخدمة"},{"line":171,"text":"377-004-001-002"},{"line":172,"text":"هيكلية ونوع الخدمة"},{"line":173,"text":"خدمة تكميلية / إجرائية"},{"line":174,"text":"مدة إتمام الخدمة"},{"line":175,"text":"5 أيام"},{"line":176,"text":"أوقات تقديم الخدمة"},{"line":177,"text":"مراكز سعادة المتعاملين : حسب ساعات العمل المعلنة نظام الخدمات الذكية (الموقع والتطبيق الذكي) : 24/7"},{"line":178,"text":"التحكم في الوصول"},{"line":179,"text":"هذه الخدمة تتطلب تسجيل الدخول باستخدام الهوية الرقمية (UAE Pass) ما هو UAE Pass؟ <https://uaepass.ae/>"},{"line":180,"text":"الأسئلة المتكررة"},{"line":181,"text":"لعرض الاسئلة المتكررةانقر هنا <https://icp.gov.ae/faq/>"},{"line":182,"text":"الدعم"},{"line":183,"text":"مركز الاتصال : 600522222 <tel:600522222> بوابة التصديق الرقمي: أنقر هنا <https://cc.icp.gov.ae/Web/landing>"},{"line":184,"text":"جهود الهيئة في الاستدامة"},{"line":185,"text":"[image: الهدف السابع عشر: عقد الشراكات لتحقيق الأهداف] https://icp.gov.ae/wp-content/uploads/2024/08/goal_17_ar.png [image: الهدف السابع عشر: عقد الشراكات لتحقيق الأهداف]"},{"line":186,"text":"data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"},{"line":187,"text":"[image: الهدف الخامس: المساواة بين الجنسين] https://icp.gov.ae/wp-content/uploads/2023/12/goal_5_ar-150x150-1.png [image: الهدف الخامس: المساواة بين الجنسين]"},{"line":188,"text":"data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"},{"line":189,"text":"[image: الهدف السادس عشر: السلام والعدل والمؤسسات] https://icp.gov.ae/wp-content/uploads/2024/12/goal_16_ar.png [image: الهدف السادس عشر: السلام والعدل والمؤسسات]"},{"line":190,"text":"data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"},{"line":191,"text":"[image: الهدف الثامن: العمل اللائق ونمو الاقتصاد] https://icp.gov.ae/wp-content/uploads/2024/12/goal_8_ar.png [image: الهدف الثامن: العمل اللائق ونمو الاقتصاد]"},{"line":192,"text":"data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%20210%20140%22%3E%3C/svg%3E"},{"line":193,"text":"معلومات مفيدة أخرى"},{"line":194,"text":"دليل بطاقة الخدمة"},{"line":195,"text":"تنزيل <https://icp.gov.ae/wp-content/themes/icp_v4/assets/attachments/user-manual-ar.pdf> PDF | 3.69 MB"},{"line":196,"text":"يمكنك أيضًا زيارة أحد مراكز الخدمات في دولة الإمارات العربية المتحدة للحصول على الخدمات قائمة مراكز الخدمة <https://icp.gov.ae/customer-happiness-centers/>"},{"line":197,"text":"الخدمات ذات الصلة"},{"line":198,"text":"إصدار بطاقة هوية جديدة <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5a>"},{"line":199,"text":"هي خدمة تُتيح للمتعامل إصدار بطاقة هوية جديدة لأول مرة"},{"line":200,"text":"ابدأ الخدمة <https://smartservices.icp.gov.ae/echannels/web/client/default.html#/login>"},{"line":201,"text":"تحديث البيانات <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5c>"},{"line":202,"text":"خدمة يتم موجبها تحديث البيانات غير الأساسية وهي رقم الهاتف والبريد الإلكتروني والعنوان."},{"line":203,"text":"ابدأ الخدمة <https://smartservices.icp.gov.ae/echannels/web/client/default.html#/login>"},{"line":204,"text":"تجديد بطاقة الهوية <https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5d>"},{"line":205,"text":"خدمة تتيح تجديد بطاقة الهوية في حال انتهاء صلاحيتها أو تبقّي أقل من سنة على انتهائها لفئة المواطنين واقل من ستة أشهر على انتهائها لفئة غير المواطنين ."}],"extraction_method":"generic_complete_HTML_body_text_with_tables_links_and_media_references_with_neutral_dropdown_class_scope_markers","human_review_pending":false,"coverage_notes":["All retained HTML body text, navigation, service tables, links and image references are included. Scripts, styles, document-head metadata and hidden-input values are excluded.","External linked images, videos, documents and other websites are references; their bytes and any text visible only inside them are not included in this HTML capture.","One structural HTML page is represented here; numbered lines are generated from the entire body, not selected for the task.","Dropdown option values and original opening/closing tag/class markers preserve every matching DOM scope; these are mechanical source-structure annotations, not authored service labels or selected answer passages.","All category branches are retained, including branches hidden by the live page's selector. External scripts are not executed."]}
```

### Retained API attempt outcome

```json
{
  "number": 6,
  "status": "processed",
  "response_id": "resp_09fc656886fa982b016ae3c7f51eb487d188763d94fc0c0842",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 18956,
    "output_tokens": 1883,
    "total_tokens": 20839
  },
  "elapsed_seconds": 26.81163123899023
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_09fc656886fa982b016ae3c7f51eb487d188763d94fc0c0842",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 18956,
    "input_tokens_details": {
      "cache_write_tokens": 3380,
      "cached_tokens": 15573
    },
    "output_tokens": 1883,
    "output_tokens_details": {
      "reasoning_tokens": 50
    },
    "total_tokens": 20839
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
  "id": "msg_09fc656886fa982b016ae3c7f70ec887d1b4642b64f63f821e",
  "type": "message",
  "status": "completed",
  "content": [
    {
      "type": "output_text",
      "annotations": [],
      "logprobs": [],
      "text": "## الخلاصة\n\n**التجديد يعالج انتهاء صلاحية الهوية أو قرب انتهائها؛ أما بدل الفاقد أو التالف فيعالج فقد البطاقة أو تلفها، ولا يمنحها مدة صلاحية جديدة.** وللمقيمين من غير مواطني مجلس التعاون، تقتصر خدمة «فوري» على **بدل الفاقد أو التالف، لا التجديد**. [AE-SRC-ICP-ID-RENEWAL#p1:L93-L93] [AE-SRC-ICP-ID-REPLACEMENT#p1:L130-L132] [AE-SRC-UAE-IDENTITY#p1:L102-L103]\n\n## مقارنة لاختيار الخدمة\n\n| وجه المقارنة | تجديد بطاقة الهوية | إصدار بدل فاقد أو تالف |\n|---|---|---|\n| **متى يكون المسار مناسباً؟** | عند انتهاء صلاحية البطاقة أو بقاء **أقل من ستة أشهر** على انتهائها لغير المواطنين. [AE-SRC-ICP-ID-RENEWAL#p1:L93-L93] | عند فقد البطاقة أو تلفها؛ وتذكر البوابة الحكومية السرقة أيضاً ضمن حالات الرجوع إلى الهيئة لطلب البدل. [AE-SRC-UAE-IDENTITY#p1:L114-L117] |\n| **الأثر على الصلاحية** | هو مسار تجديد الصلاحية. وتُحتسب رسوم المقيم عن كل سنة من سنوات الإقامة؛ لذلك لا يصح تعميم مدة ثابتة مثل خمس أو عشر سنوات على هذه الفئة من النص المتاح، ويلزم تأكيد مدة البطاقة الناتجة بحسب الإقامة. [AE-SRC-ICP-ID-RENEWAL#p1:L93-L93] [AE-SRC-ICP-ID-RENEWAL#p1:L163-L166] | تصدر البطاقة **بذات مدة صلاحية البطاقة المفقودة أو التالفة**؛ فلا يُعامل الاستبدال باعتباره تمديداً للصلاحية. [AE-SRC-ICP-ID-REPLACEMENT#p1:L130-L131] |\n| **هل يمكن إنجازه عاجلاً؟** | خدمة «فوري» ليست متاحة للتجديد لهذه الفئة وفق القيد الصريح في البوابة الحكومية. [AE-SRC-UAE-IDENTITY#p1:L98-L103] | نعم؛ تصف البوابة «فوري» بالإصدار والتسليم خلال **24 ساعة كحد أقصى** مقابل رسوم إضافية، وتجيزها لهذه الفئة في حالة البدل فقط. [AE-SRC-UAE-IDENTITY#p1:L95-L103] |\n| **كيف يبدأ المسار؟** | عبر موقع الهيئة للخدمات الذكية أو التطبيق أو المراكز المدرجة؛ ثم مراجعة البيانات، وإرفاق المطلوب، ودفع الرسوم، واستكمال البصمات والتوقيع عند الحاجة. لكن يجب مراعاة ارتباط الطلب بالإقامة كما هو موضح أدناه. [AE-SRC-ICP-ID-RENEWAL#p1:L94-L120] | المسار العادي متاح عبر الموقع والتطبيق والمراكز. أما **العاجل فيبدأ بزيارة مركز الهيئة مباشرة، لدى موظف الخدمة**، وليس بافتراض أن الطلب الإلكتروني العادي سيُحوَّل تلقائياً إلى عاجل. [AE-SRC-ICP-ID-REPLACEMENT#p1:L108-L122] [AE-SRC-ICP-ID-REPLACEMENT#p1:L130-L132] |\n\n**تنبيه إلى صياغة صفحات الخدمة:** ورود عبارة عامة عن الاستلام «في الخدمة العاجلة» في خطوات التجديد لا يثبت إتاحتها لكل الفئات؛ فالقيد الصريح يستبعد تجديد المقيم غير الخليجي من «فوري». كما أن شروط التجديد العاجل مذكورة في فرعي المواطن والخليجي، لا في فرع المقيم. [AE-SRC-ICP-ID-RENEWAL#p1:L106-L107] [AE-SRC-ICP-ID-RENEWAL#p1:L132-L156] [AE-SRC-UAE-IDENTITY#p1:L102-L103]\n\nوتعرض بطاقتا الخدمة مدة إتمام عامة قدرها **5 أيام**؛ لا يحدد النص أنها أيام عمل، ولا يوضح نقطة بدء احتسابها، فلا تُحوَّل إلى ضمان تسليم محسوب من لحظة تقديم طلب غير مكتمل. [AE-SRC-ICP-ID-RENEWAL#p1:L218-L219] [AE-SRC-ICP-ID-REPLACEMENT#p1:L174-L175]\n\n## علاقة تجديد الهوية بطلب الإقامة: أبوظبي ودبي\n\n- **أبوظبي:** تدخل ضمن قاعدة تقديم طلب تجديد الهوية **بالتزامن مع طلب الإقامة عبر الاستمارة الموحدة لطلبات الإقامة والهوية**؛ إذ ينص شرط المقيمين على تطبيق ذلك في جميع الإمارات باستثناء دبي. [AE-SRC-ICP-ID-RENEWAL#p1:L149-L151]\n- **دبي:** مستثناة صراحةً من هذه القاعدة. لكن النص المتاح **لا يحدد المسار البديل تفصيلاً ولا ترتيب تقديم الطلبين في دبي**؛ لذا لا يكفي الاستثناء لاستنتاج أن الهوية مستقلة تماماً عن الإقامة، أو أن أحد الطلبين يجب أن يسبق الآخر. [AE-SRC-ICP-ID-RENEWAL#p1:L151-L151]\n- ضمن شروط تجديد المقيم، تذكر الهيئة أن استكمال الخدمة يتطلب الموافقات اللازمة واجتياز الفحص الطبي بنتيجة «لائق». أما تفاصيل تطبيق ذلك والإعفاءات المحتملة بحسب فئة الإقامة والعمر فلا تبينها هذه الوثائق. [AE-SRC-ICP-ID-RENEWAL#p1:L149-L155]\n\n## ما الذي يحتاج إلى تحقق قبل العمل بالمقارنة؟\n\n1. **سريان المعلومات وقت التنفيذ:** هذه مقارنة لنسخ محفوظة من ثلاث صفحات رسمية، التُقطت في 25 أكتوبر 2026، وليست تحققاً حياً من الأنظمة. تاريخ الالتقاط ليس تاريخ نفاذ، وبيانات المجموعة لا تحدد بداية أو نهاية سريان الأحكام؛ لذلك يلزم مراجعة بطاقات الخدمة الحالية قبل التقديم.\n\n2. **الفئة والإمارة والمسار الفعلي:** اختيار فئة «المقيم»، وتأكيد مسار دبي وترتيب الربط بالإقامة، وكذلك مدة البطاقة التي ستنتج عن التجديد. لا تُنقل شروط المواطن أو الخليجي إلى المقيم غير الخليجي؛ فالصفحة تفصل بينها صراحةً. [AE-SRC-ICP-ID-RENEWAL#p1:L127-L130]\n\n3. **جاهزية العاجل وتكلفته:** تأكيد المركز الذي ينفذ «فوري»، وساعات عمله، واكتمال المستندات، وتوقيت التسليم الفعلي. تسجل بطاقة البدل **150 درهماً رسماً للعاجل** و**300 درهم لإصدار البدل**، مع بند للخدمات الذكية؛ لا ينبغي اعتبار رسم العاجل وحده التكلفة الإجمالية. [AE-SRC-ICP-ID-REPLACEMENT#p1:L138-L143] [AE-SRC-ICP-ID-REPLACEMENT#p1:L176-L179]\n\n4. **المستندات والحالات المتداخلة:** تذكر قائمتا المقيمين جواز السفر والصورة الشخصية، ويتطلب الدخول الرقمي UAE Pass. وإذا اجتمع فقد البطاقة مع انتهائها أو قرب انتهائها، فلا تحدد النصوص أولوية الإجراء أو إمكان دمج الطلبين؛ يجب تأكيد ذلك مع الهيئة، مع عدم إغفال إبلاغها بالفقد خلال سبعة أيام وفق البوابة الحكومية. [AE-SRC-ICP-ID-RENEWAL#p1:L195-L198] [AE-SRC-ICP-ID-REPLACEMENT#p1:L149-L152] [AE-SRC-ICP-ID-RENEWAL#p1:L222-L223] [AE-SRC-UAE-IDENTITY#p1:L115-L117]\n\n**قاعدة الاختيار العملية:** لا تختَر بدل الفاقد أو التالف لمجرد الرغبة في تجديد أسرع؛ فهو يعوّض البطاقة دون تمديد صلاحيتها. وإذا كانت المشكلة انتهاء الصلاحية، فالمسار هو التجديد مع مراعاة إجراءات الإقامة. [AE-SRC-ICP-ID-REPLACEMENT#p1:L131-L132] [AE-SRC-ICP-ID-RENEWAL#p1:L93-L93] [AE-SRC-ICP-ID-RENEWAL#p1:L151-L152]"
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
    "tool_calls": 5,
    "agent_steps": 6,
    "user_turns": 0,
    "input_tokens": 61944,
    "output_tokens": 2042,
    "total_tokens": 63986,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 6,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 61944,
      "output_tokens": 2042,
      "total_tokens": 63986
    }
  },
  "input_files_unchanged_during_run": true
}
```

The private run record may contain tool results generated after the last API request. They are not shown here as model-observed unless they appear in a retained request. Consult the run's pending evaluation and saved artifacts separately; this walkthrough assigns no grade.
