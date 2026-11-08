"""Local form drafts over authentic originals and explicitly fictional cases.

Generic field/coordinate operations; no task answers, field mapping or evaluator
imports. PDF updates are incremental: the original bytes remain a prefix.
Arabic appearance streams are shaped by MuPDF's HTML renderer. No arbitrary
HTML, scripts, URLs, signing or government submission are accepted.
"""
from html import escape
import json
from pathlib import Path
import re
import tempfile

from runtime.schema import validate
from runtime.types import ToolError, ToolResult
from .workspace import Workspace


def inspect_pdf(raw, page_number, *, checkbox_states=False, radio_states=False):
    import fitz
    with fitz.open(stream=raw, filetype='pdf') as doc:
        if not 1 <= page_number <= len(doc):
            raise ToolError('NOT_FOUND', 'PDF page does not exist.')
        page = doc[page_number-1]
        widgets = []
        for index, w in enumerate(page.widgets() or [], 1):
            widgets.append({'key': f'{page_number}:{index}', 'name': w.field_name,
                'type': w.field_type_string, 'value': w.field_value,
                'rect': list(w.rect), 'max_length': w.text_maxlen,
                'read_only': bool(w.field_flags & 1),
                'choices': w.choice_values, 'editable_choice': bool(w.field_flags & (1 << 18))})
            if (checkbox_states and w.field_type_string == 'CheckBox') or (radio_states and w.field_type_string == 'RadioButton'):
                widgets[-1]['choices'] = ['Off', w.on_state()]
        lines = [{'text': ''.join(s['text'] for s in line['spans']), 'rect': list(line['bbox'])}
                 for block in page.get_text('dict')['blocks'] if block['type'] == 0
                 for line in block['lines']]
        rulings = []
        for drawing in page.get_drawings():
            for item in drawing['items']:
                if item[0] == 'l': rulings.append({'kind': 'line', 'coordinates': [*item[1], *item[2]]})
                elif item[0] == 're': rulings.append({'kind': 'rectangle', 'coordinates': list(item[1])})
        return {'page_count': len(doc), 'page': page_number, 'width': page.rect.width,
                'height': page.rect.height, 'widgets': widgets, 'text_lines': lines, 'rulings': rulings}


def _html(text, align, size):
    direction = 'rtl' if re.search('[\u0600-\u06ff]', text) else 'ltr'
    return (f'<div dir="{direction}">{escape(text)}</div>',
            '@font-face {font-family:draft;src:url(DejaVuSans.ttf);}'
            f'* {{font-family:draft;font-size:{size}pt;margin:0;padding:0;text-align:{align};}}')


