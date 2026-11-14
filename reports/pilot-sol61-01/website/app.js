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
  const manifest = window.SARJ_MANIFEST;
  const cache = new Map();
  const pending = new Map();
  let requestNumber = 0;
  const state = {
    taskId: 'all', payload: null, spans: [], byId: new Map(), children: new Map(),
    selectedSpan: null, collapsed: new Set(), mode: 'total', query: '', service: 'all',
    sort: 'time', descending: false, zoomStart: 0, zoomEnd: 1, extent: 1,
    detailTab: 'overview', taskPanel: null, visibleCount: 0,
    taskQuery: '', domain: 'all', status: 'all'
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
    const id = summary.task_id;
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
    if (value === 'pending_review') return 'Awaiting review';
    if (value === 'scored') return 'Recorded failure';
    if (value === 'unscored') return 'Unscored error';
    return titleCase(value || 'Not recorded');
  }
  function evaluationClass(value) {
    return value === 'pending_review' ? 'pending' : value === 'scored' ? 'failed' : value === 'unscored' ? 'unscored' : 'all';
  }
  function operationType(span) {
    const service = String(span.service || '');
    const type = service.split('.').pop();
    return ['agent', 'model', 'tool', 'user', 'evaluation', 'action', 'task'].includes(type) ? type : 'action';
  }
  function matchesTask(task) {
    const text = [task.task_id, task.domain, task.reason, task.reason_code].join(' ').toLowerCase();
    return (state.domain === 'all' || task.domain === state.domain) &&
      (state.status === 'all' || task.evaluation_status === state.status) && text.includes(state.taskQuery);
  }
  function updateTaskOptions() {
    const select = $('task-select'); select.replaceChildren();
    const all = node('option', '', 'Entire run · ' + manifest.tasks.length + ' task attempts'); all.value = 'all'; select.appendChild(all);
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
        termination: task.termination, reason: task.reason_code || task.reason, sourceSpanStatus: 'UNSET' }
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
    $('metric-time-label').textContent = all ? 'Run duration' : 'Task duration';
    $('metric-time').textContent = duration(all ? meta.elapsedMs : task.durationMs);
    $('metric-time-note').textContent = all ? 'Elapsed across all attempts' : 'Includes evaluation / retention overhead';
    $('metric-tokens').textContent = integer(all ? meta.totalTokens : task.total_tokens);
    $('metric-token-note').textContent = integer(all ? meta.inputTokens : task.input_tokens) + ' input · ' + integer(all ? meta.outputTokens : task.output_tokens) + ' output';
    $('metric-calls').textContent = integer(all ? meta.modelCalls : task.model_calls);
    $('metric-call-note').textContent = integer(all ? meta.toolCalls : task.tool_calls) + ' tool calls · ' + integer(all ? meta.userTurns : task.user_turns) + ' reported user turns';
    $('metric-status-label').textContent = all ? 'Task attempts' : 'Evaluation';
    $('metric-status').textContent = all ? integer(manifest.tasks.length) : evaluationLabel(task.evaluation_status);
    const counts = meta.evaluationStatuses || {};
    $('metric-status-note').textContent = all ? integer(counts.pending_review) + ' awaiting review · ' + integer(counts.scored) + ' failed · ' + integer(counts.unscored) + ' unscored' : task.reason || task.reason_code || 'Saved evaluation status';
    $('metric-status').classList.toggle('text-status', !all);
    $('trace-domain').textContent = all ? 'RUN OVERVIEW' : titleCase(task.domain) + ' / TASK TRACE';
    $('trace-heading').textContent = all ? 'All task attempts' : state.taskId;
    $('trace-status').textContent = all ? manifest.tasks.length + ' saved attempts' : evaluationLabel(task.evaluation_status);
    $('trace-status').className = 'status-badge ' + (all ? 'all' : evaluationClass(task.evaluation_status));
    $('trace-description').textContent = all ? 'Select a row to review the outcome, then open its complete trace. The timeline starts at run start.' : 'Click any operation to inspect its inputs, returned values and saved evidence. The timeline starts at task start.';
    $('overview-button').hidden = all;
    $('task-evidence').hidden = all;
    $('source-summary').textContent = all ? 'All-attempt totals · ' + integer(meta.simulatorTokens) + ' simulator tokens tracked separately · Cost unknown' : 'Trace ' + (task.traceId || 'ID not recorded') + ' · Cost unknown';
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
        panel.appendChild(renderProperties({ domain: task.domain, evaluation: evaluationLabel(task.evaluation_status), reason: task.reason, termination: task.termination, agentTokens: integer(task.total_tokens), modelCalls: task.model_calls, toolCalls: task.tool_calls, userTurns: task.user_turns, traceId: task.traceId }));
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
    const summary = node('div', 'evaluation-summary'); summary.appendChild(node('strong', 'status-badge ' + evaluationClass(task.evaluation_status), evaluationLabel(task.evaluation_status)));
    summary.appendChild(node('p', '', task.reason || task.reason_code || 'No reason recorded.'));
    summary.appendChild(node('p', 'muted', task.evaluation_status === 'pending_review' ? 'This task still needs semantic review. Passing structural checks alone does not establish benchmark success.' : task.evaluation_status === 'unscored' ? 'This attempt is unscored. A simulator / infrastructure error is not an evaluated model failure.' : 'This is the saved evaluator outcome. Inspect each check and its evidence below.'));
    wrapper.appendChild(summary);
    if (evaluation && evaluation.checks && typeof evaluation.checks === 'object') {
      const checks = node('div', 'evaluation-checks');
      Object.entries(evaluation.checks).forEach(([name, check]) => {
        const row = node('article', 'evaluation-check'), heading = node('div', 'check-heading');
        const status = check && check.status || 'not recorded';
        heading.append(node('strong', '', name), node('span', 'check-status ' + (status === 'pass' ? 'pass' : status === 'fail' ? 'fail' : 'pending'), titleCase(status)));
        row.appendChild(heading);
        const reason = node('p', 'check-reason', check && check.reason || 'No reason recorded.'); reason.dir = 'auto'; row.appendChild(reason);
        if (check && Array.isArray(check.evidence) && check.evidence.length) row.appendChild(node('p', 'check-evidence', 'Evidence references: ' + check.evidence.join(', ')));
        if (check && (check.review_material || check.reviews && check.reviews.length)) {
          const more = node('details', 'check-evidence'); more.appendChild(node('summary', '', 'Review evidence')); const pre = node('pre', 'json-view', pretty({ review_material: check.review_material, reviews: check.reviews })); pre.dir = 'auto'; more.appendChild(pre); row.appendChild(more);
        }
        checks.appendChild(row);
      });
      wrapper.appendChild(checks);
    }
    wrapper.appendChild(renderDataPanel({ id: 'evaluation', label: 'Recorded evaluation', format: 'json', data: evaluation }, state.taskId));
    return wrapper;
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
    const params = new URLSearchParams(); params.set('task', state.taskId); if (state.selectedSpan) params.set('span', state.selectedSpan);
    try { history.replaceState(null, '', '#' + params.toString()); } catch (_) { /* local browser may restrict history */ }
    try { localStorage.setItem('sarj-results-view-v1', JSON.stringify({ task: state.taskId, span: state.selectedSpan })); } catch (_) { /* private / file storage may be disabled */ }
  }
  let wasDragging = false, drag = null;
  function bindEvents() {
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
    window.addEventListener('hashchange', () => { const params = new URLSearchParams(location.hash.slice(1)); if (params.has('task')) selectTask(params.get('task'), params.get('span')); });
  }

  window.SarjExplorer = {
    selectTask, selectSpan,
    getState: () => ({ taskId: state.taskId, selectedSpan: state.selectedSpan, spanCount: state.spans.length, visibleSpanCount: state.visibleCount, mode: state.mode, zoom: [state.zoomStart, state.zoomEnd], detailTab: state.detailTab, loadedTasks: [...cache.keys()] }),
    directTime: (id) => state.byId.has(id) ? directTime(state.byId.get(id)) : null
  };
  if (!manifest || !Array.isArray(manifest.tasks) || !manifest.meta) {
    showError('The run manifest could not be loaded. Extract the complete website folder and keep data/manifest.js beside the app.');
    $('run-subtitle').textContent = 'Local data unavailable';
    return;
  }
  $('run-subtitle').textContent = manifest.meta.run + ' · ' + manifest.meta.model + ' · ' + String(manifest.meta.startedAt || '').slice(0, 10);
  [...new Set(manifest.tasks.map((task) => task.domain))].sort().forEach((domain) => {
    const option = node('option', '', titleCase(domain)); option.value = domain; $('domain-filter').appendChild(option);
  });
  bindEvents();
  let initial = { task: 'SARJ-ES2-MD-5000012-ar' };
  try { const saved = JSON.parse(localStorage.getItem('sarj-results-view-v1') || 'null'); if (saved && saved.task) initial = saved; } catch (_) { /* ignore unavailable local state */ }
  const hash = new URLSearchParams(location.hash.slice(1));
  if (hash.has('task')) initial = { task: hash.get('task'), span: hash.get('span') };
  if (initial.task !== 'all' && !manifest.tasks.some((task) => task.task_id === initial.task)) initial = { task: manifest.tasks[0] ? manifest.tasks[0].task_id : 'all' };
  updateTaskOptions(); selectTask(initial.task, initial.span);
}());
