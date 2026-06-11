import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / "analysis" / "q1_interactive_data.json").read_text(encoding="utf-8"))
out_dir = ROOT / "outputs" / "html"
out_dir.mkdir(parents=True, exist_ok=True)
out = out_dir / "Sailor Shift Q1 Interactive.html"

template = r"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Sailor Shift Influence Atlas</title>
  <style>
    :root {
      --ink: #12110f;
      --muted: #6e665e;
      --paper: #fffaf2;
      --panel: rgba(255,255,255,.78);
      --panel-strong: rgba(255,255,255,.94);
      --line: rgba(18,17,15,.13);
      --shadow: 0 22px 70px rgba(30,22,12,.13);
      --teal: #008c89;
      --coral: #e75d3c;
      --gold: #d99b1d;
      --green: #3b7c4a;
      --violet: #6e5aa8;
      --blue: #2f72b7;
      --rose: #c74d78;
    }
    * { box-sizing: border-box; }
    html { scroll-behavior: smooth; }
    body {
      margin: 0;
      min-height: 100vh;
      color: var(--ink);
      background:
        radial-gradient(circle at 10% 5%, rgba(231,93,60,.16), transparent 24%),
        radial-gradient(circle at 82% 8%, rgba(0,140,137,.18), transparent 28%),
        radial-gradient(circle at 45% 82%, rgba(217,155,29,.13), transparent 34%),
        linear-gradient(145deg, #fffdf8 0%, #f5f4ee 48%, #eef4f1 100%);
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      letter-spacing: 0;
    }
    body.dark {
      --ink: #f7f0e8;
      --muted: #bdb2a7;
      --paper: #12110f;
      --panel: rgba(25,24,22,.72);
      --panel-strong: rgba(30,29,27,.94);
      --line: rgba(255,250,242,.16);
      --shadow: 0 24px 80px rgba(0,0,0,.38);
      background:
        radial-gradient(circle at 12% 6%, rgba(231,93,60,.22), transparent 25%),
        radial-gradient(circle at 80% 12%, rgba(0,140,137,.22), transparent 27%),
        linear-gradient(145deg, #11100f 0%, #171b1a 54%, #211d18 100%);
    }
    .shell { width: min(1500px, calc(100vw - 28px)); margin: 0 auto; padding: 18px 0 32px; }
    header {
      display: grid;
      grid-template-columns: minmax(0,1fr) auto;
      gap: 18px;
      align-items: end;
      padding: 14px 0 16px;
    }
    h1 { margin: 0; font-size: clamp(34px, 5vw, 74px); line-height: .88; max-width: 940px; letter-spacing: 0; }
    .deck { max-width: 880px; margin-top: 12px; color: var(--muted); font-size: 15px; line-height: 1.45; }
    .metric-strip { display: grid; grid-template-columns: repeat(4, minmax(100px,1fr)); gap: 8px; min-width: 510px; }
    .metric {
      border: 1px solid var(--line);
      background: var(--panel);
      backdrop-filter: blur(18px);
      border-radius: 8px;
      padding: 11px 12px;
      box-shadow: var(--shadow);
    }
    .metric b { display: block; font-size: 27px; line-height: 1; }
    .metric span { color: var(--muted); font-size: 12px; }
    .control-dock {
      display: grid;
      grid-template-columns: minmax(0,1fr) auto;
      gap: 12px;
      margin: 6px 0 14px;
      padding: 10px;
      border: 1px solid var(--line);
      background: var(--panel);
      backdrop-filter: blur(18px);
      border-radius: 8px;
      box-shadow: var(--shadow);
    }
    .top-controls, .tabs, .segmented, .range-pair { display: flex; gap: 7px; align-items: center; flex-wrap: wrap; }
    button, select, input {
      font: inherit;
      min-height: 36px;
      border: 1px solid var(--line);
      background: var(--panel-strong);
      color: var(--ink);
      border-radius: 8px;
      outline: none;
    }
    input[type="search"] { width: min(300px, 100%); padding: 8px 11px; }
    select { padding: 7px 10px; min-width: 150px; }
    input[type="range"] { accent-color: var(--teal); min-height: 26px; width: 118px; }
    button { padding: 8px 11px; cursor: pointer; transition: transform .16s ease, background .16s ease, border .16s ease; }
    button:hover { transform: translateY(-1px); border-color: color-mix(in srgb, var(--ink) 35%, transparent); }
    button.active { background: var(--ink); color: var(--paper); border-color: var(--ink); }
    .small-label { color: var(--muted); font-size: 12px; }
    .layout {
      display: grid;
      grid-template-columns: minmax(0,1fr) 360px;
      gap: 14px;
      align-items: stretch;
    }
    .stage {
      min-height: 720px;
      border: 1px solid var(--line);
      background: linear-gradient(180deg, var(--panel-strong), var(--panel));
      border-radius: 8px;
      overflow: hidden;
      position: relative;
      box-shadow: var(--shadow);
    }
    .stage::before {
      content: "";
      position: absolute;
      inset: 0;
      background-image:
        linear-gradient(var(--line) 1px, transparent 1px),
        linear-gradient(90deg, var(--line) 1px, transparent 1px);
      background-size: 42px 42px;
      opacity: .18;
      pointer-events: none;
    }
    .stage-head {
      position: relative;
      z-index: 2;
      display: grid;
      grid-template-columns: minmax(0,1fr) auto;
      gap: 12px;
      align-items: start;
      padding: 14px 16px 0;
    }
    .stage-title { font-size: 19px; font-weight: 860; }
    .stage-note { color: var(--muted); font-size: 13px; margin-top: 3px; }
    .legend { display: flex; gap: 8px; flex-wrap: wrap; justify-content: flex-end; max-width: 400px; }
    .legend span { display: inline-flex; align-items: center; gap: 5px; color: var(--muted); font-size: 11px; }
    .swatch { width: 9px; height: 9px; border-radius: 50%; display: inline-block; }
    #viz { position: relative; z-index: 1; width: 100%; height: 650px; display: block; }
    aside { display: grid; grid-template-rows: auto auto 1fr; gap: 12px; min-width: 0; }
    .panel {
      border: 1px solid var(--line);
      background: var(--panel);
      backdrop-filter: blur(18px);
      border-radius: 8px;
      padding: 14px;
      box-shadow: var(--shadow);
    }
    .panel h2 { margin: 0 0 10px; font-size: 14px; }
    .finding { color: var(--muted); font-size: 13.5px; line-height: 1.48; }
    .focus-card { min-height: 335px; }
    .detail-name { font-size: 25px; line-height: 1.05; font-weight: 880; margin-bottom: 8px; }
    .detail-sub { color: var(--muted); font-size: 13px; margin-bottom: 10px; }
    .pill-row { display: flex; gap: 6px; flex-wrap: wrap; margin: 10px 0; }
    .pill { border: 1px solid var(--line); background: var(--panel-strong); border-radius: 999px; padding: 4px 8px; font-size: 12px; color: var(--ink); }
    .actions { display: flex; gap: 7px; flex-wrap: wrap; margin: 8px 0 4px; }
    .list { display: grid; gap: 8px; max-height: 350px; overflow: auto; padding-right: 4px; }
    .item { border-left: 4px solid var(--teal); background: color-mix(in srgb, var(--panel-strong) 80%, transparent); padding: 8px 9px; border-radius: 0 7px 7px 0; font-size: 12.5px; line-height: 1.35; cursor: pointer; }
    .item:hover { outline: 1px solid var(--line); }
    .item b { display: block; color: var(--ink); }
    .rank { display: grid; gap: 8px; }
    .rank-row { display: grid; grid-template-columns: 26px 1fr auto; gap: 8px; align-items: center; font-size: 12.5px; }
    .rank-bar { height: 8px; border-radius: 999px; background: color-mix(in srgb, var(--teal) 75%, transparent); }
    svg text { font-family: inherit; letter-spacing: 0; }
    .axis { stroke: var(--line); stroke-width: 1; }
    .grid { stroke: var(--line); stroke-width: 1; opacity: .65; }
    .label { fill: var(--ink); font-size: 12px; }
    .micro { fill: var(--muted); font-size: 10px; }
    .node, .bubble, .bar, .cell { cursor: pointer; transition: opacity .15s ease; }
    .dim { opacity: .16 !important; }
    .selected { stroke: var(--ink) !important; stroke-width: 4 !important; filter: drop-shadow(0 0 8px rgba(217,155,29,.65)); }
    .edge { stroke: color-mix(in srgb, var(--ink) 28%, transparent); stroke-width: 1.2; }
    .tooltip {
      position: fixed;
      z-index: 30;
      pointer-events: none;
      max-width: 290px;
      padding: 10px 11px;
      background: rgba(18,17,15,.94);
      color: #fffaf2;
      border-radius: 8px;
      font-size: 12px;
      line-height: 1.35;
      opacity: 0;
      transform: translate(12px, 12px);
      box-shadow: 0 18px 50px rgba(0,0,0,.25);
    }
    .tooltip b { display: block; margin-bottom: 4px; }
    @media (max-width: 1120px) {
      header, .control-dock, .layout { grid-template-columns: 1fr; }
      .metric-strip { min-width: 0; grid-template-columns: repeat(2, minmax(0,1fr)); }
      .legend { justify-content: flex-start; }
    }
    @media (max-width: 640px) {
      .shell { width: min(100vw - 18px, 1500px); }
      h1 { font-size: 36px; }
      .stage-head { grid-template-columns: 1fr; }
      #viz { height: 560px; }
    }
  </style>
</head>
<body>
  <div class="shell">
    <header>
      <div>
        <h1>Sailor Shift Influence Atlas</h1>
        <div class="deck">An interactive profile for VAST MC1 Q1: explore who shaped Sailor Shift, who worked with her, and where her Oceanus Folk influence traveled next.</div>
      </div>
      <div class="metric-strip">
        <div class="metric"><b id="mWorks">0</b><span>credited works</span></div>
        <div class="metric"><b id="mYears">0</b><span>career span</span></div>
        <div class="metric"><b id="mCollabs">0</b><span>collaborators</span></div>
        <div class="metric"><b id="mReach">0</b><span>downstream works</span></div>
      </div>
    </header>

    <section class="control-dock">
      <div class="top-controls">
        <div class="tabs" id="tabs">
          <button data-view="timeline" class="active">Timeline</button>
          <button data-view="network">Network</button>
          <button data-view="collab">Collaborators</button>
          <button data-view="spread">Spread</button>
          <button data-view="matrix">Matrix</button>
        </div>
        <div class="segmented" id="modeGroup">
          <button data-mode="all" class="active">All</button>
          <button data-mode="notable">Notable</button>
          <button data-mode="oceanus">Oceanus</button>
        </div>
      </div>
      <div class="top-controls">
        <input id="searchBox" type="search" placeholder="Search artist, work, genre">
        <select id="genreSelect" aria-label="Genre filter"></select>
        <div class="range-pair">
          <span class="small-label" id="yearLabel">All years</span>
          <input id="yearStart" type="range">
          <input id="yearEnd" type="range">
        </div>
        <button id="themeBtn" title="Toggle dark mode">Theme</button>
        <button id="resetBtn">Reset</button>
      </div>
    </section>

    <main class="layout">
      <section class="stage">
        <div class="stage-head">
          <div>
            <div class="stage-title" id="stageTitle">Timeline</div>
            <div class="stage-note" id="stageNote">Hover for context. Click any mark to lock it into the evidence panel.</div>
          </div>
          <div class="legend" id="legend"></div>
        </div>
        <svg id="viz" viewBox="0 0 1040 650" role="img" aria-label="Interactive Sailor Shift visualization"></svg>
      </section>
      <aside>
        <section class="panel finding">
          <h2>Reading</h2>
          Sailor Shift rises as an Oceanus Folk lyricist/performer from 2024-2040. Her collaboration core is tight around Ivy Echos and recurring writers, while her influence spreads through seven directly affected artists into adjacent genres and back into Oceanus Folk.
        </section>
        <section class="panel">
          <h2>Top Signals</h2>
          <div class="rank" id="rankPanel"></div>
        </section>
        <section class="panel focus-card" id="detail">
          <div class="detail-name">Sailor Shift</div>
          <div class="detail-sub">Select a mark to inspect its evidence.</div>
          <div class="pill-row"><span class="pill">Ivy Echos</span><span class="pill">Oceanus Folk</span><span class="pill">2024-2040</span></div>
          <div class="actions"><button id="clearFocusBtn">Clear Focus</button></div>
          <div class="list" id="detailList"></div>
        </section>
      </aside>
    </main>
  </div>
  <div class="tooltip" id="tooltip"></div>

<script id="data" type="application/json">__DATA__</script>
<script>
const DATA = JSON.parse(document.getElementById('data').textContent);
const svg = document.getElementById('viz');
const tooltip = document.getElementById('tooltip');
const detail = document.getElementById('detail');
const detailList = document.getElementById('detailList');
const rankPanel = document.getElementById('rankPanel');
const allYears = [...DATA.careerWorks, ...DATA.actorWorks].map(d => d.year).filter(Boolean);
const yearMin = Math.min(...allYears);
const yearMax = Math.max(...allYears);
const state = { view: 'timeline', mode: 'all', genre: 'All', query: '', y0: yearMin, y1: yearMax, focus: null };
const colors = { work:'#008c89', influencer:'#3b7c4a', collaborator:'#6e5aa8', influenced:'#e75d3c', gold:'#d99b1d', blue:'#2f72b7', rose:'#c74d78', ink:'#151515' };

const genres = ['All', ...Array.from(new Set([...DATA.careerWorks, ...DATA.actorWorks].map(d => d.genre).filter(Boolean))).sort()];
document.getElementById('genreSelect').innerHTML = genres.map(g => `<option>${escapeHtml(g)}</option>`).join('');
for (const id of ['yearStart','yearEnd']) {
  const el = document.getElementById(id);
  el.min = yearMin; el.max = yearMax; el.step = 1;
}
document.getElementById('yearStart').value = yearMin;
document.getElementById('yearEnd').value = yearMax;
document.getElementById('mWorks').textContent = DATA.careerWorks.length;
document.getElementById('mYears').textContent = `${yearMin}-${yearMax}`;
document.getElementById('mCollabs').textContent = DATA.collaborators.length;
document.getElementById('mReach').textContent = DATA.actorWorks.length;

document.getElementById('tabs').addEventListener('click', e => {
  const b = e.target.closest('button[data-view]'); if (!b) return;
  state.view = b.dataset.view;
  document.querySelectorAll('#tabs button').forEach(x => x.classList.toggle('active', x === b));
  render();
});
document.getElementById('modeGroup').addEventListener('click', e => {
  const b = e.target.closest('button[data-mode]'); if (!b) return;
  state.mode = b.dataset.mode;
  document.querySelectorAll('#modeGroup button').forEach(x => x.classList.toggle('active', x === b));
  render();
});
document.getElementById('searchBox').addEventListener('input', e => { state.query = e.target.value.trim().toLowerCase(); render(); });
document.getElementById('genreSelect').addEventListener('change', e => { state.genre = e.target.value; render(); });
document.getElementById('yearStart').addEventListener('input', updateYears);
document.getElementById('yearEnd').addEventListener('input', updateYears);
document.getElementById('themeBtn').addEventListener('click', () => document.body.classList.toggle('dark'));
document.getElementById('resetBtn').addEventListener('click', () => {
  state.mode = 'all'; state.genre = 'All'; state.query = ''; state.y0 = yearMin; state.y1 = yearMax; state.focus = null;
  document.getElementById('searchBox').value = '';
  document.getElementById('genreSelect').value = 'All';
  document.getElementById('yearStart').value = yearMin;
  document.getElementById('yearEnd').value = yearMax;
  document.querySelectorAll('#modeGroup button').forEach(x => x.classList.toggle('active', x.dataset.mode === 'all'));
  render();
});
document.getElementById('clearFocusBtn').addEventListener('click', () => { state.focus = null; render(); });

function updateYears() {
  let a = Number(document.getElementById('yearStart').value);
  let b = Number(document.getElementById('yearEnd').value);
  if (a > b) [a, b] = [b, a];
  state.y0 = a; state.y1 = b;
  document.getElementById('yearLabel').textContent = `${a}-${b}`;
  render();
}
function escapeHtml(s) { return String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])); }
function clear() { svg.innerHTML = ''; }
function el(name, attrs = {}, parent = svg) {
  const node = document.createElementNS('http://www.w3.org/2000/svg', name);
  Object.entries(attrs).forEach(([k,v]) => node.setAttribute(k, v));
  parent.appendChild(node);
  return node;
}
function scale(v, a, b, c, d) { return a === b ? (c+d)/2 : c + (v-a)*(d-c)/(b-a); }
function genreColor(g) {
  const palette = ['#008c89','#e75d3c','#d99b1d','#3b7c4a','#6e5aa8','#2f72b7','#c74d78','#7b5d37','#4b8f6b'];
  let h = 0; String(g || '').split('').forEach(ch => h = (h * 31 + ch.charCodeAt(0)) >>> 0);
  return palette[h % palette.length];
}
function matchText(row) {
  if (!state.query) return true;
  return Object.values(row).flat().join(' ').toLowerCase().includes(state.query);
}
function inYear(row) { return !row.year || (row.year >= state.y0 && row.year <= state.y1); }
function passes(row) {
  if (state.mode === 'notable' && !row.notable) return false;
  if (state.mode === 'oceanus' && row.genre !== 'Oceanus Folk') return false;
  if (state.genre !== 'All' && row.genre !== state.genre) return false;
  return inYear(row) && matchText(row);
}
function careerWorks() { return DATA.careerWorks.filter(passes); }
function actorWorks() { return DATA.actorWorks.filter(passes); }
function selectedClass(name) { return state.focus && String(name).toLowerCase().includes(state.focus) ? ' selected' : ''; }
function maybeDim(name) { return state.focus && !String(name).toLowerCase().includes(state.focus) ? ' dim' : ''; }
function showTip(event, title, lines) {
  tooltip.innerHTML = `<b>${escapeHtml(title)}</b>${lines.map(x => escapeHtml(x)).join('<br>')}`;
  tooltip.style.opacity = 1; tooltip.style.left = event.clientX + 'px'; tooltip.style.top = event.clientY + 'px';
}
function hideTip() { tooltip.style.opacity = 0; }
function setLegend(rows) {
  document.getElementById('legend').innerHTML = rows.map(r => `<span><i class="swatch" style="background:${r.c}"></i>${escapeHtml(r.t)}</span>`).join('');
}
function setDetail(title, sub, pills = [], items = []) {
  state.focus = String(title).toLowerCase();
  detail.querySelector('.detail-name').textContent = title;
  detail.querySelector('.detail-sub').textContent = sub;
  detail.querySelector('.pill-row').innerHTML = pills.map(p => `<span class="pill">${escapeHtml(p)}</span>`).join('');
  detailList.innerHTML = items.map(item => `<div class="item" data-name="${escapeHtml(item.title)}"><b>${escapeHtml(item.title)}</b>${escapeHtml(item.text)}</div>`).join('');
  detailList.querySelectorAll('.item').forEach(item => item.addEventListener('click', () => { state.query = item.dataset.name.toLowerCase(); document.getElementById('searchBox').value = item.dataset.name; render(); }));
  renderRanks();
}
function renderRanks() {
  const rows = state.view === 'collab' ? DATA.collaborators.slice(0,6) : state.view === 'spread' ? DATA.downstreamGenres.slice(0,6) : DATA.directlyInfluencedActors.map(a => ({name:a.name, count: DATA.actorWorks.filter(w => w.actor === a.name).length})).slice(0,6);
  const max = Math.max(1, ...rows.map(r => r.count || 1));
  rankPanel.innerHTML = rows.map((r,i) => `<div class="rank-row"><b>${i+1}</b><div><div>${escapeHtml(r.name || r.genre)}</div><div class="rank-bar" style="width:${Math.max(8, (r.count||1)/max*100)}%"></div></div><span>${r.count||1}</span></div>`).join('');
}
function textTrim(s, n=20) { return s.length > n ? s.slice(0, n-1) + '...' : s; }

