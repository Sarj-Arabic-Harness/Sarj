# Version 2 API pair: technical audit

Both actual `gpt-6-astra` episodes completed, and all audited controls passed. This audit verifies input boundaries, source observations, continuation history and recorded measurements. It is AI-assisted technical review, not independent human grading.

| Measurement | Arabic tools | English tools |
| --- | ---: | ---: |
| API requests | 6 | 6 |
| Tool calls | 5 | 5 |
| Source documents read | 4 | 4 |
| Passages observed | 11 | 11 |
| Final-answer characters | 3396 | 3477 |
| Tool errors | 0 | 0 |
| input_tokens | 20,212 | 18,604 |
| output_tokens | 1,358 | 1,446 |
| total_tokens | 21,570 | 20,050 |

Both episodes listed the collection, then read the electronic introduction, leaflet, request form and civil-office entry, followed by an Arabic final answer. All 11 retained passages were observed. No prescribed source list was supplied in the initial prompt.

The first requests contain the same short Arabic instruction, the same neutral Arabic limits, and the same plain Arabic user question. Only the selected native tool documentation differs. No private reference answer, scoring criteria, source IDs or source passages occur in the initial request. Stable function names, field names and executable schemas remain identical.

Each later request was reconstructed exactly from its own preceding request, provider output and actual local tool result. Function-call identifiers match their returned observations; no cross-episode history was introduced. Both source states remained unchanged. The native tool list contains only the two source functions; no hosted browser, shell or other built-in tool was offered.

The entire input-file manifest matches the prespecified plan, both retained snapshots and the current files. Every record digest matches its pending evaluation and unfilled human-review template. All three automatic checks passed. Semantic/Quality judgments and formal task success remain pending.

Actual token totals include repeated conversation inputs. Arabic used 1,520 more total tokens in this single pair, which does not establish a general language effect. No translated error recovery was exercised because no tool error occurred. Cost remains unknown.

Evidence: [prespecified plan](plan.json), [machine-readable audit and artifact hashes](comparison.json), [Arabic first request](ar/api_calls/001.request.json), [English first request](en/api_calls/001.request.json), [Arabic record](ar/record.json), [English record](en/record.json), [Arabic pending evaluation](ar/evaluation.pending.json), [English pending evaluation](en/evaluation.pending.json).
