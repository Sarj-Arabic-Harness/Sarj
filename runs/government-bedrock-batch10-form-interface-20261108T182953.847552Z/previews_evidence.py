from pathlib import Path
import json,fitz
OUT=Path(__file__).resolve().parent;R=OUT.parents[1]
for row in json.loads((OUT/'execution_summary.json').read_text())['episodes']:
 d=R/row['path'];record=json.loads((d/'record.json').read_text());versions=record.get('final_state',{}).get('versions',[])
 if not versions:continue
 preview=d/'previews';items=[]
 for f in versions[-1]['files']:
  actual=d/'artifacts'/f['path']
  if actual.suffix!='.pdf':continue
  preview.mkdir(exist_ok=True)
  with fitz.open(actual) as pdf:
   for n,page in enumerate(pdf,1):
    dest=preview/(actual.stem+'-page-'+str(n)+'.png');page.get_pixmap(matrix=fitz.Matrix(1.3,1.3)).save(dest)
    items.append((dest.relative_to(d).as_posix(),actual.relative_to(d).as_posix(),n))
 if items:
  with (d/'answer_and_artifacts.md').open('a') as stream:
   stream.write('\n## Derived previews of actual saved PDFs\n\nThese renders show the latest actual output, including any errors. They are not corrected reference documents or a human layout grade.\n\n')
   for image,original,n in items:stream.write(f'[Original PDF]({original}), page {n}:\n\n![Actual saved PDF page]({image})\n\n')
print('Rendered latest saved PDFs without changing originals or model answers.')
