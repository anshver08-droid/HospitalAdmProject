const $ = (id) => document.getElementById(id);
const state = { department: 'All', month: 'All', admissions: [], departments: [], overview: null };
const plotConfig = { displayModeBar: false, responsive: true, scrollZoom: false };
const plotFont = { family: 'Manrope, sans-serif', color: '#8492ad', size: 10 };
const baseLayout = {
  paper_bgcolor: 'rgba(0,0,0,0)', plot_bgcolor: 'rgba(0,0,0,0)',
  font: plotFont, margin: { l: 38, r: 18, t: 10, b: 35 },
  xaxis: { gridcolor: '#26334d', zerolinecolor: '#26334d', linecolor: '#26334d', tickfont: { size: 9 } },
  yaxis: { gridcolor: '#26334d', zerolinecolor: '#26334d', linecolor: '#26334d', tickfont: { size: 9 } },
  hoverlabel: { bgcolor: '#1b2740', bordercolor: '#465477', font: { family: 'Manrope', color: '#f2f4fb', size: 10 } }
};

async function api(path) {
  const response = await fetch(path, { headers: { Accept: 'application/json' } });
  if (!response.ok) throw new Error(`Request failed (${response.status})`);
  return response.json();
}
function queryString(extra = {}) {
  const params = new URLSearchParams({ department: state.department, month: state.month, ...extra });
  return params.toString();
}
function number(value) { return Number(value || 0).toLocaleString('en-IN'); }
function pct(value) { return `${Number(value || 0).toFixed(1)}%`; }
function toast(message) {
  const node = $('toast'); node.textContent = message; node.classList.add('show');
  clearTimeout(toast.timer); toast.timer = setTimeout(() => node.classList.remove('show'), 2600);
}
function setText(id, value) { $(id).textContent = value; }

async function loadFilters() {
  const data = await api('/api/filters');
  for (const [id, values] of [['departmentFilter', data.departments], ['monthFilter', data.months]]) {
    const select = $(id); select.innerHTML = '';
    values.forEach(value => { const option = document.createElement('option'); option.value = value; option.textContent = value === 'All' ? 'All' : value; select.appendChild(option); });
  }
  const months = data.months.filter(v => v !== 'All');
  if (months.length) setText('periodLabel', `${months[0]} — ${months[months.length - 1]}`);
}

function renderMetrics(data) {
  state.overview = data;
  setText('mAdmissions', number(data.admissions));
  $('mOccupancy').innerHTML = `${Number(data.occupancy_pct).toFixed(1)}<small>%</small>`;
  $('mAlos').innerHTML = `${Number(data.alos_days).toFixed(2)}<small>days</small>`;
  setText('mPeak', number(data.peak_days));
  $('occupancyProgress').style.width = `${Math.min(100, Math.max(0, data.occupancy_pct))}%`;
  const start = data.date_range?.start, end = data.date_range?.end;
  if (start && end) setText('periodLabel', `${start} — ${end}`);
}

function renderTrend(rows) {
  const dates = rows.map(r => r.date), values = rows.map(r => r.occupancy);
  const traces = [{ x: dates, y: values, type: 'scatter', mode: 'lines', name: 'Occupancy',
    line: { color: '#a092ff', width: 2.5, shape: 'spline' }, fill: 'tozeroy', fillcolor: 'rgba(153,137,255,.10)',
    hovertemplate: '%{x}<br><b>%{y:.1f}%</b> occupancy<extra></extra>' }];
  const layout = { ...baseLayout, showlegend: false, margin: { l: 42, r: 12, t: 10, b: 32 },
    xaxis: { ...baseLayout.xaxis, nticks: 7, tickformat: '%b %d' },
    yaxis: { ...baseLayout.yaxis, ticksuffix: '%', rangemode: 'tozero' },
    shapes: [{ type: 'line', xref: 'paper', x0: 0, x1: 1, y0: 85, y1: 85, line: { color: '#ffb66e', width: 1, dash: 'dot' } }]
  };
  Plotly.react('occupancyChart', traces, layout, plotConfig);
}

