from tau2.utils.utils import DATA_DIR
import os

TUTORING_DATA_DIR = DATA_DIR / "tau2" / "domains" / "tutoring"
TUTORING_DB_PATH = TUTORING_DATA_DIR / "db.json"
# Legacy policy file (kept for reference); tutor skill now lives under data/tau2/skills
TUTORING_POLICY_PATH = TUTORING_DATA_DIR / "policy.md"
TUTORING_SKILLS_DIR = DATA_DIR / "tau2" / "skills"
# TAU2_TUTOR_SKILL_PATH env var overrides the default (used for baseline experiments).
_env_skill = os.getenv("TAU2_TUTOR_SKILL_PATH")
TUTOR_TUTORING_SKILL_PATH = (
    TUTORING_SKILLS_DIR / _env_skill if _env_skill else TUTORING_SKILLS_DIR / "tutor_tutoring.md"
)
TUTORING_TASK_SET_PATH = TUTORING_DATA_DIR / "tasks.json"