function renderTimeline() {
  clear(); setLegend([{t:'Sailor work',c:colors.work},{t:'Downstream work',c:colors.coral},{t:'Notable ring',c:colors.ink}]);
  document.getElementById('stageTitle').textContent = 'Career Timeline';
  document.getElementById('stageNote').textContent = 'Drag the year handles, search, then click dots for evidence.';
  const works = careerWorks();
  const downstream = actorWorks();
  const left=72, right=970, mid=248, bottom=520, minY=state.y0-1, maxY=state.y1+1;
  for (let y=state.y0; y<=state.y1; y+=2) {
    const x=scale(y,minY,maxY,left,right);
    el('line',{x1:x,y1:64,x2:x,y2:560,class:'grid'});
    el('text',{x,y:586,class:'micro','text-anchor':'middle'}).textContent=y;
  }
  el('text',{x:left,y:44,class:'label'}).textContent='Sailor catalog';
  el('text',{x:left,y:396,class:'label'}).textContent='Works by directly influenced artists';
  el('line',{x1:left,y1:mid,x2:right,y2:mid,class:'axis'});
  el('line',{x1:left,y1:bottom,x2:right,y2:bottom,class:'axis'});
  downstream.forEach((d,i) => {
    const x=scale(d.year,minY,maxY,left,right), y=bottom-25-(i%8)*18, r=d.notable?7:4.5;
    const c=el('circle',{cx:x,cy:y,r,fill:genreColor(d.genre),opacity:.68,class:'bubble'+maybeDim(d.work)+selectedClass(d.work)});
    c.addEventListener('mouseenter',ev=>showTip(ev,d.work,[d.actor,`${d.year} / ${d.genre}`,d.roles.join(', ')]));
    c.addEventListener('mouseleave',hideTip);
    c.addEventListener('click',()=>setDetail(d.work,`${d.actor} / ${d.year} / ${d.genre}`,[...d.roles,d.notable?'notable':'catalog'],[]));
  });
  works.forEach((d,i) => {
    const x=scale(d.year,minY,maxY,left,right), y=mid-94+(i%6)*38, r=10+Math.sqrt(d.upstreamCount+d.downstreamCount+d.roles.length)*5;
    el('line',{x1:x,y1:y+r+2,x2:x,y2:mid,stroke:'var(--line)','stroke-width':1});
    const c=el('circle',{cx:x,cy:y,r,fill:genreColor(d.genre),opacity:.94,stroke:'#fff','stroke-width':2.4,class:'node'+maybeDim(d.name)+selectedClass(d.name)});
    c.addEventListener('mouseenter',ev=>showTip(ev,d.name,[`${d.year} / ${d.genre}`,d.roles.join(', '),`up ${d.upstreamCount} / down ${d.downstreamCount}`]));
    c.addEventListener('mouseleave',hideTip);
    c.addEventListener('click',()=>setDetail(d.name,`${d.year} / ${d.genre}`,[...d.roles,d.notable?'notable':'catalog'],[{title:'Influence activity',text:`${d.upstreamCount} upstream links and ${d.downstreamCount} direct downstream links.`}]));
    if (d.notable) el('circle',{cx:x,cy:y,r:r+5,fill:'none',stroke:'var(--ink)','stroke-width':1.2,opacity:.5});
    if (i%4===0) el('text',{x,y:y-r-8,class:'micro','text-anchor':'middle'}).textContent=textTrim(d.name,19);
  });
}

