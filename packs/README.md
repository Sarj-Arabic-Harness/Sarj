# Trusted evaluation packs

The active focused bilingual development draft is documented in [curated/README.md](../curated/README.md), with explicit `run.active.en` and `run.active.ar` configurations. The earlier packs below remain separate source/staging or legacy regression collections.

`runtime.packs.PackRegistry` registers trusted implementations. JSON assets cannot import executable code.

| Pack | Content | Status |
| --- | --- | --- |
| `education` | Existing 12 ES2 fixed-response and 12 ET1 feedback workflows. | Development benchmark; independent content review pending. |
| `healthcare` | Existing 12 HP1 appointment and 12 HC1 record workflows. | Development benchmark; independent content review pending. |
| `dialogue-smoke` | Two synthetic student conversations with controlled utterances. | Engineering fixtures only; excluded from the 48-case benchmark. |
| `source-qa-en` | Original 332-case English source QA reserve; ES1/ES2/ET6. | Explicit reserve configuration; human-review adaptation. |
| `coverage-qa-en` | Current 1,345-case curated English QA selection across 12 functional families. | Local text/private rubrics; human validation and Arabic translation pending. |

Run `uv run python scripts/sarj.py packs` and read [the operational guide](../docs/READY_TO_USE.md).

The current curated pack is selected with [its configuration](../configs/run.source_qa.json),
and registered by [the coverage adapter](../integrations/coverage/README.md).
It supplies no fabricated reference answers and is not in the default reference run.
