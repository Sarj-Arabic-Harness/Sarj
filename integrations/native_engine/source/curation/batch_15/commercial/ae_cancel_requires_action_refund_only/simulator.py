"""Controller-owned fixed replies; semantic adapter integration is pending."""
from pathlib import Path
from curation.batch_15.support import reply

def respond(trace, interpretation):
    return reply(Path(__file__).parent, trace, interpretation)