function renderNetwork() {
  clear(); setLegend([{t:'Influencer',c:colors.influencer},{t:'Collaborator',c:colors.collaborator},{t:'Influenced',c:colors.influenced},{t:'Work',c:colors.work}]);
  document.getElementById('stageTitle').textContent = 'Influence Network';
  document.getElementById('stageNote').textContent = 'Orbit layout: upstream left, collaborators lower right, downstream upper right.';
  const center={x:520,y:330}; const nodes=[{id:'sailor',name:'Sailor Shift',type:'center',x:center.x,y:center.y,r:34,color:'var(--ink)'}]; const links=[];
  DATA.topInfluencers.slice(0,14).forEach((d,i)=>{ const a=-2.75+i*.22; const n={id:'up'+i,name:d.name,type:'upstream',x:center.x+Math.cos(a)*360,y:center.y+Math.sin(a)*230,r:12+d.count*2,color:colors.influencer,data:d}; nodes.push(n); links.push([n.id,'sailor',d.count]); });
  careerWorks().slice(0,30).forEach((d,i)=>{ const a=-Math.PI/2+i*(Math.PI*2/30); const n={id:'work'+i,name:d.name,type:'work',x:center.x+Math.cos(a)*168,y:center.y+Math.sin(a)*136,r:d.notable?10:7,color:genreColor(d.genre),data:d}; nodes.push(n); links.push(['sailor',n.id,1]); });
  DATA.collaborators.slice(0,12).forEach((d,i)=>{ const a=.1+i*.22; const n={id:'co'+i,name:d.name,type:'collaborator',x:center.x+Math.cos(a)*392,y:center.y+Math.sin(a)*250,r:10+d.count*1.7,color:colors.collaborator,data:d}; nodes.push(n); links.push([n.id,'sailor',d.count]); });
  DATA.directlyInfluencedActors.forEach((d,i)=>{ const a=.78+i*.24; const n={id:'down'+i,name:d.name,type:'downstream',x:center.x+Math.cos(a)*420,y:center.y+Math.sin(a)*270,r:15,color:colors.influenced,data:d}; nodes.push(n); links.push(['sailor',n.id,1]); });
  const byId=Object.fromEntries(nodes.map(n=>[n.id,n]));
  links.forEach(([a,b,w])=>{ const s=byId[a],t=byId[b]; el('line',{x1:s.x,y1:s.y,x2:t.x,y2:t.y,class:'edge','stroke-width':Math.min(5,1+w*.42)}); });
  nodes.forEach(n=>{ const g=el('g',{class:'node'+maybeDim(n.name)+selectedClass(n.name)});
    el('circle',{cx:n.x,cy:n.y,r:n.r,fill:n.color,opacity:.94,stroke:'#fff','stroke-width':2},g);
    el('text',{x:n.x,y:n.y+n.r+14,class:'micro','text-anchor':'middle'},g).textContent=textTrim(n.name,21);
    g.addEventListener('mouseenter',ev=>showTip(ev,n.name,[n.type]));
    g.addEventListener('mouseleave',hideTip);
    g.addEventListener('click',()=>inspectNetworkNode(n));
  });
}
function inspectNetworkNode(n) {
  if (n.type === 'collaborator') setDetail(n.name,`${n.data.count} shared credits`,Object.keys(n.data.roles),Object.entries(n.data.roles).map(([k,v])=>({title:k,text:`${v} credits`})));
  else if (n.type === 'downstream') setDetail(n.name,`${n.data.edge} from Sailor Shift`,[n.data.type],DATA.actorWorks.filter(w=>w.actor===n.name).map(w=>({title:w.work,text:`${w.year} / ${w.genre}`})));
  else if (n.type === 'work') setDetail(n.name,`${n.data.year} / ${n.data.genre}`,n.data.roles,[{title:'Influence activity',text:`upstream ${n.data.upstreamCount}, downstream ${n.data.downstreamCount}`}]);
  else setDetail(n.name,n.type,[],[]);
}

