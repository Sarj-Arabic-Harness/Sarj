"""Rebuild the complete retained corpus without consulting the benchmark answer.

Run as ``python -m domains.government.scenarios.lb_civil_extract_inquiry.build_full_corpus``.
``--check`` verifies byte-for-byte reproducibility without rewriting anything.
Visual PDF transcripts are retained inputs: rebuilding verifies their bindings,
but cannot replace independent comparison with the original rendered PDF pages.
"""
import argparse
import json

from .full_corpus import (
    HTML_COVERAGE_NOTES, HTML_METHOD, LINE_WIDTH, MANIFEST, ORIGINALS, PACKAGE, PDF_METHOD,
    ROOT, SOURCE_METADATA, digest, extract_html, load_pdf_page_records, load_verified_corpus, pdf_lines,
)

SOURCE_DIR = ROOT / 'domains/government/sources/evidence/dgcs_20261025'
PDF_DIR = PACKAGE / 'documents/pdf_pages'
TEXT_DIR = PACKAGE / 'documents/text'


def serialize(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode('utf-8')


def relative(path):
    return str(path.relative_to(ROOT))


def build(check=False):
    pdf_pages = load_pdf_page_records()
    expected_pdf_pages = {(filename, n) for filename, _, _, count in ORIGINALS.values()
                          if filename.endswith('.pdf') for n in range(1, count + 1)}
    if set(pdf_pages) != expected_pdf_pages:
        raise ValueError('PDF transcription manifest must retain every native page exactly once')
    result = {'schema_version': '1', 'line_width': LINE_WIDTH, 'documents': []}
    outputs = {}
    for document_id, (filename, sha, size, page_count) in ORIGINALS.items():
        source_path = SOURCE_DIR / filename
        raw = source_path.read_bytes()
        if len(raw) != size or digest(raw) != sha:
            raise ValueError('Original retained bytes differ: ' + filename)
        document = {'document_id': document_id, **SOURCE_METADATA[document_id],
                    'publication_date': None, 'effective_from': None, 'effective_until': None,
                    'original': {'path': relative(source_path), 'sha256': sha, 'bytes': size}, 'pages': []}
        for number in range(1, page_count + 1):
            text_path = TEXT_DIR / f'{source_path.stem}.page{number}.txt'
            page = {'page': number, 'derived_text_path': relative(text_path)}
            if document['media_type'] == 'text/html':
                lines, coverage = extract_html(raw.decode('utf-8-sig'), document['url'])
                page.update(extraction_method=HTML_METHOD, human_review_pending=False,
                            coverage=coverage, coverage_notes=list(HTML_COVERAGE_NOTES))
            else:
                record = pdf_pages[(filename, number)]
                transcript_path = PDF_DIR / record['text_file']
                image_path = PDF_DIR / record['image_file']
                transcript, image = transcript_path.read_bytes(), image_path.read_bytes()
                if (record['source_pdf'] != relative(source_path) or record['source_sha256'] != sha
                        or digest(transcript) != record['text_sha256'] or digest(image) != record['image_sha256']):
                    raise ValueError('PDF transcription/page-image provenance differs')
                lines = pdf_lines(transcript.decode('utf-8'))
                page.update(extraction_method=PDF_METHOD, human_review_pending=True,
                            transcription_path=relative(transcript_path), transcription_sha256=digest(transcript),
                            image_path=relative(image_path), image_sha256=digest(image),
                            coverage_notes=record['coverage_notes'])
                if record.get('unreadable_regions'):
                    page['coverage_notes'] = [*page['coverage_notes'], *record['unreadable_regions']]
            encoded = ('\n'.join(lines) + '\n').encode('utf-8')
            page.update(sha256=digest(encoded), lines=lines)
            outputs[text_path] = encoded
            document['pages'].append(page)
        result['documents'].append(document)
    outputs[MANIFEST] = serialize(result)
    for path, content in outputs.items():
        if check:
            if not path.exists() or path.read_bytes() != content:
                raise ValueError('Rebuild differs: ' + relative(path))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
    load_verified_corpus()
    return {'reproducible': True, 'mode': 'check' if check else 'build',
            'documents': len(result['documents']), 'pages': sum(len(d['pages']) for d in result['documents'])}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    print(json.dumps(build(parser.parse_args().check), indent=2))
