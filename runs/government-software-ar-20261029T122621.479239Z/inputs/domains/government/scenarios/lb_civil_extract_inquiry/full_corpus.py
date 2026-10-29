"""Complete retained-document text, without task-specific passage selection.

HTML extraction is structural and independent of the question/reference answer.
PDF page transcriptions cover readable page text; separate extraction metadata
identifies unreadable illustration regions. Integrity is checked, not accuracy.
"""
from copy import deepcopy
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import textwrap
from urllib.parse import urljoin

PACKAGE = Path(__file__).resolve().parent
ROOT = PACKAGE.parents[3]
MANIFEST = PACKAGE / 'full_sources.json'
LINE_WIDTH = 180
ORIGINALS = {
 'DGCS-ELECTRONIC-20261025': ('electronic.html','7aad73ece3544ef240d0a8b1fde7eccc30e09a6d72d33e6c7b7f8d8e5e2b33b6',22875,1),
 'DGCS-LEAFLET-20261025': ('leaflet.pdf','01ce28d2da96aa1acfbcc56c2e854692fcede7aebd60a2fb78761faef556bd20',4056923,4),
 'DGCS-REQUEST-FORM-20261025': ('extract-form.pdf','5844b579632b328925f906354ff181fc95d1818e25c7dad664db53880bfbca3f',866835,1),
 'DGCS-CIVIL-OFFICE-20261025': ('civil-office.html','2e5729ec4c50bee19405a1e10d6ec64cc059a5586786a57a4c9db7819321be80',101449,1),
}
SOURCE_METADATA = {
 'DGCS-ELECTRONIC-20261025': {
  'title':'إخراج القيد الإلكتروني | DGCS',
  'url':'https://www.dgcs.gov.lb/arabic/ekhraj-al-kaid-electronic',
  'media_type':'text/html','captured_at_utc':'2026-10-25T18:13:13.389311+00:00'},
 'DGCS-LEAFLET-20261025': {
  'title':'منشور',
  'url':'https://www.dgcs.gov.lb/Library/Assets/Gallery/Files/Leaflet.pdf',
  'media_type':'application/pdf','captured_at_utc':'2026-10-25T18:13:40.739718+00:00'},
 'DGCS-REQUEST-FORM-20261025': {
  'title':'طلب بيان قيد أو وثيقة من دائرة النفوس',
  'url':'https://www.dgcs.gov.lb/Library/Assets/Gallery/Files/ekhraj_qaid_electronic.pdf',
  'media_type':'application/pdf','captured_at_utc':'2026-10-25T18:13:40.740356+00:00'},
 'DGCS-CIVIL-OFFICE-20261025': {
  'title':'دوائر اقلام النفوس | DGCS',
  'url':'https://www.dgcs.gov.lb/arabic/applicationmechanisms/mechanism4',
  'media_type':'text/html','captured_at_utc':'2026-10-25T18:13:40.740738+00:00'},
}
HTML_METHOD = 'generic_complete_HTML_body_text_with_tables_links_and_media_references'
HTML_COVERAGE_NOTES = [
 'All retained HTML body text, navigation, service tables, links and image references are included. Scripts, styles, document-head metadata and hidden-input values are excluded.',
 'External linked images, videos, documents and other websites are references; their bytes and any text visible only inside them are not included in this HTML capture.',
 'One structural HTML page is represented here; numbered lines are generated from the entire body, not selected for the task.',
]
PDF_METHOD = 'full_page_AI_visual_transcription_with_separate_uncertainty_metadata_human_review_pending'
PDF_TRANSCRIPTION_MANIFEST_SHA256 = '72c397520d74f936d5ba7d3b6ed5d137e63dc8d9c77cbf7ed232837309bd6123'
SKIP = {'head','script','style','template'}
VOID = {'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}
BLOCK = {'address','article','aside','blockquote','body','button','caption','dd','details','div','dl','dt','fieldset','figcaption','figure','footer','form','h1','h2','h3','h4','h5','h6','header','hr','li','main','nav','ol','p','pre','section','summary','ul'}


def digest(data):
 return hashlib.sha256(data).hexdigest()


def normalize(text):
 return re.sub(r'\s+', ' ', text).strip()


def wrapped(text):
 """Mechanical wrapping shared by every document/page, never answer spans."""
 return textwrap.wrap(normalize(text), width=LINE_WIDTH, expand_tabs=False,
                      replace_whitespace=False, drop_whitespace=True,
                      break_long_words=False, break_on_hyphens=False)


class Node:
 def __init__(self,tag='',attrs=None):
  self.tag,self.attrs,self.children=tag,dict(attrs or []),[]


class FullHTML(HTMLParser):
 def __init__(self):
  super().__init__(convert_charrefs=True)
  self.root=Node('root');self.stack=[self.root]
 def handle_starttag(self,tag,attrs):
  node=Node(tag,attrs);self.stack[-1].children.append(node)
  if tag not in VOID:self.stack.append(node)
 def handle_startendtag(self,tag,attrs):
  self.handle_starttag(tag,attrs)
  if tag not in VOID:self.handle_endtag(tag)
 def handle_endtag(self,tag):
  for index in range(len(self.stack)-1,0,-1):
   if self.stack[index].tag==tag:
    del self.stack[index:];break
 def handle_data(self,data):self.stack[-1].children.append(data)


def walk(node):
 if isinstance(node,Node):
  yield node
  for child in node.children:yield from walk(child)


def _hidden(node):
 return node.tag in SKIP or (node.tag=='input' and node.attrs.get('type','').lower()=='hidden')


def _inline(node,url):
 if isinstance(node,str):return node
 if _hidden(node):return ''
 tag=node.tag
 if tag=='br':return ' / '
 if tag=='input':return node.attrs.get('placeholder', '') or node.attrs.get('value','')
 if tag=='img':
  alt=node.attrs.get('alt','');src=node.attrs.get('src','')
  return (' [image'+(': '+alt if alt else '')+'] '+urljoin(url,src)+' ') if src else alt
 text=''.join(_inline(c,url) for c in node.children)
 if tag=='a' and node.attrs.get('href'):
  href=node.attrs['href']
  return text+' <'+urljoin(url,href)+'>'
 if tag in {'iframe','video','audio','source'} and node.attrs.get('src'):
  return text+' ['+tag+'] '+urljoin(url,node.attrs['src'])
 if tag in BLOCK:return ' '+text+' '
 return text


def _visible_fragments(node):
 if isinstance(node,str):
  if normalize(node):yield normalize(node)
 elif not _hidden(node):
  for c in node.children:yield from _visible_fragments(c)


def extract_html(raw,url):
 parser=FullHTML();parser.feed(raw);parser.close()
 body=next((n for n in walk(parser.root) if n.tag=='body'),parser.root)
 lines=[];pending=[]
 def flush():
  if pending:
   lines.extend(wrapped(''.join(pending)));pending.clear()
 def emit(node):
  if isinstance(node,str):pending.append(node);return
  if _hidden(node):return
  if node.tag=='table':
   flush();lines.append('<table>')
   for row in walk(node):
    if row.tag!='tr':continue
    cells=[]
    for cell in row.children:
     if not isinstance(cell,Node) or cell.tag not in {'th','td'}:continue
     attrs=''.join(' '+key+'="'+str(cell.attrs[key])+'"' for key in ('rowspan','colspan') if key in cell.attrs)
     cells.append('<'+cell.tag+attrs+'>'+normalize(_inline(cell,url))+'</'+cell.tag+'>')
    if cells:lines.extend(wrapped('<tr>'+''.join(cells)+'</tr>'))
   lines.append('</table>');return
  if node.tag=='br':flush();return
  if node.tag in {'a','img','input','iframe','video','audio','source'}:
   pending.append(_inline(node,url));return
  if node.tag in BLOCK:flush()
  for child in node.children:emit(child)
  if node.tag in BLOCK:flush()
 emit(body);flush()
 # Every nonempty body text node must survive the generic rendering. Excluded
 # scripts/styles/hidden-input values are not displayed source text.
 flattened=normalize(' '.join(lines))
 fragments=list(_visible_fragments(body))
 missing=[text for text in fragments if text not in flattened]
 if missing:raise ValueError('Generic HTML extraction omitted visible text fragments: '+repr(missing[:3]))
 visible_nodes=[n for n in walk(body) if not _hidden(n)]
 counts={'nonempty_body_text_nodes':len(fragments),'body_text_nodes_covered':len(fragments),
         'tables':sum(n.tag=='table' for n in visible_nodes),
         'rows':sum(n.tag=='tr' for n in visible_nodes),
         'cells':sum(n.tag in {'td','th'} for n in visible_nodes),
         'links':sum(n.tag=='a' and bool(n.attrs.get('href')) for n in visible_nodes),
         'image_references':sum(n.tag=='img' and bool(n.attrs.get('src')) for n in visible_nodes)}
 return lines,counts


def pdf_lines(text):
 lines=[]
 for physical in text.splitlines():
  if not physical.strip():continue
  # Tabs denote whole source table cells in every PDF transcript, without
  # inspecting their meaning. Retain cell boundaries through line wrapping.
  if '\t' in physical:
   physical='<tr>'+''.join('<td>'+cell+'</td>' for cell in physical.split('\t'))+'</tr>'
  lines.extend(wrapped(physical))
 return lines


def _retained(relative):
 if not isinstance(relative,str):raise ValueError('Expected retained relative path')
 path=(ROOT/relative).resolve()
 if Path(relative).is_absolute() or '..' in Path(relative).parts or not path.is_relative_to(ROOT):
  raise ValueError('Retained path escapes checkout')
 if any(p.is_symlink() for p in [(ROOT/relative), *(ROOT/relative).parents] if p.is_relative_to(ROOT)):
  raise ValueError('Retained path must not traverse symlinks')
 return path


def load_pdf_page_records():
 """Pin transcript, image, page association and extraction uncertainty together."""
 raw=(PACKAGE/'documents/pdf_pages/manifest.json').read_bytes()
 if digest(raw)!=PDF_TRANSCRIPTION_MANIFEST_SHA256:
  raise ValueError('Pinned PDF transcription bindings changed')
 data=json.loads(raw)
 return {(Path(page['source_pdf']).name,page['page']):page for page in data['pages']}


def load_verified_corpus():
 """Return all pages and lines after exact source/extraction verification."""
 data=json.loads(MANIFEST.read_text(encoding='utf-8'))
 if data.get('schema_version')!='1' or data.get('line_width')!=LINE_WIDTH:
  raise ValueError('Unsupported complete-document corpus contract')
 documents=data.get('documents',[])
 pdf_records=load_pdf_page_records()
 if [d.get('document_id') for d in documents]!=list(ORIGINALS):
  raise ValueError('Complete-document corpus source set/order changed')
 for document in documents:
  did=document['document_id'];filename,sha,size,page_count=ORIGINALS[did]
  if any(document.get(key)!=value for key,value in SOURCE_METADATA[did].items()):
   raise ValueError('Original source metadata changed: '+did)
  original=document['original'];raw=_retained(original['path']).read_bytes()
  if (Path(original['path']).name!=filename or original['sha256']!=sha or original['bytes']!=size
      or len(raw)!=size or digest(raw)!=sha):raise ValueError('Original retained source integrity failed: '+did)
  if [p.get('page') for p in document['pages']]!=list(range(1,page_count+1)):
   raise ValueError('Original document page coverage changed: '+did)
  for date in ('publication_date','effective_from','effective_until'):
   if document.get(date) is not None:raise ValueError('Unestablished effective/publication date')
  for page in document['pages']:
   text_bytes=_retained(page['derived_text_path']).read_bytes()
   if digest(text_bytes)!=page['sha256']:raise ValueError('Full-page derived text changed')
   if page['lines']!=text_bytes.decode('utf-8').splitlines():raise ValueError('Page lines differ from frozen text')
   if any(not isinstance(line,str) or not line for line in page['lines']):raise ValueError('Invalid source line')
   if document['media_type']=='text/html':
    expected,coverage=extract_html(raw.decode('utf-8-sig'),document['url'])
    if page['lines']!=expected or page.get('coverage')!=coverage:raise ValueError('Complete HTML extraction differs')
    if page['extraction_method']!=HTML_METHOD:
     raise ValueError('Incorrect HTML extraction label')
    if page['human_review_pending'] is not False or page['coverage_notes']!=HTML_COVERAGE_NOTES:
     raise ValueError('Incorrect HTML extraction qualifications')
   elif document['media_type']=='application/pdf':
    binding=pdf_records[(filename,page['page'])]
    pdf_dir=PACKAGE/'documents/pdf_pages'
    if (page['transcription_path']!=str((pdf_dir/binding['text_file']).relative_to(ROOT))
        or page['image_path']!=str((pdf_dir/binding['image_file']).relative_to(ROOT))
        or page['transcription_sha256']!=binding['text_sha256']
        or page['image_sha256']!=binding['image_sha256']
        or page['coverage_notes']!=[*binding['coverage_notes'],*binding.get('unreadable_regions',[])]):
     raise ValueError('PDF page provenance differs from pinned transcription bindings')
    transcript=_retained(page['transcription_path']).read_bytes()
    image=_retained(page['image_path']).read_bytes()
    if digest(transcript)!=page['transcription_sha256'] or digest(image)!=page['image_sha256']:
     raise ValueError('Full PDF page transcription/image binding changed')
    if page['lines']!=pdf_lines(transcript.decode('utf-8')):raise ValueError('PDF page line coverage differs')
    if page['human_review_pending'] is not True or page['extraction_method']!=PDF_METHOD:
     raise ValueError('PDF extraction uncertainty missing')
   else:raise ValueError('Unexpected retained source media type')
 return deepcopy(data)


def verify():
 data=load_verified_corpus()
 return {'documents':len(data['documents']),'pages':sum(len(d['pages']) for d in data['documents']),
         'lines':sum(len(p['lines']) for d in data['documents'] for p in d['pages']),
         'html_tables':sum(p.get('coverage',{}).get('tables',0) for d in data['documents'] for p in d['pages']),
         'pdf_pages':sum(len(d['pages']) for d in data['documents'] if d['media_type']=='application/pdf'),
         'answer_specific_passage_ids':False,'human_transcription_review':'pending',
         'limits':'Whole retained HTML body text and readable text on all original PDF pages; external linked media bytes are not included. Separate metadata identifies unreadable illustration regions.'}


if __name__=='__main__':
 print(json.dumps(verify(),ensure_ascii=False,indent=2))