function renderCollaborators() {
  clear(); setLegend([{t:'Performer',c:'#008c89'},{t:'Composer',c:'#e75d3c'},{t:'Lyricist',c:'#d99b1d'},{t:'Producer/Label',c:'#6e5aa8'}]);
  document.getElementById('stageTitle').textContent='Collaboration Engine';
  document.getElementById('stageNote').textContent='Stacked role credits reveal the stable production circle.';
  const roles=['PerformerOf','ComposerOf','LyricistOf','ProducerOf','RecordedBy','DistributedBy'], cols=['#008c89','#e75d3c','#d99b1d','#6e5aa8','#2f72b7','#3b7c4a'];
  const rows=DATA.collaborators.filter(matchText).slice(0,20), max=Math.max(...rows.map(r=>r.count),1);
  rows.forEach((d,i)=>{ const y=46+i*28; el('text',{x:40,y:y+15,class:'label'}).textContent=textTrim(d.name,26); let x=275;
    roles.forEach((role,ri)=>{ const v=d.roles[role]||0; if(!v)return; const w=scale(v,0,max,0,565); const r=el('rect',{x,y,width:w,height:19,rx:5,fill:cols[ri],class:'bar'+maybeDim(d.name)+selectedClass(d.name)});
      r.addEventListener('mouseenter',ev=>showTip(ev,d.name,[`${role}: ${v}`,`total: ${d.count}`]));
      r.addEventListener('mouseleave',hideTip);
      r.addEventListener('click',()=>setDetail(d.name,`${d.count} shared credits`,Object.keys(d.roles),Object.entries(d.roles).map(([k,v])=>({title:k,text:`${v} credits`}))));
      x+=w;
    });
    el('text',{x:x+8,y:y+15,class:'micro'}).textContent=d.count;
  });
}

