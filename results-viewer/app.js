'use strict';

const glyphs = {
  overview: '<path d="M3 3v17h18"/><path d="M7 15v-4m5 4V6m5 9V9"/>',
  education:
      '<path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11.2v4.6c3.5 2.8 8.5 2.8 12 0v-4.6M22 9v6"/>',
  healthcare:
      '<path d="M20.3 5.7c-2-2-5.1-1.8-7 .3L12 7.5l-1.4-1.6c-1.9-2.1-5-2.3-7-.2-2.2 2.3-1.8 5.6.2 7.7L12 21l8.1-7.6c2.1-2.1 2.4-5.4.2-7.7Z"/><path d="M5.8 12h3l1.4-2.5 2.5 5 1.7-3h3"/>',
  islamic:
      '<path d="M3 20h18M5 20v-6h14v6M7 14v-1.2c0-2.5 2.8-3.9 5-6.4 2.2 2.5 5 3.9 5 6.4V14m-7 6v-2a2 2 0 0 1 4 0v2"/><path d="M12 6V4m0 0a2 2 0 0 0 2.4-.6 2 2 0 0 1-2-2.1A1.8 1.8 0 0 0 12 4Z"/>',
  commercial:
      '<path d="M4 10h16l-1.2-5H5.2zM5 13v7h14v-7M9 20v-5h4v5M3.5 10v1a2.1 2.1 0 0 0 4.2 0 2.2 2.2 0 0 0 4.3 0 2.2 2.2 0 0 0 4.3 0 2.1 2.1 0 0 0 4.2 0v-1"/>',
  government: '<path d="m3 8 9-5 9 5zM3 20h18M5 17h14M6.5 10.5V16m5.5-5.5V16m5.5-5.5V16"/>',
  activity: '<path d="M2 12h5l2.5-7 4.4 14 2.5-7H22"/>',
  list:
      '<path d="M9 6h12M9 12h12M9 18h12"/><path d="M4 6h.01M4 12h.01M4 18h.01" stroke-width="3"/>',
  search: '<circle cx="10.5" cy="10.5" r="6.8"/><path d="m16 16 4.5 4.5"/>',
  filter: '<path d="M3 6h18M6 12h12M9 18h6"/>',
  down: '<path d="m6 9 6 6 6-6"/>',
  up: '<path d="m6 15 6-6 6 6"/>',
  close: '<path d="m6 6 12 12M18 6 6 18"/>',
  check: '<path d="m4 12 5 5L20 6"/>',
  conversation: '<path d="M21 14a3 3 0 0 1-3 3H9l-5 4V6a3 3 0 0 1 3-3h11a3 3 0 0 1 3 3z"/>',
  user: '<circle cx="12" cy="8" r="3.3"/><path d="M5.5 20v-1a6.5 6.5 0 0 1 13 0v1"/>',
  assistant:
      '<path d="m12 3 1.8 5.3L19 10l-5.2 1.8L12 17l-1.7-5.2L5 10l5.3-1.7zM19 15l.8 2.3L22 18l-2.2.8L19 21l-.8-2.2L16 18l2.2-.7z"/>',
  tool: '<path d="m8 8-4 4 4 4m8-8 4 4-4 4m-3-11-2 14"/>',
  system: '<path d="M4 5h16v14H4zM7 9l3 3-3 3m5 0h4"/>',
  evaluation: '<path d="M8 4H5v16h14V4h-3M9 3h6v3H9z"/><path d="m8 13 2 2 5-6"/>',
  target:
      '<circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1"/>',
  info: '<circle cx="12" cy="12" r="9"/><path d="M12 11v5m0-9h.01" stroke-width="2"/>',
  excluded: '<circle cx="12" cy="12" r="9"/><path d="M6 18 18 6"/>',
  tag: '<path d="M4 4h7l9 9-7 7-9-9z"/><circle cx="8" cy="8" r="1"/>',
  lock:
      '<rect x="5" y="10" width="14" height="10" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
  file: '<path d="M5 3h9l5 5v13H5zM14 3v6h5M8 13h8m-8 4h8"/>',
  inspect: '<circle cx="10.5" cy="10.5" r="6.8"/><path d="m16 16 4.5 4.5m-13-8h6"/>'
};
const domainStyle = {
  education: ['#555788', '#eeedf8'],
  healthcare: ['#9b5157', '#f8e9e8'],
  islamic: ['#85662c', '#f6eedb'],
  commercial: ['#496a8b', '#e7eff6'],
  government: ['#467663', '#e6f0e9']
};
const modelColors = {
  sol: ['#619367', '#e8f0e4'],
  qwen4: ['#7566b1', '#efecf8'],
  claude: ['#b87855', '#f6ebe4'],
  qwen3: ['#8872af', '#f1ecf8'],
  jais: ['#67849f', '#e9eef4'],
  fanar: ['#b3934f', '#f5efdf'],
  k2: ['#6c7881', '#e9edf0']
};
const $ = (id) => document.getElementById(id);
const h = (tag, cls, value) => {
  const e = document.createElement(tag);
  if (cls)
    e.className = cls;
  if (value !== undefined && value !== null)
    e.textContent = String(value);
  return e
};
function append(el, ...children) {
  for (const child of children.flat())
    if (child !== null && child !== undefined)
      el.append(child);
  return el
}
function icon(key) {
  const svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg');
  svg.setAttribute('class', 'ico');
  svg.setAttribute('viewBox', '0 0 24 24');
  svg.setAttribute('aria-hidden', 'true');
  svg.innerHTML = glyphs[key] || glyphs.file;
  return svg
}
function decorateIcons() {
  for (const el of document.querySelectorAll('[data-i]'))
    el.replaceChildren(icon(el.dataset.i))
}
function button(cls, text, title, onClick) {
  const b = h('button', cls, text);
  b.type = 'button';
  if (title)
    b.setAttribute('aria-label', title);
  if (onClick)
    b.addEventListener('click', onClick);
  return b
}
function textblock(value, kind = 'record-text') {
  const p = h('div', kind, String(value));
  p.dir = 'auto';
  return p
}
function valueBlock(v) {
  if (v == null || v === '')
    return null;
  if (typeof v === 'string')
    return textblock(v);
  if (typeof v === 'object') {
    const pre = h('pre', 'record-value', JSON.stringify(v, null, 2));
    pre.dir = 'auto';
    return pre
  }
  return textblock(v)
}
function notes(title, txt) {
  return append(
      h('div', 'blank'), icon('info'), h('h3', '', title), txt ? h('p', '', txt) : null)
}
function notice(txt, i = 'info') {
  return append(h('div', 'notice'), icon(i), h('span', '', txt))
}
function heading(i, label) {
  return append(h('div', 'title-icon'), icon(i), h('h2', '', label))
}
const nf = new Intl.NumberFormat('en-US');
const fmt = v => typeof v === 'number' && Number.isFinite(v) ? nf.format(v) : v ?? '—';
const human = v =>
    String(v ?? '').replace(/[_-]+/g, ' ').replace(/(^\w)/, c => c.toUpperCase());
