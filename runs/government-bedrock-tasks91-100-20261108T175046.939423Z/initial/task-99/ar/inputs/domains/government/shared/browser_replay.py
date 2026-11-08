"""Chromium navigation over exact retained government pages and downloads.

This is a static, offline replay. Original HTML is rendered by Chromium, but
scripts and unretained subresources are disabled. No backend is simulated and
no network request can leave the isolated context. All links are observed DOM
elements; private answers and evaluator paths are never routed to the browser.
"""
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit, urlunsplit
import hashlib
import os
import subprocess
from importlib.metadata import version

from runtime.types import ToolError


def canonical_url(value):
    try:
        parts = urlsplit(value)
        invalid = (parts.scheme not in {'https', 'http'} or not parts.hostname
                   or parts.username or parts.password or parts.port)
    except ValueError:
        invalid = True
    if invalid:
        raise ToolError('NOT_FOUND', 'Only retained public HTTP(S) locations are available.')
    return urlunsplit((parts.scheme.lower(), parts.hostname.lower(),
                      quote(unquote(parts.path or '/'), safe='/:@-._~!$&\'()*+,;='),
                      parts.query, ''))


class BrowserReplay:
    @staticmethod
    def engine_info():
        executable = os.environ.get('SARJ_CHROMIUM_PATH', '/usr/bin/chromium')
        name = subprocess.run([executable, '--version'], capture_output=True,
                              text=True, check=True, timeout=10).stdout.strip()
        return {'engine': name, 'playwright': version('playwright'),
                'mode': 'static_retained_html_chromium_no_live_backend'}

    def __init__(self, root, corpus, start_urls):
        from playwright.sync_api import sync_playwright
        self.root = Path(root)
        self.documents = {}
        self.visited, self.downloaded = set(), set()
        self.allowed = {canonical_url(u) for u in start_urls}
        self.current = None
        for doc in corpus['documents']:
            for url in {doc['url'], doc.get('source_final_url', doc['url'])}:
                key = canonical_url(url)
                if key in self.documents and self.documents[key]['document_id'] != doc['document_id']:
                    raise ValueError('Ambiguous retained browser URL')
                self.documents[key] = doc
        if not self.allowed <= self.documents.keys():
            raise ValueError('Browser entrypoint is not retained')
        self.playwright = sync_playwright().start()
        try:
            self.browser = self.playwright.chromium.launch(
                executable_path=os.environ.get('SARJ_CHROMIUM_PATH', '/usr/bin/chromium'),
                headless=True, args=['--no-sandbox', '--disable-dev-shm-usage'])
            self.context = self.browser.new_context(accept_downloads=True, service_workers='block',
                                                    viewport={'width': 1280, 'height': 900})
            self.context.route('**/*', self._route)
            self.page = self.context.new_page()
        except Exception:
            self.playwright.stop()
            raise

    def close(self):
        self.context.close()
        self.browser.close()
        self.playwright.stop()

    def original(self, doc):
        path = self.root / doc['original']['path']
        if path.is_symlink() or not path.resolve().is_relative_to(self.root.resolve()):
            raise RuntimeError('Unsafe retained browser source')
        raw = path.read_bytes()
        if hashlib.sha256(raw).hexdigest() != doc['original']['sha256']:
            raise RuntimeError('Browser source bytes changed')
        return raw

    def _route(self, route):
        request = route.request
        try:
            key = canonical_url(request.url)
        except (ToolError, ValueError):
            route.abort()
            return
        doc = self.documents.get(key)
        if (request.method != 'GET' or doc is None
                or request.resource_type not in {'document', 'other'}):
            route.abort()
            return
        headers = {'content-security-policy': "default-src 'none'; script-src 'none'; style-src 'unsafe-inline'; img-src data:; form-action 'none'; frame-src 'none'",
                   'cache-control': 'no-store'}
        if doc['media_type'] != 'text/html':
            headers['content-disposition'] = 'attachment; filename="' + Path(doc['original']['path']).name + '"'
        route.fulfill(status=200, content_type=doc['media_type'] + ('; charset=utf-8' if doc['media_type']=='text/html' else ''),
                      headers=headers, body=self.original(doc))

    def _links(self):
        links = self.page.locator('a[href]').evaluate_all("""elements => elements.map((e,i) => ({
            ref: String(i+1), text: (e.innerText || e.textContent || '').trim(), url: e.href,
            label: e.getAttribute('aria-label') || e.getAttribute('title') || Array.from(e.querySelectorAll('img')).map(i=>i.alt).join(' '),
            visible: !!(e.getClientRects().length && getComputedStyle(e).visibility !== 'hidden')
        }))""")
        return links

    def observe(self, offset=0, limit=40, query=''):
        if self.current is None:
            raise ToolError('NOT_FOUND', 'Open an entrypoint first.')
        links = self._links()
        if query:
            links = [link for link in links if query.casefold() in
                     ' '.join(str(link[k]) for k in ('text', 'url', 'label')).casefold()]
        selected = links[offset:offset+limit]
        for link in selected:
            try:
                self.allowed.add(canonical_url(link['url']))
            except (ToolError, ValueError):
                pass
        doc = self.documents[canonical_url(self.page.url)]
        self.visited.add(doc['document_id'])
        return {'url': self.page.url, 'title': self.page.title(), 'document_id': doc['document_id'],
                'links': selected, 'total_links': len(links), 'query': query,
                'next_offset': offset+limit if offset+limit < len(links) else None,
                'text': self.page.locator('body').inner_text()[:12000],
                'text_truncated': len(self.page.locator('body').inner_text()) > 12000,
                'mode': 'static_retained_html_chromium_no_live_backend'}

    def open(self, url):
        key = canonical_url(url)
        if key not in self.allowed or key not in self.documents or self.documents[key]['media_type'] != 'text/html':
            raise ToolError('NOT_FOUND', 'This page is not a retained entrypoint or an observed link.')
        self.page.goto(key, wait_until='domcontentloaded', timeout=10000)
        self.current = key
        return self.observe()

    def target(self, ref):
        if self.current is None or not str(ref).isdigit():
            raise ToolError('NOT_FOUND', 'No such DOM link.')
        links = self._links()
        index = int(ref)-1
        if not 0 <= index < len(links):
            raise ToolError('NOT_FOUND', 'No such DOM link.')
        target = canonical_url(links[index]['url'])
        if target not in self.allowed or target not in self.documents:
            raise ToolError('NOT_FOUND', 'The target has not been observed or retained; no content is synthesized.')
        return index, target, self.documents[target]

    def follow(self, ref):
        index, target, doc = self.target(ref)
        if doc['media_type'] != 'text/html':
            raise ToolError('INVALID_ARGUMENTS', 'Use browser_download for a file link.')
        # Chromium performs the actual anchor click. target=_blank is directed
        # into this single tab; the destination and page bytes are unchanged.
        link = self.page.locator('a[href]').nth(index)
        link.evaluate("e => e.removeAttribute('target')")
        with self.page.expect_navigation(wait_until='domcontentloaded', timeout=10000):
            link.click(force=True, timeout=10000)
        self.current = target
        return self.observe()

    def download(self, ref, destination):
        index, target, doc = self.target(ref)
        if doc['media_type'] == 'text/html':
            raise ToolError('INVALID_ARGUMENTS', 'Use browser_follow for an HTML page.')
        link = self.page.locator('a[href]').nth(index)
        link.evaluate("e => e.removeAttribute('target')")
        with self.page.expect_download(timeout=10000) as pending:
            link.click(force=True, timeout=10000)
        download = pending.value
        destination = Path(destination)
        destination.parent.mkdir(parents=True, exist_ok=True)
        download.save_as(destination)
        raw = destination.read_bytes()
        if raw != self.original(doc):
            raise RuntimeError('Browser download differs from retained original')
        self.downloaded.add(doc['document_id'])
        return doc, raw
