import hashlib
import json
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urljoin, urlparse

from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.error import HTTPError, URLError

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

ROOT = Path('/workspace/Sarj')
stamp = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S.%fZ')
OUT = ROOT / 'runs' / ('government-amman-source-audit-' + stamp)
OUT.mkdir()
(OUT / 'capture.py').write_bytes(Path(__file__).read_bytes())
targets = [
    ('amman_catalogue', 'https://www.ammancity.gov.jo/', 'html'),
    ('amman_demolition_card', 'https://www.ammancity.gov.jo/ar/gameservices/docs/daleeldepts/95.pdf?23332', 'pdf'),
    ('amman_demolition_manual', 'https://www.ammancity.gov.jo/ar/gameservices/usermanual/157.pdf?23332', 'pdf'),
]

def capture(target):
    name, url, extension = target
    row = {'id': name, 'requested_url': url, 'started_at_utc': datetime.now(timezone.utc).isoformat(), 'redirects': []}
    try:
        for _ in range(5):
            opener = build_opener(NoRedirect())
            try:
                response = opener.open(Request(url, headers={'User-Agent': 'Sarj-source-audit/1.0'}), timeout=30)
            except HTTPError as exc:
                response = exc
            if response.code in (301,302,303,307,308):
                next_url = urljoin(url, response.headers['Location'])
                row['redirects'].append({'url': url, 'status': response.code, 'location': next_url})
                if urlparse(next_url).hostname not in {'www.ammancity.gov.jo', 'ammancity.gov.jo'}:
                    raise ValueError('Redirect leaves the audited official source host; retained for separate discovery.')
                url = next_url
                continue
            data = response.read(20 * 1024 * 1024 + 1)
            response.close()
            if len(data) > 20 * 1024 * 1024:
                raise ValueError('Response exceeds capture budget')
            path = OUT / (name + '.' + extension)
            path.write_bytes(data)
            row.update(final_url=url, status=response.code, content_type=response.headers.get('Content-Type'),
                       bytes=len(data), sha256=hashlib.sha256(data).hexdigest(), path=path.relative_to(ROOT).as_posix(),
                       is_pdf=data.startswith(b'%PDF-'), headers={k: response.headers[k] for k in ['Last-Modified', 'ETag'] if k in response.headers})
            break
        else:
            raise ValueError('Redirect budget exceeded')
    except (URLError, OSError, ValueError) as exc:
        row['error'] = type(exc).__name__ + ': ' + str(exc)
    row['finished_at_utc'] = datetime.now(timezone.utc).isoformat()
    return row

with ThreadPoolExecutor(max_workers=3) as pool:
    rows = list(pool.map(capture, targets))
report = {'purpose': 'Task 7 Amman source audit; public official GETs, no application or personal record access.',
          'TLS_verification': True, 'original_bytes_retained': True, 'capture_date_is_effective_date': False,
          'human_review': 'pending', 'records': rows}
(OUT / 'retrieval.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
Path('/tmp/amman_task7_audit_path.txt').write_text(str(OUT) + '\n')
print(json.dumps({'path': str(OUT), 'records': rows}, ensure_ascii=False))
