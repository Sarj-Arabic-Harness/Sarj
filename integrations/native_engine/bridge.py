"""Latest team/government source behind the existing isolated session bridge."""
import json
from pathlib import Path

from integrations.team_engine.bridge import TeamPack


class IntegratedNativePack(TeamPack):
    def __init__(self, root, manifest, source):
        super().__init__(root, manifest)
        self.source = source
        self.native_ref = source["git_tree"]
        self.expected_task_count = 3 if self.id == "government-development" else 10

    def configure_user(self, settings):
        if self.id == "government-development" and settings.get("mode", "scripted") != "scripted":
            raise ValueError("These government tasks declare no interactive simulator")
        return super().configure_user(settings)

    def include_task(self, task):
        return (task["domain"] == "government") == (self.id == "government-development")

    def provenance(self):
        result = super().provenance()
        result.pop("git_commit")
        return {**result, "git_tree": self.native_ref, "upstream_integration": self.source}


def register(registry, root):
    root = Path(root).resolve()
    source = json.loads((root / "integrations/native_engine/manifest.json").read_text())
    for pack_id in ("team-current", "government-development"):
        manifest = {"schema_version": "sarj-pack-v1", "pack_id": pack_id,
                    "pack_version": source["git_tree"], "status": "development_benchmark",
                    "human_validation": "pending", "required_capabilities": ["text", "json_actions", "sequential"]}
        registry.register(IntegratedNativePack(root, manifest, source))
