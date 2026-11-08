"""Read-only fictional case files and bounded arithmetic for opt-in tasks.

Case drafts are not government evidence. Only explicitly registered files below
the task's case_files directory are readable; official originals stay in the
separate complete-document corpus. No reference or expected-result imports.
"""
import ast
from decimal import Decimal, DecimalException, localcontext, ROUND_HALF_UP
import json
from pathlib import Path

from runtime.schema import validate
from runtime.types import ToolError, ToolResult
from .case_workspace import CaseWorkspace
from .form_workspace import inspect_pdf, edit_pdf
from .workspace import ROOT, digest


def calculate(expression, round_places=None):
    """Decimal +, -, *, / and parentheses; never evaluate Python code."""
    if not isinstance(expression, str) or not 0 < len(expression) <= 1000:
        raise ValueError('Invalid expression length')
    if round_places is not None and (type(round_places) is not int or not 0 <= round_places <= 6):
        raise ValueError('Invalid rounding precision')
    tree = ast.parse(expression.strip(), mode='eval')
    if sum(1 for _ in ast.walk(tree)) > 100:
        raise ValueError('Expression too complex')

    def visit(node, depth=0):
        if depth > 20:
            raise ValueError('Expression too deep')
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            token = ast.get_source_segment(expression.strip(), node)
            if token is None or len(token) > 80:
                raise ValueError('Number too long')
            value = Decimal(token)
        elif isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
            value = visit(node.operand, depth+1)
            if isinstance(node.op, ast.USub):
                value = -value
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Div)):
            left, right = visit(node.left, depth+1), visit(node.right, depth+1)
            if isinstance(node.op, ast.Add): value = left + right
            elif isinstance(node.op, ast.Sub): value = left - right
            elif isinstance(node.op, ast.Mult): value = left * right
            else: value = left / right
        else:
            raise ValueError('Unsupported expression')
        if not value.is_finite() or abs(value) > Decimal('1e30'):
            raise ValueError('Result out of range')
        if value == 0:
            return Decimal(0)
        if not -80 <= value.as_tuple().exponent <= 30:
            raise ValueError('Decimal expansion out of range')
        return value

    with localcontext() as context:
        context.prec = 80
        context.Emax, context.Emin = 100, -100
        value = visit(tree.body)
        if round_places is not None:
            value = value.quantize(Decimal(1).scaleb(-round_places), rounding=ROUND_HALF_UP)
        return format(value, 'f')


def ruling_window(data, arguments):
    """Paginate every native drawing segment without selecting relevant areas."""
    start = arguments.get('ruling_start', 0)
    count = arguments.get('max_rulings', 100)
    total = len(data['rulings'])
    if type(start) is not int or not 0 <= start <= total or type(count) is not int or not 1 <= count <= 300:
        raise ToolError('INVALID_ARGUMENTS', 'Invalid drawing window.')
    end = min(start + count, total)
    return {**data, 'rulings': data['rulings'][start:end], 'ruling_count': total,
            'ruling_start': start, 'next_ruling_start': end if end < total else None}


