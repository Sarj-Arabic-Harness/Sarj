"""Opt-in composition of case drafts, finite dialogue and retained browser forms."""
import json

from runtime.schema import validate
from runtime.types import ToolError, ToolResult
from .browser_forms import FormBrowser
from .form_workspace import FormWorkspace
from .interactive_workspace import InteractiveWorkspace
from .workspace import ROOT


class CaseWorkspace(FormWorkspace, InteractiveWorkspace):
    def _browser(self):
        if not self.config.get('browser'):
            raise ToolError('UNKNOWN_TOOL', 'Browser is not offered.')
        if self.browser is None:
            self.browser = FormBrowser(ROOT, self.corpus_loader(), self.config['browser']['entrypoints'],
                                       assets=self.config['browser'].get('assets', []))
        return self.browser

    def __call__(self, state, name, arguments):
        if name not in {'browser_forms', 'browser_edit'}:
            return super().__call__(state, name, arguments)
        if name not in self._schemas:
            raise ToolError('UNKNOWN_TOOL', 'This tool is not offered.')
        if validate(arguments, self._schemas[name]['parameters']):
            raise ToolError('INVALID_ARGUMENTS', 'Arguments do not match the public schema.')
        if state != self._state:
            raise RuntimeError('Workspace state differs')
        self.corpus_loader(); self.verify_files()
        browser = self._browser()
        data = browser.forms() if name == 'browser_forms' else browser.edit(arguments['form_ref'], arguments['changes'])
        return ToolResult({'content': json.dumps(data, ensure_ascii=False)})

    def add_outputs(self, arguments, add):
        super().add_outputs(arguments, add)
        for item in arguments.get('browser_forms', []):
            html, metadata = self._browser().export_form(item['form_ref'])
            add(item['html_name'], html, {'.html'})
            add(item['fields_name'], metadata, {'.json'})
