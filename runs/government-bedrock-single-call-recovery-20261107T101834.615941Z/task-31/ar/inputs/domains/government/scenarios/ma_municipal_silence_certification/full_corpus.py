"""Complete retained Moroccan source corpus with neutral page/line addresses.

The original HTML body is mechanically extracted, honoring its base URL.
All 17 PDF pages are visually transcribed, including unrelated annexes and
blank forms. Source transcription accuracy remains pending human review.
Runtime integrity verification uses the standard library, not PDF software.
"""
import hashlib
import json
from pathlib import Path
from urllib.parse import urljoin
from domains.government.scenarios.lb_civil_extract_inquiry import full_corpus as html

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
MANIFEST = HERE / 'full_sources.json'
EXTRACTOR = Path(html.__file__)
EXTRACTOR_SHA256 = '8ed4c1a864fee9341dd5b4e124aeda7c7bec19c9c9935e111bf1da9205fdfb99'
SOURCES = [{'document_id': 'MA-SRC-IDARATI-INFO',
  'title': 'Informations utiles | Idarati',
  'url': 'https://idarati.ma/info-utils',
  'source_final_url': 'https://idarati.ma/info-utils/',
  'authority': 'Ministère de la Transition numérique et de la Réforme de l’Administration, portail Idarati',
  'language': 'fr',
  'media_type': 'text/html',
  'captured_at_utc': '2026-10-25T21:51:18.006653+00:00',
  'page_count': 1,
  'image_prefix': 'info',
  'original': {'path': 'domains/government/scenarios/ma_municipal_silence_certification/evidence/idarati_info_20261025.html',
               'sha256': 'b582c7a66712cda38b993a260496f9757b911244c8da38178cd71ce3a0de32fd',
               'bytes': 155422,
               'archive_path': 'runs/government-source-audit-round2-20261025T220319Z/ma/idarati_infos.html'}},
 {'document_id': 'MA-SRC-DECREE-2-22-141',
  'title': 'مرسوم رقم 2.22.141 — الجريدة الرسمية عدد 7194',
  'url': 'https://idarati.ma/assets/infoutilsdocuments/Decret_N_2-22-141_24052023.pdf',
  'source_final_url': 'https://idarati.ma/assets/infoutilsdocuments/Decret_N_2-22-141_24052023.pdf',
  'authority': 'الجريدة الرسمية للمملكة المغربية؛ نسخة موزعة عبر بوابة إدارتي',
  'language': 'ar',
  'media_type': 'application/pdf',
  'captured_at_utc': '2026-10-25T21:51:37.359323+00:00',
  'page_count': 3,
  'image_prefix': 'decree',
  'original': {'path': 'domains/government/scenarios/ma_municipal_silence_certification/evidence/decree_2_22_141.pdf',
               'sha256': '763cbac8555d33dc2605a0a16d7b71b8f1d8b52b99824c0e31a76c0ce9c0c6e2',
               'bytes': 235871,
               'archive_path': 'runs/government-source-audit-round2-20261025T220319Z/ma/idarati_doc_3.pdf'}},
 {'document_id': 'MA-SRC-CIRCULAR-D2794',
  'title': 'دورية وزارة الداخلية D-2794 بشأن تطبيق مقتضيات القانون رقم 55.19 من طرف الجماعات الترابية '
           'ومجموعاتها وهيئاتها',
  'url': 'https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf',
  'source_final_url': 'https://idarati.ma/assets/infoutilsdocuments/%D8%AA%D8%B7%D8%A8%D9%8A%D9%82%20%D9%85%D9%82%D8%AA%D8%B6%D9%8A%D8%A7%D8%AA%20%D8%A7%D9%84%D9%82%D8%A7%D9%86%D9%88%D9%86%2055.19.pdf',
  'authority': 'المملكة المغربية — وزارة الداخلية — المديرية العامة للجماعات الترابية',
  'language': 'ar',
  'media_type': 'application/pdf',
  'captured_at_utc': '2026-10-25T21:51:38.680179+00:00',
  'page_count': 14,
  'image_prefix': 'circular',
  'original': {'path': 'domains/government/scenarios/ma_municipal_silence_certification/evidence/circular_d2794.pdf',
               'sha256': '8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94',
               'bytes': 5569226,
               'archive_path': 'runs/government-source-audit-round2-20261025T220319Z/ma/idarati_law.pdf'}}]
