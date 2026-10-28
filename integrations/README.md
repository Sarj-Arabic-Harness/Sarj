# Framework integrations

The active focused bilingual development draft is documented in [curated/README.md](../curated/README.md), with explicit `run.active.en` and `run.active.ar` configurations. The earlier packs below remain separate source/staging or legacy regression collections.

The [coverage adapter](coverage/README.md) executes the current curated English
source selection, preserving private answers, native label/span checks and weighted
human rubric review. Source text and Oxford resources remain local.

The [Inspect integration](inspect_ai/README.md) runs the same Sarj trial and graders inside Inspect's native solver/scorer lifecycle. Sarj remains the authority for state, consent and trace evidence.

The [source QA adapter](source_qa/README.md) registers imported self-contained English
cases with private source criteria and pending human grading. The [team bridge](team_engine/README.md)
retains the separately pinned native engine and its workflow contracts.

[native_engine/](native_engine/README.md) retains and connects the latest team/government branches in an isolated Git subtree. The historical team bridge remains available unchanged in version scope.
