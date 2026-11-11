# Government benchmark

One hundred executable Arabic development tasks cover Lebanon, Egypt, the UAE, Jordan,
Saudi Arabia, Morocco, Qatar and Kuwait. They use actual retained official
documents and local read-only retrieval or preparation tools. Human source/Arabic review, model
semantic grading and benchmark admission remain pending.

Start with the **[task catalog](../../docs/government/tasks.md)**. It links
each Arabic request, full resources, tool contracts, private criteria, evaluation
protocol and exact model outputs. Read [how evaluation works](../../docs/government/evaluation.md)
and the [current construction plan](../../docs/government/expansion_plan.md).

| Location | Responsibility |
|---|---|
| [scenarios/manifest.json](scenarios/manifest.json) | Canonical registered task IDs and review navigation. |
| [scenarios/](scenarios/README.md) | One executable package per task; sources, tools and checks stay together. |
| [shared/](shared/README.md) | Reused language validation and strict grading utilities. |
| [sources/](sources/README.md) | Original source register and capture provenance. |
| [docs/government/](../../docs/government/README.md) | Review, coverage, construction decisions and experiments. |

The old domain-level `tasks.json`, `db.json`, `tools.json` and `policy.md` are an
**unregistered fictional format example** inherited from the base repository.
They are not registered benchmark tasks and supply no government facts to them.
The registry reads the file for compatibility but executes government tasks only
from the scenario manifest. Future government work belongs in `scenarios/`.