PINNED = {'documents/pdf_pages/circular.page1.png': ('a725c1946db55d0f7f75f3d4917d10c6fa86443029efa30a145a1d6120ad11ab',
                                            498244),
 'documents/pdf_pages/circular.page10.png': ('00dafe8c10306f656882ebbea49e4380916c0efa4a82b1dd2657c216fa742954',
                                             1146889),
 'documents/pdf_pages/circular.page11.png': ('8413ee749ff811ff0cdd2a6149a62b6ac98c62aa62154a0e4d8e72c5d57b010a',
                                             1054754),
 'documents/pdf_pages/circular.page12.png': ('1c4e87ad269df57b822a294ce6ad75cb7c243e2b668cce0cf0b0ff6f79e8c504',
                                             658421),
 'documents/pdf_pages/circular.page13.png': ('b67451cf80b6d0e0ef1b23d3cfb329fedab3668854aa944f9a8b4ef684193793',
                                             682128),
 'documents/pdf_pages/circular.page14.png': ('d6386c6e61e733bf92dc4fe9eaac2af54720b855132212df919953a7fa6795d2',
                                             879144),
 'documents/pdf_pages/circular.page2.png': ('ee0b5a10aac10d348189b658744afd1968eaf7b8359740d8983b62dcc2de53d7',
                                            626376),
 'documents/pdf_pages/circular.page3.png': ('d8620c1c278873cf4ef00a4a34f6e836dd35fd8aaa2490d3e76cca1fe8b1e74b',
                                            626962),
 'documents/pdf_pages/circular.page4.png': ('0983cb38d1ce854ce03f8e8cacab04c7c5f7d3455490856d56bb9cfa8c017fc7',
                                            553886),
 'documents/pdf_pages/circular.page5.png': ('a6998ec92afd471ccf15f72c27c7c165ce96a520e6c1de58e8dfacef2c487645',
                                            355225),
 'documents/pdf_pages/circular.page6.png': ('3c016c3b41d8ff4c39ebf186290660bbe14e84c1b862377666b397fa2a743bd7',
                                            1086397),
 'documents/pdf_pages/circular.page7.png': ('19f2d82d766a3fd6dcddbbdf95af88bc78770064ddd607e4586c304d851cce36',
                                            1149042),
 'documents/pdf_pages/circular.page8.png': ('bec9faddaa2a831b9970f7c71ce4f02fa4313f8f60593698b71c36caea13caca',
                                            1112326),
 'documents/pdf_pages/circular.page9.png': ('812eb97c4aa909fd8f2b37d5fbde1214abd9d6406a861dbf4b95540a21fef719',
                                            1214313),
 'documents/pdf_pages/decree.page1.png': ('ca1434e612afcfe14d0f1ec6cd8e380aeae3378efc7f5e339760d881af4a0135',
                                          302652),
 'documents/pdf_pages/decree.page2.png': ('426c99a5cea5690ade31ab9ca9e1dceb46157871d609e65cb7a2a0bf8e202153',
                                          172289),
 'documents/pdf_pages/decree.page3.png': ('836c98c59d534fb76a6ad093dc073ebc1d54cf6aa6046e2d42ce0b9cb441fc91',
                                          256077),
 'documents/transcriptions.json': ('4d49da652acd9c0d79e2bdcdfe41714160abb5349dd31831e81bdd76290fd29f', 80416),
 'evidence/circular_d2794.pdf': ('8a913a3487ed1d814dcac71e949ea3e52b9eb21de12fcd695d19af468132aa94', 5569226),
 'evidence/decree_2_22_141.pdf': ('763cbac8555d33dc2605a0a16d7b71b8f1d8b52b99824c0e31a76c0ce9c0c6e2', 235871),
 'evidence/idarati_info_20261025.html': ('b582c7a66712cda38b993a260496f9757b911244c8da38178cd71ce3a0de32fd',
                                         155422),
 'evidence/retrieval.json': ('672a47f204295c16cd0294b0f733ab5b6913c911a5ef7d4dfb748a78867c6233', 2507)}
