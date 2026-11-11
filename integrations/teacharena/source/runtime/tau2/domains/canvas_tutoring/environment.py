from typing import Optional

from tau2.data_model.tasks import Task
from tau2.domains.canvas_tutoring.data_model import CanvasDB
from tau2.domains.canvas_tutoring.tools import CanvasTools
from tau2.domains.canvas_tutoring.utils import (
    CANVAS_DB_PATH,
    CANVAS_POLICY_PATH,
    CANVAS_TASK_SET_PATH,
)
from tau2.environment.environment import Environment
from tau2.utils import load_file


def get_environment(
    db: Optional[CanvasDB] = None, solo_mode: bool = False
) -> Environment:
    if db is None:
        db = CanvasDB.load(CANVAS_DB_PATH)
    tools = CanvasTools(db)
    with open(CANVAS_POLICY_PATH, "r") as fp:
        policy = fp.read()
    env = Environment(
        domain_name="canvas_tutoring",
        policy=policy,
        tools=tools,
        solo_mode=solo_mode,
    )
    return env


def get_tasks(task_split_name: Optional[str] = None) -> list[Task]:
    tasks = load_file(CANVAS_TASK_SET_PATH)
    normalized_tasks = []
    for index, task in enumerate(tasks):
        if "id" not in task or task["id"] is None:
            task = dict(task)
            task["id"] = str(index)
        normalized_tasks.append(task)
    return [Task.model_validate(task, strict=False) for task in normalized_tasks]
