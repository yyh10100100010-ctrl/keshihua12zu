(function () {
  const page = document.getElementById('q2GenreRadialPage');
  if (!page) return;

  const genres = [
    { name: 'Indie Folk', count: 82, share: 32.4, layer: 'core', color: '#8d6bff', angle: -90, radius: .54, size: 84, zh: '核心影响层', note: '占据主导地位，是 Oceanus Folk 最核心的灵感来源。' },
    { name: 'Dream Pop', count: 15, share: 11.6, layer: 'secondary', color: '#ff6fc9', angle: -158, radius: .72, size: 58, zh: '次级影响层', note: '与 Synthwave 共同构成次级影响层，为作品注入氛围与电子质感。' },
    { name: 'Synthwave', count: 15, share: 8.9, layer: 'secondary', color: '#48ede6', angle: -186, radius: .68, size: 56, zh: '次级影响层', note: '带来霓虹式电子脉冲，让 Oceanus Folk 在 Sailor Shift 阶段更具当代感。' },
    { name: 'Doom Metal', count: 12, share: 6.3, layer: 'secondary', color: '#a463ff', angle: -222, radius: .66, size: 54, zh: '次级影响层', note: '提供更深色的重量和戏剧性，是情绪张力的重要来源。' },
    { name: 'Synthpop', count: 9, share: 5.2, layer: 'long', color: '#ffbd55', angle: -246, radius: .72, size: 48, zh: '长尾影响层', note: '补充旋律性电子结构，使部分作品更容易传播。' },
    { name: 'Desert Rock', count: 8, share: 4.6, layer: 'long', color: '#48c8ff', angle: -270, radius: .66, size: 46, zh: '长尾影响层', note: '贡献开阔、干燥、带有公路感的吉他色彩。' },
    { name: 'Indie Rock', count: 7, share: 4.1, layer: 'long', color: '#ff7b97', angle: -306, radius: .72, size: 46, zh: '长尾影响层', note: '把独立摇滚的乐队能量嵌入 folk 内核。' },
    { name: 'Psychedelic Rock', count: 7, share: 3.6, layer: 'long', color: '#b9ff91', angle: -334, radius: .75, size: 44, zh: '长尾影响层', note: '扩展声场边界，增加迷幻和空间感。' },
    { name: 'Alternative Rock', count: 5, share: .5, layer: 'micro', color: '#cffe9b', angle: -342, radius: .98, size: 14, zh: '微量影响', note: '微弱但可识别的现代摇滚边缘。' },
    { name: 'Americana', count: 4, share: .6, layer: 'micro', color: '#ffd67b', angle: -350, radius: .98, size: 14, zh: '微量影响', note: '强化根源叙事和传统器乐底色。' },
    { name: 'Space Rock', count: 4, share: .6, layer: 'micro', color: '#9edaff', angle: -360, radius: .98, size: 14, zh: '微量影响', note: '带来回声、延展和宇宙感声场。' },
    { name: 'Blues Rock', count: 3, share: .7, layer: 'micro', color: '#c7d9ff', angle: -372, radius: .98, size: 13, zh: '微量影响', note: '提供更粗粝的吉他语汇。' },
    { name: 'Southern Gothic Rock', count: 3, share: .8, layer: 'micro', color: '#e8cfff', angle: -384, radius: .98, size: 13, zh: '微量影响', note: '带入阴郁叙事和哥特地域氛围。' },
    { name: 'Symphonic Metal', count: 3, share: .8, layer: 'micro', color: '#ffe0a6', angle: -396, radius: .98, size: 13, zh: '微量影响', note: '微量的交响化重量，提升少数作品的戏剧感。' },
    { name: 'Post-Apocalyptic Folk', count: 2, share: .8, layer: 'micro', color: '#ffc98d', angle: -410, radius: .98, size: 12, zh: '微量影响', note: '稀疏、废土式的民谣想象。' },
    { name: 'Lo-Fi Electronica', count: 1, share: .8, layer: 'micro', color: '#ffe8b8', angle: -424, radius: .98, size: 11, zh: '微量影响', note: '提供亲密的数字噪声和低保真质地。' },
    { name: 'Avant-Garde Folk', count: 1, share: .9, layer: 'micro', color: '#ffe2ae', angle: -438, radius: .98, size: 11, zh: '微量影响', note: '代表实验民谣边界。' },
    { name: 'Emo/Pop Punk', count: 1, share: 1.1, layer: 'micro', color: '#ffd0a8', angle: -452, radius: .98, size: 11, zh: '微量影响', note: '带来直接、情绪化的旋律冲击。' },
    { name: 'Indie Pop', count: 1, share: 1.5, layer: 'micro', color: '#ffe8b8', angle: -466, radius: .98, size: 11, zh: '微量影响', note: '在少量作品中提供轻盈 hook。' },
  ];

  const layerInfo = {
    all: { label: 'All Layers', zh: '全部层级', color: '#8fd9ff' },
    core: { label: 'Core Influence', zh: '核心影响层', color: '#8d6bff' },
    secondary: { label: 'Secondary Layer', zh: '次级影响层', color: '#48ede6' },
    long: { label: 'Long-tail Layer', zh: '长尾影响层', color: '#ffbd55' },
    micro: { label: 'Micro Influence', zh: '微量影响', color: '#b8c4d7' },
  };

  const years = [
    [1900, 0], [1930, 2], [1960, 4], [1980, 6], [2004, 8],
    [2017, 18], [2023, 45], [2024, 20],
  ];

  const state = {
    selected: 0,
    view: 'radial',
    layer: 'all',
    metric: 'count',
    year: 2024,
    strength: 84,
    zoom: 1,
    railY: 0,
    playing: false,
    ready: false,
    pulse: 0,
  };

  let raf = 0;
  let timer = 0;
  let hitNodes = [];
  let lastPointer = { x: 0, y: 0 };

  page.innerHTML = `
    <div class="of23-shell">
      <header class="of23-header">
        <div class="of23-brand">
          <div class="of23-orbit" aria-hidden="true"><span></span></div>
          <div>
            <h2>Genres Influencing Oceanus Folk</h2>
            <p>Contemporary Inspirations of Oceanus Folk</p>
          </div>
        </div>
        <nav class="of23-tabs" aria-label="Task 2.3 view modes">
          <button type="button" class="active" data-of23-view="radial"><i>◎</i>Radial View</button>
          <button type="button" data-of23-view="constellation"><i>⌘</i>Constellation View</button>
          <button type="button" data-of23-view="flow"><i>✣</i>Influence Flow</button>
          <button type="button" data-of23-view="timeline"><i>◷</i>Timeline</button>
        </nav>
        <button type="button" class="of23-help" data-of23-help>?</button>
      </header>

      <main class="of23-main">
        <aside class="of23-left">
          <section class="of23-panel of23-controls">
            <h3>视图控制 <span>View Controls</span></h3>
            <button type="button" class="active" data-of23-view="radial"><b>☷</b><span>总览<small>Overview</small></span></button>
            <button type="button" data-of23-view="constellation"><b>⌾</b><span>聚焦<small>Focus</small></span></button>
            <button type="button" data-of23-view="flow"><b>▽</b><span>筛选<small>Filter</small></span></button>
            <button type="button" data-of23-view="timeline"><b>▦</b><span>对比<small>Compare</small></span></button>
            <button type="button" data-of23-reset><b>↺</b><span>重置<small>Reset</small></span></button>
          </section>

          <section class="of23-panel of23-time">
            <h3>时间维度 <span>Time Dimension</span></h3>
            <div class="of23-time-row">
              <button type="button" id="of23Play">▶</button>
              <input id="of23Year" type="range" min="1900" max="2024" step="1" value="2024">
            </div>
            <div class="of23-time-label"><span>1900</span><strong id="of23YearText">2024</strong></div>
          </section>

          <section class="of23-panel of23-legend">
            <h3>图例 <span>Legend</span></h3>
            <button type="button" data-of23-layer="core"><i style="--dot:#8d6bff"></i><span>核心影响层<small>Core Influence</small></span></button>
            <button type="button" data-of23-layer="secondary"><i style="--dot:#48ede6"></i><span>次级影响层<small>Secondary Layer</small></span></button>
            <button type="button" data-of23-layer="long"><i style="--dot:#ffbd55"></i><span>长尾影响层<small>Long-tail Layer</small></span></button>
            <button type="button" data-of23-layer="micro"><i style="--dot:#aab5c6"></i><span>微量影响<small>Micro Influence</small></span></button>
            <label>连接强度 <small>Link Strength</small><input id="of23Strength" type="range" min="25" max="100" value="84"></label>
          </section>
        </aside>

        <section class="of23-stage">
          <canvas id="of23Canvas"></canvas>
          <div class="of23-hit-layer" id="of23Hits"></div>
          <article class="of23-float-card" id="of23FloatCard"></article>
          <div class="of23-minimap">
            <canvas id="of23Mini"></canvas>
            <button type="button" data-of23-zoom="in">+</button>
            <button type="button" data-of23-zoom="out">−</button>
            <button type="button" data-of23-zoom="reset">⛶</button>
          </div>
        </section>

        <aside class="of23-right">
          <section class="of23-panel of23-insights">
            <h3>洞察 <span>Insights</span></h3>
            <div id="of23Insights"></div>
          </section>
          <section class="of23-panel of23-metrics">
            <h3>关键指标 <span>Key Metrics</span></h3>
            <div id="of23Metrics"></div>
          </section>
          <section class="of23-panel of23-distribution">
            <h3>层级分布 <span>Layer Distribution</span></h3>
            <div class="of23-donut-wrap">
              <canvas id="of23Donut"></canvas>
              <div id="of23DonutLegend"></div>
            </div>
          </section>
        </aside>
      </main>

      <footer class="of23-footer">
        <button type="button" data-of23-back>back</button>
        <div class="of23-status" id="of23Status"></div>
        <button type="button" data-of23-next>next</button>
      </footer>
      <div class="of23-rail-scroll" aria-label="Scroll right data panel">
        <button type="button" data-of23-scroll="up">▲</button>
        <button type="button" data-of23-scroll="down">▼</button>
      </div>
    </div>
  `;

  const canvas = document.getElementById('of23Canvas');
  const hits = document.getElementById('of23Hits');
  const floatCard = document.getElementById('of23FloatCard');

  function selectedGenre() {
    return genres[state.selected] || genres[0];
  }

  function setupCanvas(target) {
    const rect = target.getBoundingClientRect();
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    target.width = Math.max(1, Math.floor(rect.width * dpr));
    target.height = Math.max(1, Math.floor(rect.height * dpr));
    const ctx = target.getContext('2d');
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    return { ctx, w: rect.width, h: rect.height };
  }

  function hexToRgba(hex, alpha) {
    const clean = hex.replace('#', '');
    const value = parseInt(clean, 16);
    return `rgba(${(value >> 16) & 255},${(value >> 8) & 255},${value & 255},${alpha})`;
  }

  function polar(cx, cy, radius, deg) {
    const rad = deg * Math.PI / 180;
    return { x: cx + Math.cos(rad) * radius, y: cy + Math.sin(rad) * radius };
  }

  function roundRect(ctx, x, y, w, h, r) {
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.arcTo(x + w, y, x + w, y + h, r);
    ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r);
    ctx.arcTo(x, y, x + w, y, r);
    ctx.closePath();
  }

  function drawStarfield(ctx, w, h) {
    const drift = state.pulse * .06;
    for (let i = 0; i < 260; i += 1) {
      const x = (i * 113.31 + drift * (i % 7 + 1)) % w;
      const y = (i * 47.77 + Math.sin(i * 3.2) * 90 + drift) % h;
      const bright = i % 17 === 0;
      ctx.fillStyle = bright ? 'rgba(235,248,255,.76)' : `rgba(170,220,255,${.10 + (i % 9) * .035})`;
      ctx.fillRect(x, y, bright ? 2 : 1, bright ? 2 : 1);
    }
  }

  function genrePosition(item, cx, cy, r) {
    const scale = state.view === 'constellation'
      ? item.radius + Math.sin((state.pulse + item.count) / 38) * .045
      : state.view === 'flow'
        ? item.radius * .92
        : item.radius;
    if (state.view === 'timeline') {
      const index = genres.indexOf(item);
      const row = index < 9 ? -1 : 1;
      return {
        x: cx - r * .72 + (index % 9) * r * .18,
        y: cy + row * r * .38 + Math.sin(state.pulse / 24 + index) * 8,
      };
    }
    return polar(cx, cy, r * scale * state.zoom, item.angle + (state.view === 'constellation' ? Math.sin(state.pulse / 50) * 3 : 0));
  }

  function isDimmed(item) {
    return state.layer !== 'all' && item.layer !== state.layer;
  }

  function drawPath(ctx, from, to, item, active, cx, cy, r) {
    const alpha = isDimmed(item) ? .12 : active ? .96 : .48;
    const wave = Math.sin(state.pulse / 18 + item.count) * r * .08;
    const cp1 = { x: (from.x + cx) / 2 + wave, y: (from.y + cy) / 2 - r * .12 };
    const cp2 = { x: (to.x + cx) / 2 - wave, y: (to.y + cy) / 2 + r * .08 };
    ctx.save();
    ctx.strokeStyle = hexToRgba(item.color, alpha * state.strength / 100);
    ctx.lineWidth = active ? 4.2 : item.layer === 'micro' ? 1 : 2.2;
    ctx.shadowColor = item.color;
    ctx.shadowBlur = active ? 24 : 10;
    ctx.beginPath();
    ctx.moveTo(from.x, from.y);
    ctx.bezierCurveTo(cp1.x, cp1.y, cp2.x, cp2.y, to.x, to.y);
    ctx.stroke();
    if (state.view === 'flow' || active || state.playing) {
      const t = ((state.pulse * (active ? 1.8 : 1.1) + genres.indexOf(item) * 11) % 100) / 100;
      const dot = cubicPoint(from, cp1, cp2, to, t);
      ctx.fillStyle = '#fff';
      ctx.shadowBlur = active ? 28 : 16;
      ctx.beginPath();
      ctx.arc(dot.x, dot.y, active ? 4.5 : 2.4, 0, Math.PI * 2);
      ctx.fill();
    }
    ctx.restore();
  }

  function cubicPoint(p0, p1, p2, p3, t) {
    const u = 1 - t;
    return {
      x: u ** 3 * p0.x + 3 * u ** 2 * t * p1.x + 3 * u * t ** 2 * p2.x + t ** 3 * p3.x,
      y: u ** 3 * p0.y + 3 * u ** 2 * t * p1.y + 3 * u * t ** 2 * p2.y + t ** 3 * p3.y,
    };
  }

  function drawBigArc(ctx, cx, cy, r) {
    const item = genres[0];
    const start = -154 * Math.PI / 180;
    const end = -38 * Math.PI / 180;
    ctx.save();
    ctx.beginPath();
    ctx.arc(cx, cy, r * .92, start, end);
    ctx.arc(cx, cy, r * .58, end, start, true);
    ctx.closePath();
    const grad = ctx.createRadialGradient(cx, cy, r * .35, cx, cy, r);
    grad.addColorStop(0, 'rgba(141,107,255,.10)');
    grad.addColorStop(.72, 'rgba(141,107,255,.30)');
    grad.addColorStop(1, 'rgba(141,107,255,.56)');
    ctx.fillStyle = grad;
    ctx.shadowColor = item.color;
    ctx.shadowBlur = 38;
    ctx.fill();
    ctx.lineWidth = 2;
    ctx.strokeStyle = 'rgba(190,175,255,.98)';
    ctx.stroke();
    ctx.shadowBlur = 0;
    ctx.fillStyle = '#fff';
    ctx.font = `700 ${Math.max(22, r * .075)}px Georgia, serif`;
    ctx.textAlign = 'center';
    ctx.fillText('Indie Folk', cx, cy - r * .61);
    ctx.font = `500 ${Math.max(13, r * .035)}px Georgia, serif`;
    ctx.fillText(`${item.share.toFixed(1)}%`, cx, cy - r * .54);
    ctx.restore();
  }

  function drawRadial() {
    const { ctx, w, h } = setupCanvas(canvas);
    const cx = w * .49;
    const cy = h * .53;
    const r = Math.min(w * .42, h * .47);
    const centerR = r * .18;
    hitNodes = [];
    ctx.clearRect(0, 0, w, h);
    drawStarfield(ctx, w, h);

    ctx.save();
    ctx.translate(cx, cy);
    for (let rr = r * .20; rr <= r * 1.02; rr += r * .075) {
      ctx.strokeStyle = `rgba(120,190,255,${rr % 3 ? .10 : .18})`;
      ctx.beginPath();
      ctx.arc(0, 0, rr, 0, Math.PI * 2);
      ctx.stroke();
    }
    for (let deg = 0; deg < 360; deg += 10) {
      const major = deg % 30 === 0;
      const p1 = polar(0, 0, r * .96, deg);
      const p2 = polar(0, 0, r * (major ? 1.04 : 1.0), deg);
      ctx.strokeStyle = major ? 'rgba(205,225,255,.34)' : 'rgba(205,225,255,.14)';
      ctx.beginPath();
      ctx.moveTo(p1.x, p1.y);
      ctx.lineTo(p2.x, p2.y);
      ctx.stroke();
      if (major) {
        ctx.fillStyle = 'rgba(210,225,255,.45)';
        ctx.font = '10px Inter, system-ui, sans-serif';
        ctx.textAlign = 'center';
        const label = polar(0, 0, r * 1.08, deg);
        ctx.fillText(String((deg + 360) % 360).padStart(2, '0'), label.x, label.y);
      }
    }
    ctx.restore();

    drawBigArc(ctx, cx, cy, r);

    const center = { x: cx, y: cy };
    genres.slice(1).forEach((item, index) => {
      const realIndex = index + 1;
      const pos = genrePosition(item, cx, cy, r);
      const active = realIndex === state.selected;
      drawPath(ctx, pos, center, item, active, cx, cy, r);
    });
    drawPath(ctx, { x: cx, y: cy - r * .58 }, center, genres[0], state.selected === 0, cx, cy, r);

    ctx.save();
    const globe = ctx.createRadialGradient(cx - centerR * .25, cy - centerR * .30, 2, cx, cy, centerR * 1.45);
    globe.addColorStop(0, 'rgba(150,230,255,.92)');
    globe.addColorStop(.25, 'rgba(36,138,220,.40)');
    globe.addColorStop(.70, 'rgba(7,30,58,.92)');
    globe.addColorStop(1, 'rgba(0,4,12,.96)');
    ctx.fillStyle = globe;
    ctx.shadowColor = '#6fd8ff';
    ctx.shadowBlur = 34;
    ctx.beginPath();
    ctx.arc(cx, cy, centerR, 0, Math.PI * 2);
    ctx.fill();
    ctx.lineWidth = 2;
    ctx.strokeStyle = 'rgba(183,235,255,.88)';
    ctx.stroke();
    ctx.shadowBlur = 0;
    ctx.strokeStyle = 'rgba(135,210,255,.22)';
    for (let i = -2; i <= 2; i += 1) {
      ctx.beginPath();
      ctx.ellipse(cx, cy, centerR * .88, centerR * (.18 + Math.abs(i) * .12), 0, 0, Math.PI * 2);
      ctx.stroke();
    }
    ctx.fillStyle = '#fff';
    ctx.font = `700 ${Math.max(28, r * .078)}px Georgia, serif`;
    ctx.textAlign = 'center';
    ctx.fillText('Oceanus', cx, cy - 10);
    ctx.fillText('Folk', cx, cy + 30);
    ctx.font = `500 ${Math.max(13, r * .03)}px Georgia, serif`;
    ctx.fillStyle = 'rgba(220,245,255,.80)';
    ctx.fillText('海洋民谣', cx, cy + 58);
    ctx.restore();

    genres.forEach((item, index) => {
      if (index === 0) {
        hitNodes.push({ index, x: cx, y: cy - r * .69, radius: r * .25 });
        return;
      }
      const pos = genrePosition(item, cx, cy, r);
      const active = index === state.selected;
      const dim = isDimmed(item);
      const nodeR = item.size * (active ? 1.14 : 1) * state.zoom;
      const nodeAlpha = dim ? .24 : 1;
      ctx.save();
      ctx.globalAlpha = nodeAlpha;
      const glow = ctx.createRadialGradient(pos.x, pos.y, 0, pos.x, pos.y, nodeR * 1.9);
      glow.addColorStop(0, hexToRgba(item.color, .80));
      glow.addColorStop(.35, hexToRgba(item.color, .35));
      glow.addColorStop(1, hexToRgba(item.color, 0));
      ctx.fillStyle = glow;
      ctx.beginPath();
      ctx.arc(pos.x, pos.y, nodeR * 1.9, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = hexToRgba(item.color, .34);
      ctx.strokeStyle = hexToRgba(item.color, active ? .98 : .70);
      ctx.lineWidth = active ? 2.6 : 1.3;
      ctx.shadowColor = item.color;
      ctx.shadowBlur = active ? 28 + Math.sin(state.pulse / 9) * 6 : 14;
      ctx.beginPath();
      ctx.arc(pos.x, pos.y, nodeR, 0, Math.PI * 2);
      ctx.fill();
      ctx.stroke();
      ctx.shadowBlur = 0;
      if (item.layer !== 'micro') {
        ctx.fillStyle = '#fff';
        ctx.font = active ? '700 18px Georgia, serif' : '700 15px Georgia, serif';
        ctx.textAlign = 'center';
        ctx.fillText(item.name, pos.x, pos.y - 2);
        ctx.font = '700 13px Inter, system-ui, sans-serif';
        ctx.fillStyle = item.color;
        ctx.fillText(`${item.count} | ${item.share.toFixed(1)}%`, pos.x, pos.y + 20);
      } else {
        const labelX = cx + r * 1.10;
        const alignY = pos.y;
        ctx.strokeStyle = hexToRgba(item.color, .45);
        ctx.beginPath();
        ctx.moveTo(pos.x, pos.y);
        ctx.lineTo(labelX - 10, alignY);
        ctx.stroke();
        ctx.fillStyle = 'rgba(246,249,255,.88)';
        ctx.font = active ? '800 13px Inter, system-ui, sans-serif' : '700 12px Inter, system-ui, sans-serif';
        ctx.textAlign = 'left';
        ctx.fillText(item.name, labelX, alignY - 4);
        ctx.fillStyle = item.color;
        ctx.fillText(`${item.count} | ${item.share.toFixed(1)}%`, labelX, alignY + 13);
      }
      ctx.restore();
      hitNodes.push({ index, x: pos.x, y: pos.y, radius: Math.max(nodeR + 12, 26) });
    });

    renderHitButtons();
    drawMini();
  }

  function renderHitButtons() {
    hits.innerHTML = hitNodes.map((node) => {
      const item = genres[node.index];
      return `<button type="button" class="${node.index === state.selected ? 'active' : ''}" data-of23-genre="${node.index}" style="left:${node.x - node.radius}px;top:${node.y - node.radius}px;width:${node.radius * 2}px;height:${node.radius * 2}px" title="${item.name}: ${item.count}, ${item.share.toFixed(1)}%"></button>`;
    }).join('');
  }

  function drawMini() {
    const mini = document.getElementById('of23Mini');
    const { ctx, w, h } = setupCanvas(mini);
    const cx = w * .50;
    const cy = h * .54;
    const r = Math.min(w, h) * .39;
    ctx.clearRect(0, 0, w, h);
    ctx.strokeStyle = 'rgba(180,210,255,.20)';
    for (let i = 1; i <= 4; i += 1) {
      ctx.beginPath();
      ctx.arc(cx, cy, r * i / 4, 0, Math.PI * 2);
      ctx.stroke();
    }
    genres.forEach((item, index) => {
      const pos = index === 0 ? { x: cx, y: cy - r * .70 } : polar(cx, cy, r * item.radius, item.angle);
      ctx.fillStyle = index === state.selected ? '#fff' : item.color;
      ctx.beginPath();
      ctx.arc(pos.x, pos.y, index === state.selected ? 4 : 2.3, 0, Math.PI * 2);
      ctx.fill();
    });
  }

  function drawDonut() {
    const donut = document.getElementById('of23Donut');
    const { ctx, w, h } = setupCanvas(donut);
    const slices = [
      ['core', 32.4], ['secondary', 33.8], ['long', 27.0], ['micro', 6.8],
    ];
    let start = -Math.PI / 2;
    ctx.clearRect(0, 0, w, h);
    slices.forEach(([layer, value]) => {
      const angle = value / 100 * Math.PI * 2;
      ctx.beginPath();
      ctx.moveTo(w / 2, h / 2);
      ctx.arc(w / 2, h / 2, Math.min(w, h) * .48, start, start + angle);
      ctx.closePath();
      ctx.fillStyle = layerInfo[layer].color;
      ctx.shadowColor = layerInfo[layer].color;
      ctx.shadowBlur = 12;
      ctx.fill();
      start += angle;
    });
    ctx.globalCompositeOperation = 'destination-out';
    ctx.beginPath();
    ctx.arc(w / 2, h / 2, Math.min(w, h) * .28, 0, Math.PI * 2);
    ctx.fill();
    ctx.globalCompositeOperation = 'source-over';
    ctx.fillStyle = '#fff';
    ctx.textAlign = 'center';
    ctx.font = '700 18px Georgia, serif';
    ctx.fillText('19', w / 2, h / 2);
    ctx.font = '12px Georgia, serif';
    ctx.fillText('Genres', w / 2, h / 2 + 18);
    document.getElementById('of23DonutLegend').innerHTML = slices.map(([layer, value]) => {
      return `<button type="button" data-of23-layer="${layer}" style="--dot:${layerInfo[layer].color}"><span>${layerInfo[layer].zh}</span><b>${value.toFixed(1)}%</b></button>`;
    }).join('');
  }

  function updatePanels() {
    const item = selectedGenre();
    const rank = genres.findIndex((entry) => entry.name === item.name) + 1;
    const layerItems = genres.filter((entry) => entry.layer === item.layer);
    const layerCount = layerItems.reduce((sum, entry) => sum + entry.count, 0);
    const layerShare = layerItems.reduce((sum, entry) => sum + entry.share, 0);
    const layerContribution = layerCount ? item.count / layerCount * 100 : 0;
    const strongestInLayer = layerItems.reduce((best, entry) => entry.count > best.count ? entry : best, layerItems[0] || item);
    const related = layerItems
      .filter((entry) => entry.name !== item.name)
      .slice(0, 3)
      .map((entry) => `${entry.name}: ${entry.count} / ${entry.share.toFixed(1)}%`)
      .join(' · ') || 'No peer genre in this layer';
    document.getElementById('of23Insights').innerHTML = `
      <article style="--accent:${item.color}">
        <i></i><div><b>${item.name} 占据主导地位</b><p>${item.note}</p></div>
      </article>
      <article style="--accent:#48ede6">
        <i></i><div><b>Dream Pop 与 Synthwave 构成次级影响层</b><p>两者合计影响力为 20.5%，为作品注入氛围与电子质感。</p></div>
      </article>
      <article style="--accent:#ffbd55">
        <i></i><div><b>长尾影响拓展声音边界</b><p>多元小众流派共同丰富了 Oceanus Folk 的声学光谱与情绪维度。</p></div>
      </article>
    `;
    document.getElementById('of23Metrics').innerHTML = `
      <div><span>总影响流派<small>Total Genres</small></span><b>19</b></div>
      <div><span>主导流派<small>Dominant Genre</small></span><b>Indie Folk</b></div>
      <div><span>影响集中度<small>Concentration (HHI)</small></span><b>0.214</b></div>
      <div><span>多样性指数<small>Diversity Index</small></span><b>2.48</b></div>
    `;
    floatCard.innerHTML = `
      <header><b>${item.name}</b><span>${state.metric === 'share' ? item.share.toFixed(1) + '%' : item.count}</span></header>
      <div class="of23-spark"></div>
      <p>${item.zh} · ${item.note}</p>
      <footer><span>排名 #${rank}</span><span>${item.count} influence count</span></footer>
    `;
    document.getElementById('of23Insights').innerHTML = `
      <article style="--accent:${item.color}">
        <i></i><div><b>${item.name} selected</b><p>Influence Count: <strong>${item.count}</strong>; Share: <strong>${item.share.toFixed(1)}%</strong>; Layer: <strong>${item.zh}</strong>.</p></div>
      </article>
      <article style="--accent:${layerInfo[item.layer].color}">
        <i></i><div><b>${item.zh} layer detail</b><p>This layer totals <strong>${layerCount}</strong> influence counts and <strong>${layerShare.toFixed(1)}%</strong> combined share. ${item.name} contributes <strong>${layerContribution.toFixed(1)}%</strong> of this layer's count.</p></div>
      </article>
      <article style="--accent:${strongestInLayer.color}">
        <i></i><div><b>Peer comparison</b><p>Strongest in this layer: <strong>${strongestInLayer.name}</strong> (${strongestInLayer.count} / ${strongestInLayer.share.toFixed(1)}%). Nearby genres: ${related}.</p></div>
      </article>
      <article style="--accent:#ffbd55">
        <i></i><div><b>Interpretation</b><p>${item.note}</p></div>
      </article>
    `;
    document.getElementById('of23Metrics').innerHTML = `
      <div><span>Selected Genre<small>Clicked node</small></span><b>${item.name}</b></div>
      <div><span>Influence Count<small>Exact value</small></span><b>${item.count}</b></div>
      <div><span>Influence Share<small>Percent value</small></span><b>${item.share.toFixed(1)}%</b></div>
      <div><span>Layer<small>${layerInfo[item.layer].label}</small></span><b>${item.zh}</b></div>
      <div><span>Layer Contribution<small>Within selected layer</small></span><b>${layerContribution.toFixed(1)}%</b></div>
      <div><span>Count Rank<small>Among 19 genres</small></span><b>#${rank}</b></div>
    `;
    floatCard.innerHTML = `
      <header><b>${item.name}</b><span>${item.count} | ${item.share.toFixed(1)}%</span></header>
      <div class="of23-spark"></div>
      <p>${item.zh} · ${item.note}</p>
      <footer><span>Layer ${layerContribution.toFixed(1)}%</span><span>Rank #${rank}</span></footer>
    `;
    floatCard.style.setProperty('--accent', item.color);
    floatCard.classList.add('visible');
    document.getElementById('of23YearText').textContent = state.year;
    document.getElementById('of23Year').value = state.year;
    document.getElementById('of23Status').textContent = `${item.name}: ${item.count} influence count, ${item.share.toFixed(1)}%, ${item.zh}`;
    drawDonut();
    requestAnimationFrame(applyRightRail);
  }

  function setView(view) {
    state.view = view;
    page.querySelectorAll('[data-of23-view]').forEach((button) => {
      button.classList.toggle('active', button.dataset.of23View === view);
    });
    if (view === 'constellation') state.zoom = Math.max(state.zoom, 1.08);
    if (view === 'radial') state.zoom = 1;
    drawRadial();
    updatePanels();
  }

  function setLayer(layer) {
    state.layer = layer;
    page.querySelectorAll('[data-of23-layer]').forEach((button) => {
      button.classList.toggle('active', button.dataset.of23Layer === layer);
    });
    const layerSelect = document.getElementById('of23LayerSelect');
    if (layerSelect) layerSelect.value = layer;
    if (layer !== 'all' && selectedGenre().layer !== layer) {
      const next = genres.findIndex((item) => item.layer === layer);
      if (next >= 0) state.selected = next;
    }
    drawRadial();
    updatePanels();
  }

  function setMetric(metric) {
    state.metric = metric;
    drawRadial();
    updatePanels();
  }

  function selectGenre(index) {
    state.selected = Math.max(0, Math.min(genres.length - 1, Number(index)));
    drawRadial();
    updatePanels();
  }

  function setYear(year) {
    state.year = Math.max(1900, Math.min(2024, Number(year)));
    const ratio = (state.year - 1900) / 124;
    state.selected = Math.min(genres.length - 1, Math.max(0, Math.round(ratio * (genres.length - 1))));
    drawRadial();
    updatePanels();
  }

  function togglePlay() {
    state.playing = !state.playing;
    const button = document.getElementById('of23Play');
    button.textContent = state.playing ? 'Ⅱ' : '▶';
    clearInterval(timer);
    if (!state.playing) return;
    timer = setInterval(() => {
      const next = state.selected >= genres.length - 1 ? 0 : state.selected + 1;
      state.selected = next;
      state.year = years[next % years.length][0];
      drawRadial();
      updatePanels();
    }, 900);
  }

  function rightRailMax() {
    const rail = document.querySelector('#q2GenreRadialPage .of23-right');
    if (!rail) return 0;
    const panels = Array.from(rail.querySelectorAll(':scope > .of23-panel'));
    const totalHeight = panels.reduce((sum, panel) => sum + panel.offsetHeight, 0) + Math.max(0, panels.length - 1) * 16 + 34;
    return Math.max(0, totalHeight - rail.clientHeight);
  }

  function applyRightRail() {
    const rail = document.querySelector('#q2GenreRadialPage .of23-right');
    if (!rail) return;
    const max = rightRailMax();
    state.railY = Math.max(-max, Math.min(0, state.railY));
    rail.style.setProperty('--of23-rail-y', `${state.railY}px`);
    rail.classList.toggle('at-top', state.railY >= 0);
    rail.classList.toggle('at-bottom', Math.abs(state.railY) >= max - 2);
  }

  function moveRightRail(delta) {
    state.railY -= delta;
    applyRightRail();
  }

  function handleAction(event) {
    if (!state.ready || !document.body.classList.contains('q2-genre-radial-mode')) return;
    const target = event.target instanceof Element ? event.target : null;
    if (!target || !target.closest('#q2GenreRadialPage')) return;

    const genreButton = target.closest('[data-of23-genre]');
    if (genreButton) {
      event.preventDefault();
      event.stopImmediatePropagation();
      selectGenre(genreButton.dataset.of23Genre);
      return;
    }
    const viewButton = target.closest('[data-of23-view]');
    if (viewButton) {
      event.preventDefault();
      event.stopImmediatePropagation();
      setView(viewButton.dataset.of23View);
      return;
    }
    const layerButton = target.closest('[data-of23-layer]');
    if (layerButton) {
      event.preventDefault();
      event.stopImmediatePropagation();
      setLayer(layerButton.dataset.of23Layer);
      return;
    }
    const scrollButton = target.closest('[data-of23-scroll]');
    if (scrollButton) {
      event.preventDefault();
      event.stopImmediatePropagation();
      const rail = document.querySelector('#q2GenreRadialPage .of23-right');
      const dir = scrollButton.dataset.of23Scroll === 'up' ? -1 : 1;
      moveRightRail(dir * Math.max(180, (rail?.clientHeight || 420) * .55));
      return;
    }
    if (target.closest('#of23Play')) {
      event.preventDefault();
      event.stopImmediatePropagation();
      togglePlay();
      return;
    }
    const zoomButton = target.closest('[data-of23-zoom]');
    if (zoomButton) {
      event.preventDefault();
      event.stopImmediatePropagation();
      const mode = zoomButton.dataset.of23Zoom;
      state.zoom = mode === 'in' ? Math.min(1.28, state.zoom + .08) : mode === 'out' ? Math.max(.86, state.zoom - .08) : 1;
      drawRadial();
      return;
    }
    if (target.closest('[data-of23-reset]')) {
      event.preventDefault();
      event.stopImmediatePropagation();
      Object.assign(state, { selected: 0, view: 'radial', layer: 'all', metric: 'count', year: 2024, strength: 84, zoom: 1 });
      document.getElementById('of23Year').value = 2024;
      document.getElementById('of23Strength').value = 84;
      setView('radial');
      return;
    }
    if (target.closest('[data-of23-help]')) {
      event.preventDefault();
      event.stopImmediatePropagation();
      document.getElementById('of23Status').textContent = 'Click any genre node, use view controls, adjust Link Strength, or press play to animate the influence flow.';
      return;
    }
    if (target.closest('[data-of23-back]')) {
      event.preventDefault();
      event.stopImmediatePropagation();
      closeToAnalysis();
      return;
    }
    if (target.closest('[data-of23-next]')) {
      event.preventDefault();
      event.stopImmediatePropagation();
      openFuture();
    }
  }

  function handleInput(event) {
    if (!state.ready || !document.body.classList.contains('q2-genre-radial-mode')) return;
    const target = event.target;
    if (!(target instanceof HTMLInputElement) && !(target instanceof HTMLSelectElement)) return;
    if (!target.closest('#q2GenreRadialPage')) return;
    event.stopImmediatePropagation();
    if (target.id === 'of23Year') setYear(target.value);
    if (target.id === 'of23Strength') {
      state.strength = Number(target.value);
      drawRadial();
      document.getElementById('of23Status').textContent = `Link Strength: ${state.strength}%`;
    }
  }

  function handlePointer(event) {
    if (!document.body.classList.contains('q2-genre-radial-mode')) return;
    lastPointer = { x: event.clientX, y: event.clientY };
  }

  function handleWheel(event) {
    if (!document.body.classList.contains('q2-genre-radial-mode')) return;
    const target = event.target instanceof Element ? event.target : null;
    const pointed = document.elementFromPoint(event.clientX, event.clientY);
    const rightRail = target?.closest('.of23-right') || pointed?.closest?.('.of23-right');
    if (rightRail) {
      moveRightRail(event.deltaY);
      event.preventDefault();
      event.stopImmediatePropagation();
      return;
    }
    const scrollBox = target?.closest('.of23-left') || pointed?.closest?.('.of23-left');
    if (!scrollBox) return;
    scrollBox.scrollTop += event.deltaY;
    event.preventDefault();
    event.stopImmediatePropagation();
  }

  function animate() {
    if (!document.body.classList.contains('q2-genre-radial-mode')) return;
    state.pulse += 1;
    drawRadial();
    raf = requestAnimationFrame(animate);
  }

  function openPage() {
    document.body.classList.remove('future-mode', 'future-two-mode', 'future-analysis-mode', 'influence-mode', 'q2-analysis-mode');
    document.body.classList.add('launched', 'relation-mode', 'answer-mode', 'q2-genre-radial-mode');
    document.getElementById('introAudioToggle')?.setAttribute('disabled', 'disabled');
    document.getElementById('introAudioToggle')?.setAttribute('aria-hidden', 'true');
    page.setAttribute('aria-hidden', 'false');
    document.getElementById('q2AnalysisPage')?.setAttribute('aria-hidden', 'true');
    document.getElementById('futurePage')?.setAttribute('aria-hidden', 'true');
    document.getElementById('influencePage')?.setAttribute('aria-hidden', 'true');
    state.ready = true;
    state.railY = 0;
    drawRadial();
    updatePanels();
    applyRightRail();
    cancelAnimationFrame(raf);
    raf = requestAnimationFrame(animate);
  }

  function closeToAnalysis() {
    clearInterval(timer);
    state.playing = false;
    cancelAnimationFrame(raf);
    document.body.classList.remove('q2-genre-radial-mode');
    document.getElementById('introAudioToggle')?.removeAttribute('disabled');
    document.getElementById('introAudioToggle')?.removeAttribute('aria-hidden');
    page.setAttribute('aria-hidden', 'true');
    if (window.mc1OpenQ2Analysis) window.mc1OpenQ2Analysis();
  }

  function openFuture() {
    clearInterval(timer);
    state.playing = false;
    cancelAnimationFrame(raf);
    document.body.classList.remove('q2-genre-radial-mode', 'influence-mode');
    document.getElementById('introAudioToggle')?.removeAttribute('disabled');
    document.getElementById('introAudioToggle')?.removeAttribute('aria-hidden');
    page.setAttribute('aria-hidden', 'true');
    if (window.mc1OpenFutureForecastDirect) window.mc1OpenFutureForecastDirect();
    else if (window.mc1PageRouter) window.mc1PageRouter.show('future');
  }

  page.addEventListener('click', handleAction, true);
  page.addEventListener('pointerup', handleAction, true);
  page.addEventListener('input', handleInput, true);
  page.addEventListener('change', handleInput, true);
  page.addEventListener('pointermove', handlePointer, true);
  page.addEventListener('wheel', handleWheel, { capture: true, passive: false });
  document.addEventListener('wheel', handleWheel, { capture: true, passive: false });
  window.addEventListener('resize', () => {
    if (!document.body.classList.contains('q2-genre-radial-mode')) return;
    drawRadial();
    drawDonut();
  });
  window.addEventListener('keydown', (event) => {
    if (!document.body.classList.contains('q2-genre-radial-mode')) return;
    if (event.key === 'Escape') {
      event.preventDefault();
      closeToAnalysis();
    }
    if (event.key === 'Enter') selectGenre((state.selected + 1) % genres.length);
  }, true);

  drawRadial();
  updatePanels();
  window.mc1OpenQ2GenreRadial = openPage;
})();