class CaseFilesWorkspace(CaseWorkspace):
    @staticmethod
    def pdf_editor(raw, edits):
        return edit_pdf(raw, edits, allow_checkboxes=True, allow_radio_buttons=True)

    def case_catalog(self):
        manifest = json.loads((self.package/'case_files.json').read_text())
        if manifest.get('fictional') is not True:
            raise RuntimeError('Case-file provenance must be explicit')
        files = manifest['files']
        if len({f['file_id'] for f in files}) != len(files):
            raise RuntimeError('Duplicate case file identifier')
        return files

    def case_asset(self, file_id):
        entry = next((f for f in self.case_catalog() if f['file_id'] == file_id), None)
        if entry is None:
            raise ToolError('NOT_FOUND', 'Case file does not exist.')
        folder = self.package/'case_files'
        relative = Path(entry['path'])
        path = self.package/relative
        if (relative.is_absolute() or '..' in relative.parts or folder.is_symlink()
                or path.is_symlink() or not folder.resolve().is_relative_to(self.package.resolve())
                or not path.resolve().is_relative_to(folder.resolve())):
            raise RuntimeError('Case file is outside its declared directory')
        raw = path.read_bytes()
        if digest(raw) != entry['sha256'] or len(raw) != entry['bytes']:
            raise RuntimeError('Case input bytes changed')
        return entry, raw

    def __call__(self, state, name, arguments):
        if name == 'inspect_pdf':
            # Base validation, state/file integrity and error handling stay intact.
            result = super().__call__(state, name, arguments)
            if arguments['location'] == 'source':
                _, raw = self.original(arguments['identifier'])
            else:
                raw = self._bytes[arguments['identifier']]
            data = ruling_window(inspect_pdf(raw, arguments['page'], checkbox_states=True, radio_states=True), arguments)
            return ToolResult({**result.data, 'content': json.dumps(data, ensure_ascii=False)})
        if name not in {'list_case_files', 'read_case_file', 'inspect_case_pdf', 'calculate', 'inspect_source_layout'}:
            return super().__call__(state, name, arguments)
        if name not in self._schemas:
            raise ToolError('UNKNOWN_TOOL', 'This tool is not offered.')
        if validate(arguments, self._schemas[name]['parameters']):
            raise ToolError('INVALID_ARGUMENTS', 'Arguments do not match the public schema.')
        if state != self._state:
            raise RuntimeError('Workspace state differs')
        self.corpus_loader(); self.verify_files()
        if name == 'inspect_source_layout':
            manifest = json.loads((self.package/'source_layouts.json').read_text())
            entry = next((e for e in manifest['pages']
                          if e['document_id'] == arguments['document_id']
                          and e['page'] == arguments['page']), None)
            if entry is None:
                raise ToolError('NOT_FOUND', 'No complete OCR layout is retained for this source page.')
            path = ROOT/entry['path']
            if path.is_symlink() or not path.resolve().is_relative_to(ROOT.resolve()):
                raise RuntimeError('Unsafe source layout path')
            raw = path.read_bytes()
            if digest(raw) != entry['sha256']:
                raise RuntimeError('Source layout bytes changed')
            data = json.loads(raw)
            original = next(d for d in self.corpus_loader()['documents']
                            if d['document_id'] == entry['document_id'])
            if data['original_sha256'] != original['original']['sha256']:
                raise RuntimeError('Source layout is not bound to this original')
            data = dict(data, document_id=entry['document_id'])
        elif name == 'calculate':
            try:
                value = calculate(arguments['expression'], arguments.get('round_places'))
            except (ValueError, SyntaxError, DecimalException, OverflowError, RecursionError):
                raise ToolError('INVALID_ARGUMENTS', 'Unsupported or out-of-range arithmetic.') from None
            data = {'expression': arguments['expression'], 'result': value,
                    'round_places': arguments.get('round_places'), 'rounding': 'half_up'}
        elif name == 'list_case_files':
            data = {'fictional': True, 'files': [
                {k: f[k] for k in ('file_id', 'filename', 'format', 'bytes', 'sha256', 'provenance')}
                for f in self.case_catalog()]}
        else:
            entry, raw = self.case_asset(arguments['file_id'])
            page = arguments.get('page', 1)
            data = {'fictional': True, 'file_id': entry['file_id'],
                    'filename': entry['filename'], 'sha256': entry['sha256'], 'page': page}
            if name == 'inspect_case_pdf':
                if entry['format'] != 'pdf':
                    raise ToolError('INVALID_ARGUMENTS', 'A case PDF is required.')
                data.update(ruling_window(inspect_pdf(raw, page, radio_states=True), arguments))
            else:
                if entry['format'] == 'pdf':
                    import fitz
                    with fitz.open(stream=raw, filetype='pdf') as doc:
                        if not 1 <= page <= len(doc):
                            raise ToolError('NOT_FOUND', 'Case page does not exist.')
                        text, pages = doc[page-1].get_text(sort=True), len(doc)
                elif entry['format'] in {'csv', 'json', 'text'}:
                    if page != 1:
                        raise ToolError('NOT_FOUND', 'Case page does not exist.')
                    text, pages = raw.decode('utf-8-sig'), 1
                else:
                    raise ToolError('INVALID_ARGUMENTS', 'Unsupported case file format.')
                lines = text.splitlines()
                start, count = arguments.get('start_line', 1), arguments.get('max_lines', 120)
                if not 1 <= start <= max(1, len(lines)):
                    raise ToolError('NOT_FOUND', 'Case line does not exist.')
                data.update(page_count=pages, line_count=len(lines), start_line=start,
                    end_line=min(len(lines), start+count-1),
                    lines=[{'line': i+1, 'text': lines[i]} for i in range(start-1, min(len(lines), start+count-1))])
        return ToolResult({'content': json.dumps(data, ensure_ascii=False)})