PDF_METHOD = 'complete_readable_PDF_page_visual_transcription_human_review_pending'
COMMON_NOTES = [
    'AI visual transcription of every readable original page region, not an official text edition. Human Arabic/transcription review remains pending.',
    'Neutral lines follow complete page paragraphs, form fields and table rows; no task-specific selection or approved evidence menu. Physical wrapping, decorative elongation and whitespace are normalized.',
    'The unchanged PDF and full-page image preserve all pixels, layout, stamps and nonlexical marks. This text interface does not claim PDF vision.',
    'Blank form fields remain unfilled. Historical examples and forms are source content, not supplied applicant facts or observed administrative state.'
]


def digest(raw):
    return hashlib.sha256(raw).hexdigest()


def relative(path):
    return path.relative_to(ROOT).as_posix()


def serialized(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode('utf-8')


def pinned_inputs():
    if digest(EXTRACTOR.read_bytes()) != EXTRACTOR_SHA256:
        raise ValueError('Generic HTML renderer changed; review source addresses before rebuilding')
    result = {}
    for name, (expected, size) in PINNED.items():
        path = HERE / name
        if (Path(name).is_absolute() or '..' in Path(name).parts
                or not path.resolve().is_relative_to(HERE.resolve())
                or any(p.is_symlink() for p in (path, *path.parents) if p.is_relative_to(HERE))):
            raise ValueError('Source input must be a regular package-relative path: ' + name)
        raw = path.read_bytes()
        if len(raw) != size or digest(raw) != expected:
            raise ValueError('Retained source input differs: ' + name)
        result[name] = raw
    return result


def extract_complete_html(raw, source_url):
    # Honor the original first <base href>, independently of task or content.
    parser = html.FullHTML()
    parser.feed(raw)
    parser.close()
    base = next((n.attrs['href'] for n in html.walk(parser.root)
                 if n.tag == 'base' and n.attrs.get('href')), None)
    base_url = urljoin(source_url, base) if base is not None else source_url
    lines, coverage = html.extract_html(raw, base_url)
    coverage.update(source_base_href=base, resolved_base_url=base_url)
    return lines, coverage


def build(write=False):
    inputs = pinned_inputs()
    transcription = json.loads(inputs['documents/transcriptions.json'])
    pdf_sources = [s for s in SOURCES if s['media_type'] == 'application/pdf']
    if [d['document_id'] for d in transcription['documents']] != [s['document_id'] for s in pdf_sources]:
        raise ValueError('Complete PDF transcript identities differ')
    transcripts = {d['document_id']: d for d in transcription['documents']}
    corpus = {'schema_version': '1', 'line_width': None,
              'line_segmentation': 'complete neutral HTML body (180-character mechanical wrapping) and full PDF visual paragraph/table/field rows; no answer-based selection',
              'documents': []}
    outputs = {}
    for source in SOURCES:
        name = Path(source['original']['path']).name
        raw = inputs['evidence/' + name]
        document = {k: source[k] for k in ('document_id', 'title', 'url', 'source_final_url', 'authority',
                                         'language', 'media_type', 'captured_at_utc', 'original')}
        document.update(publication_date=None, effective_from=None, effective_until=None,
                        capture_date_is_effective_date=False, independent_source_review='pending', pages=[])
        if source['media_type'] == 'text/html':
            lines, coverage = extract_complete_html(raw.decode('utf-8-sig'), source['source_final_url'])
            text_path = HERE / 'documents/text/info.page1.txt'
            text = ('\n'.join(lines) + '\n').encode('utf-8')
            page = {'page': 1, 'derived_text_path': relative(text_path), 'sha256': digest(text), 'lines': lines,
                    'extraction_method': html.HTML_METHOD + '_honoring_original_base_href',
                    'human_review_pending': False,
                    'human_review_pending_scope': 'Mechanical extraction; independent source-content and interpretation review remains pending.',
                    'coverage': coverage, 'coverage_notes': list(html.HTML_COVERAGE_NOTES) + [
                        'Relative links are resolved using the first original HTML base href; all body text, repeated sections and unrelated linked documents remain available.',
                        'Linked resources are references only unless independently retained as another corpus document.'],
                    'untranscribed_regions': []}
            document['pages'].append(page)
            outputs[text_path] = text
        else:
            if not raw.startswith(b'%PDF-'):
                raise ValueError('Original retained PDF has no PDF header')
            transcript = transcripts[source['document_id']]
            if [p['page'] for p in transcript['pages']] != list(range(1, source['page_count'] + 1)):
                raise ValueError('Complete PDF page coverage differs')
            for raw_page in transcript['pages']:
                number, lines = raw_page['page'], raw_page['lines']
                if not lines or any(not isinstance(x, str) or not x.strip() or '\n' in x or '\r' in x for x in lines):
                    raise ValueError('Invalid complete source line encoding')
                image_name = 'documents/pdf_pages/' + source['image_prefix'] + '.page' + str(number) + '.png'
                image_raw = inputs[image_name]
                if not image_raw.startswith(b'\x89PNG\r\n\x1a\n'):
                    raise ValueError('Original full-page render is not PNG')
                width, height = int.from_bytes(image_raw[16:20], 'big'), int.from_bytes(image_raw[20:24], 'big')
                if width < 500 or height < 500:
                    raise ValueError('Full-page render dimensions differ')
                text_path = HERE / 'documents/text' / (source['image_prefix'] + '.page' + str(number) + '.txt')
                text = ('\n'.join(lines) + '\n').encode('utf-8')
                page = {'page': number, 'derived_text_path': relative(text_path), 'sha256': digest(text), 'lines': lines,
                        'extraction_method': PDF_METHOD, 'human_review_pending': True,
                        'transcription_path': relative(HERE / 'documents/transcriptions.json'),
                        'transcription_sha256': PINNED['documents/transcriptions.json'][0],
                        'image_path': relative(HERE / image_name), 'image_sha256': PINNED[image_name][0],
                        'image_pixel_dimensions': [width, height], 'rendered_from_pdf_sha256': source['original']['sha256'],
                        'coverage_notes': list(COMMON_NOTES) + raw_page.get('coverage_notes', []),
                        'untranscribed_regions': raw_page.get('untranscribed_regions', [])}
                document['pages'].append(page)
                outputs[text_path] = text
        corpus['documents'].append(document)
    outputs[MANIFEST] = serialized(corpus)
    readable = ['# Complete retained Moroccan source text', '',
                'Entire retained HTML body and all 17 PDF pages; neutral positions, not an approved evidence list. All readable text, unrelated annexes and blank forms are retained. Original bytes and full-page images remain available. Human transcription/content review is pending.', '']
    for document in corpus['documents']:
        readable.extend(['## ' + document['document_id'], '', document['title'], '',
                         'Original source: <' + document['url'] + '>', ''])
        for page in document['pages']:
            readable.extend(['### Page ' + str(page['page']), '', '```text'])
            readable.extend('L' + str(i) + ': ' + line for i, line in enumerate(page['lines'], 1))
            readable.extend(['```', ''])
    outputs[HERE / 'documents/complete_text.md'] = ('\n'.join(readable).rstrip() + '\n').encode('utf-8')
    for path, content in outputs.items():
        if (not path.resolve().is_relative_to(HERE.resolve())
                or any(p.is_symlink() for p in (path, *path.parents) if p.is_relative_to(HERE))):
            raise ValueError('Derived source output must not traverse symlinks: ' + str(path))
        if write:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
        elif not path.exists() or path.read_bytes() != content:
            raise ValueError('Generated corpus missing or differs: ' + relative(path))
    return {'status': 'verified', 'mode': 'write' if write else 'check',
            'documents': len(corpus['documents']), 'pages': sum(len(d['pages']) for d in corpus['documents']),
            'PDF_pages': 17, 'HTML_pages': 1, 'lines': sum(len(p['lines']) for d in corpus['documents'] for p in d['pages']),
            'document_line_counts': {d['document_id']: sum(len(p['lines']) for p in d['pages']) for d in corpus['documents']},
            'page_line_counts': {d['document_id']: [len(p['lines']) for p in d['pages']] for d in corpus['documents']},
            'full_sources_sha256': digest(outputs[MANIFEST]), 'pinned_source_inputs': len(PINNED),
            'original_source_hashes_verified': True, 'full_page_images_verified': 17,
            'untranscribed_regions': sum(len(p['untranscribed_regions']) for d in corpus['documents'] for p in d['pages']),
            'human_source_transcription_review': 'pending', 'runtime_PDF_dependencies': False}


def load_verified_corpus():
    try:
        build(write=False)
        return json.loads(MANIFEST.read_text(encoding='utf-8'))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise RuntimeError('Morocco retained-source integrity failure: ' + str(exc)) from exc
