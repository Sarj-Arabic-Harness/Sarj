"""Native DOM editing of retained forms; no submission or server simulation.

All fields/options come from Chromium's parsing of the entire original page.
The model chooses the form and fields. No task-specific mapping is imported.
"""
import json

from runtime.types import ToolError
from .browser_replay import BrowserReplay, canonical_url
from .workspace import digest


class FormBrowser(BrowserReplay):
    def __init__(self, *args, assets=(), **kwargs):
        self.assets = {canonical_url(a['url']): a for a in assets}
        super().__init__(*args, **kwargs)
        self.observed_controls = set()

    def _route(self, route):
        try:
            asset = self.assets.get(canonical_url(route.request.url))
        except ToolError:
            asset = None
        if asset is not None and route.request.method == 'GET' and route.request.resource_type == 'stylesheet':
            route.fulfill(status=200, content_type='text/css; charset=utf-8', body=self.original(asset))
        elif route.request.resource_type == 'document':
            # Retained CSS affects actual field visibility. Other external
            # resources, scripts, frames and all submissions remain blocked.
            try:
                doc = self.documents.get(canonical_url(route.request.url))
            except ToolError:
                doc = None
            if doc is not None and doc['media_type'] == 'text/html' and route.request.method == 'GET':
                route.fulfill(status=200, content_type='text/html; charset=utf-8', body=self.original(doc),
                    headers={'content-security-policy': "default-src 'none'; style-src 'unsafe-inline' https:; form-action 'none'; frame-src 'none'", 'cache-control': 'no-store'})
            else:
                super()._route(route)
        else:
            super()._route(route)

    def forms(self, *, register=True):
        if self.current is None:
            raise ToolError('NOT_FOUND', 'Open a retained page first.')
        forms = self.page.locator('form').evaluate_all("""forms => forms.map((f,i) => ({
            ref:String(i+1), id:f.id, name:f.getAttribute('name') || '',
            action:f.getAttribute('action') || '', method:f.method,
            controls:Array.from(f.elements).map((e,j) => ({
                ref:String(j+1), tag:e.tagName, name:e.name || '', type:e.type || '',
                label:Array.from(e.labels || []).map(l=>l.innerText).join(' ').trim(),
                nearby_text:(e.closest('td, .form-group, .mb-3') || e.parentElement).innerText.trim(),
                value:e.value || '', checked:!!e.checked, required:!!e.required,
                read_only:!!e.readOnly, disabled:!!e.disabled, max_length:e.maxLength ?? -1,
                visible:!!(e.getClientRects().length && getComputedStyle(e).visibility!=='hidden'),
                options:e.options ? Array.from(e.options).map(o=>({value:o.value,label:o.text,disabled:o.disabled})) : [],
                native_valid:!e.validity || e.validity.valid,
                native_validation_message:e.validationMessage || ''
            }))
        }))""")
        if register:
            for form in forms:
                for control in form['controls']:
                    self.observed_controls.add((self.current, form['ref'], control['ref']))
        return {'url': self.current, 'forms': forms,
                'mode': 'static_local_draft_no_scripts_or_submission'}

    def edit(self, form_ref, changes):
        # Validate the whole batch before touching the DOM. Failed native
        # operations restore every field, including radio-group side effects.
        observed = set(self.observed_controls)
        data = self.forms(register=False)
        forms = {f['ref']: f for f in data['forms']}
        if form_ref not in forms:
            raise ToolError('NOT_FOUND', 'No observed form has this reference.')
        form = forms[form_ref]
        controls = {c['ref']: c for c in form['controls']}
        seen = set()
        for change in changes:
            ref, value = change['control_ref'], change['value']
            if (self.current, form_ref, ref) not in observed or ref not in controls:
                raise ToolError('NOT_FOUND', 'Inspect the field before editing it.')
            c = controls[ref]
            if ref in seen or c['read_only'] or c['disabled'] or not c['visible']:
                raise ToolError('INVALID_ARGUMENTS', 'Duplicate or noneditable field.')
            seen.add(ref)
            if c['type'] in {'checkbox', 'radio'}:
                valid = type(value) is bool and (value or c['type'] != 'radio')
            elif c['type'] == 'select-one':
                valid = isinstance(value, str) and value in {o['value'] for o in c['options'] if not o['disabled']}
            elif c['type'] in {'text', 'email', 'tel', 'url', 'number', 'date', 'textarea', 'search'}:
                valid = isinstance(value, str) and (c['max_length'] < 0 or len(value) <= c['max_length'])
            else:
                valid = False
            if not valid:
                raise ToolError('INVALID_ARGUMENTS', 'Unsupported value or field; file, hidden, password and submit controls cannot be edited.')
        locator = self.page.locator('form').nth(int(form_ref)-1)
        before = locator.evaluate("f=>Array.from(f.elements).map(e=>({value:e.value,checked:e.checked}))")
        try:
            for change in changes:
                c = controls[change['control_ref']]
                handle = locator.evaluate_handle('(f,i)=>f.elements[i]', int(c['ref'])-1)
                element = handle.as_element()
                try:
                    if c['type'] in {'checkbox', 'radio'}:
                        element.set_checked(change['value'], timeout=2000)
                    elif c['type'] == 'select-one':
                        element.select_option(value=change['value'], timeout=2000)
                    else:
                        element.fill(change['value'], timeout=2000)
                    actual = element.evaluate("e=>({value:e.value,checked:e.checked})")
                    key = 'checked' if type(change['value']) is bool else 'value'
                    if actual[key] != change['value']:
                        raise ValueError('Native field normalized or rejected the literal value')
                finally:
                    handle.dispose()
        except Exception as exc:
            locator.evaluate("(f,values)=>Array.from(f.elements).forEach((e,i)=>{if(e.type!=='file')e.value=values[i].value; if('checked' in e)e.checked=values[i].checked})", before)
            raise ToolError('INVALID_ARGUMENTS', 'Native field edit failed; previous values restored.') from exc
        return self.forms()

    def export_form(self, form_ref):
        data = self.forms(register=False)
        form = next((f for f in data['forms'] if f['ref'] == form_ref), None)
        if form is None:
            raise ToolError('NOT_FOUND', 'Form does not exist.')
        doc = self.documents[canonical_url(self.current)]
        # Serialize live values into an inert copy; original retained bytes
        # remain separately hashed and unchanged. No live DOM is modified.
        styles = [self.original(a).decode('utf-8-sig') for a in self.assets.values()
                  if self.page.locator('link[rel=stylesheet]').evaluate_all('(xs,url)=>xs.some(x=>x.href===url)', a['url'])]
        html = self.page.evaluate("""styles => {
            const clone=document.documentElement.cloneNode(true);
            const actual=document.querySelectorAll('input,textarea,select');
            clone.querySelectorAll('input,textarea,select').forEach((e,i)=>{
                const a=actual[i];
                if(e.tagName==='TEXTAREA')e.textContent=a.value;
                else if(e.tagName==='SELECT')Array.from(e.options).forEach((o,j)=>o.toggleAttribute('selected',a.options[j].selected));
                else {e.setAttribute('value',a.value);e.toggleAttribute('checked',a.checked);}
            });
            clone.querySelectorAll('script,iframe,object,embed,base,link,meta[http-equiv]').forEach(e=>e.remove());
            clone.querySelectorAll('*').forEach(e=>Array.from(e.attributes).forEach(a=>{
                if(a.name.startsWith('on') || ['src','srcset','href','action','formaction'].includes(a.name))e.removeAttribute(a.name);
            }));
            const csp=document.createElement('meta');csp.setAttribute('http-equiv','Content-Security-Policy');
            csp.content="default-src 'none'; style-src 'unsafe-inline'; form-action 'none'; sandbox";
            clone.querySelector('head').prepend(csp);
            styles.forEach(css=>{const style=document.createElement('style');style.textContent=css;clone.querySelector('head').append(style);});
            const label=document.createElement('p');label.textContent='مسودة محلية ببيانات خيالية؛ لم تُرسل ولم تصدر عن الجهة الحكومية.';
            label.setAttribute('data-sarj-draft','true');clone.querySelector('body').prepend(label);
            return '<!DOCTYPE html>\\n'+clone.outerHTML;
        }""", styles).encode('utf-8')
        metadata = {'fictional': True, 'submitted': False, 'source_id': doc['document_id'],
                    'source_sha256': doc['original']['sha256'], 'url': self.current,
                    'html_sha256': digest(html), 'form': form,
                    'limitations': 'Static retained HTML; scripts, network, uploads, login and submission unavailable. Native HTML validity is not government acceptance.'}
        return html, (json.dumps(metadata, ensure_ascii=False, indent=2)+'\n').encode('utf-8')
