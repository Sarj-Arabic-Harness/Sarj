# Complete retained DGCS documents

The active task exposes all retained text through arbitrary page/line reads and query-driven search. The six documents contain six addressable pages and 285 lines. Addresses identify positions; they are not an evidence whitelist.

| Document | Representation | Lines |
| --- | --- | ---: |
| Identity service mechanism | Entire retained HTML body | 83 |
| Identity card page | Entire retained HTML body | 103 |
| Identification affidavit | Complete one-page PDF visual transcription | 29 |
| Card collection request | Complete one-page PDF visual transcription | 30 |
| Fingerprint inability affidavit | Complete one-page PDF visual transcription | 12 |
| Fingerprint verification request | Complete one-page PDF visual transcription | 28 |

[Complete text with line addresses](complete_text.md) is generated from the retained originals and complete-page transcripts. HTML extraction reuses the pinned, task-independent renderer from Task 1 and verifies coverage of all 344 nonempty body text nodes. It includes navigation, announcements, form labels/options, complete tables, links and image references. Linked resources are references unless their actual bytes are separately retained in the collection.

All four PDFs have one native page. [Full-page visual transcripts](pdf_pages/) were made by inspecting the retained page images, including headers, blank labels, notes, signatures, photograph boxes and stamp labels. Original PDF bytes and existing full-page images remain unchanged under [evidence](../evidence/). No person, signature or stamp was filled in.

PDF transcription is AI-assisted and **awaits independent human verification**. Fine orthography, diacritics and the identification form's photograph-box words deserve inspection. Dotted blanks and date separators are normalized; page geometry and exact typography are not reproduced. These transcripts are not official transcriptions and hashes do not establish accuracy or current legal applicability.

Reproduce and verify every original, image, transcript and generated line:

```bash
python3 -m domains.government.scenarios.lb_identity_replacement.build_full_corpus --check
```

Omit `--check` to rebuild only the generated JSON/text. Neither task wording nor private reference criteria are read by the builder.
