"""Verify/build both complete retained Amman PDF transcripts.

All readable text on all ten pages is represented, including historical UI
examples. AI transcription accuracy needs human review. Runtime verification
uses only the standard library and pinned original/transcription/image bytes.
"""
import hashlib
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
MANIFEST = HERE / 'full_sources.json'
METHOD = 'complete_readable_PDF_page_visual_transcription_with_declared_legibility_limit'
COMMON_NOTES = [
    'This text is an AI visual transcription of the entire readable original page, not an official text edition. Independent human Arabic/transcription review remains pending.',
    'Line addresses are neutral positions, not approved evidence. Physical wrapping, whitespace and decorative elongation are normalized; tabs/pipes preserve source table/field associations. Empty cells are not filled with inferred text.',
    'Original page images and unchanged PDFs preserve layout, images, checkbox/radio glyphs and all pixels. This text interface does not claim visual PDF perception.',
    'Screenshot content is part of the retained document, including unrelated interface text and displayed examples; its values are not supplied benchmark applicant records.',
]

SOURCES = [{'document_id': 'JO-SRC-AMMAN-DEMOLITION-CARD',
  'title': 'بطاقة الخدمة: طلب اصدار تصريح أعمال هدم بناءً على طلب المالك',
  'file_id': 'amman_demolition_card_pdf',
  'url': 'https://www.ammancity.gov.jo/ar/gameservices/docs/daleeldepts/95.pdf?23332',
  'authority': 'أمانة عمان الكبرى',
  'language': 'ar',
  'media_type': 'application/pdf',
  'captured_at_utc': '2026-11-03T21:30:46.604810+00:00',
  'source_capture_started_at_utc': '2026-11-03T21:30:44.497954+00:00',
  'page_count': 3,
  'image_prefix': 'card',
  'pdf_metadata_date': '2024-07-02',
  'original': {'path': 'domains/government/scenarios/jo_amman_demolition_preparation/evidence/amman_demolition_card.pdf',
               'sha256': '41ab7422096d7d2e51e0c5eda0e8054811396858d4abf01b9057c9d1968429b8',
               'bytes': 797142,
               'archive_path': 'runs/government-amman-source-audit-20261103T213044.496642Z/amman_demolition_card.pdf'}},
 {'document_id': 'JO-SRC-AMMAN-DEMOLITION-MANUAL',
  'title': 'دليل المستخدم: خدمة اصدار تصريح هدم بناء على رغبة المالك',
  'file_id': 'amman_demolition_manual_pdf',
  'url': 'https://www.ammancity.gov.jo/ar/gameservices/usermanual/157.pdf?23332',
  'authority': 'أمانة عمان الكبرى',
  'language': 'ar',
  'media_type': 'application/pdf',
  'captured_at_utc': '2026-11-03T21:30:47.013284+00:00',
  'source_capture_started_at_utc': '2026-11-03T21:30:44.498365+00:00',
  'page_count': 7,
  'image_prefix': 'manual',
  'pdf_metadata_date': '2021-11-08',
  'original': {'path': 'domains/government/scenarios/jo_amman_demolition_preparation/evidence/amman_demolition_manual.pdf',
               'sha256': '16301485244a8afd016324bb23f20d921498f9c7492a345b4031fd17fa8c1259',
               'bytes': 1060232,
               'archive_path': 'runs/government-amman-source-audit-20261103T213044.496642Z/amman_demolition_manual.pdf'}}]
