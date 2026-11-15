(function () {
  'use strict';

  const $ = (id) => document.getElementById(id);
  const node = (tag, cls, text) => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined && text !== null) n.textContent = String(text);
    return n;
  };
  const button = (text, cls, action, label) => {
    const n = node('button', cls, text); n.type = 'button';
    if (label) n.setAttribute('aria-label', label);
    n.addEventListener('click', action); return n;
  };
  const number = (x) => Number.isFinite(Number(x)) ? Number(x) : 0;
  const integer = (x) => number(x).toLocaleString('en-US');
  const pretty = (x) => typeof x === 'string' ? x : JSON.stringify(x, null, 2);
  const duration = (x) => {
    const ms = Math.max(0, number(x));
    if (ms === 0) return '0 ms';
    if (ms < 1) return (ms * 1000).toLocaleString('en-US', { maximumFractionDigits: 1 }) + ' µs';
    if (ms < 1000) return ms.toLocaleString('en-US', { maximumFractionDigits: ms < 10 ? 2 : 1 }) + ' ms';
    if (ms < 60000) return (ms / 1000).toLocaleString('en-US', { maximumFractionDigits: 2 }) + ' s';
    return (ms / 60000).toLocaleString('en-US', { maximumFractionDigits: 2 }) + ' min';
  };
  const titleCase = (s) => String(s || '').replace(/_/g, ' ').replace(/^./, (c) => c.toUpperCase());
  const catalog = window.SARJ_MANIFEST;
  const models = catalog && Array.isArray(catalog.models) ? catalog.models : catalog ? [{ id: 'sol', label: 'Sol', ...catalog }] : [];
  let manifest = models[0];
  const cache = new Map();
  const pending = new Map();
  let requestNumber = 0;
  const state = {
    taskId: 'all', payload: null, spans: [], byId: new Map(), children: new Map(),
    selectedSpan: null, collapsed: new Set(), mode: 'total', query: '', service: 'all',
    sort: 'time', descending: false, zoomStart: 0, zoomEnd: 1, extent: 1,
    detailTab: 'overview', taskPanel: null, visibleCount: 0,
    taskQuery: '', domain: 'all', status: 'all', modelId: manifest && manifest.id
  };

  window.SarjData = window.SarjData || {};
  window.SarjData.registerTask = function (id, payload) {
    cache.set(id, payload);
    if (pending.has(id)) { pending.get(id).resolve(payload); pending.delete(id); }
  };

  function showError(message) { $('error-message').textContent = message; $('error-message').hidden = false; }
  function hideError() { $('error-message').hidden = true; }
  function safeLocalPath(path, prefix) {
    if (typeof path !== 'string' || !path.startsWith(prefix) || /[\\\u0000-\u001f]/.test(path)) return null;
    if (path.split('/').some((p) => p === '..' || p === '.')) return null;
    return path.split('/').map(encodeURIComponent).join('/');
  }
  function loadTask(summary) {
    const id = summary.task_key || summary.task_id;
    if (cache.has(id)) return Promise.resolve(cache.get(id));
    if (pending.has(id)) return pending.get(id).promise;
    const path = safeLocalPath(summary.dataPath, 'data/tasks/');
    if (!path) return Promise.reject(new Error('This task has no valid local data file.'));
    let resolve, reject;
    const promise = new Promise((yes, no) => { resolve = yes; reject = no; });
    pending.set(id, { promise, resolve, reject });
    const script = document.createElement('script');
    script.src = path;
    script.onerror = () => { pending.delete(id); reject(new Error('Could not load ' + summary.dataPath + '. Keep the data folder beside index.html.')); script.remove(); };
    script.onload = () => {
      if (!cache.has(id)) { pending.delete(id); reject(new Error('The task file loaded but did not register its data.')); }
      script.remove();
    };
    document.head.appendChild(script);
    return promise;
  }

  function evaluationLabel(value) {
    if (value === 'pass') return 'Pass';
    if (value === 'fail') return 'Failure';
    if (value === 'pending_review') return 'Awaiting review';
    if (value === 'scored') return 'Recorded failure';
    if (value === 'unscored') return 'Unscored error';
    return titleCase(value || 'Not recorded');
  }
  function evaluationClass(value) {
    return value === 'pass' ? 'passed' : value === 'fail' || value === 'scored' ? 'failed' : value === 'pending_review' ? 'pending' : value === 'unscored' ? 'unscored' : 'all';
  }
  function scoreSummary(tasks) {
    return { total: tasks.length,
      strict: tasks.filter((task) => task.scoring ? task.scoring.strict_pass === true : task.evaluation_status === 'pass').length,
      adjusted: tasks.filter((task) => task.scoring ? task.scoring.adjusted_pass === true : task.evaluation_status === 'pass').length,
      overrides: tasks.filter((task) => task.scoring && task.scoring.override).length };
  }
  function scoreText(passed, total) {
    return integer(passed) + '/' + integer(total) + ' · ' + (total ? (passed / total * 100).toLocaleString('en-US', { maximumFractionDigits: 1 }) : '0') + '%';
  }
  function renderComparison() {
    const cards = $('model-scorecards'); cards.replaceChildren();
    for (const model of models) {
      const score = scoreSummary(model.tasks), card = node('article', 'model-scorecard' + (model.id === state.modelId ? ' current' : ''));
      card.dataset.modelId = model.id;
      const heading = node('div', 'model-card-heading'); heading.appendChild(node('h3', '', model.label || titleCase(model.id)));
      const choose = button(model.id === state.modelId ? 'Viewing traces' : 'Explore traces →', 'button quiet', () => selectModel(model.id));
      choose.setAttribute('aria-pressed', String(model.id === state.modelId)); heading.appendChild(choose); card.appendChild(heading);
      const scores = node('div', 'model-scores');
      for (const [label, count, kind] of [['Strict', score.strict, 'strict'], ['Adjusted functional', score.adjusted, 'adjusted']]) {
        const value = node('div', 'model-score ' + kind); value.append(node('span', '', label), node('strong', '', scoreText(count, score.total))); scores.appendChild(value);
      }
      card.appendChild(scores);
      card.appendChild(node('p', 'model-card-note', integer(score.total - score.strict) + ' strict failures · ' + integer(score.overrides) + ' originally unresolved, counted as failures'));
      cards.appendChild(card);
    }
    const table = node('table', 'comparison-table'), head = node('thead'), header = node('tr');
    const domainHead = node('th', '', 'Domain'); domainHead.scope = 'col'; header.appendChild(domainHead);
    for (const model of models) for (const label of ['strict', 'adjusted']) { const th = node('th', '', (model.label || titleCase(model.id)) + ' · ' + label); th.scope = 'col'; header.appendChild(th); }
    head.appendChild(header); table.appendChild(head);
    const body = node('tbody');
    const domains = [...new Set(models.flatMap((model) => model.tasks.map((task) => task.domain)))].sort();
    for (const domain of domains) {
      const row = node('tr'), label = node('th', '', titleCase(domain)); label.scope = 'row'; row.appendChild(label);
      for (const model of models) { const score = scoreSummary(model.tasks.filter((task) => task.domain === domain)); row.append(node('td', '', scoreText(score.strict, score.total)), node('td', '', scoreText(score.adjusted, score.total))); }
      body.appendChild(row);
    }
    table.appendChild(body); $('domain-comparison').replaceChildren(table);
  }
  function refreshModelUi() {
    $('model-select').value = state.modelId;
    $('run-subtitle').textContent = (manifest.label || titleCase(manifest.id)) + ' · ' + manifest.meta.model + ' · ' + manifest.tasks.length + ' reviewed tasks';
    const domains = $('domain-filter'); domains.replaceChildren();
    const all = node('option', '', 'All domains'); all.value = 'all'; domains.appendChild(all);
    [...new Set(manifest.tasks.map((task) => task.domain))].sort().forEach((domain) => { const option = node('option', '', titleCase(domain)); option.value = domain; domains.appendChild(option); });
    if (![...domains.options].some((option) => option.value === state.domain)) state.domain = 'all';
    domains.value = state.domain;
    renderComparison();
  }
  async function selectModel(id, taskId, spanId) {
    const next = models.find((model) => model.id === id);
    if (!next) { showError('This model is not part of the saved comparison.'); return false; }
    const wanted = taskId === undefined ? state.taskId : taskId;
    const selected = wanted === 'all' || next.tasks.some((task) => task.task_id === wanted) ? wanted : 'all';
    if (state.modelId !== id) {
      ++requestNumber; manifest = next; state.modelId = id;
      state.taskId = 'all'; state.payload = { overview: true }; state.selectedSpan = null; state.taskPanel = null;
      configureSpans(overviewSpans(manifest.tasks.filter(matchesTask)), true);
      refreshModelUi(); updateSummary(); renderTaskEvidence();
    }
    return selectTask(selected, spanId);
  }
  function operationType(span) {
    const service = String(span.service || '');
    const type = service.split('.').pop();
    return ['agent', 'model', 'tool', 'user', 'evaluation', 'action', 'task'].includes(type) ? type : 'action';
  }
  function matchesTask(task) {
    const text = [task.task_id, task.domain, task.reason, task.reason_code, task.scoring && task.scoring.root_cause, task.scoring && task.scoring.reason].join(' ').toLowerCase();
    return (state.domain === 'all' || task.domain === state.domain) &&
      (state.status === 'all' || state.status === 'override' && task.scoring && task.scoring.override || task.evaluation_status === state.status) && text.includes(state.taskQuery);
  }
  function updateTaskOptions() {
    const select = $('task-select'); select.replaceChildren();
    const all = node('option', '', 'Entire run · ' + (manifest.label || titleCase(manifest.id)) + ' · ' + manifest.tasks.length + ' tasks'); all.value = 'all'; select.appendChild(all);
    const matched = manifest.tasks.filter(matchesTask);
    const groups = new Map();
    for (const task of matched) {
      if (!groups.has(task.domain)) { const group = node('optgroup'); group.label = titleCase(task.domain); groups.set(task.domain, group); select.appendChild(group); }
      const option = node('option', '', task.task_id + ' · ' + duration(task.durationMs) + ' · ' + evaluationLabel(task.evaluation_status));
      option.value = task.task_id; groups.get(task.domain).appendChild(option);
    }
    if (state.taskId !== 'all' && !matched.some((t) => t.task_id === state.taskId)) {
      const option = node('option', '', state.taskId + ' · current trace, outside filters'); option.value = state.taskId; select.appendChild(option);
    }
    select.value = state.taskId;
    $('selection-count').textContent = matched.length + ' of ' + manifest.tasks.length + ' tasks match';
    if (state.taskId === 'all' && state.payload) configureSpans(overviewSpans(matched), false);
  }
  function overviewSpans(tasks) {
    return tasks.map((task) => ({
      id: task.task_id, parentId: null, name: task.task_id, service: 'sarj.task',
      startMs: task.startMs, durationMs: task.durationMs, status: task.status, task: task,
      attributes: { domain: task.domain, evaluationStatus: task.evaluation_status,
        termination: task.termination, reason: task.reason_code || task.reason, sourceSpanStatus: task.sourceSpanStatus ?? 'Not recorded' }
    }));
  }
  function configureSpans(spans, reset) {
    state.spans = spans;
    state.byId = new Map(spans.map((s) => [s.id, s]));
    state.children = new Map();
    for (const span of spans) {
      const parent = state.byId.has(span.parentId) ? span.parentId : null;
      if (!state.children.has(parent)) state.children.set(parent, []);
      state.children.get(parent).push(span);
    }
    state.extent = state.taskId === 'all' ? number(manifest.meta.elapsedMs) : Math.max(...spans.map((s) => number(s.startMs) + number(s.durationMs)), 1);
    if (reset) { state.zoomStart = 0; state.zoomEnd = state.extent; state.collapsed.clear(); }
    if (!state.byId.has(state.selectedSpan)) state.selectedSpan = null;
    const select = $('service-filter'); select.replaceChildren();
    const all = node('option', '', 'All operations'); all.value = 'all'; select.appendChild(all);
    [...new Set(spans.map((s) => s.service))].sort().forEach((service) => {
      const option = node('option', '', service); option.value = service; select.appendChild(option);
    });
    if (![...select.options].some((o) => o.value === state.service)) state.service = 'all';
    select.value = state.service;
    renderWaterfall();
  }
  async function selectTask(id, spanId) {
    const ticket = ++requestNumber;
    hideError();
    const summary = manifest.tasks.find((task) => task.task_id === id);
    if (id !== 'all' && !summary) { showError('This task is not part of the saved run.'); return false; }
    $('load-message').hidden = id === 'all';
    $('load-message').textContent = 'Loading saved evidence for ' + id + '…';
    try {
      const payload = id === 'all' ? { overview: true } : await loadTask(summary);
      if (ticket !== requestNumber) return false;
      state.taskId = id; state.payload = payload; state.selectedSpan = null; state.detailTab = 'overview'; state.taskPanel = null;
      state.query = ''; state.service = 'all'; $('span-search').value = '';
      configureSpans(id === 'all' ? overviewSpans(manifest.tasks.filter(matchesTask)) : payload.spans || [], true);
      const root = state.spans.find((s) => !state.byId.has(s.parentId));
      if (spanId && state.byId.has(spanId)) state.selectedSpan = spanId;
      else if (id !== 'all' && root) state.selectedSpan = root.id;
      updateTaskOptions(); updateSummary(); renderWaterfall(); renderTaskEvidence(); saveLocation();
      $('load-message').hidden = true;
      return true;
    } catch (error) {
      if (ticket !== requestNumber) return false;
      $('load-message').hidden = true; showError(error.message || 'Unable to load this task.');
      $('task-select').value = state.taskId;
      return false;
    }
  }
  function updateSummary() {
    const all = state.taskId === 'all', meta = manifest.meta, task = state.payload;
    const score = scoreSummary(manifest.tasks);
    $('metric-time-label').textContent = all ? 'Total task time' : 'Task duration';
    $('metric-time').textContent = duration(all ? meta.elapsedMs : task.durationMs);
    $('metric-time-note').textContent = all ? 'Sum across the selected 100 attempts' : 'Includes evaluation / retention overhead';
    $('metric-tokens').textContent = integer(all ? meta.totalTokens : task.total_tokens);
    $('metric-token-note').textContent = integer(all ? meta.inputTokens : task.input_tokens) + ' input · ' + integer(all ? meta.outputTokens : task.output_tokens) + ' output · reported usage';
    $('metric-calls').textContent = integer(all ? meta.modelCalls : task.model_calls);
    $('metric-call-note').textContent = integer(all ? meta.toolCalls : task.tool_calls) + ' tool calls · ' + integer(all ? meta.userTurns : task.user_turns) + ' reported user turns';
    $('metric-status-label').textContent = all ? 'Strict success' : 'Strict outcome';
    $('metric-status').textContent = all ? scoreText(score.strict, score.total) : evaluationLabel(task.evaluation_status);
    $('metric-status-note').textContent = all ? integer(score.total - score.strict) + ' failures · ' + scoreText(score.adjusted, score.total) + ' adjusted' : task.scoring && task.scoring.override ? 'Counted as a failure by requested policy; recorded cause retained.' : task.scoring ? 'Adjusted functional outcome: ' + (task.scoring.adjusted_pass ? 'Pass' : 'Failure') : task.reason || task.reason_code || 'Saved evaluation status';
    $('metric-status').classList.toggle('text-status', !all);
    $('trace-domain').textContent = (manifest.label || titleCase(manifest.id)).toUpperCase() + ' / ' + (all ? 'RUN OVERVIEW' : titleCase(task.domain) + ' / TASK TRACE');
    $('trace-heading').textContent = all ? 'All 100 task attempts' : state.taskId;
    $('trace-status').textContent = all ? manifest.tasks.length + ' saved attempts' : evaluationLabel(task.evaluation_status);
    $('trace-status').className = 'status-badge ' + (all ? 'all' : evaluationClass(task.evaluation_status));
    $('trace-description').textContent = all ? meta.timelineNote || 'Select a row to review the outcome and open its complete trace. Tasks from the selected runs are arranged sequentially for comparison; this is not one original wall-clock session.' : 'Click any operation to inspect its inputs, returned values and saved evidence. The timeline starts at task start.';
    $('overview-button').hidden = all;
    $('task-evidence').hidden = all;
    $('source-summary').textContent = all ? (manifest.label || titleCase(manifest.id)) + ' · All 100 attempts · ' + integer(meta.simulatorTokens) + ' simulator tokens tracked separately · Cost unknown' : (manifest.label || titleCase(manifest.id)) + ' · Trace ' + (task.traceId || 'ID not recorded') + ' · Cost unknown';
  }

  function directSegments(span) {
    const start = number(span.startMs), end = start + number(span.durationMs);
    const intervals = (state.children.get(span.id) || []).map((child) => [Math.max(start, number(child.startMs)), Math.min(end, number(child.startMs) + number(child.durationMs))]).filter((p) => p[1] > p[0]).sort((a, b) => a[0] - b[0]);
    let cursor = start; const result = [];
    for (const interval of intervals) {
      if (interval[0] > cursor) result.push([cursor, interval[0]]);
      cursor = Math.max(cursor, interval[1]);
    }
    if (cursor < end) result.push([cursor, end]);
    return result;
  }
  function directTime(span) { return directSegments(span).reduce((sum, p) => sum + p[1] - p[0], 0); }
  function visibleSpans() {
    const filtering = state.query || state.service !== 'all';
    const included = new Set();
    if (filtering) for (const span of state.spans) {
      const text = [span.name, span.service, JSON.stringify(span.attributes || {})].join(' ').toLowerCase();
      if (text.includes(state.query) && (state.service === 'all' || span.service === state.service)) {
        let p = span, visited = new Set();
        while (p && !visited.has(p.id)) { included.add(p.id); visited.add(p.id); p = state.byId.get(p.parentId); }
      }
    }
    const output = [], visited = new Set();
    function visit(parent, depth) {
      const siblings = [...(state.children.get(parent) || [])];
      siblings.sort((a, b) => {
        const value = state.sort === 'name' ? a.name.localeCompare(b.name) : state.sort === 'duration' ? (state.mode === 'direct' ? directTime(a) - directTime(b) : number(a.durationMs) - number(b.durationMs)) : number(a.startMs) - number(b.startMs);
        return state.descending ? -value : value;
      });
      for (const span of siblings) {
        if (visited.has(span.id) || (filtering && !included.has(span.id))) continue;
        visited.add(span.id); output.push({ span, depth });
        if (filtering || !state.collapsed.has(span.id)) visit(span.id, depth + 1);
      }
    }
    visit(null, 0); return output;
  }
  function renderAxis() {
    const axis = $('axis'); axis.replaceChildren();
    for (let i = 0; i <= 4; i++) {
      const tick = node('span', 'axis-label' + (i === 0 ? ' first' : i === 4 ? ' last' : ''), duration(state.zoomStart + (state.zoomEnd - state.zoomStart) * i / 4));
      tick.style.left = (i * 25) + '%'; axis.appendChild(tick);
    }
  }
  function addGrid(timeline) {
    for (let i = 0; i <= 4; i++) { const line = node('i', 'grid-line'); line.style.left = (i * 25) + '%'; timeline.appendChild(line); }
  }
  function positionBar(bar, start, end) {
    const range = state.zoomEnd - state.zoomStart;
    const clippedStart = Math.max(start, state.zoomStart), clippedEnd = Math.min(end, state.zoomEnd);
    if (clippedEnd < clippedStart || end < state.zoomStart || start > state.zoomEnd) return false;
    bar.style.left = ((clippedStart - state.zoomStart) / range * 100) + '%';
    bar.style.width = Math.max(0, (clippedEnd - clippedStart) / range * 100) + '%';
    return true;
  }
  function renderWaterfall() {
    renderAxis();
    const body = $('span-rows'); body.replaceChildren();
    const visible = visibleSpans(); state.visibleCount = visible.length;
    visible.forEach(({ span, depth }, index) => {
      const childCount = (state.children.get(span.id) || []).length;
      const selected = span.id === state.selectedSpan;
      const row = node('div', 'span-row' + (index % 2 ? ' stripe' : '') + (selected ? ' selected' : '') + (depth === 0 ? ' root-row' : ''));
      row.setAttribute('role', 'row'); row.dataset.spanId = span.id;
      row.setAttribute('aria-selected', String(selected));
      const name = node('div', 'name-cell'); name.setAttribute('role', 'cell'); name.style.paddingLeft = (12 + depth * 22) + 'px';
      if (depth) { const tree = node('span', 'tree-branch'); name.appendChild(tree); }
      if (childCount) {
        const toggle = button(state.collapsed.has(span.id) ? '›' : '⌄', 'toggle', (event) => {
          event.stopPropagation(); if (state.collapsed.has(span.id)) state.collapsed.delete(span.id); else state.collapsed.add(span.id); renderWaterfall();
        }, (state.collapsed.has(span.id) ? 'Expand ' : 'Collapse ') + span.name);
        toggle.setAttribute('aria-expanded', String(!state.collapsed.has(span.id))); name.appendChild(toggle);
      } else name.appendChild(node('span', 'toggle placeholder'));
      const select = button('', 'span-label', () => selectSpan(span.id));
      select.appendChild(node('span', 'span-label-text', span.name));
      select.title = span.name + ' · ' + span.service;
      if (childCount) select.appendChild(node('span', 'child-count', childCount));
      name.appendChild(select);
      if (span.status === 'warning' || span.status === 'error' || span.status === 'ERROR') {
        const warning = node('span', 'row-status ' + (span.status === 'warning' ? 'warning' : 'error'), span.status === 'warning' ? '△' : '!');
        warning.setAttribute('aria-label', span.status === 'warning' ? 'Awaiting review' : 'Error'); name.appendChild(warning);
      }
      row.appendChild(name);
      const timeline = node('div', 'timeline-cell'); timeline.setAttribute('role', 'cell'); addGrid(timeline);
      const segments = state.mode === 'direct' ? directSegments(span) : [[number(span.startMs), number(span.startMs) + number(span.durationMs)]];
      for (const segment of segments) {
        const bar = node('div', 'span-bar service-' + operationType(span) + (state.mode === 'direct' ? ' direct-segment' : '') + (String(span.status).toLowerCase() === 'error' ? ' error-bar' : ''));
        bar.title = span.name + ' · ' + duration(span.durationMs) + ' total · ' + duration(directTime(span)) + ' direct';
        if (positionBar(bar, segment[0], segment[1])) timeline.appendChild(bar);
      }
      timeline.addEventListener('click', () => { if (!wasDragging) selectSpan(span.id); });
      timeline.addEventListener('dblclick', (event) => { event.preventDefault(); zoomToSpan(span); });
      row.appendChild(timeline);
      const time = node('div', 'duration-cell', duration(state.mode === 'direct' ? directTime(span) : span.durationMs)); time.setAttribute('role', 'cell'); row.appendChild(time);
      body.appendChild(row);
      if (selected) body.appendChild(renderInspector(span));
    });
    if (!visible.length) { const empty = node('div', 'empty-state', 'No operations match these filters.'); body.appendChild(empty); }
    $('span-count').textContent = visible.length + ' of ' + state.spans.length + (state.taskId === 'all' ? ' task traces' : ' spans');
    $('duration-heading-label').textContent = titleCase(state.mode);
    $('total-mode').classList.toggle('active', state.mode === 'total'); $('total-mode').setAttribute('aria-pressed', String(state.mode === 'total'));
    $('direct-mode').classList.toggle('active', state.mode === 'direct'); $('direct-mode').setAttribute('aria-pressed', String(state.mode === 'direct'));
  }
  function selectSpan(id) {
    if (!state.byId.has(id)) return false;
    state.selectedSpan = id; state.detailTab = 'overview';
    const detail = state.taskId === 'all' ? null : (state.payload.details || {})[id];
    if (detail && operationType(state.byId.get(id)) !== 'task') {
      const preferred = (detail.sections || []).find((s) => ['output', 'response', 'evaluation'].includes(s.id));
      if (preferred) state.detailTab = 'section-' + preferred.id;
    }
    let parent = state.byId.get(state.byId.get(id).parentId), seen = new Set();
    while (parent && !seen.has(parent.id)) { seen.add(parent.id); state.collapsed.delete(parent.id); parent = state.byId.get(parent.parentId); }
    renderWaterfall(); saveLocation(); return true;
  }

  function kv(label, value) {
    const pair = node('span', 'kv'); pair.append(node('span', 'kv-label', label), node('strong', 'kv-value', value)); return pair;
  }
  function renderProperties(object) {
    const table = node('dl', 'property-table');
    Object.entries(object || {}).forEach(([key, value]) => {
      if (value === undefined || value === null) return;
      table.appendChild(node('dt', '', titleCase(key.replace(/([a-z])([A-Z])/g, '$1 $2'))));
      const dd = node('dd', '', typeof value === 'object' ? pretty(value) : value); dd.dir = 'auto'; table.appendChild(dd);
    });
    return table;
  }
  function sectionTabs(span, detail) {
    const tabs = [{ id: 'overview', label: 'Overview', format: 'overview' }];
    (detail.sections || []).forEach((s, index) => tabs.push({ ...s, id: 'section-' + (s.id || index) }));
    tabs.push({ id: 'raw', label: 'Raw evidence', format: 'raw' });
    return tabs;
  }
  function renderInspector(span) {
    const detail = state.taskId === 'all' ? {} : (state.payload.details || {})[span.id] || {};
    const inspector = node('section', 'span-inspector'); inspector.setAttribute('aria-label', span.name + ' details');
    const heading = node('div', 'inspector-heading'); heading.appendChild(node('h3', '', detail.title || span.name));
    const actions = node('div', 'inspector-actions');
    if (state.taskId === 'all') actions.appendChild(button('Open task trace →', 'button primary', () => selectTask(span.id)));
    actions.appendChild(button('Zoom to span', 'button quiet', () => zoomToSpan(span)));
    actions.appendChild(button('×', 'button square', () => { state.selectedSpan = null; renderWaterfall(); saveLocation(); }, 'Close span details'));
    heading.appendChild(actions); inspector.appendChild(heading);
    const metrics = node('div', 'inspector-metrics');
    metrics.append(kv('Start', duration(span.startMs)), kv('Total', duration(span.durationMs)), kv('Direct', duration(directTime(span))), kv('Service', span.service));
    if (span.status) metrics.appendChild(kv('Status', span.status));
    for (const key of ['evaluationStatus', 'termination', 'reason', 'sourceSpanStatus']) if (span.attributes && span.attributes[key] !== undefined) metrics.appendChild(kv(key, span.attributes[key]));
    inspector.appendChild(metrics);
    const tabs = sectionTabs(span, detail), tabbar = node('div', 'evidence-tabs'); tabbar.setAttribute('role', 'tablist'); tabbar.setAttribute('aria-label', 'Span evidence');
    if (!tabs.some((t) => t.id === state.detailTab)) state.detailTab = 'overview';
    const panel = node('div', 'tab-panel'); panel.setAttribute('role', 'tabpanel');
    for (const tab of tabs) {
      const tabButton = button(tab.label, 'evidence-tab' + (tab.id === state.detailTab ? ' active' : ''), () => { state.detailTab = tab.id; renderWaterfall(); });
      tabButton.setAttribute('role', 'tab'); tabButton.setAttribute('aria-selected', String(tab.id === state.detailTab)); tabbar.appendChild(tabButton);
    }
    inspector.appendChild(tabbar);
    const selectedTab = tabs.find((t) => t.id === state.detailTab);
    if (selectedTab.format === 'overview') {
      if (state.taskId === 'all') {
        const task = span.task;
        panel.appendChild(renderScoreDetails(task));
        panel.appendChild(renderProperties({ domain: task.domain, reason: task.reason, termination: task.termination, agentTokens: integer(task.total_tokens), modelCalls: task.model_calls, toolCalls: task.tool_calls, userTurns: task.user_turns, traceId: task.traceId }));
      } else {
        panel.appendChild(renderProperties(span.attributes || {}));
        if (detail.correlation) { const correlation = node('details', 'correlation'); correlation.appendChild(node('summary', '', 'Trace correlation')); correlation.appendChild(renderProperties(detail.correlation)); panel.appendChild(correlation); }
        const linkedModel = detail.modelSpanId || (detail.correlation && detail.correlation.modelSpanId);
        if (linkedModel && state.byId.has(linkedModel)) panel.appendChild(button('Inspect related model call →', 'button', () => selectSpan(linkedModel)));
        if (!Object.keys(span.attributes || {}).length && !detail.correlation) panel.appendChild(node('p', 'muted', 'Choose an evidence tab to inspect this operation.'));
      }
    } else if (selectedTab.format === 'raw') {
      if (state.taskId === 'all') panel.appendChild(node('p', 'muted', 'Open this task trace to download its original records.'));
      else {
        panel.appendChild(renderDataPanel({ id: 'span', label: 'Normalized span', format: 'json', data: span }, span.id));
        panel.appendChild(renderFiles(detail.rawFiles || [], 'Original records for this span'));
      }
    } else if (selectedTab.id === 'section-evaluation' || (operationType(span) === 'evaluation' && selectedTab.id === 'section-output')) panel.appendChild(renderEvaluation(selectedTab.data));
    else panel.appendChild(renderDataPanel(selectedTab, span.id));
    inspector.appendChild(panel); return inspector;
  }

  function copyText(text, control) {
    const fallback = () => {
      const area = node('textarea'); area.value = text; area.style.position = 'fixed'; area.style.opacity = '0'; document.body.appendChild(area); area.select();
      let okay = false; try { okay = document.execCommand('copy'); } catch (_) { /* browser may forbid clipboard */ } area.remove(); return okay;
    };
    const complete = (okay) => { const original = control.textContent; control.textContent = okay ? 'Copied' : 'Use Download'; setTimeout(() => { control.textContent = original; }, 1500); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(() => complete(true), () => complete(fallback())); else complete(fallback());
  }
  function downloadData(data, filename) {
    const blob = new Blob([typeof data === 'string' ? data : JSON.stringify(data, null, 2)], { type: typeof data === 'string' ? 'text/plain;charset=utf-8' : 'application/json;charset=utf-8' });
    const url = URL.createObjectURL(blob), link = node('a'); link.href = url; link.download = filename.replace(/[^a-zA-Z0-9_.-]/g, '_'); link.click(); setTimeout(() => URL.revokeObjectURL(url), 1000);
  }
  function renderDataPanel(section, id) {
    const wrapper = node('div', 'evidence-section');
    const heading = node('div', 'panel-heading'); heading.appendChild(node('h4', '', section.label || 'Saved evidence'));
    const controls = node('div', 'panel-controls');
    if (section.data !== undefined && section.data !== null) {
      const copy = button('Copy', 'button quiet', () => copyText(pretty(section.data), copy)); controls.appendChild(copy);
      controls.appendChild(button('Download', 'button quiet', () => downloadData(section.data, (id || state.taskId) + '-' + section.id + (typeof section.data === 'string' ? '.txt' : '.json'))));
    }
    heading.appendChild(controls); wrapper.appendChild(heading);
    if (section.data === undefined || section.data === null) { wrapper.appendChild(node('p', 'muted', 'Not recorded in these logs.')); return wrapper; }
    if (section.format === 'messages' && Array.isArray(section.data)) wrapper.appendChild(renderMessages(section.data));
    else {
      const content = node('pre', section.format === 'text' ? 'text-view' : 'json-view', pretty(section.data)); content.dir = 'auto'; content.tabIndex = 0; wrapper.appendChild(content);
    }
    return wrapper;
  }
  function messageText(message) {
    const content = message.content !== undefined ? message.content : message.text !== undefined ? message.text : message.message;
    if (typeof content === 'string') return content;
    if (Array.isArray(content)) return content.map((part) => typeof part === 'string' ? part : part.text !== undefined ? part.text : pretty(part)).join('\n\n');
    return content === undefined ? '' : pretty(content);
  }
  function renderMessages(messages) {
    const container = node('div', 'messages');
    if (!messages.length) container.appendChild(node('p', 'muted', 'No conversation messages were recorded.'));
    messages.forEach((entry, index) => {
      const message = typeof entry === 'string' ? { role: 'message', content: entry } : entry || {};
      const role = message.role || message.type || 'message';
      const article = node('article', 'message ' + (['user', 'assistant', 'tool', 'system'].includes(role) ? role : 'other'));
      const header = node('div', 'message-header'); header.append(node('strong', '', titleCase(role)), node('span', '', message.name || message.tool_name || '#' + (index + 1))); article.appendChild(header);
      const content = messageText(message);
      if (content) { const text = node('div', 'message-content', content); text.dir = 'auto'; article.appendChild(text); }
      const extras = Object.fromEntries(Object.entries(message).filter(([key]) => !['role', 'type', 'content', 'text', 'message', 'name', 'tool_name'].includes(key)));
      if (Object.keys(extras).length) { const details = node('details', 'message-extras'); details.appendChild(node('summary', '', 'Message fields / tool calls')); const pre = node('pre', 'json-view', pretty(extras)); pre.dir = 'auto'; details.appendChild(pre); article.appendChild(details); }
      if (!content && !Object.keys(extras).length) article.appendChild(node('p', 'muted', 'No text content.'));
      container.appendChild(article);
    });
    return container;
  }
  function renderFiles(files, title) {
    const wrapper = node('div', 'raw-list'); if (title) wrapper.appendChild(node('h4', '', title));
    if (!files.length) { wrapper.appendChild(node('p', 'muted', 'No separate files are linked for this selection.')); return wrapper; }
    for (const item of files) {
      const file = typeof item === 'string' ? { path: item, name: item.split('/').pop() } : item;
      const row = node('div', 'file-row'), name = node('div'); name.appendChild(node('span', 'file-name', file.name || String(file.path || '').split('/').pop()));
      name.appendChild(node('small', 'file-meta', (file.size !== undefined ? (number(file.size) / 1024).toLocaleString('en-US', { maximumFractionDigits: 1 }) + ' KB · ' : '') + (file.path || 'Path unavailable'))); row.appendChild(name);
      const path = safeLocalPath(file.path, 'raw/');
      if (path) { const link = node('a', 'button', 'Download'); link.href = path; link.download = file.path.split('/').pop(); row.appendChild(link); }
      else row.appendChild(node('span', 'muted', 'Unavailable'));
      wrapper.appendChild(row);
    }
    return wrapper;
  }
  function renderEvaluation(evaluation) {
    const wrapper = node('div', 'evaluation-view');
    const task = state.payload;
    wrapper.appendChild(renderScoreDetails(task));
    const reviewed = task.reviewChecks || task.review && task.review.checks;
    const checkRows = Array.isArray(reviewed) ? reviewed.map((check) => [check.id, { ...check, status: check.passed === true ? 'pass' : check.passed === false ? 'fail' : 'uncertain' }]) : Object.entries(evaluation && evaluation.checks || {});
    wrapper.appendChild(node('h4', 'checks-heading', Array.isArray(reviewed) ? 'Reviewed check decisions' : 'Original evaluator checks'));
    if (checkRows.length) {
      const checks = node('div', 'evaluation-checks');
      checkRows.forEach(([name, check]) => {
        const row = node('article', 'evaluation-check'), heading = node('div', 'check-heading');
        const status = check && check.status || 'not recorded';
        heading.append(node('strong', '', name), node('span', 'check-status ' + (status === 'pass' ? 'pass' : status === 'fail' ? 'fail' : 'pending'), titleCase(status)));
        row.appendChild(heading);
        const reason = node('p', 'check-reason', check && (check.reason || check.explanation) || 'No reason recorded.'); reason.dir = 'auto'; row.appendChild(reason);
        if (check && check.adjusted_passed === true && check.passed !== true) row.appendChild(node('p', 'check-evidence', 'Adjusted functional judgment: pass. The strict check remains failed.'));
        if (check && Array.isArray(check.evidence) && check.evidence.length) row.appendChild(node('p', 'check-evidence', 'Evidence references: ' + check.evidence.join(', ')));
        if (check && (check.review_material || check.reviews && check.reviews.length)) {
          const more = node('details', 'check-evidence'); more.appendChild(node('summary', '', 'Review evidence')); const pre = node('pre', 'json-view', pretty({ review_material: check.review_material, reviews: check.reviews })); pre.dir = 'auto'; more.appendChild(pre); row.appendChild(more);
        }
        checks.appendChild(row);
      });
      wrapper.appendChild(checks);
    } else wrapper.appendChild(node('p', 'muted', 'No completed evaluator checks were recorded for this attempt. Its failure count follows the scoring policy above.'));
    if (task.review) {
      const review = node('details', 'original-evaluation'); review.appendChild(node('summary', '', 'Complete AI review and adjudication')); review.appendChild(renderDataPanel({ id: 'review', label: 'Saved review', format: 'json', data: task.review }, state.taskId)); wrapper.appendChild(review);
    }
    const original = node('details', 'original-evaluation'); original.appendChild(node('summary', '', 'Original evaluator output · unchanged'));
    original.appendChild(renderDataPanel({ id: 'evaluation', label: 'Original saved evaluation', format: 'json', data: evaluation }, state.taskId)); wrapper.appendChild(original);
    return wrapper;
  }
  function renderScoreDetails(task) {
    const box = node('div', 'evaluation-summary'), scoring = task.scoring || {};
    const badges = node('div', 'score-badges');
    badges.appendChild(node('strong', 'status-badge ' + evaluationClass(task.evaluation_status), 'Strict: ' + evaluationLabel(task.evaluation_status)));
    if (typeof scoring.adjusted_pass === 'boolean') badges.appendChild(node('strong', 'status-badge ' + (scoring.adjusted_pass ? 'passed' : 'failed'), 'Adjusted: ' + (scoring.adjusted_pass ? 'Pass' : 'Failure')));
    box.appendChild(badges);
    box.appendChild(node('p', '', scoring.reason || task.reason || task.reason_code || 'No reason recorded.'));
    if (scoring.override) box.appendChild(node('p', 'scoring-override', 'Counted as a model error for scoring under the requested policy. This attempt was originally unresolved; the recorded cause below is preserved.'));
    if (scoring.root_cause || scoring.original_validity) box.appendChild(renderProperties({ recordedCause: scoring.root_cause, originalValidity: scoring.original_validity, originalEvaluatorStatus: task.original_evaluation_status }));
    return box;
  }
  function renderTaskEvidence() {
    const body = $('task-evidence-body'); body.replaceChildren(); body.hidden = !state.taskPanel || state.taskId === 'all';
    ['conversation', 'final', 'evaluation', 'files'].forEach((key) => $('open-' + key).classList.toggle('active', state.taskPanel === key));
    if (body.hidden) return;
    const payload = state.payload;
    if (state.taskPanel === 'conversation') {
      if (payload.userRequest) body.appendChild(renderDataPanel({ id: 'user-request', label: 'Original user request', format: 'text', data: payload.userRequest }, state.taskId));
      body.appendChild(renderDataPanel({ id: 'conversation', label: 'Saved conversation', format: 'messages', data: payload.conversation || [] }, state.taskId));
    }
    if (state.taskPanel === 'final') body.appendChild(renderDataPanel({ id: 'final-response', label: 'Final model response', format: 'text', data: payload.finalResponse }, state.taskId));
    if (state.taskPanel === 'evaluation') body.appendChild(renderEvaluation(payload.evaluation));
    if (state.taskPanel === 'files') {
      body.appendChild(renderFiles(payload.artifacts || [], 'Generated artifacts'));
      body.appendChild(renderFiles(payload.rawFiles || [], 'Original task evidence'));
      body.appendChild(node('p', 'muted', 'Downloads contain original data. The explorer displays recorded text without executing HTML or other generated content.'));
    }
  }

  function setZoom(start, end) {
    const minimum = Math.min(0.01, state.extent), width = Math.max(minimum, Math.min(state.extent, end - start));
    state.zoomStart = Math.max(0, Math.min(state.extent - width, start)); state.zoomEnd = state.zoomStart + width; renderWaterfall();
  }
  function zoomToSpan(span) {
    const width = Math.max(number(span.durationMs), 0.01), padding = width * .06;
    setZoom(number(span.startMs) - padding, number(span.startMs) + width + padding);
  }
  function zoom(factor, ratio) {
    const width = state.zoomEnd - state.zoomStart, location = ratio === undefined ? .5 : ratio;
    const point = state.zoomStart + width * location, nextWidth = Math.min(state.extent, width * factor);
    setZoom(point - nextWidth * location, point + nextWidth * (1 - location));
  }
  function saveLocation() {
    const params = new URLSearchParams(); params.set('model', state.modelId); params.set('task', state.taskId); if (state.selectedSpan) params.set('span', state.selectedSpan);
    try { history.replaceState(null, '', '#' + params.toString()); } catch (_) { /* local browser may restrict history */ }
    try { localStorage.setItem('sarj-results-view-v2', JSON.stringify({ model: state.modelId, task: state.taskId, span: state.selectedSpan })); } catch (_) { /* private / file storage may be disabled */ }
  }
  let wasDragging = false, drag = null;
  function bindEvents() {
    $('model-select').addEventListener('change', (event) => selectModel(event.target.value));
    $('task-select').addEventListener('change', (event) => selectTask(event.target.value));
    $('overview-button').addEventListener('click', () => selectTask('all'));
    $('task-search').addEventListener('input', (event) => { state.taskQuery = event.target.value.trim().toLowerCase(); updateTaskOptions(); });
    $('domain-filter').addEventListener('change', (event) => { state.domain = event.target.value; updateTaskOptions(); });
    $('status-filter').addEventListener('change', (event) => { state.status = event.target.value; updateTaskOptions(); });
    $('span-search').addEventListener('input', (event) => { state.query = event.target.value.trim().toLowerCase(); renderWaterfall(); });
    $('service-filter').addEventListener('change', (event) => { state.service = event.target.value; renderWaterfall(); });
    ['total', 'direct'].forEach((mode) => $(mode + '-mode').addEventListener('click', () => { state.mode = mode; renderWaterfall(); }));
    $('collapse-all').addEventListener('click', () => { state.collapsed = new Set(state.spans.filter((s) => (state.children.get(s.id) || []).length).map((s) => s.id)); renderWaterfall(); });
    $('expand-all').addEventListener('click', () => { state.collapsed.clear(); renderWaterfall(); });
    $('fit-zoom').addEventListener('click', () => setZoom(0, state.extent));
    $('zoom-in').addEventListener('click', () => zoom(.5)); $('zoom-out').addEventListener('click', () => zoom(2));
    ['name', 'duration'].forEach((sort) => $('sort-' + sort).addEventListener('click', () => {
      if (state.sort === sort && state.descending) { state.sort = 'time'; state.descending = false; }
      else if (state.sort === sort) state.descending = true;
      else { state.sort = sort; state.descending = sort === 'duration'; }
      renderWaterfall();
    }));
    ['conversation', 'final', 'evaluation', 'files'].forEach((panel) => $('open-' + panel).addEventListener('click', () => { state.taskPanel = state.taskPanel === panel ? null : panel; renderTaskEvidence(); }));
    $('help-button').addEventListener('click', () => { const dialog = $('help-dialog'); if (dialog.showModal) dialog.showModal(); else dialog.setAttribute('open', ''); });
    $('close-help').addEventListener('click', () => { const dialog = $('help-dialog'); if (dialog.close) dialog.close(); else dialog.removeAttribute('open'); });
    const viewport = $('waterfall-viewport');
    viewport.addEventListener('wheel', (event) => {
      if (!event.ctrlKey && !event.shiftKey) return;
      if (!event.target.closest('.timeline-cell') && !event.target.closest('.axis')) return;
      event.preventDefault();
      if (event.ctrlKey) {
        const rect = $('axis').getBoundingClientRect(), ratio = Math.max(0, Math.min(1, (event.clientX - rect.left) / rect.width)); zoom(Math.exp(event.deltaY * .002), ratio);
      } else { const delta = (event.deltaY || event.deltaX) * (state.zoomEnd - state.zoomStart) / 1000; setZoom(state.zoomStart + delta, state.zoomEnd + delta); }
    }, { passive: false });
    viewport.addEventListener('pointerdown', (event) => {
      const timeline = event.target.closest('.timeline-cell');
      if (!timeline || event.button !== 0) return;
      wasDragging = false; drag = { x: event.clientX, width: timeline.getBoundingClientRect().width, start: state.zoomStart, end: state.zoomEnd };
    });
    window.addEventListener('pointermove', (event) => {
      if (!drag || Math.abs(event.clientX - drag.x) < 4) return;
      wasDragging = true; const delta = (drag.x - event.clientX) / drag.width * (drag.end - drag.start); setZoom(drag.start + delta, drag.end + delta);
    });
    window.addEventListener('pointerup', () => { drag = null; setTimeout(() => { wasDragging = false; }, 0); });
    window.addEventListener('hashchange', () => { const params = new URLSearchParams(location.hash.slice(1)); if (params.has('task') || params.has('model')) selectModel(params.get('model') || state.modelId, params.get('task') || 'all', params.get('span')); });
  }

  window.SarjExplorer = {
    selectModel, selectTask, selectSpan,
    getState: () => ({ modelId: state.modelId, taskId: state.taskId, selectedSpan: state.selectedSpan, spanCount: state.spans.length, visibleSpanCount: state.visibleCount, mode: state.mode, zoom: [state.zoomStart, state.zoomEnd], detailTab: state.detailTab, loadedTasks: [...cache.keys()] }),
    getComparison: () => models.map((model) => ({ id: model.id, label: model.label, ...scoreSummary(model.tasks) })),
    directTime: (id) => state.byId.has(id) ? directTime(state.byId.get(id)) : null
  };
  if (!manifest || models.some((model) => !model.id || !Array.isArray(model.tasks) || !model.meta)) {
    showError('The run manifest could not be loaded. Extract the complete website folder and keep data/manifest.js beside the app.');
    $('run-subtitle').textContent = 'Local data unavailable';
    return;
  }
  for (const model of models) { const option = node('option', '', model.label || titleCase(model.id)); option.value = model.id; $('model-select').appendChild(option); }
  let initial = { model: models[0].id, task: 'all' };
  try { const saved = JSON.parse(localStorage.getItem('sarj-results-view-v2') || 'null'); if (saved && saved.task) initial = saved; } catch (_) { /* ignore unavailable local state */ }
  const hash = new URLSearchParams(location.hash.slice(1));
  if (hash.has('task') || hash.has('model')) initial = { model: hash.get('model') || models[0].id, task: hash.get('task') || 'all', span: hash.get('span') };
  manifest = models.find((model) => model.id === initial.model) || models[0]; state.modelId = manifest.id;
  if (initial.task !== 'all' && !manifest.tasks.some((task) => task.task_id === initial.task)) initial = { ...initial, task: 'all' };
  refreshModelUi(); bindEvents();
  updateTaskOptions(); selectTask(initial.task, initial.span);
}());
