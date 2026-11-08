"""Private field checks for real saved drafts, never exposed to form tools."""
from io import BytesIO
from pathlib import Path
import unicodedata
from zipfile import ZipFile

from evaluation.check_functions import result
from .workspace import ROOT, _sheet_paths
from .workspace_checks import Checks, transfer_equal


def normalized(value):
    return ''.join(unicodedata.normalize('NFKC', value).split())


def overlay_ink(overlay):
    """Pixels of the actual shaped text, not unused layout-rectangle space.

    Replay verifies the saved PDF bytes. Re-render its literal overlay using
    the same font/HTML engine solely to measure ink; no model feedback is used.
    Coordinates are PDF points at two samples per point.
    """
    import fitz
    from .form_workspace import _html
    rect = fitz.Rect(overlay['rect'])
    with fitz.open() as doc:
        page = doc.new_page(width=rect.width, height=rect.height)
        markup, css = _html(overlay['text'], overlay['align'], overlay['font_size'])
        page.insert_htmlbox(page.rect, markup, css=css, scale_low=1,
            archive=fitz.Archive(str(Path(__file__).parent/'fonts')))
        pix = page.get_pixmap(matrix=fitz.Matrix(2, 2), colorspace=fitz.csGRAY, alpha=False)
        return [(rect.x0 + (i % pix.width + .5)/2,
                 rect.y0 + (i // pix.width + .5)/2)
                for i, value in enumerate(pix.samples) if value < 200]


def ink_is_blank(page, points):
    """A free-position training label may only add ink over blank source pixels.

    Check actual original raster content, including logos and lines; transparent
    margins of image/layout boxes do not count as printed government content.
    This is an overlap guard, not a human visual-readability judgement.
    """
    import fitz
    pix = page.get_pixmap(matrix=fitz.Matrix(2, 2), colorspace=fitz.csGRAY,
                         alpha=False, annots=False)
    samples = pix.samples
    return bool(points) and all(0 <= int(x*2) < pix.width and
        0 <= int(y*2) < pix.height and samples[int(y*2)*pix.width+int(x*2)] >= 230
        for x, y in points)


def matches_words(text, groups):
    return all(any(normalized(word) in normalized(text) for word in group)
               for group in groups)


class FormChecks(Checks):
    require_read_case = True

    def form_completion(self, record, check):
        import fitz
        from openpyxl import load_workbook
        r = self.replay(record); gold = self.expected(); bad = []
        versions = r['state']['versions']; expected = gold['form_stages']
        if self.require_read_case and not any(row['kind'] == 'tool_result' and row['payload']['name'] == 'read_case'
                   and row['payload']['result'].get('fictional') is True
                   and r['writes'] and row['seq'] < r['writes'][0]['seq'] for row in r['trace']):
            bad.append('Fictional case was not read before drafting')
        if len(versions) < len(expected): bad.append('Missing required draft/correction stage')
        selected = ([versions[0], versions[-1]] if len(expected) == 2 and len(versions) >= 2
                    else versions[-1:])
        docs = {d['document_id']: d for d in r['corpus']['documents']}
        for version, stage in zip(selected, expected):
            try:
                raw = r['files'][version['directory']+'/'+stage['name']]
                original = (ROOT/docs[stage['source_id']]['original']['path']).read_bytes()
                if stage['format'] == 'pdf':
                    if not raw.startswith(original): bad.append('Original PDF prefix changed')
                    with fitz.open(stream=raw, filetype='pdf') as after, fitz.open(stream=original, filetype='pdf') as before:
                        if len(after) != len(before): bad.append('PDF page count changed')
                        fields = {f'{p.number+1}:{i}': w for p in after for i,w in enumerate(p.widgets() or [],1)}
                        prior = {f'{p.number+1}:{i}': w for p in before for i,w in enumerate(p.widgets() or [],1)}
                        if set(fields) != set(prior): bad.append('PDF field identities changed')
                        for key, widget in fields.items():
                            value = stage.get('widgets', {}).get(key, prior[key].field_value)
                            actual = widget.field_value
                            aliases = stage.get('widget_aliases', {}).get(key, [value])
                            if actual not in aliases or widget.field_name != prior[key].field_name:
                                bad.append('Wrong/missing PDF field '+key)
                        draft = next(p for p in version['arguments']['pdfs'] if p['name'] == stage['name'])
                        measured = [(o, overlay_ink(o)) for o in draft['overlays']]
                        blank_labels = set()
                        for item in stage.get('regions', []):
                            groups = item.get('word_groups')
                            if item.get('blank_label'):
                                found = [i for i, (o, ink) in enumerate(measured)
                                         if o['page'] == item['page'] and matches_words(o['text'], groups)
                                         and ink_is_blank(before[o['page']-1], ink)]
                                blank_labels.update(found)
                                matched = bool(found)
                            else:
                                areas = [item['rect'], *item.get('alternative_rects', [])]
                                texts = [after[item['page']-1].get_textbox(fitz.Rect(area)) for area in areas]
                                alternatives = item.get('alternatives', [item.get('text', '')])
                                matched = any(matches_words(text, groups) if groups else
                                              any(normalized(value) in normalized(text) for value in alternatives)
                                              for text in texts)
                            if not matched:
                                bad.append('Missing text in correct form area: '+item.get('text', 'training label'))
                        # Layout boxes may extend over unedited areas; only
                        # actual rendered ink may touch applicant regions. A
                        # free-position label additionally needs blank pixels.
                        for i, (overlay, ink) in enumerate(measured):
                            zones = [fitz.Rect(z['rect']) for z in gold['allowed_overlay_regions']
                                     if z['page'] == overlay['page']]
                            if i not in blank_labels and not all(
                                    any(zone.contains(fitz.Point(x, y)) for zone in zones) for x, y in ink):
                                bad.append('Overlay touches a non-applicant area')
                else:
                    with ZipFile(BytesIO(original)) as a, ZipFile(BytesIO(raw)) as b:
                        changed = {_sheet_paths(original)[stage['sheet']]}
                        if a.namelist() != b.namelist() or any(a.read(n) != b.read(n) for n in a.namelist() if n not in changed):
                            bad.append('Unedited workbook members changed')
                    a, b = (load_workbook(BytesIO(x), data_only=False) for x in (original, raw))
                    try:
                        if a.sheetnames != b.sheetnames: bad.append('Workbook sheet set changed')
                        sheet = b[stage['sheet']]
                        for cell, value in stage['cells'].items():
                            actual = sheet[cell].value
                            good = actual is None if value is None else transfer_equal(actual, value, cell in stage['numeric_cells'])
                            if cell in stage['numeric_cells'] and type(actual) not in (int, float): good = False
                            if not good or sheet[cell].data_type == 'f': bad.append('Wrong/missing workbook field '+cell)
                        for s in b:
                            for row in s:
                                for cell in row:
                                    if s.title != stage['sheet'] or cell.coordinate not in stage['cells']:
                                        if cell.value != a[s.title][cell.coordinate].value:
                                            bad.append('Unexpected workbook edit '+cell.coordinate)
                    finally: a.close(); b.close()
            except Exception as exc:
                bad.append('Draft cannot be verified: '+type(exc).__name__)
        # Inspect the final saved bytes, not just the original form or proposal.
        if versions:
            latest = versions[-1]; target = latest['directory']+'/'+expected[-1]['name']
            calls = {x['payload']['call_id']: x for x in r['trace'] if x['kind'] == 'tool_call'}
            observed_pages, observed_cells = set(), set()
            for row in r['trace']:
                if row['kind'] != 'tool_result' or 'error' in row['payload']['result']: continue
                call = calls.get(row['payload']['call_id']); args = call['payload']['arguments']
                if args.get('location') != 'workspace' or args.get('identifier') != target: continue
                if row['payload']['name'] == 'inspect_pdf': observed_pages.add(args['page'])
                if row['payload']['name'] == 'inspect_workbook':
                    if args.get('sheet') == expected[-1].get('sheet'):
                        observed_cells.update(c['cell'] for c in row['payload']['result']['cells'])
            if expected[-1]['format'] == 'pdf':
                if not set(range(1, expected[-1]['pages']+1)) <= observed_pages: bad.append('Final PDF was not inspected')
            elif not set(expected[-1]['cells']) <= observed_cells: bad.append('Final workbook fields were not inspected')
        return result(bool(versions) and not bad and not r['bad'] and not r['actual_bad'],
            '; '.join(bad) or 'Saved applicant fields, correction, original integrity and reread agree. Legal eligibility, visual quality and evidence support require review.', paths=['final_state.versions'])