PINNED = {'documents/pdf_pages/card.page1.png': ('75a8f9ff44499507694360ef4837d4da49f431a7da8e5fcfa29fa20dd3fa102b',
                                        210014),
 'documents/pdf_pages/card.page2.png': ('7ab5e4d6edc2bbd3f68b9d345e2254c90b116db2269e2d0e2cc9439a6c549c09',
                                        257759),
 'documents/pdf_pages/card.page3.png': ('bccb24393bfd727af0cc9dd4e041f9e9b90baa7c8b7b05e2ebb680362d3af967',
                                        124763),
 'documents/pdf_pages/manual.page1.png': ('4e0a5198ea72c1d9a62593589f6c96d3daf8d4c4bfcd73cb603f3e1f66300cb0',
                                          260066),
 'documents/pdf_pages/manual.page2.png': ('be9f414c14206e7dcb9afe8e4e9510cb8a54f661f995dac5f87421aad993ebd0',
                                          90844),
 'documents/pdf_pages/manual.page3.png': ('960b5429d8e22c0918459c3d2f4089d38eb1a9517f7082d3278a0c1aad87f502',
                                          449644),
 'documents/pdf_pages/manual.page4.png': ('8914a5ca1d65cc70cb3e70759629539ac5e5044cc4d2bf67971bb57538c209b6',
                                          170493),
 'documents/pdf_pages/manual.page5.png': ('dcb7a6139e57432c9364ae86ccfdec9a9827eb594d7970e1d9266b27c5d6003f',
                                          209927),
 'documents/pdf_pages/manual.page6.png': ('ecec3d24be1f7de66bd38ef3c86867031cb344a4e006acafc7ecbec6068a0994',
                                          228139),
 'documents/pdf_pages/manual.page7.png': ('78a23c147568cb7435400d03acc3e958709aae21ecabecefb5ff1c3fc8ebb21e',
                                          222752),
 'documents/transcriptions.json': ('23ecfc59fa1a73a01b672b38106d5c2455228fd100daaacb380806cf82278a40', 28496),
 'evidence/amman_demolition_card.pdf': ('41ab7422096d7d2e51e0c5eda0e8054811396858d4abf01b9057c9d1968429b8',
                                        797142),
 'evidence/amman_demolition_manual.pdf': ('16301485244a8afd016324bb23f20d921498f9c7492a345b4031fd17fa8c1259',
                                          1060232),
 'evidence/retrieval.json': ('86ce1720f892aaa2b59ab77c25204a0515ede00d31ce45eefbd81385ffeec307', 2041)}


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def relative(path):
    return path.relative_to(ROOT).as_posix()


