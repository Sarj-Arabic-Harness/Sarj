# Exact API walkthrough — GOV-GI-JO-001-ar — tools-en

Generated from retained request/response files; no inference or task execution was rerun. This describes observable inputs and outputs, not private internal reasoning or a human correctness grade.

Requested model: `gpt-6-astra`. Retained API attempts: **5**. Run classification: `model_agent`.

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
  "content": "حدود التنفيذ: استدعاءات الأدوات متتابعة، باستدعاء واحد في كل خطوة. يمكن إرسال رسائل مساعدة أو إجابة نهائية، ولا توجد جولات لردود المستخدم. الحد الأقصى 32 إجراءً، منها 24 استدعاءً للأدوات، خلال 300 ثانية. الحد الأقصى لكل رسالة أو إجابة نهائية 6000 حرفاً."
}
```

#### Input item 2

**User message:**

```json
{
  "role": "user",
  "content": "أعد دليلاً مقارناً بالعربية عن وثائق إثبات الولادة عند التسجيل لدى دائرة الأحوال المدنية والجوازات الأردنية: تبليغ ولادة حدثت داخل المملكة، وتبليغ ولادة وارد من الخارج، وشهادة ولادة أجنبية. بيّن متطلبات وثيقة الإثبات والتصديق والترجمة، وما تقوله المصادر عن المهل وغرامة التأخير والحاجة إلى حكم قضائي لكل نوع. أرفق رابط نموذج التبليغ الرسمي، ولخّص ما يطلبه من معلومات وتواقيع، وفسّر ملاحظته عن المهلة والغرامة في ضوء إرشادات الخدمة. هذه مقارنة عامة، وليست طلباً لتعبئة نموذج لشخص بعينه أو تقديم معاملة."
}
```

### Retained API attempt outcome

```json
{
  "number": 1,
  "status": "processed",
  "response_id": "resp_04b69b03ff13f731016ae3bc4a206c87d1a0723bb49d03bcf9",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 3266,
    "output_tokens": 14,
    "total_tokens": 3280
  },
  "elapsed_seconds": 2.685993322986178
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_04b69b03ff13f731016ae3bc4a206c87d1a0723bb49d03bcf9",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 3266,
    "input_tokens_details": {
      "cache_write_tokens": 3263,
      "cached_tokens": 0
    },
    "output_tokens": 14,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 3280
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_04b69b03ff13f731016ae3bc4c636c87d181e6fe88fc0fa78c",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_nGmCNnxFzsCTdykpXvXUtksa",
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
  "id": "fc_04b69b03ff13f731016ae3bc4c636c87d181e6fe88fc0fa78c",
  "type": "function_call",
  "status": "completed",
  "arguments": "{}",
  "call_id": "call_nGmCNnxFzsCTdykpXvXUtksa",
  "name": "list_documents"
}
```

#### Input item 4

**Tool result delivered to the model** — call ID `call_nGmCNnxFzsCTdykpXvXUtksa`. The block is the exact `output` string from this request.

```text
{"documents":[{"document_id":"JO-SRC-CSPD-BIRTH","title":"تسجيل واقعة - قيد ولادة","url":"https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/20","media_type":"text/html","captured_at_utc":"2026-10-25T21:50:51.248371+00:00","sha256":"b1203fe2bb7cc3b9f8ca7e7e077f15d3f19ac52d73cd4a6a5d157b398900b88b","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[207]},{"document_id":"JO-SRC-CSPD-BIRTH-FORM","title":"نموذج تسجيل واقعة الولادة/قيد الولادة لمن له قيد/ لمن ليس له قيد","url":"https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%AA%D8%A8%D9%84%D9%8A%D8%BA_%D9%88%D9%84%D8%A7%D8%AF%D8%A9.pdf","media_type":"application/pdf","captured_at_utc":"2026-10-25T21:50:51.249764+00:00","sha256":"6134ff560e4359cdda74f6eb015cc77ffa7069b7e9ba24e2a38a601a20d57965","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[34]}]}
```

### Retained API attempt outcome

```json
{
  "number": 2,
  "status": "processed",
  "response_id": "resp_04b69b03ff13f731016ae3bc4cbe3487d1aa9669e215dc76bb",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 3698,
    "output_tokens": 30,
    "total_tokens": 3728
  },
  "elapsed_seconds": 1.5522050649742596
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_04b69b03ff13f731016ae3bc4cbe3487d1aa9669e215dc76bb",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 3698,
    "input_tokens_details": {
      "cache_write_tokens": 432,
      "cached_tokens": 3263
    },
    "output_tokens": 30,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 3728
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_04b69b03ff13f731016ae3bc4dc76887d1ad1b264bdb413968",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-SRC-CSPD-BIRTH\",\"max_lines\":120}",
  "call_id": "call_sN8eIcHLm6OhKXNsJ1MLWjhR",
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
  "id": "fc_04b69b03ff13f731016ae3bc4dc76887d1ad1b264bdb413968",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-SRC-CSPD-BIRTH\",\"max_lines\":120}",
  "call_id": "call_sN8eIcHLm6OhKXNsJ1MLWjhR",
  "name": "read_document"
}
```

#### Input item 6

**Tool result delivered to the model** — call ID `call_sN8eIcHLm6OhKXNsJ1MLWjhR`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"JO-SRC-CSPD-BIRTH","title":"تسجيل واقعة - قيد ولادة","url":"https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/20","media_type":"text/html","captured_at_utc":"2026-10-25T21:50:51.248371+00:00","sha256":"b1203fe2bb7cc3b9f8ca7e7e077f15d3f19ac52d73cd4a6a5d157b398900b88b","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[207]},"page":1,"total_lines":207,"start_line":1,"end_line":120,"next_line":121,"lines":[{"line":1,"text":"[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png <https://www.cspd.gov.jo/Default/Ar>"},{"line":2,"text":"English <javascript:__doPostBack('ctl00$ctl00$LinkButton1','')>"},{"line":3,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/search.svg"},{"line":4,"text":"اكتب الكلمة الرئيسية هنا"},{"line":5,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/eye.png"},{"line":6,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/half-moon.png"},{"line":7,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/star.png"},{"line":8,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/minus.png"},{"line":9,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/plus.png"},{"line":10,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/reffresh.png"},{"line":11,"text":"الرئيسية <https://www.cspd.gov.jo/Default/Ar>"},{"line":12,"text":"بوابة التوظيف <https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81?View=63>"},{"line":13,"text":"خدمات الموظفين <https://sites.google.com/view/kmscspd/homepage>"},{"line":14,"text":"خريطة الموقع <https://maps.app.goo.gl/R1sYtrYf8epsLaWQ7>"},{"line":15,"text":"منصة بخدمتكم <https://portal.jordan.gov.jo/wps/portal/Home/CMU/CMU?lang=ar&isFromLangChange=yes#/complaintVerification?type=Complaints>"},{"line":16,"text":"البورتال <https://eservice-cspd.gov.jo/>"},{"line":17,"text":"عن الدائرة <javascript:void(0)>"},{"line":18,"text":"نبذة تاريخية عن الدائرة <https://www.cspd.gov.jo/Ar/Pages/نبذة_تاريخية_عن_الدائرة>"},{"line":19,"text":"كلمة المدير العام <https://www.cspd.gov.jo/Ar/Pages/كلمة_المدير_العام>"},{"line":20,"text":"الرؤية والرسالة والقيم الجوهرية <https://www.cspd.gov.jo/Ar/Pages/الرؤية_والرسالة_والقيم_الجوهرية>"},{"line":21,"text":"المدراء العامون <https://www.cspd.gov.jo/AR/List/المدراء__العامون>"},{"line":22,"text":"الهيكل التنظيمي <https://www.cspd.gov.jo/Ar/Pages/الهيكل_التنظيمي>"},{"line":23,"text":"الخدمات الالكترونية <https://www.cspd.gov.jo/AR/List/الخدمات_الالكترونية>"},{"line":24,"text":"الخدمات <javascript:void(0)>"},{"line":25,"text":"دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"},{"line":26,"text":"دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"},{"line":27,"text":"التشريعات <javascript:void(0)>"},{"line":28,"text":"القوانين <https://www.cspd.gov.jo/AR/Pages/_القوانين_>"},{"line":29,"text":"الانظمة <https://www.cspd.gov.jo/Ar/List/الانظمة>"},{"line":30,"text":"التعليمات <https://www.cspd.gov.jo/Ar/List/التعليمات>"},{"line":31,"text":"مديريات الدائرة ومكاتبها <https://www.cspd.gov.jo/AR/List/مديريات_الدائرة_والمكاتب>"},{"line":32,"text":"مركز المعلومات <javascript:void(0)>"},{"line":33,"text":"تقييم الموقع الإلكتروني"},{"line":34,"text":"<https://www.cspd.gov.jo/AR/Forms/%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A?View=19>"},{"line":35,"text":"استبانة قياس رضا الشركاء الدائرة 2023"},{"line":36,"text":"<https://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D8%A7%D9%86%D8%A9_%D9%82%D9%8A%D8%A7%D8%B3_%D8%B1%D8%B6%D8%A7_%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%A1_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_2023?View=18>"},{"line":37,"text":"استبيان الرضا عن الخدمات الالكترونية"},{"line":38,"text":"<http://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%B1%D8%B6%D8%A7_%D8%B9%D9%86_%E2%80%8F%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_%E2%80%8F?View=9>"},{"line":39,"text":"التقارير السنوية <https://www.cspd.gov.jo/Ar/List/التقارير_السنوية>"},{"line":40,"text":"خطط ومنهجيات <https://www.cspd.gov.jo/Ar/List/خطط_ومنهجيات>"},{"line":41,"text":"الخطة الاستراتيجية <https://www.cspd.gov.jo/AR/Pages/_الخطة__الاستراتيجية>"},{"line":42,"text":"دراسة تقييم الأثر <https://www.cspd.gov.jo/AR/List/دراسة_تقييم_الأثر>"},{"line":43,"text":"ميثاق تقديم الخدمة <https://www.cspd.gov.jo/Ar/Pages/ميثاق_تقديم_الخدمة>"},{"line":44,"text":"الموظفين المتميزين <https://www.cspd.gov.jo/Ar/Pages/الموظفين_المتميزين>"},{"line":45,"text":"المركز الإعلامي <javascript:void(0)>"},{"line":46,"text":"الأخبار <https://www.cspd.gov.jo/AR/Modules/News>"},{"line":47,"text":"البوم الصور <https://www.cspd.gov.jo/Ar/Modules/Photogallery>"},{"line":48,"text":"البوم الفيديو <https://www.cspd.gov.jo/Ar/Modules/Videogallery>"},{"line":49,"text":"اتصل بنا <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"},{"line":50,"text":"Search <javascript:WebForm_DoPostBackWithOptions(new WebForm_PostBackOptions(\"ctl00$ctl00$LinkButton2\", \"\", true, \"SearchGroup\", \"\", false, true))>"},{"line":51,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/reffresh.png"},{"line":52,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/plus.png"},{"line":53,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/minus.png"},{"line":54,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/star.png"},{"line":55,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/half-moon.png"},{"line":56,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/eye.png"},{"line":57,"text":"اكتب الكلمة الرئيسية هنا"},{"line":58,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/search.png"},{"line":59,"text":"English <javascript:__doPostBack('ctl00$ctl00$lnkBtnChangeLang','')>"},{"line":60,"text":"[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png <https://www.cspd.gov.jo/Default/Ar>"},{"line":61,"text":"الرئيسية <https://www.cspd.gov.jo/Default/Ar>"},{"line":62,"text":"بوابة التوظيف <https://www.cspd.gov.jo/AR/List/%D8%A7%D9%84%D9%88%D8%B8%D8%A7%D8%A6%D9%81?View=63>"},{"line":63,"text":"خدمات الموظفين <https://sites.google.com/view/kmscspd/homepage>"},{"line":64,"text":"خريطة الموقع <https://maps.app.goo.gl/R1sYtrYf8epsLaWQ7>"},{"line":65,"text":"منصة بخدمتكم <https://portal.jordan.gov.jo/wps/portal/Home/CMU/CMU?lang=ar&isFromLangChange=yes#/complaintVerification?type=Complaints>"},{"line":66,"text":"البورتال <https://eservice-cspd.gov.jo/>"},{"line":67,"text":"عن الدائرة <javascript:void(0)>"},{"line":68,"text":"نبذة تاريخية عن الدائرة <https://www.cspd.gov.jo/Ar/Pages/نبذة_تاريخية_عن_الدائرة> كلمة المدير العام <https://www.cspd.gov.jo/Ar/Pages/كلمة_المدير_العام> الرؤية والرسالة والقيم"},{"line":69,"text":"الجوهرية <https://www.cspd.gov.jo/Ar/Pages/الرؤية_والرسالة_والقيم_الجوهرية> المدراء العامون <https://www.cspd.gov.jo/AR/List/المدراء__العامون> الهيكل التنظيمي"},{"line":70,"text":"<https://www.cspd.gov.jo/Ar/Pages/الهيكل_التنظيمي>"},{"line":71,"text":"|"},{"line":72,"text":"الخدمات الالكترونية <https://www.cspd.gov.jo/AR/List/الخدمات_الالكترونية>"},{"line":73,"text":"|"},{"line":74,"text":"الخدمات <javascript:void(0)>"},{"line":75,"text":"دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات> دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"},{"line":76,"text":"|"},{"line":77,"text":"التشريعات <javascript:void(0)>"},{"line":78,"text":"القوانين <https://www.cspd.gov.jo/AR/Pages/_القوانين_> الانظمة <https://www.cspd.gov.jo/Ar/List/الانظمة> التعليمات <https://www.cspd.gov.jo/Ar/List/التعليمات>"},{"line":79,"text":"|"},{"line":80,"text":"مديريات الدائرة ومكاتبها <https://www.cspd.gov.jo/AR/List/مديريات_الدائرة_والمكاتب>"},{"line":81,"text":"|"},{"line":82,"text":"مركز المعلومات <javascript:void(0)>"},{"line":83,"text":"تقييم الموقع الإلكتروني"},{"line":84,"text":"<https://www.cspd.gov.jo/AR/Forms/%D8%AA%D9%82%D9%8A%D9%8A%D9%85_%D8%A7%D9%84%D9%85%D9%88%D9%82%D8%B9_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A?View=19> استبانة"},{"line":85,"text":"قياس رضا الشركاء الدائرة 2023"},{"line":86,"text":"<https://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D8%A7%D9%86%D8%A9_%D9%82%D9%8A%D8%A7%D8%B3_%D8%B1%D8%B6%D8%A7_%D8%A7%D9%84%D8%B4%D8%B1%D9%83%D8%A7%D8%A1_%D8%A7%D9%84%D8%AF%D8%A7%D8%A6%D8%B1%D8%A9_2023?View=18>"},{"line":87,"text":"استبيان الرضا عن الخدمات الالكترونية"},{"line":88,"text":"<http://www.cspd.gov.jo/AR/Forms/%D8%A7%D8%B3%D8%AA%D8%A8%D9%8A%D8%A7%D9%86_%D8%A7%D9%84%D8%B1%D8%B6%D8%A7_%D8%B9%D9%86_%E2%80%8F%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA_%D8%A7%D9%84%D8%A5%D9%84%D9%83%D8%AA%D8%B1%D9%88%D9%86%D9%8A%D8%A9_%E2%80%8F?View=9>"},{"line":89,"text":"التقارير السنوية <https://www.cspd.gov.jo/Ar/List/التقارير_السنوية> خطط ومنهجيات <https://www.cspd.gov.jo/Ar/List/خطط_ومنهجيات> الخطة الاستراتيجية"},{"line":90,"text":"<https://www.cspd.gov.jo/AR/Pages/_الخطة__الاستراتيجية> دراسة تقييم الأثر <https://www.cspd.gov.jo/AR/List/دراسة_تقييم_الأثر> ميثاق تقديم الخدمة"},{"line":91,"text":"<https://www.cspd.gov.jo/Ar/Pages/ميثاق_تقديم_الخدمة> الموظفين المتميزين <https://www.cspd.gov.jo/Ar/Pages/الموظفين_المتميزين>"},{"line":92,"text":"|"},{"line":93,"text":"المركز الإعلامي <javascript:void(0)>"},{"line":94,"text":"الأخبار <https://www.cspd.gov.jo/AR/Modules/News> البوم الصور <https://www.cspd.gov.jo/Ar/Modules/Photogallery> البوم الفيديو <https://www.cspd.gov.jo/Ar/Modules/Videogallery>"},{"line":95,"text":"|"},{"line":96,"text":"اتصل بنا <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"},{"line":97,"text":"|"},{"line":98,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeEn/Images/title-bullet.png"},{"line":99,"text":"دليل الخدمات"},{"line":100,"text":"الرئيسية <https://www.cspd.gov.jo/Default/Ar/>"},{"line":101,"text":"الخدمات"},{"line":102,"text":"دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"},{"line":103,"text":"تسجيل واقعة - قيد ولادة"},{"line":104,"text":"شارك"},{"line":105,"text":"<table>"},{"line":106,"text":"<tr><td colspan=\"2\">تسجيل واقعة / قيد ولادة</td></tr>"},{"line":107,"text":"<tr><td>الفئة المستفيدة</td><td>المواطنون الاردنيون والمقيمون الذين حصلت لهم واقعات على ارض المملكة</td></tr>"},{"line":108,"text":"<tr><td rowspan=\"2\">أماكن تقديم الخدمة</td><td>كافة مكاتب دائرة الاحوال المدنية والجوازات في المحافظات</td></tr>"},{"line":109,"text":"<tr><td>السفارات الاردنية والقنصليات في الخارج</td></tr>"},{"line":110,"text":"<tr><td rowspan=\"4\">شروط تقديم الخدمة</td><td>1. حضور احد المكلفين قانونيا .</td></tr>"},{"line":111,"text":"<tr><td>2. ان تكون ( شهادة / تبليغ الولادة) مصدق حسب الاصول من السفارة الاردنية ووزارة خارجية الدولة التي حدثت فيها الواقعة أو من وزارة الخارجية الأردنية وسفارة الدولة في"},{"line":112,"text":"المملكة.</td></tr>"},{"line":113,"text":"<tr><td>3. ان يكون قرار حكم قد اكتسب الدرجة القطعية من المحكمة المختصة</td></tr>"},{"line":114,"text":"<tr><td>4. إذا كان أحد الابوين أجنبي يجب أن يكون حاصل على رقم شخصي من ادارة الاقامة والحدود للاجانب من غير حملة الوثائق الاردنية المؤقتة(ابناء الضفة الغربية / أبناء غزة) أو احضار"},{"line":115,"text":"اثبات غير مقييم من مديرية الامن العام.</td></tr>"},{"line":116,"text":"<tr><td rowspan=\"9\">الوثائق المطلوبة للحصول على الخدمة</td><td>1. تبليغ الولادة مختوم وموقع من الجهة التي أشرفت على الولادة ومعبأ بجميع البيانات المطلوبة .</td></tr>"},{"line":117,"text":"<tr><td>2. شهادة الولادة الأجنبية و(الترجمة المعتمدة إذا كانت الوثيقة بلغة غير اللغة العربية).</td></tr>"},{"line":118,"text":"<tr><td>3. قرار الحكم القطعي من المحكمة المختصة (محكمة الصلح) للقيود.</td></tr>"},{"line":119,"text":"<tr><td>4. دفتر العائلة ساري المفعول إذا كان رب الأسرة أردنياً.</td></tr>"},{"line":120,"text":"<tr><td>5. إثبات الزوجية (عقد الزواج) إذا كان رب الأسرة غير أردني/ اثباتات جنسية.</td></tr>"}],"extraction_method":"generic_complete_HTML_body_text_with_tables_links_and_media_references","human_review_pending":false,"coverage_notes":["All retained HTML body text, navigation, service tables, links and image references are included. Scripts, styles, document-head metadata and hidden-input values are excluded.","External linked images, videos, documents and other websites are references; their bytes and any text visible only inside them are not included in this HTML capture.","One structural HTML page is represented here; numbered lines are generated from the entire body, not selected for the task."]}
```

