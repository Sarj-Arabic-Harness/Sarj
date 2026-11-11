"""
EduAgent Domain — Environment Builder

Assembles the full tool suite based on EDU_CANVAS_MODE:
  "mock"   → CanvasTools (mock DB) + analytics + content tools
  "docker" → CanvasHTTPTools (Canvas Docker) + all tools
  "real"   → CanvasHTTPTools (real Canvas) + all tools
"""

import json
import shutil
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

from tau2.data_model.tasks import Task
from tau2.domains.edu_agent.data_model import EduAgentDB
from tau2.domains.edu_agent.utils import (
    ARTIFACTS_DIR,
    CANVAS_MODE,
    CANVAS_TOKEN,
    CANVAS_URL,
    CODE_WORKSPACE,
    DOCS_WORKSPACE,
    EDU_AGENT_DB_PATH,
    EDU_AGENT_POLICY_PATH,
    EDU_AGENT_TASK_SET_PATH,
    EXCEL_WORKSPACE,
    SLIDES_WORKSPACE,
)
from tau2.domains.edu_agent.tools.analytics_tools import AnalyticsTools
from tau2.domains.edu_agent.tools.code_tools import CodeTools
from tau2.domains.edu_agent.tools.docx_tools import DocxTools
from tau2.domains.edu_agent.tools.excel_tools import ExcelTools
from tau2.domains.edu_agent.tools.google_slides_tools import GoogleSlidesTools
from tau2.domains.edu_agent.tools.search_tools import SearchTools
from tau2.domains.edu_agent.tools.slides_tools import SlidesTools
from tau2.domains.edu_agent.tools.utility_tools import UtilityTools
from tau2.environment.environment import Environment
from tau2.environment.toolkit import GenericToolKit, ToolKitBase
from tau2.utils import load_file


class CombinedToolKit(ToolKitBase):
    """
    Combines multiple ToolKitBase sub-toolkits into a single flat tool namespace.

    Tools from each sub-kit are registered at the combined level, so the agent
    sees one unified tool list regardless of which kit they came from.
    """

    def __init__(self, *kits: ToolKitBase, db=None):
        super().__init__(db)
        self._kits = list(kits)

    @property
    def tools(self):
        """Merge bound-method tool dicts from all sub-kits into one namespace."""
        combined = {}
        for kit in self._kits:
            combined.update(kit.tools)
        return combined

    def __getattr__(self, name: str):
        for kit in self._kits:
            try:
                return getattr(kit, name)
            except AttributeError:
                continue
        raise AttributeError(f"No tool '{name}' found in any sub-kit.")


def get_environment(
    db: Optional[EduAgentDB] = None,
    solo_mode: bool = False,
    canvas_mode: Optional[str] = None,
) -> Environment:
    """
    Build the EduAgent environment with the appropriate tool suite.

    Args:
        db:           Optional pre-loaded EduAgentDB (loads from disk if None).
        solo_mode:    Pass-through to Environment.
        canvas_mode:  Override EDU_CANVAS_MODE environment variable.
                      'mock' | 'docker' | 'real'
    """
    mode = canvas_mode or CANVAS_MODE

    if db is None:
        try:
            db = EduAgentDB.load(EDU_AGENT_DB_PATH)
        except FileNotFoundError:
            # Fall back to canvas_tutoring DB if edu_agent DB not yet seeded
            from tau2.domains.canvas_tutoring.utils import CANVAS_DB_PATH
            from tau2.domains.canvas_tutoring.data_model import CanvasDB
            canvas_db = CanvasDB.load(CANVAS_DB_PATH)
            db = EduAgentDB(**canvas_db.model_dump())

    # Always include these tool kits
    analytics = AnalyticsTools(db)
    search = SearchTools()
    slides = SlidesTools(workspace_dir=SLIDES_WORKSPACE)
    docs = DocxTools(workspace_dir=DOCS_WORKSPACE)
    excel = ExcelTools(workspace_dir=EXCEL_WORKSPACE)
    # Content-generation/evaluation helper tools (generate_quiz_questions / generate_student_feedback /
    # generate_content / evaluate_response) are intentionally NOT provided or registered: per standard agent-benchmark
    # convention (tau-bench/SWE-bench), the agent IS the LLM and generates/evaluates
    # content itself — tools are only for environment reads/actions/compute. The agent
    # designs questions/feedback itself, then calls create_quiz/send_message.
    code = CodeTools(workspace_dir=CODE_WORKSPACE)
    generic = GenericToolKit()
    google_slides = GoogleSlidesTools(db=db)
    utility = UtilityTools()

    if mode in ("docker", "real"):
        from tau2.domains.edu_agent.tools.canvas_http_tools import (
            CanvasHTTPClient,
            CanvasHTTPTools,
        )
        client = CanvasHTTPClient(base_url=CANVAS_URL, token=CANVAS_TOKEN)
        canvas_tools = CanvasHTTPTools(client=client, db=db)
    else:
        # mock mode — use existing CanvasTools
        from tau2.domains.canvas_tutoring.tools import CanvasTools
        canvas_tools = CanvasTools(db)

    tools = CombinedToolKit(
        canvas_tools,
        analytics,
        search,
        slides,
        docs,
        excel,
        google_slides,
        code,
        generic,
        utility,
        db=db,
    )

    with open(EDU_AGENT_POLICY_PATH, "r") as fp:
        policy = fp.read()

    return Environment(
        domain_name="edu_agent",
        policy=policy,
        tools=tools,
        solo_mode=solo_mode,
    )


