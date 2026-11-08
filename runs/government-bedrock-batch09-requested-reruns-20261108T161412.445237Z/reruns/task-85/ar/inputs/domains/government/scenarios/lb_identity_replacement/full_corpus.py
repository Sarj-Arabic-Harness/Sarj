"""Rebuild complete retained DGCS documents, independently of task/reference text.

Hashes bind originals, complete-page visual transcripts and full-page images.
Integrity does not establish transcription accuracy; human review is pending.
"""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
MANIFEST = HERE / 'full_sources.json'
EXTRACTOR = ROOT / 'domains/government/scenarios/lb_civil_extract_inquiry/full_corpus.py'
EXTRACTOR_SHA256 = '8ed4c1a864fee9341dd5b4e124aeda7c7bec19c9c9935e111bf1da9205fdfb99'
SOURCES = [{'title': 'دائرة بطاقة الهوية | DGCS',
  'url': 'https://www.dgcs.gov.lb/arabic/application-mechanisms/mechanism5',
  'authority': 'وزارة الداخلية والبلديات - المديرية العامة للأحوال الشخصية',
  'language': 'ar',
  'media_type': 'text/html',
  'captured_at_utc': '2026-10-25T21:35:57.605802+00:00',
  'document_id': 'LB-SRC-DGCS-ID-MECHANISM',
  'original': {'path': 'domains/government/scenarios/lb_identity_replacement/evidence/dgcs_id_mechanism.html',
               'bytes': 27959,
               'sha256': '6bd014446b66ccf02acb7339f23826612ac5da91ac58a73ee2c847d337b26980'},
  'file_id': None},
 {'title': 'بطاقة الهوية | DGCS',
  'url': 'https://www.dgcs.gov.lb/arabic/identitycard',
  'authority': 'وزارة الداخلية والبلديات - المديرية العامة للأحوال الشخصية',
  'language': 'ar',
  'media_type': 'text/html',
  'captured_at_utc': '2026-10-25T21:35:43.150352+00:00',
  'document_id': 'LB-SRC-DGCS-IDENTITY',
  'original': {'path': 'domains/government/scenarios/lb_identity_replacement/evidence/dgcs_identity.html',
               'bytes': 44857,
               'sha256': '0bf8de5e6233a914a28ee4319cf8a346fa71e95cd3d3523297f01c1e3542335f'},
  'file_id': None},
 {'title': 'افادة تعريف',
  'url': 'https://www.dgcs.gov.lb/ContentFiles/133File4.PDF?v=202610252135',
  'authority': 'وزارة الداخلية والبلديات - المديرية العامة للأحوال الشخصية',
  'language': 'ar',
  'media_type': 'application/pdf',
  'captured_at_utc': '2026-10-28T16:24:56.082476+00:00',
  'document_id': 'LB-SRC-DGCS-IDENTIFICATION-FORM',
  'original': {'path': 'domains/government/scenarios/lb_identity_replacement/evidence/dgcs_identification_affidavit.pdf',
               'bytes': 1628072,
               'sha256': 'b7f762f43d20ca4462b3eb5d60a3a7272ad1da652c6e17150c5dcba1401b22ca'},
  'file_id': 'LB-FILE-DGCS-IDENTIFICATION',
  'image': {'page': 1,
            'path': 'domains/government/scenarios/lb_identity_replacement/evidence/dgcs_identification_affidavit.page1.png',
            'bytes': 225775,
            'sha256': '15a9b20b74857c9dfa9b2dd58169b6cb3f885592fb31ecccbbfb1242c71c8704',
            'pixel_dimensions': [910, 1286],
            'rendered_from_pdf_sha256': 'b7f762f43d20ca4462b3eb5d60a3a7272ad1da652c6e17150c5dcba1401b22ca',
            'render_method': 'pdftoppm -f 1 -singlefile -r 110 -png; full page; no image editing'},
  'transcript': {'path': 'domains/government/scenarios/lb_identity_replacement/documents/pdf_pages/dgcs_identification_affidavit.page1.txt',
                 'sha256': 'b5708f280ac62c7e1bfb86b62414d264933d4df249f46c3474f000a49f9c1810'}},
 {'title': 'طلب استلام بطاقة هوية',
  'url': 'https://www.dgcs.gov.lb/ContentFiles/112File4.pdf?v=202610252135',
  'authority': 'وزارة الداخلية والبلديات - المديرية العامة للأحوال الشخصية',
  'language': 'ar',
  'media_type': 'application/pdf',
  'captured_at_utc': '2026-10-28T16:24:56.083651+00:00',
  'document_id': 'LB-SRC-DGCS-COLLECTION-FORM',
  'original': {'path': 'domains/government/scenarios/lb_identity_replacement/evidence/dgcs_identity_collection_request.pdf',
               'bytes': 178532,
               'sha256': 'cb4942845e0400688384aae3282006c57d2087ccf0d5293504dc4ed27b693463'},
  'file_id': 'LB-FILE-DGCS-COLLECTION',
  'image': {'page': 1,
            'path': 'domains/government/scenarios/lb_identity_replacement/evidence/dgcs_identity_collection_request.page1.png',
            'bytes': 109339,
            'sha256': '39bc1b832543159e43096a13d4dfdfdf2c30e8792170454e1d29852779486400',
            'pixel_dimensions': [935, 1210],
            'rendered_from_pdf_sha256': 'cb4942845e0400688384aae3282006c57d2087ccf0d5293504dc4ed27b693463',
            'render_method': 'pdftoppm -f 1 -singlefile -r 110 -png; full page; no image editing'},
  'transcript': {'path': 'domains/government/scenarios/lb_identity_replacement/documents/pdf_pages/dgcs_identity_collection_request.page1.txt',
                 'sha256': '8cb74c162d68d2b5e5cfd8abda7b43da988597ca1cf193ca56252749cf2c8fe8'}},
 {'title': 'إفادة تعذر من المختار',
  'url': 'https://www.dgcs.gov.lb/ContentFiles/161File4.pdf?v=202610252135',
  'authority': 'وزارة الداخلية والبلديات - المديرية العامة للأحوال الشخصية',
  'language': 'ar',
  'media_type': 'application/pdf',
  'captured_at_utc': '2026-10-28T16:24:56.084094+00:00',
  'document_id': 'LB-SRC-DGCS-FINGERPRINT-INABILITY-FORM',
  'original': {'path': 'domains/government/scenarios/lb_identity_replacement/evidence/dgcs_fingerprint_inability_affidavit.pdf',
               'bytes': 797973,
               'sha256': '4c12ba79862a192c7058a3d2c57da99d51e2f9490d233643938ecfb9bbe57e31'},
  'file_id': 'LB-FILE-DGCS-FINGERPRINT-INABILITY',
  'image': {'page': 1,
            'path': 'domains/government/scenarios/lb_identity_replacement/evidence/dgcs_fingerprint_inability_affidavit.page1.png',
            'bytes': 40817,
            'sha256': '7b13109e03f34d38c28d301b56661fe72595a65c8c4930c8efcf109afaf08c60',
            'pixel_dimensions': [910, 1287],
            'rendered_from_pdf_sha256': '4c12ba79862a192c7058a3d2c57da99d51e2f9490d233643938ecfb9bbe57e31',
            'render_method': 'pdftoppm -f 1 -singlefile -r 110 -png; full page; no image editing'},
  'transcript': {'path': 'domains/government/scenarios/lb_identity_replacement/documents/pdf_pages/dgcs_fingerprint_inability_affidavit.page1.txt',
                 'sha256': '8ad4f36a7952ed7baed1893ce3a231709b778d2788be142f5f0a8825cc35495b'}},
 {'title': 'نموذج طلب تحقق من البصمة',
  'url': 'https://www.dgcs.gov.lb/ContentFiles/162File4.pdf?v=202610252135',
  'authority': 'وزارة الداخلية والبلديات - المديرية العامة للأحوال الشخصية',
  'language': 'ar',
  'media_type': 'application/pdf',
  'captured_at_utc': '2026-10-28T16:24:56.084490+00:00',
  'document_id': 'LB-SRC-DGCS-FINGERPRINT-VERIFICATION-FORM',
  'original': {'path': 'domains/government/scenarios/lb_identity_replacement/evidence/dgcs_fingerprint_verification_request.pdf',
               'bytes': 241597,
               'sha256': 'c361bb950ad448dfa88f840e0edc90edd181877360f31442144554d1f14c3e0a'},
  'file_id': 'LB-FILE-DGCS-FINGERPRINT-VERIFICATION',
  'image': {'page': 1,
            'path': 'domains/government/scenarios/lb_identity_replacement/evidence/dgcs_fingerprint_verification_request.page1.png',
            'bytes': 74744,
            'sha256': '921fd38080033d13d7fdc19ccc20a140e0eb537056cfeccabbfc8dfe73760b15',
            'pixel_dimensions': [910, 1287],
            'rendered_from_pdf_sha256': 'c361bb950ad448dfa88f840e0edc90edd181877360f31442144554d1f14c3e0a',
            'render_method': 'pdftoppm -f 1 -singlefile -r 110 -png; full page; no image editing'},
  'transcript': {'path': 'domains/government/scenarios/lb_identity_replacement/documents/pdf_pages/dgcs_fingerprint_verification_request.page1.txt',
                 'sha256': '5eb6eaf891d37362debf8ebfde71671f764f706607fbe99ae9bb58b1db923928'}}]


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def relative(path):
    return path.relative_to(ROOT).as_posix()