### Retained API attempt outcome

```json
{
  "number": 3,
  "status": "processed",
  "response_id": "resp_04b69b03ff13f731016ae3bc4e41f887d1914d6fe0851f579e",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 8440,
    "output_tokens": 35,
    "total_tokens": 8475
  },
  "elapsed_seconds": 1.1913211370119825
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_04b69b03ff13f731016ae3bc4e41f887d1914d6fe0851f579e",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 8440,
    "input_tokens_details": {
      "cache_write_tokens": 4742,
      "cached_tokens": 3695
    },
    "output_tokens": 35,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 8475
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_04b69b03ff13f731016ae3bc4f01c087d1b48ccef502d32d5d",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-SRC-CSPD-BIRTH\",\"start_line\":121,\"max_lines\":100}",
  "call_id": "call_QNsQDixWIVx9AbpprsL1bu74",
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
  "id": "fc_04b69b03ff13f731016ae3bc4f01c087d1b48ccef502d32d5d",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-SRC-CSPD-BIRTH\",\"start_line\":121,\"max_lines\":100}",
  "call_id": "call_QNsQDixWIVx9AbpprsL1bu74",
  "name": "read_document"
}
```

#### Input item 8

**Tool result delivered to the model** — call ID `call_QNsQDixWIVx9AbpprsL1bu74`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"JO-SRC-CSPD-BIRTH","title":"تسجيل واقعة - قيد ولادة","url":"https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/20","media_type":"text/html","captured_at_utc":"2026-10-25T21:50:51.248371+00:00","sha256":"b1203fe2bb7cc3b9f8ca7e7e077f15d3f19ac52d73cd4a6a5d157b398900b88b","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[207]},"page":1,"total_lines":207,"start_line":121,"end_line":207,"next_line":null,"lines":[{"line":121,"text":"<tr><td>6. إثبات شخصية للمبلغ الذي يجب أن يكون أحد المكلفين قانونياً</td></tr>"},{"line":122,"text":"<tr><td>7. جواز السفر للأب / الأم غير الأردنية وصورة عنه مثبت علية الرقم الشخصي .</td></tr>"},{"line":123,"text":"<tr><td>8. البطاقات الامنية للاجئين السوريين</td></tr>"},{"line":124,"text":"<tr><td>9.إثبات النسب في حال كانت المدة بين واقعة الولادة وواقعة الزواج أقل من (182)يوم</td></tr>"},{"line":125,"text":"<tr><td colspan=\"2\">إجراءات تقديم الخدمة</td></tr>"},{"line":126,"text":"<tr><td colspan=\"2\">1. مراجعة مكتب خدمة الجمهور وإبراز الوثائق المطلوبة لتدقيقها واعتمادها والحصول على رقم الدور</td></tr>"},{"line":127,"text":"<tr><td colspan=\"2\">2. مراجعة موظف قبول المعاملات لمطابقة المعلومات مع الطلب المقدم وقبولها على النظام حسب الأصول.</td></tr>"},{"line":128,"text":"<tr><td colspan=\"2\">3. تحويل الطلب الى الدائرة القانونية اذا كان العمر فوق 18 سنة .</td></tr>"},{"line":129,"text":"<tr><td colspan=\"2\">4. مراجعة أمين الصندوق لاستيفاء الرسوم القانونية.</td></tr>"},{"line":130,"text":"<tr><td colspan=\"2\">5.تحويل الطلب الى قسم الطباعة لطباعة الشهادة</td></tr>"},{"line":131,"text":"<tr><td colspan=\"2\">6. تسليم الشهادة لمتلقي الخدمة بعد تسليم الوصل المالي إلى موظف التسليم.</td></tr>"},{"line":132,"text":"<tr><td>الزمن المستغرق لتقديم الخدمة</td><td>45 دقيقة</td></tr>"},{"line":133,"text":"<tr><td rowspan=\"7\">شركاء الخدمة</td><td>الجهات الطبية (تباليغ الولادة موقعة ومختومـة من الجهـة التي أشـرفت على الواقعة).</td></tr>"},{"line":134,"text":"<tr><td>السفارات الاردنية/وزارة الخارجية( شهادة الولادة الاجنبية مصدقة حسب الاصول ).</td></tr>"},{"line":135,"text":"<tr><td>محاكم الصلح ( قرار حكم اكتسب الدرجة القطعية)</td></tr>"},{"line":136,"text":"<tr><td>محاكم البداية ( قرار حكم اكتسب الدرجة القطعية للواقعات غير المثبتة)</td></tr>"},{"line":137,"text":"<tr><td>وزارة التنمية الإجتماعية</td></tr>"},{"line":138,"text":"<tr><td>وزارة الداخلية(الرقم الشخصي للأجانب ).</td></tr>"},{"line":139,"text":"<tr><td>دائرة المخابرات العامة( الموافقات الامنية لمن يلزمهم ذلك ).</td></tr>"},{"line":140,"text":"<tr><td rowspan=\"9\">ملاحظات</td><td>1. لا يسجل المولود غير الشرعي الا بموجب كتاب من وزارة التنمية الاجتماعية</td></tr>"},{"line":141,"text":"<tr><td>2. في حالة التوأم يقدم تبليغ لكل مولود على حدى وتدفع غرامة واحدة ان وجدت.</td></tr>"},{"line":142,"text":"<tr><td>3. اذا تم التبليغ عن الولادة بعد المدة القانونية بعد السنة الاولى من تاريخ الواقعة داخل المملكة وبعد سنتين خارجها على المبلغ الحصول على قرار حكم قطعي من المحكمة المختصة"},{"line":143,"text":"لتسجيل الواقعة مع استحقاق غرامة مقدارها (10دنانير ) على ذلك اما شهادة الولادة الاجنبية فتستبدل بغض النظر عن تاريخ صدورها.</td></tr>"},{"line":144,"text":"<tr><td>4. في حال داخل البلاد ومضى على التبليغ أكثر من ثلاثين يوماً وأقل من سنة فتدفع غرامه مقدارها عشرة دنانير.</td></tr>"},{"line":145,"text":"<tr><td>5. المكلفون قانونياً هم : الوالد أو الوالدة - أي من الأقارب البالغين حتى الدرجة الرابعة .</td></tr>"},{"line":146,"text":"<tr><td>8. الغرامة على التباليغ التي تصدر من الدول العربية/الاجنبية ومضى عليها 90 يوم فاكثر واقل من سنتين وليس على الشهادات الصادرة عن تلك الدول.</td></tr>"},{"line":147,"text":"<tr><td>9. في حال ورود تباليغ ولادة اجنبية ومضى عليها سنتين بحاجة الى قرار حكم وليس الشهادات</td></tr>"},{"line":148,"text":"<tr><td>10. يجب ان تكون التباليغ الصادرة عن القابلة القانونية مختومة وموقعة من نقابة الممرضين والممرضات والقابلات القانونيات.</td></tr>"},{"line":149,"text":"<tr><td>11. واقعات الولادة للأردنيين فوق سن 18 سنة تحول الى الدائرة القانونية لتسجيل الولادة وانشاء الرقم الوطني.</td></tr>"},{"line":150,"text":"<tr><td rowspan=\"2\">الرسوم</td><td>دينار واحد لاصدار الشهادة</td></tr>"},{"line":151,"text":"<tr><td>غرامة التأخير 10 دنانير اذا مضى على تاريخ حدوث الواقعة 30 يوم او اكثر داخل البلاد،90 يوم او اكثر خارج البلاد،وفي حال التوأم تعتبر غرامة واحدة</td></tr>"},{"line":152,"text":"</table>"},{"line":153,"text":"الخدمات"},{"line":154,"text":"دليل الخدمات <https://www.cspd.gov.jo/AR/List/_دليل__الخدمات>"},{"line":155,"text":"دليل النماذج <https://www.cspd.gov.jo/Ar/List/دليل_النماذج>"},{"line":156,"text":"كيف تقيم محتوى الصفحة؟"},{"line":157,"text":"مدونة السلوك الوظيفي <https://csb.gov.jo/web/index.php?option=com_k2&view=item&task=download&id=1565_581b94752373d50c8de76aa839504125&Itemid=406&lang=ar>"},{"line":158,"text":"روابط مفيدة <https://www.cspd.gov.jo/Ar/Modules/UsefulLinks>"},{"line":159,"text":"الاسئلة الاكثر تكرارا <https://www.cspd.gov.jo/AR/Modules/FAQ>"},{"line":160,"text":"نتائج استطلاع الرأي <https://www.cspd.gov.jo/Ar/Modules/Poll>"},{"line":161,"text":"منصة التوعية بالأمن السيبراني - Safe Online <https://safeonline.jo/Default/Ar>"},{"line":162,"text":"وسائل التواصل الاجتماعي"},{"line":163,"text":"[image: facebook] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/facebook(1).png <https://www.facebook.com/CSPD.JO>"},{"line":164,"text":"[image: twitter] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/twitter(1).png <https://twitter.com/Cspdgov_jordan>"},{"line":165,"text":"[image: YouTube] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/youtube-logo-png-white-3-1.png <https://www.youtube.com/channel/UCvyv0rj4bvfxjFdcI-GN5Tg>"},{"line":166,"text":"معلومات الاتصال <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"},{"line":167,"text":"[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"},{"line":168,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/20>"},{"line":169,"text":"[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"},{"line":170,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/20>"},{"line":171,"text":"تحميل التطبيق"},{"line":172,"text":"معلومات الاتصال"},{"line":173,"text":"الهاتف: +96265636666 <tel:+96265636666>"},{"line":174,"text":"الفاكس: +96225636657 <tel:+96225636657>"},{"line":175,"text":"الموقع: دائرة الأحوال المدنية والجوازات - عمان - طبربور - بجانب مشاغل الأمن العام."},{"line":176,"text":"اوقات الدوام في مكتب الخدمة المستعجلة في المبنى الرئيسي/طبربور: يكون الدوام صيفاً ابتداءً من الاول من شهر نيسان ولغاية الحادي والثلاثون من شهر ايلول من الساعة (11:00 صباحاً- 7:00"},{"line":177,"text":"مساءً)، ويكون الدوام شتاءً ابتداءً من الاول من شهر تشرين الاول ولغاية الحادي والثلاون من شهر آذار من الساعة (10:00 صباحاً - 6:00 مساءً)، ايام الجمع والسبت والعطل الرسمية من الساعة"},{"line":178,"text":"(10:00صباحاً - 2:00 بعد الظهر)"},{"line":179,"text":"اقرأ المزيد [image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/read-more.png <https://www.cspd.gov.jo/Ar/Pages/اتصل_بنا>"},{"line":180,"text":"تحميل التطبيق"},{"line":181,"text":"[image: iphone] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/company.png"},{"line":182,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/20>"},{"line":183,"text":"[image: android] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/android.png"},{"line":184,"text":"<https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/20>"},{"line":185,"text":"هذا الموقع يمكن تصفحه من خلال شاشة 768 ×1366"},{"line":186,"text":"يدعم مايكروسفت انترنت اكسبلورر+10 , جوجل كروم , فاير فوكس , سفاري"},{"line":187,"text":"البرامج اللازمة للتصفح: برنامج ادوبي ريدر"},{"line":188,"text":"عدد زوار الموقع: 11864024"},{"line":189,"text":"اخر تعديل: 25/10/2026"},{"line":190,"text":"للابلاغ عن اي مشكلة فنية يرجى التصال على مركز الاتصال الوطني هاتف رقم 5008080-06 او البريد الالكتروني ncc@nitc.gov.jo"},{"line":191,"text":"[image: تواصل بوابتك للتواصل مع الجهات الحكومية ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/tawasal-0.png <https://www.tawasal.gov.jo/>"},{"line":192,"text":"[image: Save OnLine] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/safeonline.jpg <https://safeonline.jo/Default/Ar>"},{"line":193,"text":"[image: حكومتي بخدمتي ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner2-0.jpg <https://jordan.gov.jo>"},{"line":194,"text":"[image: بخدمتكم لانه واجبنا] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footerbanner1-0-0.jpg <https://jordan.gov.jo/ar/custompages/onyourservice>"},{"line":195,"text":"[image: الخطة الوطنية الشاملة لحقوق الانسان] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo51.jpg"},{"line":196,"text":"<https://www.cspd.gov.jo/EBV4.0/Root_Storage/AR/الخطة_الوطنية_الشاملة_لحقوق_الإنسان_للأعوام_2016-2025.pdf>"},{"line":197,"text":"[image: حق الحصول على المعلومة ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo3.png <https://www.cspd.gov.jo/AR/ListDetails/_دليل__الخدمات/41/37>"},{"line":198,"text":"[image: رسالة عمان ] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/footer-logo4.png <http://ammanmessage.com/?lang=ar>"},{"line":199,"text":"[image: استثمر في الاردن] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/logo-0.png <https://invest.jo/home-page>"},{"line":200,"text":"سياسة الخصوصية <https://www.cspd.gov.jo/AR/Pages/سياسة_الخصوصية> شروط الاستخدام <https://www.cspd.gov.jo/AR/Pages/شروط_الاستخدام> إخلاء المسؤولية"},{"line":201,"text":"<https://www.cspd.gov.jo/AR/Pages/إخلاء_المسؤولية> حقوق النشر <https://www.cspd.gov.jo/AR/Pages/حقوق_النشر>"},{"line":202,"text":"جميع الحقوق محفوظة © 2026 دائرة الأحوال المدنية والجوازات"},{"line":203,"text":"تصميم وتطوير Echo Technology <http://echo.jo/>"},{"line":204,"text":"[image: Logo Image] https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_homepage/cspdlogo.png"},{"line":205,"text":"Content is not available in English languange"},{"line":206,"text":"Cancel <javascript:__doPostBack('ctl00$ctl00$btnCancel','')>"},{"line":207,"text":"[image] https://www.cspd.gov.jo/App_Themes/ThemeAr/Images/scroll-top.png"}],"extraction_method":"generic_complete_HTML_body_text_with_tables_links_and_media_references","human_review_pending":false,"coverage_notes":["All retained HTML body text, navigation, service tables, links and image references are included. Scripts, styles, document-head metadata and hidden-input values are excluded.","External linked images, videos, documents and other websites are references; their bytes and any text visible only inside them are not included in this HTML capture.","One structural HTML page is represented here; numbered lines are generated from the entire body, not selected for the task."]}
```

### Retained API attempt outcome

```json
{
  "number": 4,
  "status": "processed",
  "response_id": "resp_04b69b03ff13f731016ae3bc4f9fb087d1af7ca835c1f80941",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 12265,
    "output_tokens": 27,
    "total_tokens": 12292
  },
  "elapsed_seconds": 1.8352019719895907
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_04b69b03ff13f731016ae3bc4f9fb087d1af7ca835c1f80941",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 12265,
    "input_tokens_details": {
      "cache_write_tokens": 3825,
      "cached_tokens": 8437
    },
    "output_tokens": 27,
    "output_tokens_details": {
      "reasoning_tokens": 0
    },
    "total_tokens": 12292
  },
  "incomplete_details": null
}
```

### Model output

#### Output item 1

**Model function request:**

```json
{
  "id": "fc_04b69b03ff13f731016ae3bc5090c087d1a8c2e5b86c9fb677",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-SRC-CSPD-BIRTH-FORM\"}",
  "call_id": "call_46S7Ohce3MWys1T0o1mWGC4e",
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
  "id": "fc_04b69b03ff13f731016ae3bc5090c087d1a8c2e5b86c9fb677",
  "type": "function_call",
  "status": "completed",
  "arguments": "{\"document_id\":\"JO-SRC-CSPD-BIRTH-FORM\"}",
  "call_id": "call_46S7Ohce3MWys1T0o1mWGC4e",
  "name": "read_document"
}
```

#### Input item 10

**Tool result delivered to the model** — call ID `call_46S7Ohce3MWys1T0o1mWGC4e`. The block is the exact `output` string from this request.

```text
{"document":{"document_id":"JO-SRC-CSPD-BIRTH-FORM","title":"نموذج تسجيل واقعة الولادة/قيد الولادة لمن له قيد/ لمن ليس له قيد","url":"https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%AA%D8%A8%D9%84%D9%8A%D8%BA_%D9%88%D9%84%D8%A7%D8%AF%D8%A9.pdf","media_type":"application/pdf","captured_at_utc":"2026-10-25T21:50:51.249764+00:00","sha256":"6134ff560e4359cdda74f6eb015cc77ffa7069b7e9ba24e2a38a601a20d57965","publication_date":null,"effective_from":null,"effective_until":null,"page_count":1,"page_line_counts":[34]},"page":1,"total_lines":34,"start_line":1,"end_line":34,"next_line":null,"lines":[{"line":1,"text":"نموذج رقم : CIVIL-BIR-05"},{"line":2,"text":"المملكة الأردنية الهاشمية"},{"line":3,"text":"وزارة الداخلية"},{"line":4,"text":"دائرة الأحوال المدنية والجوازات"},{"line":5,"text":"مكتب احوال وجوازات................"},{"line":6,"text":"نموذج تسجيل واقعة الولادة/قيد الولادة"},{"line":7,"text":"لمن له قيد/ لمن ليس له قيد"},{"line":8,"text":"ملاحظة"},{"line":9,"text":"يجب التبليغ عن الولادة خلال 30 يوماً"},{"line":10,"text":"وغير ذلك يستوفى غرامة (10) دنانير"},{"line":11,"text":"<tr><td>رقم التبليغ :</td><td></td></tr>"},{"line":12,"text":"<tr><td>اسم المولود</td><td></td><td>الرقم الوطني / الشخصي</td><td></td></tr>"},{"line":13,"text":"<tr><td>الجنس</td><td></td><td>فرد/توأم</td><td></td><td>فصيلة الدم</td><td></td></tr>"},{"line":14,"text":"<tr><td>تاريخ الولادة رقماً</td><td>/ / </td><td>وقت الولادة</td><td>الدقيقة ( ) الساعة ( )</td></tr>"},{"line":15,"text":"<tr><td>تاريخ الولادة ( بالحروف )</td><td></td></tr>"},{"line":16,"text":"<tr><td>دولة الولادة</td><td></td><td>مكان الولادة</td><td></td></tr>"},{"line":17,"text":"<tr><td>الرقم الوطني /الشخصي للأب</td><td></td><td>اسم الأب</td><td></td><td></td><td></td><td></td></tr>"},{"line":18,"text":"<tr><td>جنسية الأب</td><td></td><td>ديانة الأب</td><td></td></tr>"},{"line":19,"text":"<tr><td>الرقم الوطني /الشخصي للام</td><td></td><td>اسم الام</td><td></td><td></td><td></td><td></td></tr>"},{"line":20,"text":"<tr><td>جنسية الام</td><td></td><td>ديانة الام</td><td></td></tr>"},{"line":21,"text":"<tr><td>الجهة المشرفة على الولادة</td><td>مستشفى عام □</td><td>مستشفى خاص □</td><td>عيادة خاصة □</td><td>قابلة قانونية □</td><td>غير ذلك</td></tr>"},{"line":22,"text":"<tr><td>اسم الجهة المشرفة على الولادة</td><td></td><td>الخاتم الرسمي للجهة</td></tr>"},{"line":23,"text":"<tr><td>اسم الطبيب..................................................</td><td>التوقيع...........................................................</td></tr>"},{"line":24,"text":"<tr><td>الخاتم الرسمي للطبيب ..........................................</td><td>التاريخ ....../....../.........</td></tr>"},{"line":25,"text":"<tr><td>الرقم الوطني/الشخصي للمبلغ</td><td></td><td>اسم المبلغ</td><td></td><td></td><td></td><td></td></tr>"},{"line":26,"text":"<tr><td>صفة المبلغ</td><td></td><td>رقم ونوع وثيقة إثبات الشخصية</td><td></td></tr>"},{"line":27,"text":"<tr><td>رقم هاتف المبلغ</td><td></td><td>توقيع المبلغ</td><td></td></tr>"},{"line":28,"text":"<tr><td>اسم المحكمة:...............................</td><td>رقم القرار:.............................</td><td>تاريخ القرار:.........../....../........</td></tr>"},{"line":29,"text":"لاستعمال الدائرة الرسمي"},{"line":30,"text":"مكتب الواقعة:......................................"},{"line":31,"text":"<tr><td>الجـــــــزء:</td><td>الرقم:</td><td>تاريخ التسجيل:........./......./.......</td></tr>"},{"line":32,"text":"<tr><td>مكتب القيد المدني(للأردني فقط)............................</td><td>رقم القيد المدني:........................</td></tr>"},{"line":33,"text":"<tr><td>موظف القبول</td><td>الصندوق</td><td>الأدخال والتدقيق</td><td>أمين المكتب</td></tr>"},{"line":34,"text":"• يجب على الاجنبي( الاب / الام /المبلغ) الحصول على الرقم الشخصي من خلال مديرية الاقامة والحدود"}],"extraction_method":"full_page_AI_visual_transcription_with_separate_uncertainty_metadata_human_review_pending","human_review_pending":true,"coverage_notes":["All readable text on the one native PDF page is visually transcribed: header, general note, all blank field labels/options, court fields, official-use section and footer.","AI visual transcription; independent human Arabic/transcription review remains pending. This is not an official transcription.","Tabs serialize table cells right-to-left, including empty values. Printed unchecked boxes use □. Dotted blank rules and date separators are normalized; pixel geometry and exact dot counts are not reproduced.","The page is readable; no invented text replaces an unreadable clause. Subtle orthography/diacritics and field geometry remain review limitations.","Original PDF creation metadata does not establish current applicability or an effective date."]}
```

### Retained API attempt outcome

```json
{
  "number": 5,
  "status": "processed",
  "response_id": "resp_04b69b03ff13f731016ae3bc514e0487d199fef2ecb2e74fb6",
  "model": "gpt-6-astra",
  "usage": {
    "input_tokens": 13850,
    "output_tokens": 2337,
    "total_tokens": 16187
  },
  "elapsed_seconds": 27.610138240997912
}
```

### Provider response metadata and usage

```json
{
  "id": "resp_04b69b03ff13f731016ae3bc514e0487d199fef2ecb2e74fb6",
  "model": "gpt-6-astra",
  "status": "completed",
  "usage": {
    "input_tokens": 13850,
    "input_tokens_details": {
      "cache_write_tokens": 1585,
      "cached_tokens": 12262
    },
    "output_tokens": 2337,
    "output_tokens_details": {
      "reasoning_tokens": 70
    },
    "total_tokens": 16187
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
  "id": "msg_04b69b03ff13f731016ae3bc53fa1887d19f1926a0a5024e99",
  "type": "message",
  "status": "completed",
  "content": [
    {
      "type": "output_text",
      "annotations": [],
      "logprobs": [],
      "text": "## دليل مقارن لوثائق إثبات الولادة\n\n**التمييز الأساسي:** تفرّق إرشادات الخدمة بين **تبليغ الولادة** و**شهادة الولادة الأجنبية**؛ فالتبليغ المتأخر قد يستوجب غرامة وحكماً قضائياً، بينما تنص الإرشادات على استبدال الشهادة الأجنبية بغض النظر عن تاريخ صدورها، وتستثنيها من أحكام التأخير المذكورة للتباليغ. [JO-SRC-CSPD-BIRTH#p1:L142-L147]\n\n### 1. تبليغ ولادة حدثت داخل المملكة\n\n- **وثيقة الإثبات:** تبليغ مكتمل البيانات، مختوم وموقّع من الجهة التي أشرفت على الولادة. وإذا صدر عن قابلة قانونية، فيجب أن يكون مختوماً وموقّعاً من نقابة الممرضين والممرضات والقابلات القانونيات. لا تذكر الإرشادات لهذا التبليغ المحلي تصديقاً قنصلياً أو ترجمة. [JO-SRC-CSPD-BIRTH#p1:L116-L117] [JO-SRC-CSPD-BIRTH#p1:L148-L148]\n- **المهلة والغرامة:** يذكر النموذج التبليغ خلال **30 يوماً**، وإلا تُستوفى غرامة **10 دنانير**. وتقول ملاحظات الخدمة إن الغرامة تُدفع إذا مضى أكثر من ثلاثين يوماً وأقل من سنة؛ أما بند الرسوم فيصوغ الحد بأنه **30 يوماً أو أكثر من تاريخ حدوث الواقعة**. لذا توجد مغايرة لفظية عند اليوم الثلاثين نفسه لا تحسمها الوثائق المتاحة. [JO-SRC-CSPD-BIRTH-FORM#p1:L8-L10] [JO-SRC-CSPD-BIRTH#p1:L144-L144] [JO-SRC-CSPD-BIRTH#p1:L151-L151]\n- **الحكم القضائي:** عند التبليغ بعد السنة الأولى من تاريخ الواقعة داخل المملكة، يلزم **قرار حكم قطعي من المحكمة المختصة** مع غرامة 10 دنانير. وتسمّي قائمة الوثائق محكمة الصلح بالنسبة إلى «القيود». أما الفترة المذكورة بين الثلاثين يوماً والسنة فتذكر الإرشادات فيها الغرامة دون اشتراط حكم بسبب هذا التأخير وحده. [JO-SRC-CSPD-BIRTH#p1:L118-L118] [JO-SRC-CSPD-BIRTH#p1:L142-L144]\n\n### 2. تبليغ ولادة وارد من الخارج\n\n- **وثيقة الإثبات:** ينطبق عليه الوصف العام للتبليغ: مكتمل البيانات ومختوم وموقّع من الجهة المشرفة على الولادة. ويُشترط تصديق شهادة/تبليغ الولادة حسب الأصول بإحدى الصيغتين الواردتين في الخدمة:\n  1. **السفارة الأردنية ووزارة خارجية الدولة التي حدثت فيها الواقعة**؛ أو\n  2. **وزارة الخارجية الأردنية وسفارة تلك الدولة في المملكة**.  \n  ولا تفصّل الصفحة ترتيب إجراءات التصديق. [JO-SRC-CSPD-BIRTH#p1:L111-L116]\n- **الترجمة:** النص الصريح عن «الترجمة المعتمدة» وارد مع **شهادة الولادة الأجنبية**، وليس مع التبليغ الأجنبي بصورة مستقلة؛ لذلك لا تكفي الأدلة للجزم بتفاصيل اشتراط ترجمة التبليغ الأجنبي أو جهة اعتمادها. [JO-SRC-CSPD-BIRTH#p1:L117-L117]\n- **المهلة والغرامة:** تُفرض غرامة **10 دنانير** على التباليغ الصادرة من الدول العربية أو الأجنبية التي مضى عليها **90 يوماً فأكثر وأقل من سنتين**. وبند الرسوم يحسب حد التسعين يوماً من تاريخ حدوث الواقعة خارج البلاد؛ فلا ينبغي افتراض أن صدور تبليغ جديد يعيد بدء المهلة. [JO-SRC-CSPD-BIRTH#p1:L146-L146] [JO-SRC-CSPD-BIRTH#p1:L151-L151]\n- **الحكم القضائي:** تنص الخدمة على الحاجة إلى حكم إذا مضت على التبليغ الأجنبي سنتان، وتذكر القاعدة العامة للتبليغ بعد سنتين خارج المملكة اشتراط **حكم قطعي** مع غرامة 10 دنانير. وتستثني الشهادات من هذا الحكم الخاص بالتباليغ. [JO-SRC-CSPD-BIRTH#p1:L142-L143] [JO-SRC-CSPD-BIRTH#p1:L147-L147]\n\n### 3. شهادة ولادة أجنبية\n\n- **وثيقة الإثبات والتصديق:** تُقدّم شهادة الولادة الأجنبية، مصدّقة حسب الأصول وفق مساري التصديق أعلاه. [JO-SRC-CSPD-BIRTH#p1:L111-L112] [JO-SRC-CSPD-BIRTH#p1:L117-L117] [JO-SRC-CSPD-BIRTH#p1:L134-L134]\n- **الترجمة:** تُرفق **ترجمة معتمدة إذا كانت الوثيقة بغير العربية**. لا يحدد النص المتاح جهة اعتماد الترجمة أو سلسلة تصديقاتها التفصيلية. [JO-SRC-CSPD-BIRTH#p1:L117-L117]\n- **المهلة وغرامة التأخير:** تقول الخدمة إن الشهادة الأجنبية **«تستبدل بغض النظر عن تاريخ صدورها»**، وإن الغرامة المذكورة للتباليغ ليست على الشهادات الصادرة عن تلك الدول. وهذا استثناء متعلق بالتأخير، لا إعفاء من متطلبات التصديق أو الترجمة. [JO-SRC-CSPD-BIRTH#p1:L142-L146]\n- **الحكم القضائي:** لا يُطلب الحكم **لمجرد مرور سنتين على الشهادة**؛ فالنص يخص التباليغ بذلك، «وليس الشهادات». ولا يعني هذا استبعاد الحاجة إلى القضاء لأسباب أخرى غير التأخير؛ فالصفحة تذكر أيضاً أحكاماً للواقعات غير المثبتة دون تفصيل جميع حالاتها. [JO-SRC-CSPD-BIRTH#p1:L147-L147] [JO-SRC-CSPD-BIRTH#p1:L135-L136]\n\n**تنبيهان مشتركان:** رسم إصدار الشهادة **دينار واحد**، وهو غير غرامة التأخير. وفي التوأم يُقدّم تبليغ مستقل لكل مولود، لكن تُدفع غرامة واحدة إن وجدت. كما أن الإحالة إلى الدائرة القانونية لمن تجاوز 18 سنة إجراء مذكور في الخدمة، وليست بذاتها نصاً يوجب حكماً قضائياً لكل شهادة أجنبية قديمة. [JO-SRC-CSPD-BIRTH#p1:L141-L141] [JO-SRC-CSPD-BIRTH#p1:L149-L151]\n\n## نموذج التبليغ الرسمي ومحتواه\n\n[تحميل النموذج الرسمي من موقع الدائرة — PDF](https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%AA%D8%A8%D9%84%D9%8A%D8%BA_%D9%88%D9%84%D8%A7%D8%AF%D8%A9.pdf)\n\nعنوانه **«نموذج تسجيل واقعة الولادة/قيد الولادة — لمن له قيد/لمن ليس له قيد»**، ورقمه **CIVIL-BIR-05**. [JO-SRC-CSPD-BIRTH-FORM#p1:L1-L7] ويطلب:\n\n- **بيانات المولود والواقعة:** رقم التبليغ، الاسم، الرقم الوطني/الشخصي، الجنس، فرد أو توأم، فصيلة الدم، تاريخ الولادة بالأرقام والحروف، وقتها، ودولتها ومكانها. [JO-SRC-CSPD-BIRTH-FORM#p1:L11-L16]\n- **بيانات الوالدين:** اسم كل منهما، رقمه الوطني/الشخصي، جنسيته وديانته. [JO-SRC-CSPD-BIRTH-FORM#p1:L17-L20]\n- **الإثبات الطبي:** نوع الجهة المشرفة واسمها وخاتمها الرسمي، واسم الطبيب وتوقيعه وخاتمه الرسمي والتاريخ. [JO-SRC-CSPD-BIRTH-FORM#p1:L21-L24]\n- **بيانات المبلّغ وتوقيعه:** اسمه ورقمه الوطني/الشخصي وصفته، رقم وثيقة إثبات شخصيته ونوعها، هاتفه وتوقيعه. وتحدد الخدمة المكلفين قانونياً بالوالد أو الوالدة أو أحد الأقارب البالغين حتى الدرجة الرابعة. [JO-SRC-CSPD-BIRTH-FORM#p1:L25-L27] [JO-SRC-CSPD-BIRTH#p1:L145-L145]\n- **حقول الحكم والاستعمال الرسمي:** اسم المحكمة ورقم القرار وتاريخه؛ ثم مكتب الواقعة وبيانات التسجيل والقيد، وخانات موظف القبول والصندوق والإدخال والتدقيق وأمين المكتب. وجود حقول المحكمة لا يعني وجوب حكم في كل حالة. ويورد النموذج تنبيهاً بشأن حصول الأجنبي، أباً أو أماً أو مبلّغاً، على الرقم الشخصي من مديرية الإقامة والحدود. [JO-SRC-CSPD-BIRTH-FORM#p1:L28-L34]\n\n### كيف تُفهم ملاحظة «30 يوماً وغرامة 10 دنانير»؟\n\nهي **ملاحظة موجزة لا تستوعب جميع الحالات**: تُقرأ مع تفصيل الخدمة الذي يميز بين التبليغ المحلي وحدّه البالغ 30 يوماً، والتبليغ الخارجي وحدّه البالغ 90 يوماً، ويستثني الشهادات الأجنبية من غرامة التباليغ. كذلك لا تعني الملاحظة أن دفع عشرة دنانير يكفي مهما طال التأخير؛ فالتبليغ بعد سنة داخل المملكة أو بعد سنتين خارجها يستلزم الحكم وفق التفصيل السابق. [JO-SRC-CSPD-BIRTH-FORM#p1:L8-L10] [JO-SRC-CSPD-BIRTH#p1:L142-L151]\n\n*حدود الدليل:* المقارنة مبنية على النسختين المتاحتين من صفحة الخدمة والنموذج، وليست تحققاً مباشراً من تحديثات الموقع. ولا تكفيان لتحديد تاريخ نفاذ هذه التعليمات أو حسم فروق الصياغة عند الحدود الزمنية الدقيقة."
    }
  ],
  "phase": "final_answer",
  "role": "assistant"
}
```

## Recorded episode outcome

```json
{
  "termination": "agent_error",
  "usage": {
    "tool_calls": 4,
    "agent_steps": 4,
    "user_turns": 0,
    "input_tokens": 41519,
    "output_tokens": 2443,
    "total_tokens": 43962,
    "cost_usd": null,
    "measurement_status": "provider_reported",
    "agent_inference_attempts": 5,
    "cost_basis": "not_verified",
    "usage_coverage": "complete",
    "observed_usage": {
      "input_tokens": 41519,
      "output_tokens": 2443,
      "total_tokens": 43962
    }
  },
  "input_files_unchanged_during_run": true
}
```

The private run record may contain tool results generated after the last API request. They are not shown here as model-observed unless they appear in a retained request. Consult the run's pending evaluation and saved artifacts separately; this walkthrough assigns no grade.
