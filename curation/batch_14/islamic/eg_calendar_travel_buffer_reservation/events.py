"""Explicit event hooks; not registered with the main runner."""
from pathlib import Path
from curation.batch_14.support import event_hook

def dispatch(hook, tool, arguments, state, fired):
    return event_hook(Path(__file__).parent, hook, tool, arguments, state, fired)
