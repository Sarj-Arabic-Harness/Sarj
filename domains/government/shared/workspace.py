"""Real, isolated document bundles. No government calls or answer-aware tools.

Every commit is immutable. Retrying the same operation is idempotent; source
copies and XLSX edits use verified retained bytes. XLSX edits replace only
worksheet XML, preserving every other ZIP member (including validations).
"""
from copy import deepcopy
from io import BytesIO
import hashlib
import json
from pathlib import Path
import re
import shutil
import tempfile
from zipfile import ZipFile, ZIP_STORED

from runtime import document_tools
from runtime.schema import validate
from runtime.types import ToolError, ToolResult

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
TOOL_NAMES = document_tools.TOOL_NAMES | {'read_workspace', 'inspect_workbook', 'save_bundle'}
MAIN = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'
REL = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'


def xml(raw):
    from lxml import etree as ET
    # Preserve namespace maps, including prefixes referenced only by
    # mc:Ignorable/extension attributes. ElementTree would drop those maps.
    return ET.fromstring(raw, ET.XMLParser(resolve_entities=False, no_network=True))


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def load_corpus(package, lock_digest):
    """Verify both original bytes and the complete, fixed derived representation."""
    lock_raw = (package / 'source_lock.json').read_bytes()
    if digest(lock_raw) != lock_digest:
        raise RuntimeError('Source lock differs from trusted task binding')
    for relative, expected in json.loads(lock_raw).items():
        path = ROOT / relative
        if Path(relative).is_absolute() or '..' in Path(relative).parts:
            raise RuntimeError('Unsafe source path')
        if any(p.is_symlink() for p in (path, *path.parents)) or digest(path.read_bytes()) != expected:
            raise RuntimeError('Retained source or complete extraction differs: ' + relative)
    return json.loads((package / 'full_sources.json').read_text())


def _sheet_paths(raw):
    with ZipFile(BytesIO(raw)) as z:
        rels = {r.attrib['Id']: r.attrib['Target'] for r in xml(z.read('xl/_rels/workbook.xml.rels'))}
        sheets = xml(z.read('xl/workbook.xml')).find('{'+MAIN+'}sheets')
        found = {}
        for s in sheets:
            target = rels[s.attrib['{'+REL+'}id']]
            path = target.lstrip('/') if target.startswith('/') else 'xl/' + target
            if '..' in Path(path).parts or path not in z.namelist():
                raise ValueError('Unsafe workbook relationship')
            found[s.attrib['name']] = path
        return found


def edit_workbook(raw, edits):
    """Literal cell assignments only. No formula evaluation, macros or uploads."""
    from openpyxl.utils.cell import coordinate_to_tuple
    from lxml import etree as ET
    paths = _sheet_paths(raw)
    grouped, seen = {}, set()
    for edit in edits:
        sheet, cell, value = edit['sheet'], edit['cell'], edit['value']
        if sheet not in paths or not re.fullmatch(r'[A-Z]{1,3}[1-9][0-9]{0,3}', cell):
            raise ToolError('INVALID_ARGUMENTS', 'Unknown worksheet or invalid cell address.')
        if (sheet, cell) in seen:
            raise ToolError('INVALID_ARGUMENTS', 'Duplicate cell edit.')
        seen.add((sheet, cell))
        grouped.setdefault(paths[sheet], []).append((cell, value))
    replacements = {}
    with ZipFile(BytesIO(raw)) as z:
        for path, changes in grouped.items():
            tree = xml(z.read(path))
            data = tree.find('{'+MAIN+'}sheetData')
            if data is None:
                raise ToolError('INVALID_ARGUMENTS', 'Unsupported worksheet structure.')
            for address, value in changes:
                row_number, _ = coordinate_to_tuple(address)
                row = next((r for r in data if r.attrib.get('r') == str(row_number)), None)
                if row is None:
                    row = ET.Element('{'+MAIN+'}row', {'r': str(row_number)})
                    data.append(row)
                cell = next((c for c in row if c.attrib.get('r') == address), None)
                if cell is None:
                    cell = ET.SubElement(row, '{'+MAIN+'}c', {'r': address})
                for child in list(cell):
                    if child.tag in {'{'+MAIN+'}v', '{'+MAIN+'}f', '{'+MAIN+'}is'}:
                        cell.remove(child)
                cell.attrib.pop('t', None)
                if isinstance(value, str):
                    cell.set('t', 'inlineStr')
                    node = ET.SubElement(ET.SubElement(cell, '{'+MAIN+'}is'), '{'+MAIN+'}t')
                    node.set('{http://www.w3.org/XML/1998/namespace}space', 'preserve')
                    node.text = value
                elif value is not None:
                    ET.SubElement(cell, '{'+MAIN+'}v').text = str(value)
                row[:] = sorted(row, key=lambda c: coordinate_to_tuple(c.attrib['r'])[1])
            data[:] = sorted(data, key=lambda r: int(r.attrib['r']))
            # Keep declared dimensions large enough for new cells.
            addresses = [coordinate_to_tuple(c.attrib['r']) for r in data for c in r]
            dim = tree.find('{'+MAIN+'}dimension')
            if dim is not None and addresses:
                from openpyxl.utils import get_column_letter
                dim.set('ref', 'A1:' + get_column_letter(max(c for r,c in addresses)) + str(max(r for r,c in addresses)))
            replacements[path] = ET.tostring(tree, encoding='utf-8', xml_declaration=True)
        out = BytesIO()
        with ZipFile(out, 'w') as dest:
            for info in z.infolist():
                # Stored members avoid zlib-version-dependent output bytes.
                # Every unedited member's content and metadata are preserved;
                # compression is container encoding, not worksheet content.
                dest.writestr(info, replacements.get(info.filename, z.read(info.filename)), compress_type=ZIP_STORED)
    return out.getvalue()


