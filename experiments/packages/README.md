# Frozen runner packages

| Package | Evaluated model(s) | Context / interface |
| --- | --- | --- |
| [sarj-staged-full-loop-v1/](sarj-staged-full-loop-v1/README.md) | Qwen3-8B | 16,384 tokens; local vLLM, JSON action grammar. |
| [sarj-staged-allam-full-loop-v1/](sarj-staged-allam-full-loop-v1/README.md) | ALLaM-7B | 4,096 tokens; local vLLM, JSON action grammar. |
| [sarj-openai-api-v2/](sarj-openai-api-v2/README.md) | Luna 6 and Sol 6.1 | Responses API; phase-aware JSON actions. |

The package names and internal files are unchanged from the tested uploads.
Their READMEs describe the original notebook sequence; use the external
[Colab entrypoints](../colab/README.md) for a fresh session, especially for API v2.
API v1 and the earlier staged development packages are not required.

Every package includes a frozen `snapshot/` of the ten-task implementation,
source hashes, executable loop, transport recording, strict action validation
and offline tests. All three snapshots are identical. They derive from commit
`b85315bc57a95a4ced88361a273cccbf50b512c8` with the declared interpreter transport
injection needed to record its API responses. The current main runtime retains
that tested injection too.

The packages are self-contained so their recorded provenance remains valid.
Do not consolidate their shared files without declaring and testing a new runner
version. No credentials, model weights, virtual environments or generated caches
belong here.
