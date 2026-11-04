"""A new selectable pack reusing existing ES2 data, not extra benchmark items."""
from copy import deepcopy
from runtime.packs import EvaluationPack


def register(registry, root):
    base = registry.get("education")
    manifest = deepcopy(base.manifest)
    manifest.update(pack_id="education-qa", family_modes={"ES2": "qa"})
    selected = [task for task in base.tasks() if task["domain_context"]["pilot_family"] == "ES2"]
    registry.register(EvaluationPack(root, manifest, _tasks=selected))