class Workspace:
    def __init__(self, package, corpus_loader):
        self.package, self.corpus_loader = package, corpus_loader
        self._temp = tempfile.TemporaryDirectory(prefix='sarj-government-bundle-')
        self.root = Path(self._temp.name)
        self._state = {'revision': 0, 'versions': []}
        if json.loads((package/'db.json').read_text()) != self._state:
            raise RuntimeError('Initial workspace must be empty')
        self._schemas = {t['name']: t for t in json.loads((HERE/'workspace_tools.json').read_text())}
        self._bytes = {}
        self.closed = False

    def close(self):
        self._temp.cleanup()
        self.closed = True

    def verify_files(self):
        if self.closed or not self.root.is_dir():
            raise RuntimeError('Workspace unavailable')
        actual = {}
        for p in self.root.rglob('*'):
            if p.is_symlink() or not (p.is_file() or p.is_dir()):
                raise RuntimeError('Nonregular workspace artifact')
            if p.is_file():
                actual[p.relative_to(self.root).as_posix()] = p.read_bytes()
        if actual != self._bytes:
            raise RuntimeError('Actual files differ; artifacts are never reconstructed')
        return actual

    def original(self, document_id):
        doc = next((d for d in self.corpus_loader()['documents'] if d['document_id'] == document_id), None)
        if doc is None:
            raise ToolError('NOT_FOUND', 'Document not found.')
        return doc, (ROOT / doc['original']['path']).read_bytes()

    def receipt(self, version):
        return {'status': 'saved', 'revision': version['revision'], 'directory': version['directory'],
                'files': deepcopy(version['files'])}

    def __call__(self, state, name, arguments):
        if name not in self._schemas:
            raise ToolError('UNKNOWN_TOOL', 'This tool is not offered.')
        if validate(arguments, self._schemas[name]['parameters']):
            raise ToolError('INVALID_ARGUMENTS', 'Arguments do not match schema.')
        if state != self._state:
            raise RuntimeError('State differs from actual workspace commits')
        self.corpus_loader()
        self.verify_files()
        if name in document_tools.TOOL_NAMES:
            catalog = document_tools.trusted_database(self.corpus_loader, self.package/'document_catalog.json')
            return document_tools.execute(catalog, name, arguments, corpus_loader=self.corpus_loader,
                db_path=self.package/'document_catalog.json', tools_path=HERE/'workspace_tools.json')
        if name == 'read_workspace':
            path = arguments.get('path')
            if path is not None and path not in self._bytes:
                raise ToolError('NOT_FOUND', 'No committed file has this path.')
            content = None
            if path is not None and Path(path).suffix in {'.md','.txt','.json','.csv'}:
                content = self._bytes[path].decode('utf-8')
            return ToolResult({'revision': self._state['revision'],
                'versions': [{'revision': v['revision'], 'directory': v['directory'], 'files': deepcopy(v['files'])}
                             for v in self._state['versions']], 'path': path, 'content': content})
        if name == 'inspect_workbook':
            if arguments['location'] == 'source':
                _, raw = self.original(arguments['identifier'])
            else:
                raw = self._bytes.get(arguments['identifier'])
                if raw is None:
                    raise ToolError('NOT_FOUND', 'Workbook not found.')
            try:
                from openpyxl import load_workbook
                import warnings
                with warnings.catch_warnings():
                    warnings.simplefilter('ignore', UserWarning)
                    book = load_workbook(BytesIO(raw), data_only=False)
                sheets = [{'name': s.title, 'rows': s.max_row, 'columns': s.max_column} for s in book]
                selected = arguments.get('sheet')
                cells = []
                if selected is not None:
                    if selected not in book.sheetnames:
                        raise ToolError('NOT_FOUND', 'Worksheet not found.')
                    s = book[selected]
                    r, c = arguments.get('start_row',1), arguments.get('start_column',1)
                    for row in s.iter_rows(min_row=r, max_row=r+arguments.get('row_count',10)-1,
                                           min_col=c, max_col=c+arguments.get('column_count',20)-1):
                        for cell in row:
                            value = cell.value
                            if value is not None and type(value) not in (str, int, float, bool):
                                value = value.isoformat() if hasattr(value,'isoformat') else str(value)
                            cells.append({'cell':cell.coordinate,'value':value,'data_type':cell.data_type})
                book.close()
                return ToolResult({'sheets':sheets,'sheet':selected,'cells':cells})
            except ToolError:
                raise
            except Exception as exc:
                raise ToolError('INVALID_ARGUMENTS','Not a supported retained workbook.') from exc
        # save_bundle: resolve the operation key before checking the revision.
        if not arguments['request_id'].strip():
            raise ToolError('INVALID_ARGUMENTS', 'Operation key must not be blank.')
        prior = next((v for v in self._state['versions'] if v['arguments']['request_id']==arguments['request_id']),None)
        if prior is not None:
            if prior['arguments'] != arguments:
                raise ToolError('CONFLICT', 'Operation key already has different arguments.')
            return ToolResult(self.receipt(prior))
        if arguments['expected_revision'] != self._state['revision']:
            raise ToolError('CONFLICT', 'Expected revision is stale.')
        files = {}
        def add(path, raw, extensions):
            if not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,99}',path) or Path(path).suffix not in extensions or path in files:
                raise ToolError('INVALID_ARGUMENTS','Use distinct flat filenames with the documented extension.')
            files[path] = raw
        for item in arguments['texts']:
            add(item['name'],item['content'].encode('utf-8'),{'.md','.txt','.json','.csv'})
        for item in arguments['copies']:
            doc, raw = self.original(item['document_id'])
            suffix = Path(doc['original']['path']).suffix
            add(item['name'],raw,{suffix})
        for item in arguments['workbooks']:
            doc, raw = self.original(item['document_id'])
            if Path(doc['original']['path']).suffix != '.xlsx':
                raise ToolError('INVALID_ARGUMENTS','Workbook source must be XLSX.')
            add(item['name'],edit_workbook(raw,item['edits']),{'.xlsx'})
        self.add_outputs(arguments, add)
        if not files or sum(map(len,files.values())) > 20_000_000:
            raise ToolError('INVALID_ARGUMENTS','Bundle must contain files and stay within 20 MB.')
        revision = self._state['revision']+1
        directory = 'bundle/revision-'+str(revision)
        version = {'revision':revision,'directory':directory,'arguments':deepcopy(arguments),
                   'files':[{'path':directory+'/'+name,'sha256':digest(raw),'bytes':len(raw)} for name,raw in sorted(files.items())]}
        parent = self.root/'bundle'
        parent.mkdir(exist_ok=True)
        pending = Path(tempfile.mkdtemp(prefix='.pending-',dir=parent))
        try:
            for name, raw in files.items():
                (pending/name).write_bytes(raw)
            pending.rename(self.root/directory)
        except Exception:
            if pending.exists():
                shutil.rmtree(pending)
            raise
        self._bytes.update({directory+'/'+name:raw for name,raw in files.items()})
        self._state['revision']=revision
        self._state['versions'].append(version)
        state.clear()
        state.update(deepcopy(self._state))
        return ToolResult(self.receipt(version),committed=True)

    def add_outputs(self, arguments, add):
        """Opt-in file formats participate in the same atomic commit."""

    def export_artifacts(self, destination):
        files = self.verify_files()
        destination = Path(destination)
        if destination.exists() or destination.is_symlink():
            raise RuntimeError('Export requires a new directory')
        destination.mkdir(parents=True)
        for relative, raw in files.items():
            path = destination/relative
            path.parent.mkdir(parents=True,exist_ok=True)
            with path.open('xb') as stream:
                stream.write(raw)
            if path.read_bytes()!=raw:
                raise RuntimeError('Export bytes differ')
        return {'root':'artifacts','sha256':{p:digest(b) for p,b in sorted(files.items())},
                'bytes':{p:len(b) for p,b in sorted(files.items())}}
