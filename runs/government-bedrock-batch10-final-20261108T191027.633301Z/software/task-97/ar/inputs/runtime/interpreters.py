"""Explicit interpreter selection for a registered task; never starts a call."""
from .catalog import get_profile


def openai_interpreter_for(task_id, **settings):
    """Create the appropriate narrow adapter for any of the ten registered tasks.

    Settings match OpenAIInterpreter (model, timeout_seconds, etc.). Credentials
    are read locally by the adapter. The task ID only selects a contract; hidden
    task facts and grading keys are never passed to the language model.
    """
    profile = get_profile(task_id)
    if profile["package"] is None:
        from .semantic_interpreter import OpenAIInterpreter
        return OpenAIInterpreter(**settings)
    from .package_openai_interpreter import OpenAIPackageInterpreter
    return OpenAIPackageInterpreter(**settings)
