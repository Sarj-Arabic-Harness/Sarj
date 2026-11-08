"""Opt-in browser discovery and conversation handoff over real local bundles.

Task-specific public interaction data supplies finite user preferences and
session scheduling. No handler loads reference answers or expected results.
"""
import json
from pathlib import Path

from runtime.schema import validate
from runtime.types import ToolError, ToolResult
from .workspace import Workspace, ROOT, digest
from .browser_replay import BrowserReplay

EXTRA_TOOLS = {'browser_open', 'browser_observe', 'browser_follow', 'browser_download',
               'ask_user', 'finish_session'}


class InteractiveWorkspace(Workspace):
    def __init__(self, package, corpus_loader):
        super().__init__(package, corpus_loader)
        self.config = json.loads((package/'interaction.json').read_text())
        self._schemas = {t['name']: t for t in json.loads((package/'tools.json').read_text())}
        self.browser = None
        self.session = 1
        self.session_reset_requested = False
        self.question_sent = False

    def close(self):
        try:
            if self.browser is not None:
                self.browser.close()
                self.browser = None
        finally:
            super().close()

    def _browser(self):
        if not self.config.get('browser'):
            raise ToolError('UNKNOWN_TOOL', 'Browser is not offered for this task.')
        if self.browser is None:
            self.browser = BrowserReplay(ROOT, self.corpus_loader(), self.config['browser']['entrypoints'])
        return self.browser

    def original(self, document_id):
        if self.config.get('browser') and (self.browser is None or
                document_id not in self.browser.visited | self.browser.downloaded):
            raise ToolError('NOT_FOUND', 'Visit or download the source through the browser first.')
        return super().original(document_id)

    def __call__(self, state, name, arguments):
        if name not in self._schemas:
            raise ToolError('UNKNOWN_TOOL', 'This tool is not offered.')
        if validate(arguments, self._schemas[name]['parameters']):
            raise ToolError('INVALID_ARGUMENTS', 'Arguments do not match the public schema.')
        if state != self._state:
            raise RuntimeError('Workspace state differs')
        self.corpus_loader()
        self.verify_files()
        if name == 'read_document' and self.config.get('browser'):
            self.original(arguments['document_id'])
        if name not in EXTRA_TOOLS:
            return super().__call__(state, name, arguments)
        if name == 'ask_user':
            if self.question_sent or not self.config.get('clarification'):
                raise ToolError('CONFLICT', 'No further supplied user reply is available.')
            self.question_sent = True
            # Trial's declared after_tool event delivers the actual fixed user
            # preference. The model still chooses whether/what to ask.
            return ToolResult({'status': 'question_sent'})
        if name == 'finish_session':
            if self.session != 1 or not self.config.get('handoff'):
                raise ToolError('CONFLICT', 'There is no further session.')
            if not state['versions']:
                raise ToolError('INVALID_ARGUMENTS', 'No persisted workspace exists for handoff.')
            self.session = 2
            self.session_reset_requested = True
            return ToolResult({'status': 'session_ready', 'session': 2})
        browser = self._browser()
        if name == 'browser_open':
            return ToolResult(browser.open(arguments['url']))
        if name == 'browser_observe':
            return ToolResult(browser.observe(arguments.get('offset', 0), arguments.get('limit', 40), arguments.get('query', '')))
        if name == 'browser_follow':
            return ToolResult(browser.follow(arguments['ref']))
        _, _, doc = browser.target(arguments['ref'])
        # The local filename is controller-derived, never an arbitrary path.
        relative = 'downloads/' + doc['document_id'] + Path(doc['original']['path']).suffix
        target = self.root/relative
        doc, raw = browser.download(arguments['ref'], target)
        self._bytes[relative] = raw
        self.verify_files()
        return ToolResult({'document_id': doc['document_id'], 'path': relative,
                           'sha256': digest(raw), 'bytes': len(raw), 'url': doc['url']})

    def consume_session_reset(self):
        requested = self.session_reset_requested
        self.session_reset_requested = False
        return requested
