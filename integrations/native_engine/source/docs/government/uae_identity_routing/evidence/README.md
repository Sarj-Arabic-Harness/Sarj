# Retained UAE identity-service evidence

These three files are byte-exact copies of the official HTML captured in the second government source audit on 25 October 2026 (UTC timestamps below). No website was re-fetched and no missing document or clause was synthesized for this specification. The originals were verified against the recorded byte counts and SHA-256 digests before copying.

| Source | Capture time (UTC) | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| [AE-SRC-UAE-IDENTITY](uae_emirates_id_20261025.html) ([official page](https://u.ae/ar/information-and-services/visa-and-emirates-id/emirates-id)) | 2026-10-25T21:51:30.626725+00:00 | 98,063 | `22b855862e7492e234a294805341680fdf24d5befb68f85fde6e0da9d5a6ae17` |
| [AE-SRC-ICP-ID-REPLACEMENT](icp_replacement_20261025.html) ([official page](https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5b)) | 2026-10-25T21:51:30.628567+00:00 | 616,068 | `83102e702164144ef90186669ce8604200fba5c85e8164985699dd3e0f1c8fef` |
| [AE-SRC-ICP-ID-RENEWAL](icp_renewal_20261025.html) ([official page](https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5d)) | 2026-10-25T21:51:30.629073+00:00 | 624,468 | `93c5d607c538e1c31b69efba4377a3cc9219230c4312950c8f9b1931ff8609ef` |

The local `.gitattributes` disables text conversion and textual diffs for HTML, preserving original bytes in Git. Original public scripts, styles and other page data are retained as evidence; they are not executed by the source verifier or proposed task tools.

## Extracted evidence and category structure

The [source map](../source_map.json) contains 20 quotations of complete selected structural nodes: six portal sections, six replacement sections/cards, and eight renewal sections/cards. It retains all three renewal applicant-category terms, common channels and steps, the Resident document lists, and the related-service cards. Original HTML retains all other page content. This is a declared excerpt collection, not a full-site browser.

Text normalization decodes HTML entities, joins DOM text nodes with spaces and collapses whitespace. It does not paraphrase, repair spelling or remove clauses within the selected node. Repeated display/tooltip wording in service steps is retained. The replacement page uses literal category code `GCCcitizens`; renewal uses `GCCCitizen`. The case/spelling difference is preserved and each code is bound to its actual Arabic option label and section class.

The common renewal steps mention urgent collection. The actual Resident renewal terms do not contain the urgent-service visit clause; that clause belongs to Citizen and GCC sections. Together with the portal’s explicit category restriction, the retained evidence does not present an urgent-renewal contradiction for the requested non-GCC resident scope. Flattening category sections would lose this distinction.

The renewal page’s related-service card repeats replacement’s original-validity statement. This evidence is retained, so a sufficient answer may use the portal and renewal document without reading replacement separately. No fixed reading order or three-document requirement follows from the collection.

## Verification and visibility

From the repository root:

```bash
python3 docs/government/uae_identity_routing/verify_sources.py
```

The verifier checks each raw file’s byte count/hash, exact normalized text under its structural selector, actual heading, category-option label and section-class binding, and the related-service anchor. Category scope is derived from the actual customer-classification selector and node classes, so removing a category, dropping one common-category label or falsely relabelling a scoped section as shared text is rejected. Missing, altered or structurally mismatched evidence fails; there is no synthesized fallback. Verification is software evidence, not administrative correctness or human approval.

The full source map is private construction material. A future tool response must whitelist the documented public metadata and passage fields, strip structural locators and local paths, and exclude `private_construction_notes`. The public passage heading, category and quotation describe the actual source, not the reference answer.

Capture timestamps and page/footer update labels do not establish legal effective dates or current applicability. No actual applicant, filled form, official transaction state or government API is supplied. Independent source/Arabic interpretation and source-use clearance remain pending for the approximately ten-task human-review checkpoint. Public accessibility alone is not an open-data licence.