const termDisplay = {
  final: 'Final answer',
  completed: 'Final answer',
  final_answer: 'Final answer',
  agent_error: 'Agent error',
  budget_exhausted: 'Execution budget exhausted',
  infrastructure_error: 'Infrastructure interruption',
  error: 'Agent error'
};
const namedOutcome = {
  passed: 'Passed',
  failed: 'Failed',
  excluded_infrastructure: 'Excluded',
  pass: 'Pass',
  fail: 'Fail',
  pending_review: 'Pending review'
};
const validStates = new Set(['passed', 'failed', 'excluded_infrastructure', 'pass', 'fail']);
const badge = (s, custom) => {
  const b = h('span', 'badge ' + (validStates.has(s) ? s : 'neutral'));
  return append(
      b,
      icon(
          s === 'pass' || s === 'passed'      ? 'check' :
              s === 'fail' || s === 'failed'  ? 'close' :
              s === 'excluded_infrastructure' ? 'excluded' :
                                                'info'),
      custom ?? namedOutcome[s] ?? (human(s) || 'Unavailable'))
};
function chevron() {
  return append(h('span', 'disclose'), icon('down'))
}
function disclosure(cls, label, body) {
  const d = h('details', cls), sum = h('summary');
  append(sum, h('span', 'check-label', label), chevron());
  append(d, sum, append(h('div', 'details-body'), body));
  return d
}
function collapseText(parent, txt) {
  if (!txt)
    return;
  const long = typeof txt === 'string' && txt.length > 1450;
  const content = typeof txt === 'string' ?
      textblock(long ? txt.slice(0, 1150) + '…' : txt, 'prose') :
      valueBlock(txt);
  parent.append(content);
  if (long) {
    let open = false;
    const b = button('inline-btn chat-more', 'Show full message', null, () => {
      open = !open;
      content.textContent = open ? txt : txt.slice(0, 1150) + '…';
      b.textContent = open ? 'Show less' : 'Show full message';
      b.setAttribute('aria-expanded', String(open))
    });
    b.setAttribute('aria-expanded', 'false');
    parent.append(b)
  }
}
const state = {
  index: null,
  domain: null,
  task: null,
  model: null,
  detail: null,
  tab: 'overview',
  error: null
};
let taskLoad = 0;
const cache = new Map();
const cacheTask = (id, data) => {
  cache.delete(id);
  cache.set(id, data);
  if (cache.size > 10)
    cache.delete(cache.keys().next().value)
};
function activeTrial() {
  return state.detail?.trials?.[state.model.id] || null
}
function getHash() {
  return new URLSearchParams(location.hash.slice(1))
}
function writeHash(replace) {
  const qp = new URLSearchParams(
      {domain: state.domain.id, task: state.task.id, model: state.model.id});
  const hash = '#' + qp;
  if (location.hash !== hash)
    history[replace ? 'replaceState' : 'pushState'](null, '', hash)
}
async function fetchData(path) {
  const res = await fetch(path, {credentials: 'same-origin'});
  if (!res.ok)
    throw new Error('Request failed');
  return res.json()
}
function orderedDomains() {
  const order = ['education', 'healthcare', 'islamic', 'commercial', 'government'];
  return [...state.index.domains].sort((a, b) => order.indexOf(a.id) - order.indexOf(b.id))
}
function studyStats() {
  const s = $('study-stats');
  s.replaceChildren();
  for (const [v, label] of [
           [state.index.domains.reduce((n, d) => n + d.tasks.length, 0), 'Tasks'],
           [state.index.models.length, 'Models'], [state.index.totals.assigned, 'Trials']])
    s.append(append(h('div'), h('dt', '', label), h('dd', '', fmt(v))))
}
function renderNav() {
  const domains = $('domains');
  domains.replaceChildren();
  for (const d of orderedDomains()) {
    const b = button(
        'domain', null, d.name + ', ' + d.tasks.length + ' tasks',
        () => select(d.id, d.id === state.domain.id ? state.task.id : null, state.model.id));
    b.dataset.domain = d.id;
    b.setAttribute('aria-pressed', String(d.id === state.domain.id));
    const colors = domainStyle[d.id] || domainStyle.government;
    b.style.setProperty('--domain-ink', colors[0]);
    b.style.setProperty('--domain-wash', colors[1]);
    const sym = append(h('span', 'domain-symbol'), icon(d.id));
    append(
        b, sym,
        append(
            h('span'), h('span', 'domain-name', d.name),
            h('span', 'domain-count', d.tasks.length + ' tasks')));
    if (d.id === state.domain.id)
      append(b, append(h('span', 'domain-check'), icon('check')));
    domains.append(b)
  }
  const models = $('models');
  models.replaceChildren();
  for (const m of state.index.models) {
    const b = button(
        'model-chip', null, m.name, () => select(state.domain.id, state.task.id, m.id));
    b.dataset.model = m.id;
    b.setAttribute('aria-pressed', String(m.id === state.model.id));
    const colors = modelColors[m.id] || modelColors.k2;
    b.style.setProperty('--model-color', colors[0]);
    b.style.setProperty('--model-wash', colors[1]);
    append(b, h('span', 'model-sign'), m.name);
    models.append(b)
  }
}
function renderTasks(scroll = false) {
  const query = $('task-search').value.trim().toLocaleLowerCase(),
        outcome = $('task-outcome').value;
  const pool = state.domain.tasks,
        items = pool.filter(
            t => (outcome === 'all' || t.outcomes?.[state.model.id] === outcome) &&
                (!query || [
                   t.title, t.id, t.taskId, t.request, t.number
                 ].some(v => String(v ?? '').toLocaleLowerCase().includes(query))));
  const list = $('task-list');
  const prior = list.scrollTop;
  list.replaceChildren();
  $('task-count').textContent = pool.length;
  for (const t of items) {
    const b = button('task-row', null, null, () => {
      select(state.domain.id, t.id, state.model.id);
      if (window.matchMedia('(max-width:670px)').matches)
        setMobile($('tasks'), false)
    });
    b.dataset.task = t.id;
    b.setAttribute('aria-current', String(t.id === state.task.id));
    const st = t.outcomes?.[state.model.id];
    b.title = t.title + ' · ' + (namedOutcome[st] || 'Outcome unavailable');
    const copy = h('span', 'task-copy'), tt = h('span', 'task-title', t.title);
    tt.dir = 'auto';
    append(copy, tt);
    const dot = h('span', 'outcome-dot ' + (validStates.has(st) ? st : ''));
    dot.title = namedOutcome[st] || 'Outcome unavailable';
    append(
        b, h('span', 'task-number', String(t.number).padStart(2, '0')), copy, dot,
        h('span', 'sr', namedOutcome[st]));
    list.append(b)
  }
  if (!items.length)
    list.append(notes('No matching tasks', 'Try another search or outcome.'));
  $('list-summary').textContent = items.length === pool.length ?
      pool.length + ' tasks in ' + state.domain.name :
      items.length + ' of ' + pool.length + ' tasks';
  list.scrollTop = scroll ? 0 : prior;
}
function setMobile(panel, open) {
  panel.classList.toggle('mobile-open', open);
  const b = panel.querySelector('.mobile-toggle');
  if (b) {
    b.setAttribute('aria-expanded', String(open));
    b.replaceChildren(open ? 'Collapse' : 'Expand', icon(open ? 'up' : 'down'))
  }
}
function mobileToggle(panel) {
  const b = button(
      'mobile-toggle', null,
      'Expand or collapse ' + (panel.id === 'tasks' ? 'task list' : 'task telemetry'),
      () => setMobile(panel, !panel.classList.contains('mobile-open')));
  const open = panel.classList.contains('mobile-open');
  b.setAttribute('aria-expanded', String(open));
  return append(b, open ? 'Collapse' : 'Expand', icon(open ? 'up' : 'down'))
}
function restore() {
  const q = getHash();
  return select(q.get('domain'), q.get('task'), q.get('model'), true)
}
async function select(domainId, taskId, modelId, replace = false) {
  const domain = state.index.domains.find(d => d.id === domainId) || orderedDomains()[0];
  const task =
      domain.tasks.find(t => t.id === taskId || t.taskId === taskId) || domain.tasks[0];
  const model = state.index.models.find(m => m.id === modelId) || state.index.models[0];
  if (!task || !model)
    return;
  const domainChanged = state.domain?.id !== domain.id,
        taskChanged = state.task?.id !== task.id;
  const focused = document.activeElement, focusDomain = focused?.dataset?.domain,
        focusModel = focused?.dataset?.model;
  Object.assign(state, {domain, task, model, error: null});
  if (domainChanged) {
    $('task-search').value = '';
    $('task-outcome').value = 'all'
  }
  writeHash(replace);
  renderNav();
  renderTasks(domainChanged);
  if (focusDomain)
    Array.from($('domains').children).find(a => a.dataset.domain === focusDomain)?.focus({
      preventScroll: true
    });
  if (focusModel)
    Array.from($('models').children).find(a => a.dataset.model === focusModel)?.focus({
      preventScroll: true
    });
  if (taskChanged || !state.detail) {
    state.detail = cache.get(task.id) || null
  }
  if (focused?.dataset?.task && taskId === focused.dataset.task) {
    Array.from($('task-list').children).find(n => n.dataset.task === taskId)?.focus({
      preventScroll: true
    })
  }
  const serial = ++taskLoad;
  renderTrial();
  if (!state.detail) {
    try {
      const data = await fetchData(task.path);
      if (data.id !== task.id || !data.trials)
        throw new Error('Invalid task');
      cacheTask(task.id, data);
      if (serial !== taskLoad)
        return;
      state.detail = data
    } catch {
      if (serial !== taskLoad)
        return;
      state.error = 'The saved trial could not be loaded.'
    }
    renderTrial()
  }
  $('announcer').textContent = state.model.name + ' · ' + state.task.title + ', ' +
      (namedOutcome[activeTrial()?.outcome] || 'trial selected');
}
function rows(pairs) {
  const dl = h('dl');
  for (const [label, v] of pairs) {
    if (v !== null && v !== undefined && v !== '')
      dl.append(append(h('div', 'telemetry-row'), h('dt', '', label), h('dd', '', fmt(v))))
  }
  return dl
}
function duration(v) {
  if (typeof v !== 'number' || !Number.isFinite(v))
    return v ?? null;
  if (v < 60)
    return v.toFixed(v < 10 ? 1 : 0) + ' s';
  return Math.floor(v / 60) + ' min ' + Math.floor(v % 60) + ' s'
}
function money(v) {
  return typeof v === 'number' && Number.isFinite(v) ? '$' + v.toFixed(4) : null
}
function teleGroup(label, content) {
  return append(
      h('div', 'telemetry-group'), label ? h('h3', 'group-label', label) : null, content)
}
function telemetry(trial) {
  const el = $('telemetry'), body = h('div', 'telemetry-body'), m = trial?.metrics || {};
  const lead = append(
      h('div'), h('div', 'telemetry-key', 'Task outcome'),
      badge(trial?.outcome ?? state.task.outcomes?.[state.model.id]));
  const end = trial?.termination;
  if (end)
    append(
        lead, h('div', 'telemetry-key spacing', 'Run ending'),
        h('span', 'telemetry-value', termDisplay[end] ?? human(end)));
  append(
      body, teleGroup(null, lead),
      teleGroup('Execution', rows([
                  ['Agent steps', m.steps], ['Tool calls', m.toolCalls],
                  ['User turns', m.userTurns], ['Duration', duration(m.duration)],
                  ['Input tokens', m.inputTokens], ['Output tokens', m.outputTokens],
                  ['Recorded cost', money(m.cost)]
                ])));
  if (trial?.originalGrade) {
    append(
        body,
        teleGroup(
            'Original grading', h('span', 'telemetry-value', human(trial.originalGrade))))
  }
  const ids = h('div');
  append(
      ids, h('div', 'telemetry-key', 'Task ID'),
      h('span', 'telemetry-value mono', state.task.taskId || state.task.id));
  if (trial?.runId)
    append(
        ids, h('div', 'telemetry-key', 'Run ID'),
        h('span', 'telemetry-value trial-id mono', trial.runId));
  append(body, teleGroup('Identifiers', ids));
  el.replaceChildren(
      append(h('div', 'card-head'), heading('activity', 'Task telemetry'), mobileToggle(el)),
      body);
}
function msgKind(m) {
  return ({
           initial: 'Initial request',
           question: 'Question to user',
           user_reply: 'Simulated user turn',
           assistant_message: 'Message to user',
           environment_message: 'Environment message',
           final: 'Final answer',
           attempt: 'Recorded attempt',
           tool_call: 'Tool call',
           tool_result: 'Tool result'
         })[m.kind] ??
      human(m.kind)
}
function messageNode(m) {
  const role = ['user', 'assistant', 'system', 'tool'].includes(m.role) ? m.role : 'system',
        model = state.model.name;
  const el = h('div', 'chat-entry ' + role), right = h('div');
  el.dataset.kind = m.kind;
  const author = role === 'assistant' ? model :
      role === 'user' ? (m.kind === 'user_reply' ? 'Simulated user' : 'User') :
      role === 'tool' ? 'Tool' :
                        'Environment';
  const head = append(
      h('div', 'chat-author'), h('strong', '', author),
      h('span', m.kind === 'final' ? 'chat-mark' : 'chat-kind', msgKind(m)));
  const bubble = h('div', 'chat-bubble');
  if (m.text === '' && m.kind === 'final')
    append(bubble, h('span', 'chat-kind', 'The recorded final answer was empty.'));
  else if (m.text != null && m.text !== '')
    collapseText(bubble, m.text);
  else
    append(bubble, h('span', 'chat-kind', 'Message text unavailable.'));
  if (m.kind === 'attempt' && m.deliveryStatus)
    append(bubble, h('div', 'chat-kind', 'Delivery status · ' + human(m.deliveryStatus)));
  append(right, head, bubble);
  return append(el, append(h('span', 'avatar ' + role), icon(role)), right)
}
function isTool(m) {
  return m.role === 'tool' || m.kind === 'tool_call' || m.kind === 'tool_result'
}
function toolGroup(messages) {
  const names =
      [...new Set(messages.map(m => m.tool).filter(x => typeof x === 'string' && x.length))];
  const summary = h('summary');
  const label = messages.length === 1 ? msgKind(messages[0]) : 'Tool activity';
  append(
      summary, icon('tool'),
      h('span', 'check-label',
        label +
            (names.length ?
                 ' · ' + (names.length === 1 ? names[0] : names.length + ' tools') :
                 messages.length > 1 ? ' · ' + messages.length + ' events' :
                                       '')),
      chevron());
  const list = h('div', 'tool-events');
  for (const m of messages) {
    const v = m.text ?? m.tool ?? '';
    const e = append(h('div', 'tool-event'), h('strong', '', msgKind(m)));
    if (v !== '')
      append(e, valueBlock(v));
    list.append(e)
  }
  return append(h('details', 'tool-fold'), summary, list)
}
function conversation(trial) {
  const el = $('conversation'), head = h('div', 'conversation-head'),
        top = h('div', 'panel-top');
  const tag = append(
      h('span', 'task-ident'), icon('tag'),
      'Task ' + String(state.task.number).padStart(2, '0'));
  append(top, heading('conversation', 'Conversation'), tag);
  const title = h('h3', 'trial-heading', state.task.title);
  title.dir = 'auto';
  const titleRow = append(h('div', 'conversation-title-row'), title);
  append(head, top, titleRow);
  const stream = h('div', 'chat-stream');
  stream.setAttribute('tabindex', '0');
  stream.setAttribute('aria-label', 'Chronological conversation and tool events');
  if (!trial) {
    if (state.error) {
      append(
          stream, notes('Trial unavailable', state.error),
          button(
              'inline-btn', 'Retry', null,
              () => select(state.domain.id, state.task.id, state.model.id, true)))
    } else if (state.detail) {
      append(stream, notes('No saved trial', 'No model record is available for this task.'))
    } else {
      append(stream, notes('Loading trial', 'Reading the saved conversation…'))
    }
  } else {
    const msgs = Array.isArray(trial.messages) ? [...trial.messages] : [];
    if (!msgs.some(m => m.kind === 'initial') && trial.prompt != null && trial.prompt !== '')
      msgs.unshift({role: 'user', kind: 'initial', text: trial.prompt});
    if (!msgs.some(m => m.kind === 'final') &&
        (trial.finalAnswer !== null && trial.finalAnswer !== undefined))
      msgs.push({role: 'assistant', kind: 'final', text: trial.finalAnswer});
    if (trial.restricted)
      stream.append(notice(
          'Healthcare dialogue is withheld from the released record. Available tool and evaluation evidence appears below.',
          'lock'));
    else {
      if (trial.localEvidence && state.domain.id === 'healthcare')
        stream.append(notice(
            'This local clinical replay masks patient identifiers. Raw clinical tool payloads are withheld.',
            'lock'));
      if (trial.turnsAvailable === false && !trial.localEvidence)
        stream.append(notice(
            'Separate model-turn exports were unavailable. This replay uses the surviving recorded events.'));
      if (!msgs.length)
        append(
            stream,
            notes(
                'No dialogue available',
                trial.outcome === 'excluded_infrastructure' ?
                    'An infrastructure interruption ended this trial.' :
                    'The saved trial contains no visible conversation text.'));
      let group = [];
      const flush = () => {
        if (group.length)
          stream.append(toolGroup(group));
        group = []
      };
      for (const m of msgs) {
        if (isTool(m))
          group.push(m);
        else {
          flush();
          stream.append(messageNode(m))
        }
      }
      flush();
      const finalMessage = stream.querySelector('[data-kind="final"]');
      if (finalMessage && msgs.length > 2) {
        const atFinalMessage = () => stream.scrollTop > 0 && ( finalMessage.getBoundingClientRect().top <=
                  stream.getBoundingClientRect().top + 35 ||
              stream.scrollTop + stream.clientHeight >= stream.scrollHeight - 2);
        const jump = button('jump-button', null, 'Jump to final answer', () => {
          if (atFinalMessage()) {
            stream.scrollTop = 0;
          } else {
            stream.scrollTop += finalMessage.getBoundingClientRect().top -
                stream.getBoundingClientRect().top - 12;
          }
        });
        function syncJump() {
          const atEnd = atFinalMessage();
          jump.replaceChildren(
              icon(atEnd ? 'up' : 'down'), atEnd ? 'First request' : 'Final answer');
          jump.setAttribute(
              'aria-label', atEnd ? 'Jump to first request' : 'Jump to final answer');
          jump.hidden = stream.isConnected && stream.scrollHeight <= stream.clientHeight + 2;
        }
        stream.addEventListener('scroll', syncJump, {passive: true});
        stream.addEventListener('toggle', syncJump, true);
        titleRow.append(jump);
        syncJump();
        requestAnimationFrame(syncJump);
      }
      if (msgs.length && !msgs.some(m => m.kind === 'final') && trial.termination) {
        const stopped = trial.outcome === 'excluded_infrastructure' ?
            'An infrastructure interruption ended this run.' :
            /error|budget|limit/.test(String(trial.termination).toLowerCase()) ?
            'The run ended before a final answer.' :
            'No final answer text is available in the saved record.';
        stream.append(notice(stopped))
      }
    }
  }
  el.replaceChildren(head, stream);
  if (trial) {
    const context = h('div', 'details-body');
    let count = 0;
    for (const [key, v] of [
             ['Visible task context', trial.context],
             ['Policy', trial.policy ?? trial.instructions],
             ['Interaction protocol', trial.protocol]]) {
      if (v === null || v === undefined || v === '' || (Array.isArray(v) && !v.length))
        continue;
      append(context, append(h('div', 'context-group'), h('h4', '', key), valueBlock(v)));
      count++
    }
    if (count) {
      const d = disclosure(
          'info-details context-details', 'Instructions and visible task context', context);
      el.append(d)
    }
  }
}
function section(label, children) {
  return append(h('section', 'field-section'), h('h3', '', label), children)
}
function metric(v, desc) {
  return append(h('div', 'metric'), h('strong', '', fmt(v)), h('small', '', desc))
}
function fieldmeta(pairs) {
  const dl = h('dl', 'field-meta');
  for (const [k, v] of pairs) {
    if (v != null && v !== '')
      append(dl, h('dt', '', k), h('dd', '', String(v)))
  }
  return dl
}
function refs(ref) {
  if (!Array.isArray(ref) || !ref.length)
    return null;
  return h(
      'p', 'evidence',
      'Evidence · ' + ref.map(v => typeof v === 'string' ? v : JSON.stringify(v)).join(', '))
}
const judgeSources = {
  original_unflagged: 'Original GPT-5.4 mini verdict',
  ai_assisted_review: 'AI-assisted review',
  original: 'Original GPT-5.4 mini verdict',
  original_judge: 'Original GPT-5.4 mini verdict',
  review_confirmed: 'AI-assisted review confirmed the verdict',
  review_corrected: 'AI-assisted review corrected the verdict',
  review_resolved_abstention: 'AI-assisted review resolved an abstention',
  review_supplied_missing_verdict: 'AI-assisted review supplied a missing verdict',
  supplemental_review: 'Supplemental AI-assisted review',
  ai_assisted_adjudication: 'AI-assisted adjudication'
};
const sourceName = v => judgeSources[v] || human(v);
function brief(value) {
  return typeof value === 'string' ? value : value == null ? '' : JSON.stringify(value)
}
function checkNode(item, judge = false) {
  const d = h('details', 'check-card'), sum = h('summary');
  append(
      sum, badge(item.status), h('span', 'check-label', brief(item.rule) || item.id),
      chevron());
  d.append(sum);
  const body = append(
      h('div', 'details-body'), fieldmeta([
        ['Criterion', item.id], ['Method', item.method ? human(item.method) : null],
        ['Source', item.source ? sourceName(item.source) : null],
        [
          'Original judge verdict',
          judge && item.originalStatus ? human(item.originalStatus) : null
        ]
      ]),
      refs(item.evidence));
  d.append(body);
  return d;
}
function evalOverview(trial) {
  const wrap = h('div'), m = trial.metrics || {}, checks = trial.checks || [];
  if (trial.outcome === 'excluded_infrastructure')
    wrap.append(notice(
        'Infrastructure interruption. This trial is excluded from task success rates.'));
  else if (
      trial.outcome === 'failed' && trial.termination &&
      /error|budget|limit/.test(trial.termination))
    wrap.append(notice(
        'The run ended early. A requirement may have been missed because the agent never reached that step.'));
  append(
      wrap,
      append(
          h('div', 'metric-line'), metric(m.requiredPassed, 'Required checks passed'),
          metric(m.requiredFailed, 'Required checks failed'),
          metric(m.toolCalls, 'Recorded tool calls')));
  if (trial.failureReasons?.length) {
    const list = h('ul', 'reason-list');
    for (const r of trial.failureReasons)
      append(list, h('li', '', brief(r)));
    wrap.append(section('Why the trial failed', list))
  }
  if (checks.length) {
    const cl = h('div', 'check-list');
    for (const ch of checks)
      cl.append(checkNode(ch));
    wrap.append(section('Rubric checks', cl))
  } else
    wrap.append(section(
        'Rubric checks',
        h('p', '',
          trial.outcome === 'excluded_infrastructure' ?
              'No strict score was assigned.' :
              'No individual check records are available.')));
  if (trial.quality?.length) {
    const grid = h('div', 'quality-grid');
    for (const q of trial.quality) {
      const box = metric(q.score == null ? '—' : q.score + ' / 2', human(q.id));
      if (q.source)
        box.append(h('div', 'source', sourceName(q.source)));
      grid.append(box)
    }
    wrap.append(section('Communication scores', grid))
  }
  return wrap;
}
function expected(trial) {
  const wrap = h('div');
  if (trial.groundTruth !== null && trial.groundTruth !== undefined)
    wrap.append(section('Ground truth', valueBlock(trial.groundTruth)));
  if (trial.responseChecklist !== null && trial.responseChecklist !== undefined)
    wrap.append(section('Expected response', valueBlock(trial.responseChecklist)));
  const ex = trial.expectations || [];
  if (ex.length) {
    const ls = h('div');
    for (const item of ex) {
      const box = h('div', 'expectation');
      if (item.id)
        box.append(h('span', 'reference', item.id));
      if (item.rule)
        append(box, h('span', '', brief(item.rule)));
      if (item.expected !== null && item.expected !== undefined)
        append(box, valueBlock(item.expected));
      ls.append(box)
    }
    wrap.append(section('Expected behavior', ls))
  }
  if (trial.groundTruth === null || trial.groundTruth === undefined)
    wrap.append(notice(
        trial.restricted ?
            'The clinical reference answer is withheld from this release.' :
            'A separate reference answer is unavailable in this record. Use the task requirements where available.'));
  return wrap;
}
function toolPanel(trial) {
  const wrap = h('div'), items = trial.tools || [], m = trial.metrics || {};
  wrap.append(append(
      h('div', 'metric-line'), metric(m.toolCalls, 'Recorded calls'),
      metric(m.validCalls, 'Schema-valid calls'), metric(m.toolErrors, 'Tool errors')));
  if (!items.length) {
    wrap.append(notes(
        'No tool calls to display',
        m.toolCalls === 0 ? 'The saved trial recorded zero tool calls.' :
                            'Individual tool dispatches are unavailable for this trial.'));
    return wrap
  }
  const ls = h('div', 'tool-cards');
  items.forEach((tool, i) => {
    const d = h('details', 'tool-card'), sum = h('summary'),
          status = tool.status === 'normal' ? 'Normal return' :
        tool.status === 'error'             ? 'Tool error' :
                                              human(tool.status) || 'Unknown';
    append(
        sum, h('span', 'tools-index', String(i + 1).padStart(2, '0')),
        append(h('span', 'tool-name'), icon('tool'), tool.name || 'Tool call'),
        badge(
            tool.status === 'normal'    ? 'pass' :
                tool.status === 'error' ? 'fail' :
                                          'unknown',
            status),
        chevron());
    const body = h('div', 'details-body');
    let filled = false;
    for (const [key, v] of [['Arguments', tool.arguments], ['Result', tool.result]]) {
      if (v !== null && v !== undefined) {
        append(body, section(key, valueBlock(v)));
        filled = true
      }
    }
    if (!filled)
      body.append(
          h('p', 'tools-empty',
            trial.restricted ? 'Clinical tool arguments and results are withheld.' :
                               'The payload is unavailable in this record.'));
    append(d, sum, body);
    ls.append(d)
  });
  wrap.append(ls);
  return wrap;
}
function judgePanel(trial) {
  const wrap = h('div'), j = trial.judge;
  if (!j)
    return notes(
        'No semantic judgment',
        trial.outcome === 'excluded_infrastructure' ?
            'This trial was excluded from evaluation.' :
            'No LLM-as-a-judge result is available for this trial.');
  append(
      wrap,
      append(
          h('div', 'judge-head'), append(h('span', 'avatar assistant'), icon('assistant')),
          h('strong', 'judge-name',
            j.model === 'openai/gpt-5.4-mini' ? 'GPT-5.4 mini' :
                                                j.model || 'Semantic judge')),
      fieldmeta([
        [
          'Original response',
          ({
            provisional: 'Provisional response saved',
            invalid_for_human_review: 'Rejected twice',
            timeout_unconfirmed: 'Timed out · submission unconfirmed'
          })[j.originalStatus] ||
              human(j.originalStatus) || 'Unavailable'
        ],
        [
          'Human validation',
          j.humanValidated === true      ? 'Validated' :
              j.humanValidated === false ? 'Pending' :
                                           'Unrecorded'
        ]
      ]));
  if (j.originalStatus === 'invalid_for_human_review' ||
      j.originalStatus === 'timeout_unconfirmed')
    wrap.append(
        notice('AI-assisted review supplied the missing decisions from the saved evidence.'));
  if (j.quality?.length) {
    const q = h('div', 'quality-grid');
    for (const item of j.quality) {
      const ss = item.score == null ? '—' : item.score + ' / 2',
            box = metric(ss, human(item.id));
      if (item.source)
        box.append(h('div', 'source', sourceName(item.source)));
      if (item.originalScore != null)
        box.append(h('div', 'source', 'Original score · ' + item.originalScore));
      q.append(box)
    }
    wrap.append(section('Communication ratings', q))
  }
  if (j.checks?.length) {
    const list = h('div', 'check-list');
    for (const item of j.checks) {
      const rule = trial.checks?.find(check => check.id === item.id)?.rule;
      list.append(checkNode({...item, rule}, true))
    }
    wrap.append(section('Semantic decisions', list))
  }
  return wrap;
}
const tabList = [
  ['overview', 'Overview', 'evaluation'], ['expected', 'Expected behavior', 'target'],
  ['tools', 'Tools', 'tool'], ['judge', 'LLM judge', 'assistant']
];
function evaluation(trial) {
  const el = $('evaluation'),
        top = append(
            h('div', 'panel-top'), heading('evaluation', 'Evaluation'),
            trial ? badge(trial.outcome) : null);
  el.replaceChildren(top);
  if (!trial) {
    el.append(h(
        'p', 'blank', state.error || 'Select an available trial to inspect its evaluation.'));
    return
  }
  const tabs = h('div', 'tabs');
  tabs.setAttribute('role', 'tablist');
  tabs.setAttribute('aria-label', 'Evaluation views');
  function choose(id, focus = false) {
    state.tab = id;
    evaluation(trial);
    if (focus)
      $('tab-' + id)?.focus({preventScroll: true})
  }
  tabList.forEach(([id, label, i], order) => {
    const b = button('tab', null, null, () => choose(id, true));
    b.id = 'tab-' + id;
    b.setAttribute('role', 'tab');
    b.setAttribute('aria-controls', 'eval-content');
    b.setAttribute('aria-selected', String(state.tab === id));
    b.tabIndex = state.tab === id ? 0 : -1;
    append(b, icon(i), label);
    b.addEventListener('keydown', ev => {
      const next = ev.key === 'ArrowRight' ? (order + 1) % 4 :
          ev.key === 'ArrowLeft'           ? (order + 3) % 4 :
          ev.key === 'Home'                ? 0 :
          ev.key === 'End'                 ? 3 :
                                             null;
      if (next != null) {
        ev.preventDefault();
        choose(tabList[next][0], true)
      }
    });
    tabs.append(b)
  });
  const body = h('div', 'eval-content');
  body.id = 'eval-content';
  body.setAttribute('role', 'tabpanel');
  body.setAttribute('aria-labelledby', 'tab-' + state.tab);
  body.tabIndex = 0;
  body.append(
      ({overview: evalOverview, expected, tools: toolPanel, judge: judgePanel})[state.tab](
          trial));
  append(el, tabs, body);
}
function renderTrial() {
  const tr = activeTrial();
  telemetry(tr);
  conversation(tr);
  evaluation(tr)
}
function overview() {
  const body = $('overview-body'), idx = state.index;
  body.replaceChildren();
  if (!idx)
    return;
  const totals = idx.totals;
  const table = h('table', 'overview-table'), thead = h('thead'), tr = h('tr');
  for (const s of ['Model', 'Passed', 'Eligible', 'Success'])
    tr.append(h('th', '', s));
  thead.append(tr);
  table.append(thead);
  const tbody = h('tbody');
  for (const model of idx.models) {
    let p = 0, f = 0;
    for (const d of idx.domains)
      for (const t of d.tasks) {
        const result = t.outcomes?.[model.id];
        p += Number(result === 'passed');
        f += Number(result === 'failed')
      }
    const row = h('tr');
    for (const v
             of [model.name, fmt(p), fmt(p + f),
                 p + f ? (p / (p + f) * 100).toFixed(1) + '%' : '—'])
      row.append(h('td', '', v));
    tbody.append(row)
  }
  table.append(tbody);
  append(
      body,
      h('p', '',
        fmt(totals.assigned) + ' assignments across five domains. ' + fmt(totals.excluded) +
            ' infrastructure interruptions were excluded from strict task success.'),
      table,
      h('p', '',
        'A trial passes when the agent reaches a final answer and satisfies every required check.'));
  const links = h('p', 'overview-links');
  for (
      const [label, url] of [
          [
            'Evaluation code',
            'https://github.com/Sarj-Arabic-Harness/Sarj/blob/de7d2f92cc97f7b3a26d2a401d104860b950bc32/docs/SEVEN_MODEL_EVALUATION.md'
          ],
          [
            'Saved results',
            'https://github.com/Sarj-Arabic-Harness/Sarj/tree/de7d2f92cc97f7b3a26d2a401d104860b950bc32/runs/offline-eval-combined-all-trials-20261126/reports'
          ]]) {
    const a = h('a', '', label);
    a.href = url;
    a.target = '_blank';
    a.rel = 'noopener noreferrer';
    links.append(a)
  }
  body.append(links);
}
async function init() {
  try {
    state.index = await fetchData('data/index.json');
    if (!state.index.models?.length || !state.index.domains?.length || !state.index.totals)
      throw new Error('Invalid index');
    studyStats();
    $('global-state').hidden = true;
    $('workspace').hidden = false;
    await restore()
  } catch {
    const s = $('global-state');
    s.hidden = false;
    $('workspace').hidden = true;
    s.replaceChildren(
        'The study index could not be loaded.', button('inline-btn', 'Try again', null, init))
  }
}
decorateIcons();
$('tasks').querySelector('.task-list-head').append(mobileToggle($('tasks')));
$('task-search').addEventListener('input', () => renderTasks(true));
$('task-outcome').addEventListener('change', () => renderTasks(true));
$('overview-open').addEventListener('click', () => {
  overview();
  $('overview').showModal()
});
$('overview-close').addEventListener('click', () => $('overview').close());
$('overview').addEventListener('click', e => {
  if (e.target === $('overview')) {
    const r = $('overview').getBoundingClientRect();
    if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top ||
        e.clientY > r.bottom)
      $('overview').close()
  }
});
window.addEventListener('popstate', () => {
  if (state.index)
    restore()
});
document.addEventListener('keydown', ev => {
  if (ev.key === '/' && !ev.ctrlKey && !ev.altKey && !ev.metaKey &&
      !['INPUT', 'TEXTAREA', 'SELECT'].includes(document.activeElement.tagName) &&
      !$('overview').open) {
    ev.preventDefault();
    if (window.matchMedia('(max-width:670px)').matches)
      setMobile($('tasks'), true);
    $('task-search').focus()
  }
});
init();
