#!/usr/bin/env python3
"""Verify/rebuild the complete Jordan design corpus from actual retained sources.

No task question, reference criteria or evidence map is consulted. The default
is read-only verification; --write rebuilds generated text/JSON only. PDF visual
transcription accuracy still requires independent human review.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
EXTRACTOR = ROOT / 'domains/government/scenarios/lb_civil_extract_inquiry/full_corpus.py'
EXTRACTOR_SHA256 = '8ed4c1a864fee9341dd5b4e124aeda7c7bec19c9c9935e111bf1da9205fdfb99'
TRANSCRIPT = HERE / 'documents/pdf_pages/cspd_birth_form.page1.txt'
TRANSCRIPT_SHA256 = '01aae14f560483283eb4fed7f61a7d0899bf2a64a18572a8a5d4ef627644c20d'
IMAGE = HERE / 'documents/pdf_pages/cspd_birth_form.page1.png'
IMAGE_SHA256 = '771e8d2af077e8a88a6bc8143e6546261c7904dfd29e9d0260cc389764dfa8a4'
ARCHIVE = 'runs/government-source-audit-round2-20261025T220319Z/jo'
SOURCES = [
    {
        'document_id': 'JO-SRC-CSPD-BIRTH',
        'filename': 'cspd_birth.html',
        'title': 'تسجيل واقعة - قيد ولادة',
        'url': 'https://www.cspd.gov.jo/AR/ListDetails/_%D8%AF%D9%84%D9%8A%D9%84__%D8%A7%D9%84%D8%AE%D8%AF%D9%85%D8%A7%D8%AA/41/20',
        'media_type': 'text/html',
        'captured_at_utc': '2026-10-25T21:50:51.248371+00:00',
        'bytes': 189564,
        'sha256': 'b1203fe2bb7cc3b9f8ca7e7e077f15d3f19ac52d73cd4a6a5d157b398900b88b',
    },
    {
        'document_id': 'JO-SRC-CSPD-BIRTH-FORM',
        'filename': 'cspd_birth_form.pdf',
        'title': 'نموذج تسجيل واقعة الولادة/قيد الولادة لمن له قيد/ لمن ليس له قيد',
        'url': 'https://www.cspd.gov.jo/ebv4.0/root_storage/ar/eb_list_page/%D8%AA%D8%A8%D9%84%D9%8A%D8%BA_%D9%88%D9%84%D8%A7%D8%AF%D8%A9.pdf',
        'media_type': 'application/pdf',
        'captured_at_utc': '2026-10-25T21:50:51.249764+00:00',
        'bytes': 268169,
        'sha256': '6134ff560e4359cdda74f6eb015cc77ffa7069b7e9ba24e2a38a601a20d57965',
    },
]


def digest(data):
    return hashlib.sha256(data).hexdigest()


def relative(path):
    return path.relative_to(ROOT).as_posix()


def pinned(path, expected_hash, expected_bytes=None):
    raw = path.read_bytes()
    if digest(raw) != expected_hash or (expected_bytes is not None and len(raw) != expected_bytes):
        raise ValueError('Retained input differs: ' + relative(path))
    return raw


def serialized(value):
    return (json.dumps(value, ensure_ascii=False, indent=2) + '\n').encode('utf-8')


def build(write=False):
    # Only the pure generic renderer is reused. Its Task 1 resource loader and
    # grading data are never called. Pin its file so changes cannot silently
    # relabel this design's page/line addresses.
    pinned(EXTRACTOR, EXTRACTOR_SHA256)
    if str(ROOT) not in sys.path:
        sys.path.insert(0, str(ROOT))
    from domains.government.scenarios.lb_civil_extract_inquiry.full_corpus import (
        HTML_COVERAGE_NOTES, HTML_METHOD, LINE_WIDTH, PDF_METHOD,
        extract_html, pdf_lines,
    )

    transcript = pinned(TRANSCRIPT, TRANSCRIPT_SHA256).decode('utf-8')
    pinned(IMAGE, IMAGE_SHA256)
    pinned(ROOT / ARCHIVE / 'birth_form_page1.png', IMAGE_SHA256)
    corpus = {'schema_version': '1', 'line_width': LINE_WIDTH, 'documents': []}
    outputs = {}
    for source in SOURCES:
        original = HERE / 'evidence' / source['filename']
        raw = pinned(original, source['sha256'], source['bytes'])
        archived = ROOT / ARCHIVE / source['filename']
        pinned(archived, source['sha256'], source['bytes'])
        document = {key: source[key] for key in (
            'document_id', 'title', 'url', 'media_type', 'captured_at_utc')}
        document.update(
            authority='Jordan Civil Status and Passports Department (CSPD)',
            language='ar', publication_date=None, effective_from=None, effective_until=None,
            independent_source_review='pending',
            original={'path': relative(original), 'sha256': source['sha256'],
                      'bytes': source['bytes'], 'archive_path': relative(archived)},
        )
        text_path = HERE / 'documents/text' / (original.stem + '.page1.txt')
        page = {'page': 1, 'derived_text_path': relative(text_path)}
        if source['media_type'] == 'text/html':
            lines, coverage = extract_html(raw.decode('utf-8-sig'), source['url'])
            page.update(extraction_method=HTML_METHOD, human_review_pending=False,
                        human_review_pending_scope='Visual transcription review only; HTML text is mechanically extracted. Independent source-content review remains pending.',
                        coverage=coverage, coverage_notes=list(HTML_COVERAGE_NOTES))
        else:
            lines = pdf_lines(transcript)
            page.update(
                extraction_method=PDF_METHOD, human_review_pending=True,
                transcription_path=relative(TRANSCRIPT), transcription_sha256=TRANSCRIPT_SHA256,
                image_path=relative(IMAGE), image_sha256=IMAGE_SHA256,
                coverage_notes=[
                    'All readable text on the one native PDF page is visually transcribed: header, general note, all blank field labels/options, court fields, official-use section and footer.',
                    'AI visual transcription; independent human Arabic/transcription review remains pending. This is not an official transcription.',
                    'Tabs serialize table cells right-to-left, including empty values. Printed unchecked boxes use □. Dotted blank rules and date separators are normalized; pixel geometry and exact dot counts are not reproduced.',
                    'The page is readable; no invented text replaces an unreadable clause. Subtle orthography/diacritics and field geometry remain review limitations.',
                    'Original PDF creation metadata does not establish current applicability or an effective date.',
                ],
            )
        text_bytes = ('\n'.join(lines) + '\n').encode('utf-8')
        page.update(sha256=digest(text_bytes), lines=lines)
        document['pages'] = [page]
        corpus['documents'].append(document)
        outputs[text_path] = text_bytes
    outputs[HERE / 'full_sources.json'] = serialized(corpus)
    readable = [
        '# Complete source text with neutral line addresses', '',
        'Generated from the complete retained sources. Addresses identify locations, not approved evidence. PDF transcription review remains pending.', '',
    ]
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
        'full_sources_sha256': digest(outputs[HERE / 'full_sources.json']),
        'original_archive_bytes_unchanged': True,
        'pdf_transcription_human_review': 'pending',
        'runtime_implemented': False,
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--write', action='store_true', help='Rebuild generated outputs from pinned inputs')
    group.add_argument('--check', action='store_true', help='Read-only reproducibility check (default)')
    args = parser.parse_args()
    print(json.dumps(build(write=args.write), ensure_ascii=False, indent=2))
