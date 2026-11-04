# Actual-source register for the Lebanon government work

This directory records source discovery and evidence admission. Six actual DGCS resources have been retrieved and retained under [evidence/dgcs_20261025](evidence/dgcs_20261025/README.md), with their source URLs, retrieval times, byte counts, and SHA-256 hashes in the manifest. Capture integrity is verified; independent administrative review and release clearance remain pending.

| File | Meaning |
| --- | --- |
| [manifest.json](manifest.json) | Captured source records, unresolved candidates, and the empty independently admitted-source list. |
| [access_log.json](access_log.json) | Historical denials, successful DGCS retry, and distinct ministry/municipal failures. |
| [Evidence](evidence/dgcs_20261025/README.md) | Six original source captures; no reconstructed or invented documents. |

The DGCS publisher identity is evidenced by its actual page title/footer and direct document links. Other candidates remain unverified because no origin content was retrieved. In particular, the Beirut candidate does not choose the municipality for the benchmark. Its latest response is HTTP503 with an upstream connection timeout, distinct from a CONNECT403 access denial.

The original six bare/www domain settings are now saved, and `www.dgcs.gov.lb` is reachable. DGCS's homepage also contains an actual link to `http://www.moim.gov.lb`; its HTTPS version failed at CONNECT. Additions for `www.moim.gov.lb` and `moim.gov.lb` are saved in a new draft, preserving the existing rules and package-manager preset. The bare host is a companion access entry, not a separately verified source or observed redirect. A draft save does not apply runtime access. After relevant settings are saved/applied, retry through the normal platform route; propagation may be asynchronous. Publication separately activates the saved environment version and snapshots prepared filesystem state; the draft tool reported that publication is required.

Continue preserving actual source bytes and recording their hash, origin, retrieval time, relevant passages, version/applicability evidence, and review status according to the [admission protocol](../../../docs/government/release_protocol.md). Proxy error bodies are diagnostic records and are never admitted as official documents. Published stamp amounts differ between the retrieved leaflet/form and procedure page; the [candidate brief](../../../docs/government/history/task1/civil_extract_candidate.md) records the discrepancy without inventing a current fee.

No invented fees, deadlines, document requirements, citizen records, forms, APIs, source translations, or earlier document versions may substitute for missing evidence. The pre-existing fictional government fixture is excluded.
