# Trusted evaluation packs

`runtime.packs.PackRegistry` registers trusted implementations. JSON assets cannot import executable code.

| Pack | Content | Status |
| --- | --- | --- |
| `education` | Existing 12 ES2 fixed-response and 12 ET1 feedback workflows. | Development benchmark; independent content review pending. |
| `healthcare` | Existing 12 HP1 appointment and 12 HC1 record workflows. | Development benchmark; independent content review pending. |
| `dialogue-smoke` | Two synthetic student conversations with controlled utterances. | Engineering fixtures only; excluded from the 48-case benchmark. |

Run `uv run python scripts/sarj.py packs` and read [the operational guide](../docs/READY_TO_USE.md).
