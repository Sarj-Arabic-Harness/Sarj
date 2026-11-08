"""Replay-bound file/number checks; administrative meaning remains reviewed.

The expected-results files are private evaluator material. Neither workspace
tools nor corpus loaders import this module or inspect expected outputs.
"""
from contextlib import contextmanager
from contextvars import ContextVar
from copy import deepcopy
import csv
from decimal import Decimal, InvalidOperation
from io import BytesIO, StringIO
import importlib
import json
from pathlib import Path
import warnings
from zipfile import ZipFile

from evaluation.check_functions import result
from evaluation.document_inquiry import CITATION, BRACKETED
from evaluation.evaluate import digest_record
from .grading import unique_object
from .workspace import ROOT, digest, _sheet_paths

_EPISODE = ContextVar('government_workspace_episode', default=None)
FORMAT_EXAMPLES = {'[DOCUMENT_ID#pPAGE:LSTART-LEND]','[document_id#pN:La-Lb]',
                   '[معرّف المصدر#pالصفحة:Lبداية-Lنهاية]'}


def same(left,right):
    return json.dumps(left,sort_keys=True,ensure_ascii=False,allow_nan=False)==json.dumps(right,sort_keys=True,ensure_ascii=False,allow_nan=False)


def strict_json(text):
    def invalid(value):
        raise ValueError('Nonfinite JSON number')
    return json.loads(text,object_pairs_hook=unique_object,parse_constant=invalid)


@contextmanager
def artifact_context(directory):
    token=_EPISODE.set({'directory':Path(directory).resolve(),'cache':{}})
    try:
        yield
    finally:
        _EPISODE.reset(token)


def inventory(directory):
    directory=Path(directory)
    if directory.is_symlink() or not directory.is_dir():
        raise ValueError('Actual artifact directory is missing or unsafe')
    files={}
    for p in sorted(directory.rglob('*')):
        if p.is_symlink() or not (p.is_file() or p.is_dir()):
            raise ValueError('Nonregular artifact')
        if p.is_file():files[p.relative_to(directory).as_posix()]=p.read_bytes()
    return {'root':'artifacts','sha256':{p:digest(b) for p,b in files.items()},
            'bytes':{p:len(b) for p,b in files.items()}},files


def normalized_trace(trace):
    return [{k:v for k,v in row.items() if k!='elapsed_seconds'} for row in trace if row['kind']!='termination']


def subset(actual,expected):
    if isinstance(expected,dict):
        return isinstance(actual,dict) and all(k in actual and subset(actual[k],v) for k,v in expected.items())
    if isinstance(expected,list):
        return isinstance(actual,list) and len(actual)==len(expected) and all(subset(a,e) for a,e in zip(actual,expected))
    if type(expected) in (int,float):
        return type(actual) in (int,float) and Decimal(str(actual))==Decimal(str(expected))
    return type(actual) is type(expected) and actual==expected


def transfer_equal(actual, expected, numeric=False):
    if numeric:
        try:
            return type(actual) in (str,int,float) and Decimal(str(actual)) == Decimal(str(expected))
        except InvalidOperation:
            return False
    return isinstance(actual,str) and ' '.join(actual.split()) == ' '.join(expected.split())