def save_run_artifacts(
    run_id: str,
    db: Optional[EduAgentDB] = None,
    extra_metadata: Optional[dict] = None,
) -> Path:
    """
    Save all intermediate artifacts from an agent run to a persistent directory.

    Copies .pptx / .docx / .xlsx files from the temp workspaces and optionally
    serialises the final DB write-state to JSON for post-run inspection.

    Args:
        run_id:         A unique label for this run (e.g. task_id or timestamp).
        db:             The EduAgentDB / CanvasDB in-memory state after the run.
                        If provided, its write-state is serialised.
        extra_metadata: Optional dict written to metadata.json alongside artifacts.

    Returns:
        Path to the artifact directory created for this run.
    """
    ts = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    artifact_dir = ARTIFACTS_DIR / f"{run_id}_{ts}"
    artifact_dir.mkdir(parents=True, exist_ok=True)

    copied: list[str] = []

    # Copy office files from all temp workspaces
    for workspace_env, suffix in [
        (SLIDES_WORKSPACE, ".pptx"),
        (DOCS_WORKSPACE, ".docx"),
        (EXCEL_WORKSPACE, ".xlsx"),
        (CODE_WORKSPACE, ".pptx"),
        (CODE_WORKSPACE, ".docx"),
        (CODE_WORKSPACE, ".xlsx"),
    ]:
        workspace = Path(workspace_env)
        if workspace.exists():
            for src in workspace.glob(f"*{suffix}"):
                dst = artifact_dir / src.name
                shutil.copy2(src, dst)
                copied.append(src.name)

    # Serialise DB write-state
    if db is not None:
        try:
            db_state: dict = {}
            # Canvas write-state fields
            for field in (
                "messages", "advisor_flags", "created_quizzes",
                "course_quizzes", "announcements", "grade_submissions",
                "pages", "rubrics", "modules", "calendar_events",
            ):
                items = getattr(db, field, {})
                if items:
                    db_state[field] = {k: v.model_dump() for k, v in items.items()}

            # Google Slides presentations (mock state with slide content)
            presentations = getattr(db, "presentations", {})
            if presentations:
                db_state["presentations"] = {}
                for pid, prs in presentations.items():
                    db_state["presentations"][pid] = prs.model_dump() if hasattr(prs, 'model_dump') else prs

            if db_state:
                db_path = artifact_dir / "db_write_state.json"
                db_path.write_text(json.dumps(db_state, indent=2, ensure_ascii=False))
                copied.append("db_write_state.json")
        except Exception as exc:
            print(f"[save_run_artifacts] WARN: could not serialise DB state: {exc}")

    # Write metadata
    metadata = {
        "run_id": run_id,
        "timestamp": ts,
        "files_saved": copied,
        **(extra_metadata or {}),
    }
    (artifact_dir / "metadata.json").write_text(json.dumps(metadata, indent=2))

    print(f"[save_run_artifacts] Saved {len(copied)} artifacts to {artifact_dir}")
    return artifact_dir


def get_tasks(task_split_name: Optional[str] = None) -> list[Task]:
    tasks = load_file(EDU_AGENT_TASK_SET_PATH)
    normalised = []
    for idx, task in enumerate(tasks):
        if "id" not in task or task["id"] is None:
            task = dict(task)
            task["id"] = str(idx)
        normalised.append(task)
    return [Task.model_validate(t, strict=False) for t in normalised]
