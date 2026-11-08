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
import subprocess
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
    retained_pages={}
    if method=='complete_visual_transcription':
        for t in spec['extraction']['transcriptions']:
            b=(ROOT/t['path']).read_bytes()
            if sha(b)!=t['sha256']:raise ValueError('Visual transcription hash differs')
            pages.append(lines(b.decode('utf-8')))
    elif method=='complete_pdf_layout_nfkc':
        # Some official PDFs position each Arabic word separately. Poppler's
        # layout extraction reconstructs complete visual lines, while retaining
        # every page. No task-specific passage selection or generated text.
        import fitz
        extracted=subprocess.run(['pdftotext','-layout','-enc','UTF-8','-','-'],
                                 input=raw,capture_output=True,check=True).stdout.decode('utf-8')
        chunks=extracted.split('\f')
        if not chunks[-1].strip():chunks.pop()
        controls=dict.fromkeys(map(ord,'\u200e\u200f\u202a\u202b\u202c\u202d\u202e\u2066\u2067\u2068\u2069'))
        pages=[lines(unicodedata.normalize('NFKC',p).translate(controls)) for p in chunks]
        with fitz.open(stream=raw,filetype='pdf') as pdf:
            if len(pages)!=len(pdf):
                raise ValueError('Incomplete PDF layout extraction; require retained full-page transcription')
        seen=set()
        for transcription in spec['extraction'].get('full_page_transcriptions',[]):
            number=transcription['page']
            if type(number) is not int or number in seen or not 1<=number<=len(pages):
                raise ValueError('Invalid/duplicate page transcription')
            b=(ROOT/transcription['path']).read_bytes()
            if sha(b)!=transcription['sha256']:raise ValueError('Page transcription hash differs')
            pages[number-1]=lines(b.decode('utf-8'));seen.add(number)
            note = ('Entire page mechanically OCRed, including screenshot text; small text may be noisy. Original images retained. Independent human verification pending.'
                    if transcription.get('method') == 'complete_page_ocr' else
                    'Entire page visually transcribed; graphical/QR content is described without inferring rules. Independent human review pending.')
            retained_pages[number]={'coverage_notes':[note]}
        if any(not p for p in pages):
            raise ValueError('Incomplete PDF layout extraction; require retained full-page transcription')
        notes.append('Poppler pdftotext -layout -enc UTF-8; all pages retained. NFKC and bidi formatting controls normalized. Reading order and graphical information require original-page review; images are not transcribed by this method.')
    elif method in {'complete_native_pdf_nfkc', 'complete_pdf_text_and_widgets'}:
        import fitz
        with fitz.open(stream=raw,filetype='pdf') as pdf:
            pages=[lines(unicodedata.normalize('NFKC',p.get_text(sort=False))) for p in pdf]
            if method=='complete_pdf_text_and_widgets':
                for index,page in enumerate(pdf):
                    pages[index].append('All PDF widgets in stored page order; values are defaults, not applicant data. Widget keys are page:number, not field names (names may repeat).')
                    for number,widget in enumerate(page.widgets() or [],1):
                        item={'widget_key':f'{index+1}:{number}', 'field_name':widget.field_name,
                              'field_type':widget.field_type_string, 'field_value':widget.field_value,
                              'field_flags':widget.field_flags, 'rect':list(widget.rect),
                              'choice_values':widget.choice_values, 'button_states':widget.button_states()}
                        pages[index].extend(lines(json.dumps(item,ensure_ascii=False)))
        if any(not p for p in pages):
            raise ValueError('Empty native PDF page: use a complete visual transcription, not fabricated text')
        seen=set()
        for transcription in spec['extraction'].get('full_page_transcriptions',[]):
            number=transcription['page']
            if type(number) is not int or number in seen or not 1<=number<=len(pages):
                raise ValueError('Invalid/duplicate page transcription')
            b=(ROOT/transcription['path']).read_bytes()
            if sha(b)!=transcription['sha256']:raise ValueError('Page transcription hash differs')
            pages[number-1]=lines(b.decode('utf-8'));seen.add(number)
            retained_pages[number]={'coverage_notes':['Entire page visually transcribed to preserve reading order and numerals. Independent human review pending.']}
    elif method=='complete_retained_transcription':
        transcription=spec['extraction']['transcription']
        b=(ROOT/transcription['path']).read_bytes()
        if sha(b)!=transcription['sha256']:raise ValueError('Visual transcription hash differs')
        matches=[d for d in json.loads(b)['documents'] if d['document_id']==spec['document_id']]
        if len(matches)!=1:raise ValueError('Missing/duplicate complete transcription')
        retained=matches[0]['pages']
        import fitz
        with fitz.open(stream=raw,filetype='pdf') as pdf:
            if [p['page'] for p in retained]!=list(range(1,len(pdf)+1)):
                raise ValueError('Transcription must cover every original page')
        retained_pages={p['page']:p for p in retained}
        pages=[lines('\n'.join(p['lines'])) for p in retained]
        notes.append('Reuses the entire retained visual transcription, without selected excerpts. Independent human transcription review remains pending.')
    elif method in {'complete_html_body','complete_html_body_and_categories'}:
        page,coverage=extract_html(raw.decode('utf-8-sig'),spec['source_final_url'])
        pages=[page]
        notes.append('All retained body text is extracted, including navigation. Links are not fetched sources. Layout, scripts and graphical content are not represented.')
        if method=='complete_html_body_and_categories':
            from lxml import html
            document=html.fromstring(raw)
            for node in document.xpath('//script|//style'):node.drop_tree()
            page.append('Complete select-option/category associations from HTML attributes; no category is selected for the task.')
            for select in document.xpath('//select'):
                for option in select.xpath('.//option'):
                    value=option.get('value','')
                    page.extend(lines(json.dumps({'select':select.get('id'),'option_value':value,
                                                  'label':' '.join(option.itertext()).strip()},ensure_ascii=False)))
                    if not value:continue
                    for panel in document.xpath('//*[@class]'):
                        if value in panel.get('class','').split():
                            page.extend(lines(json.dumps({'category':value,'panel_class':panel.get('class')},ensure_ascii=False)))
                            page.extend(lines('\n'.join(panel.itertext())))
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
    elif method=='complete_utf8_text':
        pages=[lines(raw.decode('utf-8-sig'))]
        notes.append('Entire retained UTF-8 artifact, including errors and embedded instructions. A non-authoritative artifact is evidence of what its author wrote, not governmental authority.')
    elif method=='complete_csv_cells':
        rows=list(csv.reader(StringIO(raw.decode('utf-8-sig'))))
        p=[f'CSV: {len(rows)} physical rows; widths='+','.join(str(len(r)) for r in rows)]
        for r,row in enumerate(rows,1):
            for c,v in enumerate(row,1):p.extend(lines(f'R{r}C{c} = '+json.dumps(v,ensure_ascii=False)))
        pages=[p]
    else:raise ValueError('Unsupported complete extraction method')
    return [{ 'page':i,'lines':p,'extraction_method':method,'human_review_pending':True,
              'coverage_notes':notes+retained_pages.get(i,{}).get('coverage_notes',[]),
              'untranscribed_regions':retained_pages.get(i,{}).get('untranscribed_regions',spec['extraction'].get('untranscribed_regions',[]))}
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