function renderMix(rows) {
  const labels = rows.map(r => r.type), values = rows.map(r => r.count);
  const colors = ['#9b8cff', '#5dd8d0', '#ffb66e', '#6e9cff', '#e58bb7', '#8292ae'];
  Plotly.react('mixChart', [{ type: 'pie', labels, values, hole: .68, sort: false,
    marker: { colors, line: { color: '#111a2e', width: 3 } }, textinfo: 'none',
    hovertemplate: '<b>%{label}</b><br>%{value:,} admissions · %{percent}<extra></extra>' }],
    { ...baseLayout, showlegend: true, margin: { l: 4, r: 4, t: 5, b: 5 }, legend: { orientation: 'h', y: -.05, x: .5, xanchor: 'center', font: { size: 8, color: '#98a5bf' } },
      annotations: [{ text: `<b>${number(values.reduce((a,b)=>a+b,0))}</b><br><span style="font-size:9px;color:#8190aa">TOTAL</span>`, showarrow: false, font: { size: 16, color: '#edf1fb', family: 'Manrope' } }] }, plotConfig);
  setText('mixTotal', `${number(values.reduce((a,b)=>a+b,0))} records`);
}

function renderDepartments(rows) {
  state.departments = rows;
  const names = rows.map(r => r.department).reverse();
  const values = rows.map(r => r.occupancy).reverse();
  Plotly.react('departmentChart', [{ type: 'bar', orientation: 'h', y: names, x: values,
    marker: { color: values.map(v => v >= 90 ? '#ffad75' : v >= 85 ? '#b49aff' : '#6bcdc8') },
    text: values.map(v => `${v.toFixed(1)}%`), textposition: 'outside', cliponaxis: false,
    hovertemplate: '<b>%{y}</b><br>%{x:.1f}% occupancy<extra></extra>' }],
    { ...baseLayout, margin: { l: 135, r: 55, t: 3, b: 28 }, showlegend: false,
      xaxis: { ...baseLayout.xaxis, ticksuffix: '%', range: [0, Math.max(100, ...values) + 12] },
      yaxis: { ...baseLayout.yaxis, gridcolor: 'rgba(0,0,0,0)' }, bargap: .38 }, plotConfig);
  const body = $('departmentRows');
  body.innerHTML = rows.map(r => `<tr><td class="dept-name">${escapeHtml(r.department)}</td><td class="occupancy-cell">${r.occupancy.toFixed(1)}%</td><td>${number(r.admissions)}</td><td>${r.alos.toFixed(2)} days</td><td><span class="mini-track"><i style="width:${Math.min(100, r.occupancy)}%"></i></span>${r.occupancy.toFixed(0)}%</td></tr>`).join('') || '<tr><td colspan="5" class="empty-cell">No department data for this selection.</td></tr>';
}

