"""Complete mechanically extracted official HTML; private answer maps are never read."""
import hashlib
import json
from pathlib import Path
from domains.government.scenarios.lb_civil_extract_inquiry import full_corpus as html
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
PINNED = {'source_manifest.json': 'a39db4e9ae649a8c29dc9a6013ce54fcf7c55fb69717604d370db2c94174a265', 'evidence/dgcs_expat.html': '5e26d9f978b467b03b9eb343b8440c04fcf71cbb887f5c8589ed2d7525d22e06', 'evidence/retrieval.json': '29e6b951e0f6bb3d63b4789d76dc002cde0b747423c87ce934f77b7c1cab9079'}
EXTRACTOR_SHA256 = "8ed4c1a864fee9341dd5b4e124aeda7c7bec19c9c9935e111bf1da9205fdfb99"
def digest(data):
    return hashlib.sha256(data).hexdigest()
def serialized(value):
    return (json.dumps(value,ensure_ascii=False,indent=2)+"\n").encode()
def build(write=False):
    if digest(Path(html.__file__).read_bytes()) != EXTRACTOR_SHA256:
        raise ValueError("Complete HTML extractor changed")
    for name, expected in PINNED.items():
        path=HERE/name
        if any(x.is_symlink() for x in (path,*path.parents) if x.is_relative_to(HERE)) or digest(path.read_bytes()) != expected:
            raise ValueError("Original source binding changed: "+name)
    source=json.loads((HERE/'source_manifest.json').read_text())
    raw=(HERE/'evidence/dgcs_expat.html').read_bytes()
    if len(raw)!=source['original']['bytes'] or digest(raw)!=source['original']['sha256']:
        raise ValueError("Original HTML bytes differ")
    lines,coverage=html.extract_html(raw.decode('utf-8-sig'),source['source_final_url'])
    text=('\n'.join(lines)+'\n').encode()
    page={'page':1,'lines':lines,'derived_text_path':(HERE/'documents/page1.txt').relative_to(ROOT).as_posix(),
          'sha256':digest(text),'extraction_method':'complete_retained_HTML_body_mechanical_extraction',
          'human_review_pending':True,'coverage':coverage,'coverage_notes':list(html.HTML_COVERAGE_NOTES)+[
          'All retained body text is available; linked resources are not retrieved documents.',
          'The local guide revision operations are benchmark workspace behavior, not government website operations.'],
          'untranscribed_regions':[]}
    doc={**source,'publication_date':None,'effective_from':None,'effective_until':None,
         'capture_date_is_effective_date':False,'independent_source_review':'pending','pages':[page]}
    corpus={'schema_version':'1','line_width':180,'line_segmentation':'Complete HTML body, neutral mechanical wrapping; no answer-based selection','documents':[doc]}
    readable='# Complete retained Lebanese consular birth service page\n\nOriginal URL: <'+source['url']+'>\n\n```text\n'+'\n'.join('L'+str(i)+': '+line for i,line in enumerate(lines,1))+'\n```\n'
    outputs={HERE/'full_sources.json':serialized(corpus),HERE/'documents/page1.txt':text,HERE/'documents/complete_text.md':readable.encode()}
    for path,data in outputs.items():
        if any(x.is_symlink() for x in (path,*path.parents) if x.is_relative_to(HERE)):
            raise ValueError("Derived path traverses a symlink")
        if write:path.write_bytes(data)
        elif not path.is_file() or path.read_bytes()!=data:raise ValueError("Complete derived source changed: "+str(path))
    return {'status':'verified','documents':1,'pages':1,'lines':len(lines),'body_nodes_covered':coverage['body_text_nodes_covered'],'source_sha256':digest(raw),'full_sources_sha256':digest(serialized(corpus))}
def load_verified_corpus():
    try:
        build(False)
        return json.loads((HERE/'full_sources.json').read_text())
    except (OSError,ValueError,KeyError,TypeError) as exc:
        raise RuntimeError('Lebanese consular birth source integrity failure: '+str(exc)) from exc