function renderSpread() {
  clear(); setLegend([{t:'Genre volume',c:colors.blue},{t:'Year pulse',c:colors.influenced}]);
  document.getElementById('stageTitle').textContent='Downstream Spread';
  document.getElementById('stageNote').textContent='Click a genre or year to list the underlying downstream works.';
  const rows=DATA.downstreamGenres.filter(d=>state.genre==='All'||d.genre===state.genre).filter(matchText), max=Math.max(...rows.map(d=>d.count),1);
  rows.forEach((d,i)=>{ const y=76+i*45,w=scale(d.count,0,max,0,430); const r=el('rect',{x:70,y,width:w,height:29,rx:8,fill:genreColor(d.genre),opacity:.9,class:'bar'+selectedClass(d.genre)});
    el('text',{x:70,y:y-8,class:'micro'}).textContent=d.genre; el('text',{x:70+w+10,y:y+20,class:'label'}).textContent=d.count;
    r.addEventListener('mouseenter',ev=>showTip(ev,d.genre,[`${d.count} downstream works`]));
    r.addEventListener('mouseleave',hideTip);
    r.addEventListener('click',()=>setDetail(d.genre,`${d.count} downstream works`,[],DATA.actorWorks.filter(w=>w.genre===d.genre).map(w=>({title:w.work,text:`${w.actor} / ${w.year}`}))));
  });
  const ys=DATA.downstreamYears.filter(d=>d.year>=state.y0&&d.year<=state.y1), minY=Math.min(...ys.map(d=>d.year)), maxY=Math.max(...ys.map(d=>d.year)), maxC=Math.max(...ys.map(d=>d.count),1);
  let points=''; ys.forEach(d=>{ const x=scale(d.year,minY,maxY,575,945), y=scale(d.count,0,maxC,535,145); points+=`${x},${y} `; const dot=el('circle',{cx:x,cy:y,r:8+d.count*.7,fill:colors.influenced,opacity:.86,class:'bubble'});
    dot.addEventListener('mouseenter',ev=>showTip(ev,String(d.year),[`${d.count} works`]));
    dot.addEventListener('mouseleave',hideTip);
    dot.addEventListener('click',()=>setDetail(String(d.year),`${d.count} downstream works`,[],DATA.actorWorks.filter(w=>w.year===d.year).map(w=>({title:w.work,text:`${w.actor} / ${w.genre}`}))));
    el('text',{x,y:566,class:'micro','text-anchor':'middle'}).textContent=d.year;
  });
  el('polyline',{points,fill:'none',stroke:'var(--ink)','stroke-width':3,'stroke-linejoin':'round'});
}