function renderInsights(rows) {
  $('insightList').innerHTML = rows.map(r => `<div class="insight-item"><span class="insight-bullet"></span><div><b>${escapeHtml(r.title)}</b><p>${escapeHtml(r.body)}</p></div></div>`).join('');
}
function renderAdmissions(rows) {
  state.admissions = rows;
  $('admissionRows').innerHTML = rows.map(r => {
    const isOpen = String(r.stay_status).toLowerCase().includes('open');
    return `<tr><td class="dept-name">${escapeHtml(r.admission_id)}</td><td>${escapeHtml(r.patient_id)}</td><td>${escapeHtml(r.department_name)}</td><td>${escapeHtml(r.admission_type)}</td><td>${escapeHtml(r.primary_diagnosis)}</td><td>${escapeHtml(r.admission_dt || '—')}</td><td><span class="status-pill ${isOpen ? 'open' : ''}">${escapeHtml(r.stay_status)}</span></td><td>${r.los_calendar_days == null ? 'Open' : `${Number(r.los_calendar_days).toFixed(0)} d`}</td></tr>`;
  }).join('') || '<tr><td colspan="8" class="empty-cell">No matching admission records.</td></tr>';
  setText('recordCount', `Showing ${number(rows.length)} records`);
}
function escapeHtml(value) {
  return String(value ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
}

async function loadDashboard() {
  try {
    const q = queryString();
    const [overview, trend, departments, mix, insights, admissions] = await Promise.all([
      api(`/api/overview?${q}`), api(`/api/trend?${q}`), api(`/api/departments?month=${encodeURIComponent(state.month)}`),
      api(`/api/admission-mix?${q}`), api(`/api/insights?${q}`), api(`/api/admissions?${q}&limit=100`)
    ]);
    renderMetrics(overview); renderTrend(trend); renderDepartments(departments); renderMix(mix); renderInsights(insights); renderAdmissions(admissions);
    await updateScenario();
  } catch (error) {
    console.error(error); toast(`Unable to load dashboard: ${error.message}`);
  }
}

async function updateScenario() {
  try {
    const extra = Number($('bedSlider').value);
    const data = await api(`/api/capacity-scenario?department=${encodeURIComponent(state.department)}&extra_beds=${extra}`);
    setText('bedCount', `${extra} beds`);
    setText('scenarioOccupancy', pct(data.scenario_average));
    setText('scenarioCurrent', pct(data.current_average));
    setText('scenarioPeak', pct(data.peak_scenario));
  } catch (error) { console.error(error); }
}

function downloadCsv(filename, rows) {
  if (!rows || !rows.length) { toast('There is no data to export.'); return; }
  const headers = Object.keys(rows[0]);
  const csv = [headers.join(','), ...rows.map(row => headers.map(key => `"${String(row[key] ?? '').replace(/"/g, '""')}"`).join(','))].join('\n');
  const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
  const url = URL.createObjectURL(blob); const link = document.createElement('a');
  link.href = url; link.download = filename; link.click(); URL.revokeObjectURL(url);
  toast('CSV export prepared.');
}

async function searchRecords() {
  try {
    const search = $('recordSearch').value.trim();
    const rows = await api(`/api/admissions?${queryString({ search, limit: 100 })}`);
    renderAdmissions(rows);
  } catch (error) { toast(`Search failed: ${error.message}`); }
}

function initEvents() {
  $('departmentFilter').addEventListener('change', async e => { state.department = e.target.value; await loadDashboard(); });
  $('monthFilter').addEventListener('change', async e => { state.month = e.target.value; await loadDashboard(); });
  $('resetFilters').addEventListener('click', async () => { state.department = 'All'; state.month = 'All'; $('departmentFilter').value = 'All'; $('monthFilter').value = 'All'; await loadDashboard(); });
  $('bedSlider').addEventListener('input', updateScenario);
  $('recordSearch').addEventListener('input', () => { clearTimeout(searchRecords.timer); searchRecords.timer = setTimeout(searchRecords, 250); });
  $('exportRecords').addEventListener('click', () => downloadCsv('hospital-admissions-bed-occupancy-admission-records.csv', state.admissions));
  $('exportOverview').addEventListener('click', () => {
    const rows = [{ ...state.overview, department: state.department, reporting_period: state.month }];
    downloadCsv('hospital-admissions-bed-occupancy-overview.csv', rows);
  });
  $('menuToggle').addEventListener('click', () => $('sidebar').classList.toggle('open'));
  document.querySelectorAll('.nav-link').forEach(link => link.addEventListener('click', () => $('sidebar').classList.remove('open')));
}

(async function start() {
  setText('todayLabel', 'HOSPITAL OPERATIONS');
  initEvents();
  try { await loadFilters(); await loadDashboard(); }
  catch (error) { console.error(error); toast(`Startup error: ${error.message}`); }
})();