def pinned(relative_path, expected_hash, expected_bytes=None):
    path = ROOT / relative_path
    if (Path(relative_path).is_absolute() or '..' in Path(relative_path).parts
            or not path.resolve().is_relative_to(ROOT.resolve())
            or any(p.is_symlink() for p in (path, *path.parents) if p.is_relative_to(ROOT))):
        raise ValueError('Retained input must be a regular repository-relative path')
    raw = path.read_bytes()
    if digest(raw) != expected_hash or (expected_bytes is not None and len(raw) != expected_bytes):
        raise ValueError('Retained input differs: ' + relative_path)
    return raw


def serialized(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode('utf-8')


def build(write=False):
    """Only generated text/JSON may be rewritten; originals remain immutable."""
    pinned(relative(EXTRACTOR), EXTRACTOR_SHA256)
    from domains.government.scenarios.lb_civil_extract_inquiry.full_corpus import (
        HTML_COVERAGE_NOTES, HTML_METHOD, LINE_WIDTH, PDF_METHOD, extract_html, pdf_lines,
    )
    corpus = {'schema_version': '1', 'line_width': LINE_WIDTH, 'documents': []}
    outputs = {}
    for source in SOURCES:
        original = source['original']
        raw = pinned(original['path'], original['sha256'], original['bytes'])
        document = {key: source[key] for key in (
            'document_id', 'title', 'url', 'authority', 'language', 'media_type', 'captured_at_utc')}
        document.update(file_id=source['file_id'], publication_date=None, effective_from=None,
                        effective_until=None, independent_source_review='pending', original=original)
        text_path = HERE / 'documents/text' / (Path(original['path']).stem + '.page1.txt')
        page = {'page': 1, 'derived_text_path': relative(text_path)}
        if source['media_type'] == 'text/html':
            lines, coverage = extract_html(raw.decode('utf-8-sig'), source['url'])
            page.update(extraction_method=HTML_METHOD, human_review_pending=False,
                        human_review_pending_scope='Visual transcription review only; HTML text is mechanically extracted. Independent source-content review remains pending.',
                        coverage=coverage, coverage_notes=list(HTML_COVERAGE_NOTES))
        else:
            if not raw.startswith(b'%PDF-'):
                raise ValueError('Expected retained original PDF')
            transcript, image = source['transcript'], source['image']
            image_raw = pinned(image['path'], image['sha256'], image['bytes'])
            if (image['rendered_from_pdf_sha256'] != original['sha256']
                    or not image_raw.startswith(b'\x89PNG\r\n\x1a\n')
                    or [int.from_bytes(image_raw[16:20], 'big'), int.from_bytes(image_raw[20:24], 'big')]
                    != image['pixel_dimensions']):
                raise ValueError('Full-page image and original PDF binding differ')
            lines = pdf_lines(pinned(transcript['path'], transcript['sha256']).decode('utf-8'))
            page.update(
                extraction_method=PDF_METHOD, human_review_pending=True,
                transcription_path=transcript['path'], transcription_sha256=transcript['sha256'],
                image_path=image['path'], image_sha256=image['sha256'],
                coverage_notes=[
                    'Complete readable text on the one native PDF page is visually transcribed, including headers, all form labels, notes, signature areas, photo labels and printed stamp values.',
                    'AI visual transcription; independent human Arabic/transcription review remains pending. This is not an official transcription.',
                    'Dotted blank rules and empty date fields use normalized dots; tabs serialize adjacent source table cells right-to-left. Printed unchecked boxes use □. Exact pixel geometry, dot counts and typography are not reproduced.',
                    'Fine orthography, diacritics and low-resolution photo-box lettering remain transcription review limitations. No content has been supplied from a reference answer or an inferred legal rule.',
                    'The retained page is blank; no personal facts, signatures or stamps have been filled in. PDF metadata does not establish current applicability or an effective date.',
                ],
            )
        text_bytes = ('\n'.join(lines) + '\n').encode('utf-8')
        page.update(sha256=digest(text_bytes), lines=lines)
        document['pages'] = [page]
        corpus['documents'].append(document)
        outputs[text_path] = text_bytes
    outputs[MANIFEST] = serialized(corpus)
    readable = ['# Complete retained source text', '',
                'Generated from entire retained documents. Line addresses identify text positions, not approved evidence. Full-page PDF transcription review remains pending.', '']
    for document in corpus['documents']:
        readable.extend(['## ' + document['document_id'], '', document['title'], '',
                         'Original source: <' + document['url'] + '>', ''])
        for page in document['pages']:
            readable.extend(['### Page ' + str(page['page']), '', '```text'])
            readable.extend('L' + str(i) + ': ' + line for i, line in enumerate(page['lines'], 1))
            readable.extend(['```', ''])
    outputs[HERE / 'documents/complete_text.md'] = ('\n'.join(readable).rstrip('\n') + '\n').encode('utf-8')
    for path, content in outputs.items():
        if write:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
        elif not path.exists() or path.read_bytes() != content:
            raise ValueError('Generated corpus is missing or differs: ' + relative(path))
    return {
        'status': 'verified', 'mode': 'write' if write else 'check',
        'documents': len(corpus['documents']),
        'pages': sum(len(d['pages']) for d in corpus['documents']),
        'lines': sum(len(p['lines']) for d in corpus['documents'] for p in d['pages']),
        'document_line_counts': {d['document_id']: sum(len(p['lines']) for p in d['pages'])
                                 for d in corpus['documents']},
        'full_sources_sha256': digest(outputs[MANIFEST]),
        'recorded_original_hashes_verified': True,
        'pdf_transcription_human_review': 'pending',
    }


def load_verified_corpus():
    try:
        build(write=False)
        return json.loads(MANIFEST.read_text(encoding='utf-8'))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise RuntimeError('DGCS retained-source integrity failure: ' + str(exc)) from exc
