from pathlib import Path
from typing import Optional

from tau2.data_model.tasks import Task
from tau2.domains.tutoring.data_model import TutoringDB
from tau2.domains.tutoring.utils import (
    TUTORING_DB_PATH,
    TUTORING_POLICY_PATH,
    TUTORING_TASK_SET_PATH,
    TUTOR_TUTORING_SKILL_PATH,
)
from tau2.environment.environment import Environment
from tau2.utils import load_file


def get_environment(
    db: Optional[TutoringDB] = None, solo_mode: bool = False
) -> Environment:
    if db is None:
        db = TutoringDB.load(TUTORING_DB_PATH)
    tools = None
    # Prefer markdown tutor skill card; fall back to legacy policy.md if needed
    try:
        policy = TUTOR_TUTORING_SKILL_PATH.read_text(encoding="utf-8")
    except FileNotFoundError:
        with open(TUTORING_POLICY_PATH, "r") as fp:
            policy = fp.read()
    env = Environment(
        domain_name="tutoring",
        policy=policy,
        tools=tools,
        solo_mode=solo_mode,
    )
    return env


def get_tasks(task_split_name: Optional[str] = "base") -> list[Task]:
    tasks = load_file(TUTORING_TASK_SET_PATH)
    normalized_tasks = []
    for index, task in enumerate(tasks):
        if "id" not in task or task["id"] is None:
            task = dict(task)
            task["id"] = str(index)
            # # add language
            # if ('language' in task['user_scenario']) and ('language' not in task['user_scenario']['persona']):
            #     task['user_scenario']['persona']['language'] = task['user_scenario']['language']
                
        normalized_tasks.append(task)

    tasks = [Task.model_validate(task, strict=False) for task in normalized_tasks]
    if task_split_name is None:
        return tasks
    task_splits = get_tasks_split()
    if len(task_splits) == 0:
        return tasks
    if task_split_name not in task_splits:
        raise ValueError(
            f"Invalid task split name: {task_split_name}. Valid splits are: {task_splits.keys()}"
        )
    return [task for task in tasks if task.id in task_splits[task_split_name]]


def get_tasks_split() -> dict[str, list[str]]:
    split_file = (
        Path(TUTORING_TASK_SET_PATH).parent
        / f"split_{Path(TUTORING_TASK_SET_PATH).stem}.json"
    )
    return load_file(split_file)
