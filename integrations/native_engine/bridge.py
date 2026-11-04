"""Latest team/government source behind the existing isolated session bridge."""
import json
import subprocess
from pathlib import Path

from integrations.team_engine.bridge import TeamPack


class IntegratedNativePack(TeamPack):
    def __init__(self, root, manifest, source):
        super().__init__(root, manifest)
        self.source = source
        if source.get("execution_tree"):
            entries = subprocess.check_output(["git", "ls-tree", "-z", source["git_tree"]], cwd=root)
            excluded = set(source["execution_tree_exclusions"])
            selected = [row for row in entries.split(b"\0") if row and row.split(b"\t", 1)[1].decode() not in excluded]
            actual = subprocess.check_output(["git", "mktree", "-z"], input=b"\0".join(selected)+b"\0", cwd=root).decode().strip()
            if actual != source["execution_tree"]:
                raise ValueError("Native execution tree differs from the pinned source selection")
        self.native_ref = source.get("execution_tree", source["git_tree"])
        self.expected_task_count = 5 if self.id == "government-development" else 10

    def configure_user(self, settings):
        if self.id == "government-development" and settings.get("mode", "scripted") != "scripted":
            raise ValueError("These government tasks declare no interactive simulator")
        return super().configure_user(settings)

    def include_task(self, task):
        return (task["domain"] == "government") == (self.id == "government-development")

    def provenance(self):
        result = super().provenance()
        result.pop("git_commit")
        return {**result, "git_tree": self.source["git_tree"],
                "execution_tree": self.native_ref, "upstream_integration": self.source}


def register(registry, root):
    root = Path(root).resolve()
    source = json.loads((root / "integrations/native_engine/manifest.json").read_text())
    for pack_id in ("team-current", "government-development"):
        manifest = {"schema_version": "sarj-pack-v1", "pack_id": pack_id,
                    "pack_version": source.get("execution_tree", source["git_tree"]), "status": "development_benchmark",
                    "human_validation": "pending", "required_capabilities": ["text", "json_actions", "sequential"]}
        registry.register(IntegratedNativePack(root, manifest, source))
