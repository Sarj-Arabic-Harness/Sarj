/* Exercise the actual offline app in a deliberately small DOM test double.
 * This is interaction/state validation, not a browser rendering or layout test.
 * It makes no network requests and never calls the benchmark or model APIs.
 */
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const root = path.resolve(__dirname, '..');

class Events {
  constructor() { this.listeners = new Map(); }
  addEventListener(type, fn) { if (!this.listeners.has(type)) this.listeners.set(type, []); this.listeners.get(type).push(fn); }
  async fire(type, extra = {}) {
    const event = { type, target: this, preventDefault() {}, stopPropagation() {}, ...extra };
    await Promise.all((this.listeners.get(type) || []).map(fn => fn(event)));
  }
}
class Element extends Events {
  constructor(tag) {
    super(); this.tagName = tag.toUpperCase(); this.children = []; this.parentNode = null;
    this.style = {}; this.dataset = {}; this.attributes = {}; this.className = ''; this.hidden = false;
    this.value = this.tagName === 'SELECT' ? 'all' : ''; this._text = '';
    this.classList = { toggle: (key, force) => {
      const parts = new Set(this.className.split(/\s+/).filter(Boolean));
      const on = force === undefined ? !parts.has(key) : force;
      if (on) parts.add(key); else parts.delete(key); this.className = [...parts].join(' '); return on;
    }, contains: key => this.className.split(/\s+/).includes(key) };
  }
  get textContent() { return this._text + this.children.map(x => x.textContent).join(''); }
  set textContent(value) { this.children = []; this._text = String(value); }
  set innerHTML(_) { throw new Error('Executable HTML insertion is forbidden'); }
  set outerHTML(_) { throw new Error('Executable HTML insertion is forbidden'); }
  appendChild(child) { child.parentNode = this; this.children.push(child); return child; }
  append(...children) { children.forEach(child => this.appendChild(typeof child === 'string' ? Object.assign(new Element('#text'), { textContent: child }) : child)); }
  replaceChildren(...children) { this.children.forEach(c => c.parentNode = null); this.children = []; this._text = ''; this.append(...children); }
  remove() { if (this.parentNode) this.parentNode.children = this.parentNode.children.filter(x => x !== this); this.parentNode = null; }
  setAttribute(key, value) { this.attributes[key] = String(value); if (key === 'class') this.className = String(value); }
  getAttribute(key) { return this.attributes[key] ?? null; }
  removeAttribute(key) { delete this.attributes[key]; }
  get options() { return descendants(this).filter(x => x.tagName === 'OPTION'); }
  getBoundingClientRect() { return { left: 0, top: 0, width: 900, height: 40, right: 900, bottom: 40 }; }
  closest(selector) { for (let e = this; e; e = e.parentNode) if (selector.startsWith('.') && e.classList.contains(selector.slice(1))) return e; return null; }
  click() { if (this.tagName === 'A') downloads.push({ href: this.href, download: this.download }); return this.fire('click'); }
  select() {}
  showModal() { this.setAttribute('open', ''); }
  close() { this.removeAttribute('open'); }
}
function descendants(element) { return element.children.flatMap(child => [child, ...descendants(child)]); }
const ids = new Map(), downloads = [], blobs = new Map(), loads = [], loadedPayloads = new Map(), delays = new Map(), failures = [];
const html = fs.readFileSync(path.join(root, 'index.html'), 'utf8');
for (const match of html.matchAll(/<([a-z][\w-]*)\b([^>]*\bid="([^"]+)"[^>]*)>/g)) {
  const element = new Element(match[1]); element.id = match[3]; element.hidden = /\bhidden\b/.test(match[2]);
  const cls = match[2].match(/class="([^"]*)"/); if (cls) element.className = cls[1]; ids.set(match[3], element);
}
const document = { head: new Element('head'), body: new Element('body'), createElement: tag => new Element(tag),
  getElementById: id => { assert(ids.has(id), 'Unknown app element: ' + id); return ids.get(id); }, execCommand: () => false };
document.body.append(...ids.values());
const storage = new Map(), location = { hash: '' }, window = new Events();
class AppURL extends URL {}
AppURL.createObjectURL = blob => { const id = 'blob:test-' + blobs.size; blobs.set(id, blob); return id; };
AppURL.revokeObjectURL = () => {};
const context = vm.createContext({ window, document, location, history: { replaceState: (_, __, hash) => { location.hash = hash; } },
  localStorage: { getItem: key => storage.get(key) ?? null, setItem: (key, value) => storage.set(key, value) },
  navigator: {}, URL: AppURL, URLSearchParams, Blob, setTimeout, clearTimeout, console });
