# Government task packages

The [manifest](manifest.json) registers the ten active development tasks.
**[Open the task catalog](../../../docs/government/tasks.md)** for every request,
source, tool, reference, evaluator and selected pilot. The catalog is generated
from this manifest and the task files, so counts and check names are not maintained
in a second handwritten list.

Each package owns its task definition and evaluation. Shared infrastructure lives
in [runtime/](../../../runtime/README.md), [evaluation/](../../../evaluation/README.md)
and [government/shared/](../shared/README.md). See the
[package guide](../../../docs/government/package_layout.md) before adding a task.

All tasks offer complete-document listing, search and arbitrary page/line reading.
The model chooses its evidence; private reference spans are not a citation menu.
Preparation tasks additionally save actual local guides or reference packets.
These local operations are not government transactions.

Task/source review and model-run grading are separate. Exact historical experiments
remain in [runs/](../../../runs/README.md); grade them with their frozen inputs and
grader. The current refactor does not replace an archived result or input hash.
