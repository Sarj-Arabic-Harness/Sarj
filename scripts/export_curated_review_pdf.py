#!/usr/bin/env python3
"""Print the self-contained review HTML, adding case bookmarks and page numbers.

Optional document tools: local Chrome/Chromium, pypdf and reportlab. Benchmark
execution has no dependency on these tools. Existing annotated PDFs are kept.
"""
import argparse
from io import BytesIO
import json
from pathlib import Path
import re
import shutil
import subprocess
import tempfile

ROOT=Path(__file__).resolve().parents[1]


def export(root=ROOT,output=None,browser=None):
    from pypdf import PdfReader,PdfWriter
    from reportlab.pdfgen.canvas import Canvas
    root=Path(root).resolve();output=Path(output) if output else root/'curated/PAIR_REVIEW.pdf'
    source=root/'curated/PAIR_REVIEW.html'
    if not source.exists():raise ValueError('Generate the embedded sample documents with scripts/prepare_curated_review.py first')
    if output.exists():
        old=PdfReader(output)
        if any(annotation.get_object().get('/Subtype')!='/Link' for page in old.pages for annotation in page.get('/Annots',[])):
            raise ValueError('The PDF has annotations. Preserve it and choose a new --output path.')
    browser=browser or next((p for p in ['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',shutil.which('google-chrome'),shutil.which('chromium'),shutil.which('chromium-browser')] if p and Path(p).is_file()),None)
    if not browser:raise ValueError('Supply an installed Chrome/Chromium executable with --browser')
    index=json.loads((root/'curated/index.json').read_text());found={}
    with tempfile.TemporaryDirectory(prefix='sarj-review-pdf-') as folder:
        raw=Path(folder)/'review.pdf'
        command=[browser,'--headless','--disable-gpu','--disable-background-networking','--disable-extensions','--no-first-run','--user-data-dir='+str(Path(folder)/'profile'),'--no-pdf-header-footer','--print-to-pdf='+str(raw),source.as_uri()]
        completed=subprocess.run(command,capture_output=True,text=True,timeout=180)
        if completed.returncode or not raw.exists():raise RuntimeError('Chrome PDF export failed: '+completed.stderr[-1500:])
        reader=PdfReader(raw);writer=PdfWriter();total=len(reader.pages)
        active=None
        for number,page in enumerate(reader.pages,1):
            page_text=page.extract_text() or ''
            for match in re.finditer(r'Sample\s+(\d{3})\s*\|',page_text):
                active=int(match.group(1));found.setdefault(active,number)
            if 'Shared review material' in page_text:active=None
            buffer=BytesIO();canvas=Canvas(buffer,pagesize=(float(page.mediabox.width),float(page.mediabox.height)))
            canvas.setFont('Helvetica',8);canvas.setFillColorRGB(.38,.43,.48)
            canvas.drawString(36,13,'Sarj | '+(index[active-1]['underlying_case_id'] if active else 'Shared review material'))
            canvas.drawRightString(float(page.mediabox.width)-36,13,f'{number} / {total}')
            canvas.save();buffer.seek(0);page.merge_page(PdfReader(buffer).pages[0]);writer.add_page(page)
            writer.pages[-1].compress_content_streams()
        if set(found)!=set(range(1,len(index)+1)):raise ValueError('PDF did not contain every sample heading; refusing incomplete output')
        families={}
        for i,row in enumerate(index,1):
            family=row['family']
            if family not in families:families[family]=writer.add_outline_item(family,found[i]-1)
            writer.add_outline_item(f'{i:03d} - {row["underlying_case_id"]}',found[i]-1,parent=families[family])
        writer.add_metadata({'/Title':'Sarj - complete English-Arabic sample review','/Subject':f'{len(index)} complete source case pairs; human reviews pending','/Author':'Sarj local review export'})
        output.parent.mkdir(parents=True,exist_ok=True)
        with output.open('wb') as stream:writer.write(stream)
    return {'path':str(output),'pages':total,'sample_bookmarks':len(found),'case_pages':{index[i-1]['underlying_case_id']:page for i,page in sorted(found.items())}}


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output',type=Path);parser.add_argument('--browser');args=parser.parse_args()
    print(json.dumps(export(output=args.output,browser=args.browser)))