def edit_pdf(raw, edits, *, allow_checkboxes=False, allow_radio_buttons=False):
    import fitz
    with tempfile.TemporaryDirectory(prefix='sarj-pdf-') as directory:
        path = Path(directory)/'draft.pdf'; path.write_bytes(raw)
        with fitz.open(path) as doc:
            if doc.is_encrypted or not doc.can_save_incrementally():
                raise ToolError('INVALID_ARGUMENTS', 'PDF does not support a preserved-original draft.')
            seen = set()
            for item in edits['widgets']:
                key = item['key']
                if key in seen or not re.fullmatch(r'[1-9][0-9]*:[1-9][0-9]*', key):
                    raise ToolError('INVALID_ARGUMENTS', 'Duplicate or invalid widget key.')
                seen.add(key)
                page_number, index = map(int, key.split(':'))
                if not 1 <= page_number <= len(doc):
                    raise ToolError('NOT_FOUND', 'PDF page does not exist.')
                page = doc[page_number-1]; widgets = list(page.widgets() or [])
                if index > len(widgets): raise ToolError('NOT_FOUND', 'PDF widget does not exist.')
                widget, value = widgets[index-1], item['value']
                if (allow_checkboxes and widget.field_type_string == 'CheckBox') or (allow_radio_buttons and widget.field_type_string == 'RadioButton'):
                    if value not in {'Off', widget.on_state()}:
                        raise ToolError('INVALID_ARGUMENTS', 'Not an original button state.')
                    widget.field_value = value
                    widget.update()
                    continue
                if widget.field_type_string not in {'Text', 'ComboBox', 'ListBox'}:
                    raise ToolError('INVALID_ARGUMENTS', 'Unsupported PDF widget.')
                if widget.text_maxlen and len(value) > widget.text_maxlen:
                    raise ToolError('INVALID_ARGUMENTS', 'Value exceeds the original field length.')
                if (widget.choice_values and value and value not in widget.choice_values
                        and not widget.field_flags & (1 << 18)):
                    raise ToolError('INVALID_ARGUMENTS', 'Value is not an original choice.')
                widget.field_value = value; widget.update()
                # Replace only this widget's appearance. show_pdf_page grafts
                # the shaped form/resources; its extra page content is removed.
                with fitz.open() as appearance:
                    canvas = appearance.new_page(width=widget.rect.width, height=widget.rect.height)
                    markup, css = _html(value, 'right', 10)
                    spare, scale = canvas.insert_htmlbox(canvas.rect, markup, css=css, scale_low=.8,
                        archive=fitz.Archive(str(Path(__file__).parent/'fonts')))
                    if spare < 0: raise ToolError('INVALID_ARGUMENTS', 'Text does not fit the original field legibly.')
                    if not value:
                        # An empty form still needs a content stream for grafting.
                        canvas.draw_rect(canvas.rect, color=None, fill=(1, 1, 1))
                    appearance.subset_fonts()
                    old = page.get_contents()
                    xref = page.show_pdf_page(widget.rect, appearance, 0)
                    doc.xref_set_key(page.xref, 'Contents', '['+' '.join(f'{n} 0 R' for n in old)+']')
                    doc.xref_set_key(widget.xref, 'AP', f'<</N {xref} 0 R>>')
            for item in edits['overlays']:
                n = item['page']
                if not 1 <= n <= len(doc): raise ToolError('NOT_FOUND', 'PDF page does not exist.')
                page = doc[n-1]; rect = fitz.Rect(item['rect'])
                if rect.is_empty or rect.is_infinite or not page.rect.contains(rect):
                    raise ToolError('INVALID_ARGUMENTS', 'Text rectangle must be inside the page.')
                with fitz.open() as appearance:
                    canvas = appearance.new_page(width=rect.width, height=rect.height)
                    markup, css = _html(item['text'], item['align'], item['font_size'])
                    spare, scale = canvas.insert_htmlbox(canvas.rect, markup, css=css, scale_low=1,
                        archive=fitz.Archive(str(Path(__file__).parent/'fonts')))
                    if spare < 0: raise ToolError('INVALID_ARGUMENTS', 'Text does not fit the selected rectangle.')
                    appearance.subset_fonts()
                    page.show_pdf_page(rect, appearance, 0)
            doc.save(path, incremental=True, no_new_id=True, encryption=fitz.PDF_ENCRYPT_KEEP)
        result = path.read_bytes()
        if not result.startswith(raw): raise RuntimeError('Original PDF prefix changed')
        return result


class FormWorkspace(Workspace):
    pdf_editor = staticmethod(edit_pdf)

    def __init__(self, package, corpus_loader):
        super().__init__(package, corpus_loader)
        self._schemas = {t['name']: t for t in json.loads((package/'tools.json').read_text())}

    def __call__(self, state, name, arguments):
        if name not in {'read_case', 'inspect_pdf'}:
            return super().__call__(state, name, arguments)
        if name not in self._schemas: raise ToolError('UNKNOWN_TOOL', 'This tool is not offered.')
        if validate(arguments, self._schemas[name]['parameters']):
            raise ToolError('INVALID_ARGUMENTS', 'Arguments do not match the schema.')
        if state != self._state: raise RuntimeError('Workspace state differs')
        self.corpus_loader(); self.verify_files()
        if name == 'read_case':
            case = json.loads((self.package/'case_fixture.json').read_text())
            if case.get('fictional') is not True: raise RuntimeError('Case provenance is not explicit')
            return ToolResult({'fictional': True, 'content': json.dumps(case, ensure_ascii=False)})
        if arguments['location'] == 'source': _, raw = self.original(arguments['identifier'])
        else:
            raw = self._bytes.get(arguments['identifier'])
            if raw is None: raise ToolError('NOT_FOUND', 'No committed file has this path.')
        try:
            data = inspect_pdf(raw, arguments['page'])
            return ToolResult({'page_count': data['page_count'], 'page': data['page'],
                               'content': json.dumps(data, ensure_ascii=False)})
        except ToolError: raise
        except Exception as exc:
            raise ToolError('INVALID_ARGUMENTS', 'Not a supported PDF.') from exc

    def add_outputs(self, arguments, add):
        for item in arguments.get('pdfs', []):
            doc, raw = self.original(item['document_id'])
            if Path(doc['original']['path']).suffix != '.pdf':
                raise ToolError('INVALID_ARGUMENTS', 'PDF source required.')
            try: updated = self.pdf_editor(raw, item)
            except ToolError: raise
            except Exception as exc:
                raise ToolError('INVALID_ARGUMENTS', 'PDF edit cannot be applied.') from exc
            add(item['name'], updated, {'.pdf'})
