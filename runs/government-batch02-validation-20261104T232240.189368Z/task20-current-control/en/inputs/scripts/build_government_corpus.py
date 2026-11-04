#!/usr/bin/env python3
"""Offline full-document extraction for new government packages.

No fetching, answer filtering or generated administrative content. Originals
and any full-page visual transcriptions must already be retained and hashed.
Use --write during construction, then explicitly bind the resulting hashes.
"""
import argparse
import csv
from io import BytesIO, StringIO
import hashlib
import json
from pathlib import Path
import sys
import textwrap
import unicodedata
import warnings

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from domains.government.scenarios.lb_civil_extract_inquiry.full_corpus import extract_html


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def lines(text):
    result=[]
    for line in text.replace('\x00','').splitlines():
        if line.strip():
            result.extend(textwrap.wrap(line.strip(),width=180,replace_whitespace=False,
                                       break_long_words=False,break_on_hyphens=False) or [''])
    return result


def extract(spec):
    raw=(ROOT/spec['original']['path']).read_bytes()
    if sha(raw)!=spec['original']['sha256'] or len(raw)!=spec['original']['bytes']:
        raise ValueError('Original bytes do not match capture')
    method=spec['extraction']['method']
    notes=list(spec['extraction'].get('notes',[]))
    pages=[]
    if method=='complete_visual_transcription':
        for t in spec['extraction']['transcriptions']:
            b=(ROOT/t['path']).read_bytes()
            if sha(b)!=t['sha256']:raise ValueError('Visual transcription hash differs')
            pages.append(lines(b.decode('utf-8')))
    elif method=='complete_native_pdf_nfkc':
        import fitz
        with fitz.open(stream=raw,filetype='pdf') as pdf:
            pages=[lines(unicodedata.normalize('NFKC',p.get_text(sort=False))) for p in pdf]
        if any(not p for p in pages):
            raise ValueError('Empty native PDF page: use a complete visual transcription, not fabricated text')
    elif method=='complete_html_body':
        page,coverage=extract_html(raw.decode('utf-8-sig'),spec['source_final_url'])
        pages=[page]
        notes.append('All retained body text is extracted, including navigation. Links are not fetched sources. Layout, scripts and graphical content are not represented.')
    elif method=='complete_workbook_cells':
        from openpyxl import load_workbook
        with warnings.catch_warnings():
            warnings.simplefilter('ignore',UserWarning)
            book=load_workbook(BytesIO(raw),data_only=False)
        for s in book:
            p=[f'Worksheet: {s.title}',f'Dimensions: {s.max_row} rows x {s.max_column} columns; state={s.sheet_state}',
               'All nonempty stored cells follow; omitted coordinates within these dimensions are blank. Formula text is not recalculated.']
            for row in s:
                for c in row:
                    if c.value is not None:
                        v=c.value if type(c.value) in (str,int,float,bool) else str(c.value)
                        p.extend(lines(c.coordinate+' = '+json.dumps(v,ensure_ascii=False)))
                    if c.comment:p.extend(lines(c.coordinate+' comment = '+c.comment.text))
            if s.merged_cells:p.append('Merged cells: '+str(s.merged_cells))
            pages.append(p)
        book.close()
        notes.append('One addressable page per worksheet, including hidden sheets. Every nonempty cell/formula and comment is represented. Original workbook retains formatting and validation extensions; these are not executable government validation.')
    elif method=='complete_csv_cells':
        rows=list(csv.reader(StringIO(raw.decode('utf-8-sig'))))
        p=[f'CSV: {len(rows)} physical rows; widths='+','.join(str(len(r)) for r in rows)]
        for r,row in enumerate(rows,1):
            for c,v in enumerate(row,1):p.extend(lines(f'R{r}C{c} = '+json.dumps(v,ensure_ascii=False)))
        pages=[p]
    else:raise ValueError('Unsupported complete extraction method')
    return [{ 'page':i,'lines':p,'extraction_method':method,'human_review_pending':True,
              'coverage_notes':notes,'untranscribed_regions':spec['extraction'].get('untranscribed_regions',[])}
            for i,p in enumerate(pages,1)]


def build(package,write=False):
    specs=json.loads((package/'source_manifest.json').read_text())['documents']
    docs=[]
    for spec in specs:
        d={k:v for k,v in spec.items() if k!='extraction'}
        d.update(pages=extract(spec),publication_date=spec.get('publication_date'),
                 effective_from=spec.get('effective_from'),effective_until=spec.get('effective_until'),
                 capture_date_is_effective_date=False,independent_source_review='pending')
        docs.append(d)
    corpus={'schema_version':'1','line_width':180,'line_segmentation':'Exhaustive mechanical page/cell representation; no answer-selected ranges','documents':docs}
    text=['# Complete retained sources','', 'Derived text is reviewer-visible and model-readable through generic document tools. Original bytes remain authoritative; extraction and rights review are pending.','']
    for d in docs:
        text.extend(['## '+d['document_id']+' — '+d['title'],'','Original: <'+d['url']+'>',''])
        for p in d['pages']:
            text.extend(['### Page '+str(p['page']),'','```text',*[f'L{i}: {l}' for i,l in enumerate(p['lines'],1)],'```',''])
    outputs={package/'full_sources.json':json.dumps(corpus,ensure_ascii=False,indent=2)+'\n',
             package/'documents/complete_text.md':'\n'.join(text)+'\n'}
    for path,value in outputs.items():
        if write:
            path.parent.mkdir(parents=True,exist_ok=True)
            path.write_text(value,encoding='utf-8')
        elif path.read_text(encoding='utf-8')!=value:raise ValueError('Derived corpus differs: '+str(path))
    return corpus


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('package',type=Path)
    parser.add_argument('--write',action='store_true')
    args=parser.parse_args()
    c=build(args.package,args.write)
    print('Complete documents:',len(c['documents']))