document.head.appendChild = script => {
  assert.equal(script.tagName, 'SCRIPT');
  const local = decodeURIComponent(script.src);
  assert(local.startsWith('data/tasks/') && !local.split('/').includes('..'));
  loads.push(local);
  setTimeout(() => {
    try { vm.runInContext(fs.readFileSync(path.join(root, local), 'utf8'), context, { filename: local }); script.onload?.(); }
    catch (error) { failures.push(String(error)); script.onerror?.(); }
  }, delays.get(local) || 0);
  return script;
};
const tick = () => new Promise(resolve => setImmediate(resolve));
const el = id => document.getElementById(id);
async function change(id, value, event = 'change') { el(id).value = value; await el(id).fire(event); }
const state = () => window.SarjExplorer.getState();
const text = id => el(id).textContent;
const checks = [];
async function check(label, fn) { await fn(); checks.push(label); }

(async () => {
  vm.runInContext(fs.readFileSync(path.join(root, 'data/manifest.js'), 'utf8'), context);
  vm.runInContext(fs.readFileSync(path.join(root, 'app.js'), 'utf8'), context);
  const register = window.SarjData.registerTask;
  window.SarjData.registerTask = (key, payload) => { loadedPayloads.set(key, payload); register(key, payload); };
  await tick();
  const models = window.SARJ_MANIFEST.models;
  assert.equal(models.length, 2);
  await check('Two scorecards use a 100-task denominator', async () => {
    assert.equal(state().modelId, 'sol'); assert.equal(state().taskId, 'all');
    assert.deepEqual(JSON.parse(JSON.stringify(window.SarjExplorer.getComparison())).map(x => [x.id, x.total, x.strict, x.adjusted, x.overrides]),
      [['sol', 100, 83, 89, 8], ['luna', 100, 70, 76, 6]]);
    for (const value of ['83/100', '89/100', '70/100', '76/100']) assert(text('model-scorecards').includes(value));
    assert.equal(el('model-select').options.length, 2);
  });
  const tid = 'ISL-TA-017-ar';
  await check('Same task across models loads distinct evidence and cache keys', async () => {
    assert(await window.SarjExplorer.selectTask(tid));
    const sol = loadedPayloads.get('sol::' + tid); assert(sol);
    assert(await window.SarjExplorer.selectModel('luna'));
    const luna = loadedPayloads.get('luna::' + tid); assert(luna);
    assert.equal(state().taskId, tid); assert.notEqual(sol.traceId, luna.traceId);
    assert(state().loadedTasks.includes('sol::' + tid)); assert(state().loadedTasks.includes('luna::' + tid));
    assert.equal(state().spanCount, luna.spans.length);
    await el('open-final').click(); assert(text('task-evidence-body').includes(String(luna.finalResponse)));
    assert(location.hash.includes('model=luna') && location.hash.includes('task=' + tid));
    const before = loads.length; await window.SarjExplorer.selectModel('sol'); assert.equal(loads.length, before);
    await el('open-final').click(); assert(text('task-evidence-body').includes(String(sol.finalResponse)));
  });
  await check('Filters count strict failures and policy overrides independently', async () => {
    await window.SarjExplorer.selectModel('luna', 'all');
    await change('status-filter', 'fail'); assert.equal(text('selection-count'), '30 of 100 tasks match');
    await change('status-filter', 'override'); assert.equal(text('selection-count'), '6 of 100 tasks match');
    await change('domain-filter', 'healthcare'); assert.equal(text('selection-count'), '4 of 100 tasks match');
    await change('task-search', 'not-a-real-task-id', 'input'); assert.equal(text('selection-count'), '0 of 100 tasks match');
    assert(text('span-rows').includes('No operations match'));
    await change('task-search', '', 'input'); await change('domain-filter', 'all'); await change('status-filter', 'all');
    await window.SarjExplorer.selectModel('sol', 'all'); await change('status-filter', 'override'); assert.equal(text('selection-count'), '8 of 100 tasks match');
    await change('status-filter', 'all');
  });
  await check('Policy failure preserves the actual infrastructure cause and absent response', async () => {
    const blocked = 'SARJ-HC3-MAB-ADAPT-S6330912-535144-ar';
    await window.SarjExplorer.selectModel('luna', blocked); await el('open-evaluation').click();
    const view = text('task-evidence-body'); assert(view.includes('Counted as a model error for scoring'));
    assert(view.includes('proxy') || view.includes('Proxy')); assert(view.includes('Original evaluator output'));
    await el('open-final').click(); assert(text('task-evidence-body').includes('Not recorded in these logs.'));
  });
  await check('Strict failure and adjusted functional pass remain separate', async () => {
    await window.SarjExplorer.selectModel('luna', 'COM-TA-026-ar'); await el('open-evaluation').click();
    const view = text('task-evidence-body'); assert(view.includes('Strict: Failure')); assert(view.includes('Adjusted: Pass'));
    assert(view.includes('observe_updated'));
  });
  await check('Late task load cannot overwrite a newer model selection', async () => {
    const raceTask = models[0].tasks.find(t => !state().loadedTasks.includes('sol::' + t.task_id) && !state().loadedTasks.includes('luna::' + t.task_id)).task_id;
    const solTask = models[0].tasks.find(t => t.task_id === raceTask);
    delays.set(solTask.dataPath, 70);
    const slow = window.SarjExplorer.selectModel('sol', raceTask);
    const quick = window.SarjExplorer.selectModel('luna', raceTask);
    assert.equal(await quick, true); assert.equal(await slow, false);
    assert.equal(state().modelId, 'luna'); assert.equal(state().taskId, raceTask);
    assert.equal(state().spanCount, loadedPayloads.get('luna::' + raceTask).spans.length);
  });
  await check('Model and task hash navigation restores the correct evidence', async () => {
    location.hash = '#model=sol&task=' + encodeURIComponent(tid); await window.fire('hashchange');
    assert.equal(state().modelId, 'sol'); assert.equal(state().taskId, tid);
    assert.equal(JSON.parse(storage.get('sarj-results-view-v2')).model, 'sol');
  });
  await check('Waterfall navigation, filters, collapse and zoom remain usable', async () => {
    const payload = loadedPayloads.get('sol::' + tid);
    const modelSpan = payload.spans.find(s => s.service === 'sarj.model'); assert(modelSpan);
    assert(window.SarjExplorer.selectSpan(modelSpan.id)); assert.equal(state().selectedSpan, modelSpan.id);
    await el('direct-mode').click(); assert.equal(state().mode, 'direct');
    await el('collapse-all').click(); assert(state().visibleSpanCount < state().spanCount);
    await el('expand-all').click(); assert.equal(state().visibleSpanCount, state().spanCount);
    const range = state().zoom[1] - state().zoom[0]; await el('zoom-in').click(); assert(state().zoom[1]-state().zoom[0] < range);
    await el('fit-zoom').click(); await change('span-search', '__missing_span__', 'input'); assert.equal(state().visibleSpanCount, 0);
    await change('span-search', '', 'input'); assert.equal(state().visibleSpanCount, state().spanCount);
  });
  await check('Raw downloads point only to existing local evidence', async () => {
    await el('open-files').click();
    const links = descendants(el('task-evidence-body')).filter(x => x.tagName === 'A'); assert(links.length > 0);
    for (const link of links) { assert(link.href.startsWith('raw/')); assert(fs.existsSync(path.join(root, decodeURIComponent(link.href)))); }
  });
  await check('Model text remains inert and generated downloads contain the exact value', async () => {
    const payload = loadedPayloads.get('sol::' + tid), original = payload.finalResponse;
    const hostile = '<img src=x onerror="window.__ran=true"><script>window.__ran=true</script>نص عربي';
    payload.finalResponse = hostile;
    await el('open-final').click(); assert(text('task-evidence-body').includes(hostile)); assert.equal(window.__ran, undefined);
    assert(!descendants(el('task-evidence-body')).some(x => ['IMG','SCRIPT'].includes(x.tagName)));
    const download = descendants(el('task-evidence-body')).find(x => x.tagName === 'BUTTON' && x.textContent === 'Download'); assert(download);
    await download.click(); const last = downloads.at(-1); assert(last.href.startsWith('blob:test-'));
    assert.equal(await blobs.get(last.href).text(), hostile); payload.finalResponse = original;
  });
  assert.equal(el('error-message').hidden, true); assert.deepEqual(failures, []);
  const report = { passed: true, validation: 'Actual app logic in an offline DOM test double',
    browser_visual_validation: false, limitations: 'No browser layout, rendering, device width, or real browser event propagation was exercised.',
    checks, loaded_task_files: loads.length, no_network_requests: true };
  fs.writeFileSync(path.join(__dirname, 'comparison-ui-validation.json'), JSON.stringify(report, null, 2)+'\n');
  console.log(JSON.stringify(report, null, 2));
})().catch(error => { console.error(error); fs.writeFileSync(path.join(__dirname, 'comparison-ui-validation.json'), JSON.stringify({ passed: false, error: String(error), checks, browser_visual_validation: false }, null, 2)+'\n'); process.exitCode = 1; });