function renderMatrix() {
  clear(); setLegend([{t:'More works',c:colors.gold},{t:'Actor x genre',c:colors.teal}]);
  document.getElementById('stageTitle').textContent='Influence Matrix';
  document.getElementById('stageNote').textContent='Rows are directly influenced artists; columns are genres in their later catalogs.';
  const actors=DATA.directlyInfluencedActors.map(a=>a.name);
  const genres=Array.from(new Set(actorWorks().map(w=>w.genre))).sort();
  const counts={}; actorWorks().forEach(w=>{ const k=w.actor+'||'+w.genre; counts[k]=(counts[k]||0)+1; });
  const left=205, top=92, cw=Math.min(86, 710/Math.max(1,genres.length)), ch=46, max=Math.max(1,...Object.values(counts));
  genres.forEach((g,i)=>{ el('text',{x:left+i*cw+cw/2,y:60,class:'micro','text-anchor':'middle',transform:`rotate(-28 ${left+i*cw+cw/2} 60)`}).textContent=textTrim(g,14); });
  actors.forEach((a,ri)=>{ const y=top+ri*ch; el('text',{x:38,y:y+28,class:'label'}).textContent=textTrim(a,23);
    genres.forEach((g,ci)=>{ const v=counts[a+'||'+g]||0; const opacity=v? .25+v/max*.7 : .06; const rect=el('rect',{x:left+ci*cw,y,width:cw-6,height:ch-8,rx:7,fill:v?genreColor(g):'var(--line)',opacity,class:'cell'});
      if(v){ rect.addEventListener('mouseenter',ev=>showTip(ev,`${a} x ${g}`,[`${v} works`])); rect.addEventListener('mouseleave',hideTip); rect.addEventListener('click',()=>setDetail(`${a} / ${g}`,`${v} works`,[],DATA.actorWorks.filter(w=>w.actor===a&&w.genre===g).map(w=>({title:w.work,text:`${w.year} / ${w.roles.join(', ')}`})))); }
      if(v) el('text',{x:left+ci*cw+cw/2,y:y+25,class:'micro','text-anchor':'middle'}).textContent=v;
    });
  });
}

function render() {
  renderRanks();
  if (state.view === 'timeline') renderTimeline();
  if (state.view === 'network') renderNetwork();
  if (state.view === 'collab') renderCollaborators();
  if (state.view === 'spread') renderSpread();
  if (state.view === 'matrix') renderMatrix();
}
render();
</script>
</body>
</html>
"""

out.write_text(template.replace("__DATA__", json.dumps(data, ensure_ascii=False)), encoding="utf-8")
print(out)