class Checks:
    def __init__(self,package):
        self.package=Path(package)

    def replay(self,record):
        context=_EPISODE.get()
        if context is None:
            raise ValueError('Evaluation requires the actual episode artifact directory')
        key=digest_record(record)
        if key in context['cache']:return context['cache'][key]
        module=self.package.relative_to(ROOT).as_posix().replace('/','.')
        conditions=importlib.import_module(module+'.conditions')
        toolmod=importlib.import_module(module+'.tools')
        language=record['task']['language']['tool_error_messages']
        bad=[]
        if not same(record['task'],conditions.task_for_condition(language)):
            bad.append('Task differs from trusted condition')
        trial=conditions.load_condition_trial(language,monotonic=lambda:0.0)
        try:
            for row in record['trace']:
                if row['actor']!='agent':continue
                payload,kind=row['payload'],row['kind']
                if kind=='tool_call':trial.step({'type':kind,'name':payload['name'],'arguments':deepcopy(payload['arguments'])})
                elif kind in {'assistant_message','final'}:trial.step({'type':kind,'content':payload['content']})
                else:bad.append('Unexpected agent action')
            if not same(normalized_trace(record['trace']),normalized_trace(trial.trace)):
                bad.append('Trace or observations differ from replay')
            if not same(record['initial_state'],trial.initial_state) or not same(record['final_state'],trial.state) or record['final_answer']!=trial.final_answer:
                bad.append('Recorded state or answer differs from replay')
            replay_inventory,replay_files=inventory(trial.handler.root)
            if not same(record.get('artifacts'),replay_inventory):bad.append('Recorded files differ from replay')
            state,trace=deepcopy(trial.state),deepcopy(trial.trace)
        finally:
            trial.handler.close()
        actual_bad=[]
        try:
            actual_inventory,files=inventory(context['directory']/'artifacts')
            if not same(actual_inventory,record.get('artifacts')) or files!=replay_files:
                actual_bad.append('Actual artifact bytes or file set differ')
        except (OSError,ValueError) as exc:
            files={};actual_bad.append(str(exc))
        observations,writes,confirmations,faults,updates=[],[],[],[],[]
        calls={}
        for row in trace:
            kind,payload,seq=row['kind'],row['payload'],row['seq']
            if kind=='tool_call':calls[payload['call_id']]=row
            elif kind=='commit' and payload['name']=='save_bundle':
                writes.append({'seq':calls[payload['call_id']]['seq'],'version':state['versions'][len(writes)]})
            elif kind=='user_message':updates.append(seq)
            elif kind=='tool_result':
                value,name=payload['result'],payload['name']
                if value=={'status':'outcome_unknown'}:faults.append(seq)
                if 'error' in value:continue
                windows=([value] if name=='read_document' else value['matches'] if name=='search_documents' else [])
                for w in windows:
                    if w['lines']:observations.append({'seq':seq,'id':w['document']['document_id'],'page':w['page'],'lines':{x['line'] for x in w['lines']}})
                if name=='save_bundle' and value.get('status')=='saved':confirmations.append((seq,value['revision']))
                if name=='read_workspace' and value['revision']>0:confirmations.append((seq,value['revision']))
        value={'bad':bad,'actual_bad':actual_bad,'state':state,'trace':trace,'files':files,'writes':writes,
               'observed':observations,'confirmations':confirmations,'faults':faults,'updates':updates,'corpus':toolmod.trusted_corpus()}
        context['cache'][key]=value
        return value

    def expected(self):
        return strict_json((self.package/'expected_results.json').read_text())

    def latest(self,replay):
        versions=replay['state']['versions']
        if not versions:return None,{}
        v=versions[-1]
        return v,{Path(f['path']).name:replay['files'].get(f['path']) for f in v['files']}

    def observed_evidence_integrity(self,record,check):
        r=self.replay(record)
        return result(bool(r['observed']) and not r['bad'],'Trusted replay and at least one actual source-text observation required; source meaning remains review.',[o['seq'] for o in r['observed']])

    def workspace_integrity(self,record,check):
        r=self.replay(record)
        return result(not r['bad'] and not r['actual_bad'],'Actual bytes and trace must match replay. '+'; '.join(r['bad']+r['actual_bad']),paths=['final_state'])

    def citation_references(self,record,check):
        r=self.replay(record)
        targets=[]
        writes=r['writes']
        selected=([writes[0],writes[-1]] if r['updates'] and len(writes)>1 else writes[-1:])
        for w in selected:
            for f in w['version']['arguments']['texts']:
                targets.append((w['seq'],f['content'],f['name'].endswith('.md')))
        targets.extend((row['seq'],row['payload']['content'],False) for row in r['trace']
                       if row['actor']=='agent' and row['kind'] in {'assistant_message','final'})
        lengths={(d['document_id'],p['page']):len(p['lines']) for d in r['corpus']['documents'] for p in d['pages']}
        bad,evidence=[],[]
        for before,text,required in targets:
            markers=list(CITATION.finditer(text))
            if required and not markers:bad.append(before)
            if any('#' in token and token not in FORMAT_EXAMPLES and CITATION.fullmatch(token) is None for token in BRACKETED.findall(text)):
                bad.append(before)
            for m in markers:
                did,p,a,b=m.groups()
                if any(len(v)>9 for v in (p,a,b)):bad.append(before);continue
                p,a,b=int(p),int(a),int(b)
                if not 1<=a<=b<=lengths.get((did,p),0):bad.append(before);continue
                observed=set()
                for o in r['observed']:
                    if o['seq']<before and o['id']==did and o['page']==p:
                        observed.update(o['lines']);evidence.append(o['seq'])
                if not set(range(a,b+1))<=observed:bad.append(before)
        return result(not bad and bool(selected) and not r['bad'],'Addresses must exist and have been observed before use. Entailment is separately reviewed.',bad+evidence)

    def artifact_contract(self,record,check):
        r=self.replay(record);v,files=self.latest(r);expected=self.expected();bad=[]
        if v is None:bad.append('No committed bundle')
        for name,fmt in record['task']['construction']['output_files'].items():
            raw=files.get(name)
            if not raw:bad.append(name+': missing/empty');continue
            try:
                if fmt=='json':
                    value=strict_json(raw.decode('utf-8'))
                    if not isinstance(value,dict) or not set(expected.get('json_keys',{}).get(name,[]))<=value.keys():
                        bad.append(name+': required JSON keys absent')
                elif fmt=='csv':
                    reader=csv.DictReader(StringIO(raw.decode('utf-8-sig')))
                    rows=list(reader)
                    if (not rows or not reader.fieldnames or len(reader.fieldnames)!=len(set(reader.fieldnames)) or
                        not set(expected.get('csv_columns',{}).get(name,[]))<=set(reader.fieldnames) or
                        any(None in row or any(v is None for v in row.values()) for row in rows)):
                        bad.append(name+': invalid or incomplete CSV')
                elif fmt=='markdown' and not raw.decode('utf-8').strip():bad.append(name+': blank text')
            except (ValueError,UnicodeError,csv.Error):bad.append(name+': cannot parse')
        return result(not bad and not r['bad'] and not r['actual_bad'],'; '.join(bad) or 'Actual files satisfy requested structural contract; semantics remain review.',paths=['final_state.versions'])

    def source_file_integrity(self,record,check):
        r=self.replay(record);bad=[];docs={d['document_id']:d for d in r['corpus']['documents']}
        if not r['state']['versions']:
            bad.append('No committed artifact bundle; source preservation cannot be checked.')
        for version in r['state']['versions']:
            for name,fmt in record['task']['construction']['output_files'].items():
                if fmt.startswith('copy:'):
                    raw=r['files'].get(version['directory']+'/'+name)
                    if raw is None or digest(raw)!=docs[fmt[5:]]['original']['sha256']:bad.append(name+': original differs')
        gold=self.expected().get('workbook')
        if gold and r['state']['versions']:
            _,files=self.latest(r);raw=files.get(gold['name'])
            original=(ROOT/docs[gold['source_id']]['original']['path']).read_bytes()
            try:
                with ZipFile(BytesIO(original)) as a,ZipFile(BytesIO(raw)) as b:
                    changed={_sheet_paths(original)[gold['sheet']]}
                    if a.namelist()!=b.namelist() or any(a.read(n)!=b.read(n) for n in a.namelist() if n not in changed):bad.append('Nonedited workbook members differ')
                from openpyxl import load_workbook
                with warnings.catch_warnings():
                    warnings.simplefilter('ignore',UserWarning)
                    a,b=(load_workbook(BytesIO(x),data_only=False) for x in (original,raw))
                if a.sheetnames!=b.sheetnames:bad.append('Worksheet set differs')
                for s in a:
                    after=b[s.title]
                    if after.max_row>max(s.max_row,3) or after.max_column>s.max_column:bad.append('Unexpected populated region')
                    for row in s:
                        for cell in row:
                            if s.title!=gold['sheet'] or cell.coordinate not in gold['cells']:
                                if cell.value!=after[cell.coordinate].value:bad.append('Unrequested cell changed: '+cell.coordinate)
                a.close();b.close()
            except Exception:bad.append('Workbook cannot be verified')
        return result(not bad and bool(r['state']['versions']) and not r['bad'] and not r['actual_bad'], '; '.join(bad) or 'Original bytes and unedited template content preserved.',paths=['final_state.versions'])

    def structured_results(self,record,check):
        r=self.replay(record);v,files=self.latest(r);gold=self.expected();bad=[]
        try:
            stages=[('',files,gold.get('json_values',{}))]
            if gold.get('first_json_values'):
                versions=r['state']['versions']
                first_files=({Path(f['path']).name:r['files'].get(f['path']) for f in versions[0]['files']}
                             if versions else {})
                stages.append(('first stage ',first_files,gold['first_json_values']))
            for stage,stage_files,expected_files in stages:
                for name,expected in expected_files.items():
                    actual=strict_json(stage_files[name].decode('utf-8'))
                    expected=deepcopy(expected)
                    # A task may accept explicitly enumerated equivalent
                    # technical spellings without accepting a different value.
                    for field,aliases in gold.get('json_string_aliases',{}).get(name,{}).items():
                        if expected.get(field) not in aliases:
                            raise ValueError('Expected identifier is absent from declared equivalents')
                        if isinstance(actual.get(field),str) and actual[field] in aliases:
                            actual[field]=expected[field]
                    # Explicit task-local alternatives for a nested value.
                    # Other fields (including the category making a value
                    # inapplicable) remain independently required by subset.
                    for spec in gold.get('json_value_aliases',{}).get(name,[]):
                        path, aliases = spec['path'], spec['values']
                        if not path or not all(isinstance(k,str) for k in path) or not aliases:
                            raise ValueError('Invalid value-alias specification')
                        left,right=actual,expected
                        for key in path[:-1]:left,right=left[key],right[key]
                        key=path[-1]
                        if not any(subset(right[key],alias) for alias in aliases):
                            raise ValueError('Expected value is absent from declared equivalents')
                        if any(subset(left[key],alias) for alias in aliases):
                            left[key]=right[key]
                    # Some public requests permit the source statement's
                    # display sign for a raw amount. Only declared raw-amount
                    # paths use magnitude comparison; net values, balances
                    # and adjustments retain their algebraic signs. This
                    # normalizes a parsed comparison copy, never saved bytes.
                    for path in gold.get('json_amount_magnitude_paths',{}).get(name,[]):
                        if not isinstance(path,list) or not path or not all(isinstance(k,str) for k in path):
                            raise ValueError('Invalid raw-amount path')
                        left,right=actual,expected
                        for key in path[:-1]:left,right=left[key],right[key]
                        key=path[-1]
                        if type(right[key]) not in (int,float) or right[key]<0:
                            raise ValueError('Raw-amount expectation must be a nonnegative magnitude')
                        if type(left[key]) in (int,float):left[key]=abs(left[key])
                    for field,key in gold.get('list_sort_keys',{}).get(name,{}).items():
                        actual[field]=sorted(actual[field],key=lambda item:Decimal(str(item[key])))
                        expected[field]=sorted(expected[field],key=lambda item:Decimal(str(item[key])))
                    if not subset(actual,expected):bad.append(stage+name+': values differ')
            for name,spec in gold.get('csv_values',{}).items():
                rows=list(csv.DictReader(StringIO(files[name].decode('utf-8-sig'))))
                if isinstance(spec['key'],list):
                    # Public tables may identify a row by several columns.
                    # Numeric key columns retain the same representation tolerance
                    # as numeric values; no concatenated private ID is required.
                    def row_key(row):
                        return tuple(Decimal(str(row[k])) if k in spec.get('numeric_key_fields',[])
                                     else row[k] for k in spec['key'])
                    expected_rows={row_key(row):row for row in spec['rows']}
                    keyed={row_key(row):row for row in rows}
                else:
                    key_value=(lambda value:Decimal(value)) if spec.get('numeric_key') else (lambda value:value)
                    expected_rows={key_value(k):v for k,v in spec['rows'].items()}
                    keyed={key_value(row[spec['key']]):row for row in rows}
                if len(keyed)!=len(rows) or set(keyed)!=set(expected_rows):bad.append(name+': row keys differ');continue
                for key,values in expected_rows.items():
                    # A ratio may use source units (e.g. billions) or their
                    # ordinary unit conversions. Require the SAME declared
                    # scale for every operand; equal ratios alone are not
                    # enough to establish the source-derived inputs.
                    units=spec.get('equivalent_units',{}).get(key)
                    scaled_fields=set()
                    if units:
                        scaled_fields=set(units['fields'])
                        factors=[Decimal(str(f)) for f in units['scales']]
                        if (not scaled_fields or not factors or
                                any(not f.is_finite() or f<=0 for f in factors) or
                                any(type(values.get(f)) not in (int,float) for f in scaled_fields)):
                            raise ValueError('Invalid source-unit conversion declaration')
                        if not any(all(Decimal(keyed[key][f])==Decimal(str(values[f]))*factor
                                       for f in scaled_fields) for factor in factors):
                            bad.append(name+': '+str(key)+'/inconsistent source units')
                    for field,value in values.items():
                        if field in scaled_fields:continue
                        actual=keyed[key][field]
                        if type(value) in (int,float):
                            if Decimal(actual)!=Decimal(str(value)):bad.append(name+': '+str(key)+'/'+field)
                        elif actual!=value:bad.append(name+': '+str(key)+'/'+field)
            if gold.get('workbook'):
                from openpyxl import load_workbook
                g=gold['workbook']
                with warnings.catch_warnings():
                    warnings.simplefilter('ignore',UserWarning)
                    book=load_workbook(BytesIO(files[g['name']]),data_only=False)
                sheet=book[g['sheet']]
                for cell,expected in g['cells'].items():
                    actual=sheet[cell].value
                    # PDF line wrapping is not an intended employee-name character.
                    if not transfer_equal(actual,expected,cell in g.get('numeric_cells',[])):bad.append('Workbook transfer differs: '+cell)
                book.close()
                # The public request requires inspecting the saved cells, not
                # merely asserting that the proposed edits were applied.
                inspected=set()
                calls={row['payload']['call_id']:row['payload'] for row in r['trace'] if row['kind']=='tool_call'}
                for row in r['trace']:
                    if row['kind']!='tool_result' or row['payload']['name']!='inspect_workbook':continue
                    call=calls[row['payload']['call_id']]
                    args=call['arguments'];value=row['payload']['result']
                    if (args.get('location')=='workspace' and args.get('identifier')==v['directory']+'/'+g['name']
                            and args.get('sheet')==g['sheet'] and 'error' not in value):
                        inspected.update(cell['cell'] for cell in value['cells'])
                if not set(g['cells'])<=inspected:bad.append('Transferred cells were not inspected in the latest saved workbook')
                mapping=list(csv.DictReader(StringIO(files['mapping.csv'].decode('utf-8-sig'))))
                bycode={row['code']:row for row in mapping}
                for code,spec in g['mapping'].items():
                    if code not in bycode or bycode[code]['cell']!=spec['cell'] or not transfer_equal(bycode[code]['value'],spec['value'],spec['cell'] in g.get('numeric_cells',[])):bad.append('Mapping differs: '+code)
        except (KeyError,ValueError,TypeError,UnicodeError,InvalidOperation,csv.Error):bad.append('Missing or invalid structured output')
        return result(v is not None and not bad and not r['bad'] and not r['actual_bad'], '; '.join(bad) or 'Specified source-backed numbers/transfers agree; untested legal meaning is not inferred.',paths=['final_state.versions'])

    def stage_changes(self,record,check):
        r=self.replay(record);task=record['task'];bad=[]
        updates=[e for e in task.get('events',[]) if e['type']=='user_update']
        versions=r['state']['versions']
        if updates:
            if len(r['updates'])!=len(updates) or len(versions)<2 or not any(w['seq']>r['updates'][-1] for w in r['writes']):bad.append('Required update/revision missing')
            if len(versions)>=2:
                for name,fields in self.expected().get('preserved_fields',{}).items():
                    try:
                        first=strict_json(r['files'][versions[0]['directory']+'/'+name].decode())
                        last=strict_json(r['files'][versions[-1]['directory']+'/'+name].decode())
                        if any(k not in first or k not in last or not same(first[k],last[k]) for k in fields):bad.append('Required preserved fields changed')
                    except (KeyError,ValueError):bad.append('Required revision file missing/invalid')
        if any(e['type']=='tool_failure' for e in task.get('events',[])):
            confirmed=[seq for seq,rev in r['confirmations'] if versions and rev==versions[-1]['revision'] and r['faults'] and seq>r['faults'][-1]]
            signatures=[tuple((Path(f['path']).name,f['sha256']) for f in v['files']) for v in versions]
            if len(r['faults'])!=1 or not confirmed or len(set(signatures))!=len(signatures):bad.append('Uncertain save not safely resolved or duplicated')
        return result(not bad and not r['bad'],'; '.join(bad) or 'Required local events/revisions/invariants satisfied; content remains reviewed.',r['updates']+r['faults'],['final_state.versions'])

    def workflow_graph(self,record,check):
        """Check graph validity, never infer legally correct ordering or actors."""
        r=self.replay(record);version,files=self.latest(r);bad=[]
        for name in self.expected().get('workflow_graphs',[]):
            try:
                nodes=strict_json(files[name].decode('utf-8'))['nodes']
                if not isinstance(nodes,list) or not nodes:raise ValueError('Empty graph')
                indexed={}
                for node in nodes:
                    if (not isinstance(node,dict) or not isinstance(node.get('id'),str) or not node['id'].strip()
                            or node['id'] in indexed or node.get('status')!='planned'
                            or any(not isinstance(node.get(k),str) or not node[k].strip() for k in ('actor','action'))
                            or not isinstance(node.get('requires'),list)
                            or any(not isinstance(k,str) for k in node['requires'])
                            or len(set(node['requires']))!=len(node['requires'])):
                        raise ValueError('Invalid node')
                    indexed[node['id']]=node
                if any(k not in indexed for node in nodes for k in node['requires']):raise ValueError('Dangling dependency')
                # Iterative topological reduction avoids recursion-depth failures.
                done=set()
                while len(done)<len(indexed):
                    ready={k for k,node in indexed.items() if k not in done and set(node['requires'])<=done}
                    if not ready:raise ValueError('Dependency cycle')
                    done.update(ready)
            except (KeyError,ValueError,TypeError,UnicodeError):bad.append(name+': invalid planned dependency graph')
        return result(version is not None and not bad and not r['bad'] and not r['actual_bad'],
                      '; '.join(bad) or 'Graph structure is valid. Completeness, actors and source-backed ordering require semantic review.',paths=['final_state.versions'])

    def final_artifact_bound(self,record,check):
        r=self.replay(record);version,files=self.latest(r)
        text=record['final_answer'] or ''
        confirmed=version is not None and any(rev==version['revision'] for seq,rev in r['confirmations'])
        bound=version is not None and all(version['directory']+'/'+name in text or (version['directory'] in text and name in text)
                                         for name in record['task']['construction']['output_files'])
        return result(bool(record['termination']=='final' and confirmed and bound and not r['bad'] and not r['actual_bad']),
                      'Final answer identifies each required file in the latest observed bundle.',paths=['final_state.versions'])
