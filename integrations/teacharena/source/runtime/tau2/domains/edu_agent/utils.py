from tau2.utils.utils import DATA_DIR
import os

EDU_AGENT_DATA_DIR = DATA_DIR / "tau2" / "domains" / "edu_agent"
EDU_AGENT_DB_PATH = EDU_AGENT_DATA_DIR / "edu_agent_db_v1.json"
EDU_AGENT_POLICY_PATH = EDU_AGENT_DATA_DIR / "policy.md"
EDU_AGENT_S0_POLICY_PATH = EDU_AGENT_DATA_DIR / "policy_situated_tutoring.md"
EDU_AGENT_TASK_SET_PATH = EDU_AGENT_DATA_DIR / "tasks_v1.json"

# Canvas environment mode: "mock" | "docker" | "real"
CANVAS_MODE = os.getenv("EDU_CANVAS_MODE", "mock")
CANVAS_URL = os.getenv("EDU_CANVAS_URL", "http://localhost:10001")
CANVAS_TOKEN = os.getenv("EDU_CANVAS_TOKEN", "")

# Office tool workspaces (temp dirs; files are copied to ARTIFACTS_DIR after each run)
SLIDES_WORKSPACE = os.getenv("EDU_SLIDES_WORKSPACE", "/tmp/edu_agent_slides")
DOCS_WORKSPACE = os.getenv("EDU_DOCS_WORKSPACE", "/tmp/edu_agent_docs")
EXCEL_WORKSPACE = os.getenv("EDU_EXCEL_WORKSPACE", "/tmp/edu_agent_excel")
CODE_WORKSPACE = os.getenv("EDU_CODE_WORKSPACE", "/tmp/edu_agent_code")

# Artifacts output directory (persistent, committed-to-disk run artifacts)
ARTIFACTS_DIR = DATA_DIR / "run_output" / "artifacts"