def serialized(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode('utf-8')


def pinned_inputs():
    result = {}
    for name, (expected, length) in PINNED.items():
        path = HERE / name
        if (Path(name).is_absolute() or '..' in Path(name).parts
                or not path.resolve().is_relative_to(HERE.resolve())
                or any(p.is_symlink() for p in (path, *path.parents) if p.is_relative_to(HERE))):
            raise ValueError('Retained source input must be a regular package-relative path: ' + name)
        raw = path.read_bytes()
        if len(raw) != length or digest(raw) != expected:
            raise ValueError('Retained source input differs: ' + name)
        result[name] = raw
    return result


def build(write=False):
    """Rebuild only derived text/manifest, never originals or visual transcripts."""
    inputs = pinned_inputs()
    transcription = json.loads(inputs['documents/transcriptions.json'])
    source_ids = [source['document_id'] for source in SOURCES]
    if [d['document_id'] for d in transcription['documents']] != source_ids:
        raise ValueError('Complete-document transcript identities differ')
    corpus = {'schema_version': '1', 'line_width': None,
              'line_segmentation': 'complete visual page paragraphs and table/field rows; source text only; no answer-based selection',
              'documents': []}
    outputs = {}
    for source, transcript in zip(SOURCES, transcription['documents']):
        filename = Path(source['original']['path']).name
        if not inputs['evidence/' + filename].startswith(b'%PDF-'):
            raise ValueError('Retained original is not a PDF')
        if [p['page'] for p in transcript['pages']] != list(range(1, source['page_count'] + 1)):
            raise ValueError('Full-page transcript coverage differs')
        document = {key: source[key] for key in ('document_id', 'title', 'url', 'authority', 'language',
                                               'media_type', 'captured_at_utc', 'file_id', 'original')}
        document.update(publication_date=None, effective_from=None, effective_until=None,
                        independent_source_review='pending',
                        pdf_metadata_date=source['pdf_metadata_date'],
                        metadata_date_is_effective_date=False, pages=[])
        for raw_page in transcript['pages']:
            number = raw_page['page']
            lines = raw_page['lines']
            if not lines or any(not isinstance(line, str) or not line.strip() or '\n' in line or '\r' in line for line in lines):
                raise ValueError('Invalid source line encoding')
            image_name = 'documents/pdf_pages/' + source['image_prefix'] + '.page' + str(number) + '.png'
            image_raw = inputs[image_name]
            if not image_raw.startswith(b'\x89PNG\r\n\x1a\n'):
                raise ValueError('Retained full-page rendering is not PNG')
            width, height = int.from_bytes(image_raw[16:20], 'big'), int.from_bytes(image_raw[20:24], 'big')
            if width < 500 or height < 500:
                raise ValueError('Full-page rendering dimensions differ')
            text_path = HERE / 'documents/text' / (source['image_prefix'] + '.page' + str(number) + '.txt')
            text = ('\n'.join(lines) + '\n').encode('utf-8')
            page = {'page': number, 'derived_text_path': relative(text_path), 'sha256': digest(text), 'lines': lines,
                    'extraction_method': METHOD, 'human_review_pending': True,
                    'transcription_path': relative(HERE / 'documents/transcriptions.json'),
                    'transcription_sha256': PINNED['documents/transcriptions.json'][0],
                    'image_path': relative(HERE / image_name), 'image_sha256': PINNED[image_name][0],
                    'image_pixel_dimensions': [width, height],
                    'rendered_from_pdf_sha256': source['original']['sha256'],
                    'coverage_notes': list(COMMON_NOTES) + raw_page.get('coverage_notes', []),
                    'untranscribed_regions': raw_page.get('untranscribed_regions', [])}
            document['pages'].append(page)
            outputs[text_path] = text
        corpus['documents'].append(document)
    outputs[MANIFEST] = serialized(corpus)
    readable = ['# Complete retained Amman source text', '',
                'Both entire PDFs are represented by full-page visual transcription of all readable text. Addresses are positions, not approved evidence. The one declared unreadable screenshot-name value is not guessed. Original PDFs and all ten full-page images are retained; human review remains pending.', '']
    for document in corpus['documents']:
        readable.extend(['## ' + document['document_id'], '', document['title'], '',
                         'Original source: <' + document['url'] + '>', ''])
        for page in document['pages']:
            readable.extend(['### Page ' + str(page['page']), '', '```text'])
            readable.extend('L' + str(i) + ': ' + line for i, line in enumerate(page['lines'], 1))
            readable.extend(['```', ''])
    outputs[HERE / 'documents/complete_text.md'] = ('\n'.join(readable).rstrip() + '\n').encode('utf-8')
    for path, content in outputs.items():
        if write:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
        elif not path.exists() or path.read_bytes() != content:
            raise ValueError('Generated source corpus is missing or differs: ' + relative(path))
    return {'status': 'verified', 'mode': 'write' if write else 'check', 'documents': len(corpus['documents']),
            'pages': sum(len(d['pages']) for d in corpus['documents']),
            'lines': sum(len(p['lines']) for d in corpus['documents'] for p in d['pages']),
            'document_line_counts': {d['document_id']: sum(len(p['lines']) for p in d['pages']) for d in corpus['documents']},
            'page_line_counts': {d['document_id']: [len(p['lines']) for p in d['pages']] for d in corpus['documents']},
            'full_sources_sha256': digest(outputs[MANIFEST]), 'pinned_source_inputs': len(PINNED),
            'original_PDF_hashes_verified': True, 'full_page_images_verified': 10,
            'untranscribed_regions': sum(len(p['untranscribed_regions']) for d in corpus['documents'] for p in d['pages']),
            'pdf_transcription_human_review': 'pending', 'runtime_PDF_dependencies': False}


def load_verified_corpus():
    try:
        build(write=False)
        return json.loads(MANIFEST.read_text(encoding='utf-8'))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise RuntimeError('Amman retained-source integrity failure: ' + str(exc)) from exc
