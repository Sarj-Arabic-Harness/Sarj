# Retained UAE identity-service evidence

These three files are byte-exact copies of the official HTML captured in the second government source audit on 25 October 2026 (UTC timestamps below). No website was re-fetched and no missing document or clause was synthesized for this task package. The originals were verified against the recorded byte counts and SHA-256 digests before copying.

| Source | Capture time (UTC) | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| [AE-SRC-UAE-IDENTITY](uae_emirates_id_20261025.html) ([official page](https://u.ae/ar/information-and-services/visa-and-emirates-id/emirates-id)) | 2026-10-25T21:51:30.626725+00:00 | 98,063 | `22b855862e7492e234a294805341680fdf24d5befb68f85fde6e0da9d5a6ae17` |
| [AE-SRC-ICP-ID-REPLACEMENT](icp_replacement_20261025.html) ([official page](https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5b)) | 2026-10-25T21:51:30.628567+00:00 | 616,068 | `83102e702164144ef90186669ce8604200fba5c85e8164985699dd3e0f1c8fef` |
| [AE-SRC-ICP-ID-RENEWAL](icp_renewal_20261025.html) ([official page](https://icp.gov.ae/services-details/?serviceid=64afe3c1035448005bd52e5d)) | 2026-10-25T21:51:30.629073+00:00 | 624,468 | `93c5d607c538e1c31b69efba4377a3cc9219230c4312950c8f9b1931ff8609ef` |

The local `.gitattributes` disables text conversion and textual diffs for HTML, preserving original bytes in Git. Original public scripts, styles and other page data are retained as evidence; they are not executed by the source verifier or task tools.

## Extracted evidence and category structure

The [full corpus](../full_sources.json) exposes every retained HTML body through 188 portal lines, 317 replacement lines and 361 renewal lines. The [readable text](../documents/complete_text.md) is mechanically generated independently of the question and private answer. All nonempty body text, links, media references and category branches are included. Scripts, styles, head metadata and hidden-input values are excluded; external linked resources are references only.

Source category scope is stored in the original DOM. The generic extraction preserves every dropdown option value/label and adds exact opening/closing tag/class markers around every element whose class matches any option value. This includes unrelated fees, document requirements and fines, not just task-relevant conditions. The differing original codes `GCCcitizens` and `GCCCitizen` remain unchanged. No authored category interpretation is inserted into tool output.

Run the reproducible integrity/coverage check from the repository root:

```bash
python3 -m domains.government.scenarios.ae_identity_service_routing.build_full_corpus --check
```

The verifier hashes all original bytes, reproduces the complete body extraction and compares every line and generated file. It reads no private reference, task question or curated source map. The model can search or read any range and cite any supporting observed lines. Original paths, private criteria and reviewer mappings remain outside tool observations.

Capture timestamps and page/footer update labels do not establish legal effective dates or current applicability. No actual applicant, filled form, official transaction state or government API is supplied. Independent source/Arabic interpretation and source-use clearance remain pending for the approximately ten-task human-review checkpoint. Public accessibility alone is not an open-data licence.
