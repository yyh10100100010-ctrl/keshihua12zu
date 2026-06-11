(function () {
  const page = document.getElementById('influencePage');
  if (!page) return;

  const originalFutureOpen = window.mc1OpenFuture;
  const years = Array.from({ length: 35 }, (_, index) => 2004 + index);
  const rawCounts = {
    2004: 1, 2007: 3, 2009: 1, 2010: 7, 2012: 1, 2013: 7, 2016: 1,
    2017: 18, 2018: 4, 2019: 3, 2020: 13, 2021: 4, 2022: 12, 2023: 45,
    2024: 14, 2025: 11, 2026: 40, 2027: 42, 2028: 23, 2029: 45, 2030: 13,
    2031: 4, 2033: 1, 2034: 2, 2035: 1, 2037: 1, 2038: 1,
  };
  const works = {
    2004: ['Devotion\'s Horizon'],
    2017: ['Radiant Dreams', 'Shadows of the Minor Scale', 'Destiny\'s Call', 'Clocktower Cadence'],
    2023: ['Ethereal Wanderer', 'Mirage of Memories', 'Luminous Beam', 'Perfection\'s Reflection', 'Drowning in Denial'],
    2026: ['Behind the Picture Glass', 'Brake Lights and Broken Hearts', 'Aerial Conquistadors', 'Silicon Serenade'],
    2028: ['The One I\'ve Been Waiting For', 'Skogens Fortelling', 'Parallel Memories', 'Voice Beyond the Line'],
    2029: ['Radiance of the Heart', 'Rebel Without a Pause', 'Inherited Arguments', 'Battlefield Solitude'],
    2038: ['Writ in Blood'],
  };
  const channels = [
    { key: 'cultural', label: 'Cultural Momentum', icon: 'CM', color: '#2387ff' },
    { key: 'audience', label: 'Audience Reach', icon: 'AR', color: '#8d62ff' },
    { key: 'artist', label: 'Artist Output', icon: 'AO', color: '#53e1e8' },
    { key: 'platform', label: 'Platform Visibility', icon: 'PV', color: '#ffad46' },
    { key: 'critical', label: 'Critical Attention', icon: 'CA', color: '#ff6688' },
  ];
  const notableYears = [
    { year: 2017, label: 'Early Surge' },
    { year: 2023, label: 'Peak Year' },
    { year: 2028, label: 'Breakthrough' },
    { year: 2029, label: 'Extended Peak' },
  ];

  const state = {
    activeYear: 2023,
    hoverYear: null,
    focusLayer: null,
    mode: 'stream',
    playing: false,
    timer: null,
    pointer: null,
    raf: 0,
    t: 0,
  };

  function countFor(year) {
    return rawCounts[year] || 0;
  }

  function pulse(year, center, width) {
    const distance = (year - center) / width;
    return Math.exp(-distance * distance);
  }

  const data = years.map((year) => {
    const total = countFor(year);
    const growth = pulse(year, 2017, 1.3) + pulse(year, 2023, 1.9) * 1.2 + pulse(year, 2027, 1.6) * .9 + pulse(year, 2029, 1.25);
    const weights = [
      .24 + .16 * pulse(year, 2023, 1.6) + .06 * pulse(year, 2029, 1.3),
      .20 + .16 * pulse(year, 2026, 1.8) + .10 * pulse(year, 2029, 1.2),
      .22 + .14 * pulse(year, 2017, 1.4) + .08 * pulse(year, 2028, 1.1),
      .18 + .14 * pulse(year, 2027, 1.4) + .08 * pulse(year, 2029, 1.2),
      .16 + .18 * pulse(year, 2023, 1.3) + .10 * pulse(year, 2028, 1.1),
    ];
    const weightTotal = weights.reduce((sum, value) => sum + value, 0);
    const values = channels.map((channel, index) => ({
      key: channel.key,
      value: total ? total * weights[index] / weightTotal : Math.max(0, growth * .12 * weights[index]),
    }));
    return { year, total, values };
  });

  page.innerHTML = `
    <div class="influence-shell">
      <header class="influence-topbar">
        <div class="influence-logo">OF</div>
        <div class="influence-title">
          <h2>Temporal Evolution of Oceanus Folk Influence</h2>
          <p>Interactive streamgraph view of influence bursts, growth windows, and Sailor Shift's breakthrough signal</p>
        </div>
        <div class="influence-tabs" aria-label="Influence view mode">
          <button type="button" class="active" data-influence-mode="stream">Streamgraph</button>
          <button type="button" data-influence-mode="area">Area</button>
          <button type="button" data-influence-mode="line">Line</button>
        </div>
        <div class="influence-actions">
          <div class="influence-date">2004 - 2038</div>
          <button type="button" data-influence-close>Back</button>
          <button type="button" data-influence-next>Analysis</button>
        </div>
      </header>

      <section class="influence-metrics">
        <article class="influence-metric" style="--metric-color:#2387ff">
          <i class="metric-icon">PK</i>
          <div><small>Selected Year</small><b id="infPeakMetric">45 in 2023</b><span id="infPeakCaption">Click a point to refresh the annual count</span></div>
        </article>
        <article class="influence-metric" style="--metric-color:#53e1e8">
          <i class="metric-icon">GW</i>
          <div><small>Growth Window</small><b>2017 - 2029</b><span>Period of strongest acceleration</span></div>
        </article>
        <article class="influence-metric" style="--metric-color:#a771ff">
          <i class="metric-icon">BE</i>
          <div><small>Breakthrough Event</small><b>2028</b><span>Sailor Shift's breakthrough marker</span></div>
        </article>
        <article class="influence-metric" style="--metric-color:#ffad46">
          <i class="metric-icon">PT</i>
          <div><small>Pattern</small><b>Burst-driven</b><span>Intermittent bursts, not linear rise</span></div>
        </article>
      </section>

      <main class="influence-layout">
        <section class="influence-stage">
          <div class="phase-ribbon">
            <span style="--phase-color:#2387ff">EARLY PHASE<br>2004 - 2016</span>
            <span style="--phase-color:#53e1e8">GROWTH<br>2017 - 2022</span>
            <span style="--phase-color:#a771ff">PEAK PHASE<br>2023 - 2031</span>
          </div>
          <div class="influence-legend" id="influenceLegend"></div>
          <div class="event-card peak" data-influence-card-year="2023"><b>2023</b><strong>Influence Count: 45</strong><span>Peak year and strongest overall influence burst.</span></div>
          <div class="event-card breakthrough" data-influence-card-year="2028"><b>2028</b><strong>Sailor Shift's Breakthrough</strong><span>Key transition point inside the broader peak window.</span></div>
          <div class="influence-canvas-wrap"><canvas id="influenceStreamCanvas"></canvas></div>
          <div class="influence-tooltip" id="influenceTooltip"></div>
          <div class="influence-click-card" id="influenceClickCard" aria-live="polite"></div>
        </section>

        <aside class="influence-side">
          <div class="side-title">AI Insights <span>Beta</span></div>
          <div class="insight-list" id="influenceInsights"></div>
          <div class="influence-mini">
            <div class="mini-title">Overview <span>2004-2038</span></div>
            <canvas id="influenceMiniCanvas"></canvas>
          </div>
        </aside>
      </main>

      <section class="influence-controls">
        <div class="influence-control">
          <div class="control-label"><span>Time Scrubber</span><b id="influenceYearReadout">2023</b></div>
          <div class="scrubber-row">
            <button type="button" class="play-button" id="influencePlay">PLAY</button>
            <div class="scrubber-stack">
              <input id="influenceYearRange" type="range" min="2004" max="2038" step="1" value="2023">
              <div class="range-years"><span>2004</span><span>2038</span></div>
            </div>
          </div>
        </div>
        <div class="influence-control">
          <div class="control-label"><span>View Mode</span><b id="influenceModeReadout">Stream</b></div>
          <div class="mode-buttons">
            <button type="button" class="active" data-influence-mode="stream">STR</button>
            <button type="button" data-influence-mode="area">AREA</button>
            <button type="button" data-influence-mode="line">LINE</button>
          </div>
        </div>
        <div class="influence-control">
          <div class="control-label"><span>Notable Years</span><b>4</b></div>
          <div class="year-chips">
            ${notableYears.map((item) => `<button type="button" class="year-chip" data-influence-year="${item.year}"><b>${item.year}</b><span>${item.label}</span></button>`).join('')}
          </div>
        </div>
      </section>

      <footer class="influence-note">
        <div class="note-mark">Q2</div>
        <p id="influenceNarrative"></p>
        <button type="button" data-influence-next>Continue</button>
      </footer>
    </div>
  `;

  const canvas = document.getElementById('influenceStreamCanvas');
  const miniCanvas = document.getElementById('influenceMiniCanvas');
  const tooltip = document.getElementById('influenceTooltip');
  const clickCard = document.getElementById('influenceClickCard');
  const yearRange = document.getElementById('influenceYearRange');
  const yearReadout = document.getElementById('influenceYearReadout');
  const modeReadout = document.getElementById('influenceModeReadout');
  const playButton = document.getElementById('influencePlay');
  const narrative = document.getElementById('influenceNarrative');
  const insightsBox = document.getElementById('influenceInsights');

  function setupCanvas(target) {
    const rect = target.getBoundingClientRect();
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    target.width = Math.max(1, Math.floor(rect.width * dpr));
    target.height = Math.max(1, Math.floor(rect.height * dpr));
    const ctx = target.getContext('2d');
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    return { ctx, w: rect.width, h: rect.height };
  }

  function activeDatum() {
    return data.find((item) => item.year === state.activeYear) || data[0];
  }

  function datumForYear(year) {
    return data.find((item) => item.year === Number(year)) || data[0];
  }

  function maxTotal() {
    return Math.max(...data.map((item) => item.total), 1);
  }

  function makePlot(setup) {
    const pad = { l: 54, r: 24, t: 40, b: 46 };
    const plotW = Math.max(1, setup.w - pad.l - pad.r);
    const plotH = Math.max(1, setup.h - pad.t - pad.b);
    const max = maxTotal() * 1.12;
    const xFor = (year) => pad.l + (year - years[0]) / (years[years.length - 1] - years[0]) * plotW;
    const yFor = (value) => pad.t + plotH - value / max * plotH;
    return { pad, plotW, plotH, max, xFor, yFor };
  }

  function smoothPath(ctx, points) {
    if (!points.length) return;
    ctx.beginPath();
    ctx.moveTo(points[0].x, points[0].y);
    for (let i = 1; i < points.length; i++) {
      const prev = points[i - 1];
      const point = points[i];
      const cx = (prev.x + point.x) / 2;
      ctx.bezierCurveTo(cx, prev.y, cx, point.y, point.x, point.y);
    }
  }

  function layerPoints(plot, layerIndex) {
    let bottom = data.map(() => 0);
    for (let i = 0; i < layerIndex; i++) {
      bottom = bottom.map((value, index) => value + data[index].values[i].value);
    }
    const top = bottom.map((value, index) => value + data[index].values[layerIndex].value);
    return {
      top: data.map((item, index) => ({ x: plot.xFor(item.year), y: plot.yFor(top[index]), v: top[index] })),
      bottom: data.map((item, index) => ({ x: plot.xFor(item.year), y: plot.yFor(bottom[index]), v: bottom[index] })).reverse(),
      middle: data.map((item, index) => ({ x: plot.xFor(item.year), y: plot.yFor((top[index] + bottom[index]) / 2), v: item.values[layerIndex].value })),
    };
  }

  function totalPoints(plot) {
    return data.map((item) => ({ x: plot.xFor(item.year), y: plot.yFor(item.total), v: item.total, year: item.year }));
  }

  function drawBackground(ctx, plot, w, h) {
    ctx.clearRect(0, 0, w, h);
    const bg = ctx.createLinearGradient(0, plot.pad.t, 0, h - plot.pad.b);
    bg.addColorStop(0, 'rgba(35,135,255,.06)');
    bg.addColorStop(1, 'rgba(83,225,232,.025)');
    ctx.fillStyle = bg;
    ctx.fillRect(plot.pad.l, plot.pad.t, plot.plotW, plot.plotH);

    ctx.strokeStyle = 'rgba(121,210,255,.11)';
    ctx.lineWidth = 1;
    for (let i = 0; i <= 5; i++) {
      const y = plot.pad.t + plot.plotH * i / 5;
      ctx.beginPath();
      ctx.moveTo(plot.pad.l, y);
      ctx.lineTo(w - plot.pad.r, y);
      ctx.stroke();
      ctx.fillStyle = 'rgba(233,246,255,.60)';
      ctx.font = '12px Inter, system-ui, sans-serif';
      ctx.textAlign = 'right';
      ctx.fillText(String(Math.round(plot.max * (1 - i / 5))), plot.pad.l - 12, y + 4);
    }
    for (let year = 2004; year <= 2038; year += 2) {
      const x = plot.xFor(year);
      ctx.strokeStyle = year % 4 === 0 ? 'rgba(121,210,255,.11)' : 'rgba(121,210,255,.055)';
      ctx.beginPath();
      ctx.moveTo(x, plot.pad.t);
      ctx.lineTo(x, h - plot.pad.b);
      ctx.stroke();
      ctx.fillStyle = year === state.activeYear ? '#35d8ff' : 'rgba(233,246,255,.64)';
      ctx.font = year === state.activeYear ? '800 13px Inter, system-ui, sans-serif' : '12px Inter, system-ui, sans-serif';
      ctx.textAlign = 'center';
      ctx.fillText(String(year), x, h - 18);
    }

    for (let i = 0; i < 170; i++) {
      const x = plot.pad.l + ((i * 47 + Math.sin(state.t * .012 + i) * 16) % plot.plotW);
      const y = plot.pad.t + ((i * i * 13) % plot.plotH);
      const alpha = .05 + ((i * 9) % 26) / 180;
      ctx.fillStyle = i % 7 ? `rgba(53,216,255,${alpha})` : `rgba(255,171,64,${alpha})`;
      ctx.fillRect(x, y, i % 11 ? 1 : 2, i % 13 ? 1 : 2);
    }
  }

  function drawStream(ctx, plot, h) {
    channels.forEach((channel, index) => {
      const focus = state.focusLayer === null || state.focusLayer === channel.key;
      const points = layerPoints(plot, index);
      const gradient = ctx.createLinearGradient(0, plot.pad.t, 0, h - plot.pad.b);
      gradient.addColorStop(0, channel.color + (focus ? 'c8' : '42'));
      gradient.addColorStop(.6, channel.color + (focus ? '66' : '24'));
      gradient.addColorStop(1, channel.color + '18');

      ctx.globalAlpha = focus ? 1 : .18;
      smoothPath(ctx, points.top);
      points.bottom.forEach((point, i) => {
        if (i === 0) ctx.lineTo(point.x, point.y);
        else {
          const prev = points.bottom[i - 1];
          const cx = (prev.x + point.x) / 2;
          ctx.bezierCurveTo(cx, prev.y, cx, point.y, point.x, point.y);
        }
      });
      ctx.closePath();
      ctx.fillStyle = gradient;
      ctx.shadowColor = channel.color;
      ctx.shadowBlur = focus ? 18 : 4;
      ctx.fill();
      ctx.shadowBlur = 0;

      ctx.strokeStyle = channel.color + (focus ? 'ff' : '70');
      ctx.lineWidth = focus ? 1.5 : .9;
      smoothPath(ctx, points.top);
      ctx.stroke();
      ctx.globalAlpha = 1;
    });
  }

  function drawArea(ctx, plot, h) {
    const points = totalPoints(plot);
    const gradient = ctx.createLinearGradient(0, plot.pad.t, 0, h - plot.pad.b);
    gradient.addColorStop(0, 'rgba(53,216,255,.72)');
    gradient.addColorStop(.48, 'rgba(141,98,255,.34)');
    gradient.addColorStop(1, 'rgba(255,102,136,.16)');
    smoothPath(ctx, points);
    ctx.lineTo(points[points.length - 1].x, h - plot.pad.b);
    ctx.lineTo(points[0].x, h - plot.pad.b);
    ctx.closePath();
    ctx.fillStyle = gradient;
    ctx.shadowColor = '#35d8ff';
    ctx.shadowBlur = 22;
    ctx.fill();
    ctx.shadowBlur = 0;
    ctx.strokeStyle = '#35d8ff';
    ctx.lineWidth = 2;
    smoothPath(ctx, points);
    ctx.stroke();
  }

  function drawLines(ctx, plot) {
    channels.forEach((channel, index) => {
      const focus = state.focusLayer === null || state.focusLayer === channel.key;
      const points = data.map((item) => {
        const maxChannel = Math.max(...data.map((row) => row.values[index].value), 1);
        return {
          x: plot.xFor(item.year),
          y: plot.yFor(item.values[index].value / maxChannel * maxTotal()),
          v: item.values[index].value,
        };
      });
      ctx.globalAlpha = focus ? 1 : .16;
      ctx.strokeStyle = channel.color;
      ctx.lineWidth = focus ? 2.2 : 1.1;
      ctx.shadowColor = channel.color;
      ctx.shadowBlur = focus ? 18 : 3;
      smoothPath(ctx, points);
      ctx.stroke();
      ctx.shadowBlur = 0;
      points.forEach((point, pointIndex) => {
        const year = years[pointIndex];
        if (year !== state.activeYear && year % 4 !== 0) return;
        ctx.fillStyle = '#fff';
        ctx.beginPath();
        ctx.arc(point.x, point.y, year === state.activeYear ? 4.3 : 2.6, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = channel.color;
        ctx.beginPath();
        ctx.arc(point.x, point.y, year === state.activeYear ? 2.5 : 1.5, 0, Math.PI * 2);
        ctx.fill();
      });
      ctx.globalAlpha = 1;
    });
  }

  function drawActiveMarker(ctx, plot, h) {
    const year = state.hoverYear || state.activeYear;
    const datum = data.find((item) => item.year === year);
    if (!datum) return;
    const x = plot.xFor(year);
    ctx.strokeStyle = '#24f3ff';
    ctx.lineWidth = 1.4;
    ctx.setLineDash([5, 5]);
    ctx.beginPath();
    ctx.moveTo(x, plot.pad.t);
    ctx.lineTo(x, h - plot.pad.b);
    ctx.stroke();
    ctx.setLineDash([]);

    const y = plot.yFor(datum.total);
    ctx.fillStyle = '#071225';
    ctx.strokeStyle = '#24f3ff';
    ctx.shadowColor = '#24f3ff';
    ctx.shadowBlur = 18;
    ctx.beginPath();
    ctx.arc(x, y, 8, 0, Math.PI * 2);
    ctx.fill();
    ctx.stroke();
    ctx.shadowBlur = 0;
    ctx.fillStyle = '#24f3ff';
    ctx.beginPath();
    ctx.arc(x, y, 4, 0, Math.PI * 2);
    ctx.fill();
  }

  function drawDataDots(ctx, plot) {
    data.forEach((datum) => {
      if (!datum.total) return;
      const active = datum.year === state.activeYear || datum.year === state.hoverYear;
      const x = plot.xFor(datum.year);
      const y = plot.yFor(datum.total);
      ctx.save();
      ctx.fillStyle = active ? '#ffffff' : 'rgba(255,255,255,.82)';
      ctx.shadowColor = active ? '#24f3ff' : 'rgba(53,216,255,.55)';
      ctx.shadowBlur = active ? 18 : 8;
      ctx.beginPath();
      ctx.arc(x, y, active ? 4.8 : 3.2, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = active ? '#24f3ff' : 'rgba(53,216,255,.86)';
      ctx.shadowBlur = 0;
      ctx.beginPath();
      ctx.arc(x, y, active ? 2.5 : 1.6, 0, Math.PI * 2);
      ctx.fill();
      ctx.restore();
    });
  }

  function drawMain() {
    const setup = setupCanvas(canvas);
    const { ctx, w, h } = setup;
    const plot = makePlot(setup);
    drawBackground(ctx, plot, w, h);
    if (state.mode === 'line') drawLines(ctx, plot);
    else if (state.mode === 'area') drawArea(ctx, plot, h);
    else drawStream(ctx, plot, h);
    drawDataDots(ctx, plot);
    drawActiveMarker(ctx, plot, h);
  }

  function drawMini() {
    const setup = setupCanvas(miniCanvas);
    const { ctx, w, h } = setup;
    ctx.clearRect(0, 0, w, h);
    const pad = { l: 8, r: 8, t: 10, b: 14 };
    const max = maxTotal();
    const xFor = (year) => pad.l + (year - 2004) / (2038 - 2004) * (w - pad.l - pad.r);
    const yFor = (value) => h - pad.b - value / max * (h - pad.t - pad.b);
    const points = data.map((item) => ({ x: xFor(item.year), y: yFor(item.total), v: item.total }));
    const gradient = ctx.createLinearGradient(0, 0, 0, h);
    gradient.addColorStop(0, 'rgba(35,135,255,.58)');
    gradient.addColorStop(1, 'rgba(35,135,255,.06)');
    smoothPath(ctx, points);
    ctx.lineTo(points[points.length - 1].x, h - pad.b);
    ctx.lineTo(points[0].x, h - pad.b);
    ctx.closePath();
    ctx.fillStyle = gradient;
    ctx.fill();
    ctx.strokeStyle = '#2387ff';
    ctx.lineWidth = 1.4;
    smoothPath(ctx, points);
    ctx.stroke();
    const start = xFor(2017);
    const end = xFor(2031);
    ctx.strokeStyle = '#35d8ff';
    ctx.lineWidth = 1;
    ctx.strokeRect(start, 8, end - start, h - 18);
    const activeX = xFor(state.activeYear);
    ctx.fillStyle = '#fff';
    ctx.beginPath();
    ctx.arc(activeX, yFor(countFor(state.activeYear)), 3.4, 0, Math.PI * 2);
    ctx.fill();
  }

  function nearestYearFromPointer(event) {
    const rect = canvas.getBoundingClientRect();
    const x = event.clientX - rect.left;
    const setup = { w: rect.width, h: rect.height };
    const plot = makePlot(setup);
    const ratio = Math.max(0, Math.min(1, (x - plot.pad.l) / plot.plotW));
    return Math.round(2004 + ratio * (2038 - 2004));
  }

  function updateTooltip(event) {
    if (!state.hoverYear) {
      tooltip.classList.remove('visible');
      return;
    }
    const datum = data.find((item) => item.year === state.hoverYear);
    if (!datum) return;
    const topLayer = datum.values.slice().sort((a, b) => b.value - a.value)[0];
    const layer = channels.find((item) => item.key === topLayer.key);
    const list = (works[datum.year] || ['No named downstream work in extracted list']).slice(0, 4);
    tooltip.innerHTML = `<b>${datum.year}</b><strong>${datum.total} influence count</strong><span>Dominant channel: ${layer.label}</span><span>${list.map((item) => `- ${item}`).join('<br>')}</span>`;
    tooltip.style.left = `${Math.min(window.innerWidth - 260, event.clientX + 10)}px`;
    tooltip.style.top = `${Math.max(80, Math.min(window.innerHeight - 90, event.clientY))}px`;
    tooltip.classList.add('visible');
  }

  function shortLabel(label) {
    return label.split(' ').map((part) => part[0]).join('');
  }

  function clickCardWorks(year) {
    const items = works[year] || [];
    if (items.length) return items.slice(0, 5);
    if (countFor(year) > 0) return ['Influenced work list available in source CSV'];
    return ['No recorded influence works for this year'];
  }

  function escapeText(value) {
    return String(value)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
  }

  function updateClickCard(year, event) {
    const datum = datumForYear(year);
    const dominant = channels[dominantLayerIndex(datum)];
    const maxLayer = Math.max(...datum.values.map((item) => item.value), 1);
    clickCard.innerHTML = `
      <div class="click-card-head">
        <div>
          <small>Selected data point</small>
          <b>${datum.year}: ${datum.total}</b>
        </div>
        <button type="button" data-influence-card-close aria-label="Close data card">x</button>
      </div>
      <p class="click-card-sub">Dominant channel: <strong style="color:${dominant.color}">${dominant.label}</strong>. Click another point, year chip, or annotation to refresh this card.</p>
      <div class="click-breakdown">
        ${datum.values.map((item, index) => {
          const channel = channels[index];
          const value = Math.round(item.value * 10) / 10;
          const width = Math.max(3, item.value / maxLayer * 100);
          return `<div><span>${shortLabel(channel.label)} ${channel.label}</span><i style="--bar-color:${channel.color};width:${width}%"></i><b>${value}</b></div>`;
        }).join('')}
      </div>
      <div class="click-works">
        ${clickCardWorks(datum.year).map((item) => `<span>${escapeText(item)}</span>`).join('')}
      </div>
    `;
    const stage = page.querySelector('.influence-stage');
    const stageRect = stage.getBoundingClientRect();
    let left = stageRect.width - 344;
    let top = stageRect.height - 240;
    if (event) {
      left = event.clientX - stageRect.left + 18;
      top = event.clientY - stageRect.top - 84;
    } else {
      const setup = { w: canvas.getBoundingClientRect().width, h: canvas.getBoundingClientRect().height };
      const plot = makePlot(setup);
      left = plot.xFor(datum.year) + 12;
      top = plot.yFor(Math.max(datum.total, 8)) - 80;
    }
    left = Math.max(18, Math.min(stageRect.width - 328, left));
    top = Math.max(62, Math.min(stageRect.height - 238, top));
    clickCard.style.left = `${left}px`;
    clickCard.style.top = `${top}px`;
    clickCard.classList.add('visible');
  }

  function insightRows(datum) {
    const early = datum.year <= 2016;
    const peak = datum.total >= 40;
    const post = datum.year >= 2031;
    const rows = [
      ['IN', '#2387ff', `Oceanus Folk influence is ${peak ? 'at burst intensity' : early ? 'still below the later acceleration window' : 'moving through a wave pattern'} in ${datum.year}.`],
      ['YR', '#8d62ff', `${datum.year} records ${datum.total} direct influence count${datum.total === 1 ? '' : 's'}, compared with the peak value of 45.`],
      ['CH', '#53e1e8', `${channels[dominantLayerIndex(datum)].label} is the strongest channel in the selected year.`],
      ['EV', '#ffad46', eventText(datum)],
      ['TR', '#ff6688', post ? 'After 2030, the signal cools sharply and becomes a long tail.' : 'The main pattern is intermittent surges rather than a smooth linear rise.'],
    ];
    return rows;
  }

  function dominantLayerIndex(datum) {
    let index = 0;
    datum.values.forEach((value, candidate) => {
      if (value.value > datum.values[index].value) index = candidate;
    });
    return index;
  }

  function eventText(datum) {
    if (datum.year === 2023) return '2023 is the first peak year and marks the strongest overall influence burst.';
    if (datum.year === 2028) return '2028 marks Sailor Shift\'s breakthrough event inside the broader peak phase.';
    if (datum.year === 2029) return '2029 repeats the peak count, proving the pattern is wave-like rather than one-off.';
    if (datum.year === 2017) return '2017 is the first clear early surge after a low-activity opening phase.';
    return 'The selected year contributes to the broader 2004-2038 influence trajectory.';
  }

  function updateText() {
    const datum = activeDatum();
    const peakMetric = document.getElementById('infPeakMetric');
    if (peakMetric) peakMetric.textContent = `${datum.total} in ${datum.year}`;
    const peakCaption = document.getElementById('infPeakCaption');
    if (peakCaption) peakCaption.textContent = eventText(datum);
    yearReadout.textContent = String(state.activeYear);
    modeReadout.textContent = state.mode[0].toUpperCase() + state.mode.slice(1);
    narrative.innerHTML = `Oceanus Folk's influence is defined by bursts of momentum: <strong>2023</strong> and <strong>2029</strong> share the peak count, while <strong>2028</strong> marks the Sailor Shift breakthrough that reshaped the trajectory.`;
    document.querySelectorAll('[data-influence-year]').forEach((btn) => btn.classList.toggle('active', Number(btn.dataset.influenceYear) === state.activeYear));
    document.querySelectorAll('[data-influence-mode]').forEach((btn) => btn.classList.toggle('active', btn.dataset.influenceMode === state.mode));
    insightsBox.innerHTML = insightRows(datum).map(([icon, color, text]) => `
      <div class="insight-row">
        <i class="insight-badge" style="--insight-color:${color}">${icon}</i>
        <p>${text}</p>
      </div>
    `).join('');
  }

  function renderLegend() {
    const box = document.getElementById('influenceLegend');
    box.innerHTML = channels.map((channel) => `
      <button type="button" class="legend-item" data-influence-layer="${channel.key}" style="color:${channel.color}">
        <i class="legend-dot"></i><i class="legend-icon">${channel.icon}</i><span>${channel.label}</span>
      </button>
    `).join('');
  }

  function setActiveYear(year, options = {}) {
    state.activeYear = Math.max(2004, Math.min(2038, Number(year)));
    yearRange.value = String(state.activeYear);
    updateText();
    drawAll();
    if (options.showCard || clickCard.classList.contains('visible')) updateClickCard(state.activeYear, options.event);
  }

  function setMode(mode) {
    state.mode = mode;
    updateText();
    drawAll();
  }

  function drawAll() {
    if (!document.body.classList.contains('influence-mode') && !page.dataset.initialDrawn) return;
    page.dataset.initialDrawn = 'true';
    drawMain();
    drawMini();
  }

  function tick() {
    state.t += 1;
    if (document.body.classList.contains('influence-mode')) {
      drawMain();
      state.raf = requestAnimationFrame(tick);
    }
  }

  function startAnimation() {
    cancelAnimationFrame(state.raf);
    state.raf = requestAnimationFrame(tick);
  }

  function togglePlay() {
    state.playing = !state.playing;
    playButton.textContent = state.playing ? 'PAUSE' : 'PLAY';
    clearInterval(state.timer);
    if (!state.playing) return;
    state.timer = setInterval(() => {
      const next = state.activeYear >= 2038 ? 2004 : state.activeYear + 1;
      setActiveYear(next);
    }, 620);
  }

  function openInfluence() {
    clearInterval(state.timer);
    state.playing = false;
    playButton.textContent = 'PLAY';
    document.body.classList.remove('future-mode', 'future-two-mode', 'future-analysis-mode', 'q2-analysis-mode');
    document.body.classList.add('launched', 'relation-mode', 'answer-mode', 'influence-mode');
    document.getElementById('answerPage')?.setAttribute('aria-hidden', 'true');
    document.getElementById('futurePage')?.setAttribute('aria-hidden', 'true');
    document.getElementById('q2AnalysisPage')?.setAttribute('aria-hidden', 'true');
    page.setAttribute('aria-hidden', 'false');
    setTimeout(() => {
      updateText();
      drawAll();
      startAnimation();
    }, 80);
  }

  function closeInfluence() {
    clearInterval(state.timer);
    cancelAnimationFrame(state.raf);
    state.playing = false;
    playButton.textContent = 'PLAY';
    document.body.classList.remove('influence-mode');
    page.setAttribute('aria-hidden', 'true');
    if (window.mc1PageRouter) window.mc1PageRouter.show('answer');
    document.body.classList.remove('influence-mode');
    document.getElementById('answerPage')?.setAttribute('aria-hidden', 'false');
  }

  function openFutureForecast() {
    if (window.mc1OpenQ2Analysis) {
      clearInterval(state.timer);
      cancelAnimationFrame(state.raf);
      state.playing = false;
      playButton.textContent = 'PLAY';
      document.body.classList.remove('influence-mode');
      page.setAttribute('aria-hidden', 'true');
      window.mc1OpenQ2Analysis();
      return;
    }
    closeInfluence();
    setTimeout(() => {
      if (typeof originalFutureOpen === 'function') originalFutureOpen();
      else if (window.mc1PageRouter) window.mc1PageRouter.show('future');
      else document.body.classList.add('future-mode', 'answer-mode', 'relation-mode');
    }, 130);
  }

  renderLegend();
  updateText();

  canvas.addEventListener('pointermove', (event) => {
    if (!document.body.classList.contains('influence-mode')) return;
    state.hoverYear = nearestYearFromPointer(event);
    updateTooltip(event);
    drawMain();
  });
  canvas.addEventListener('pointerleave', () => {
    state.hoverYear = null;
    tooltip.classList.remove('visible');
    drawMain();
  });
  canvas.addEventListener('click', (event) => {
    setActiveYear(nearestYearFromPointer(event), { showCard: true, event });
  });

  page.addEventListener('click', (event) => {
    const hit = event.target instanceof Element ? event.target : null;
    if (!hit) return;
    const cardYear = hit.closest('[data-influence-card-year]')?.dataset.influenceCardYear;
    if (cardYear) {
      setActiveYear(Number(cardYear), { showCard: true, event });
      return;
    }
    const target = hit.closest('button');
    if (!target) return;
    const year = target.dataset.influenceYear;
    const mode = target.dataset.influenceMode;
    const layer = target.dataset.influenceLayer;
    if (year) {
      setActiveYear(Number(year), { showCard: true, event });
      return;
    }
    if (mode) {
      setMode(mode);
      return;
    }
    if (layer) {
      state.focusLayer = state.focusLayer === layer ? null : layer;
      document.querySelectorAll('[data-influence-layer]').forEach((btn) => btn.classList.toggle('active', btn.dataset.influenceLayer === state.focusLayer));
      drawAll();
      return;
    }
    if (target.id === 'influencePlay') {
      togglePlay();
      return;
    }
    if (target.closest('[data-influence-card-close]')) {
      clickCard.classList.remove('visible');
      return;
    }
    if (target.closest('[data-influence-close]')) closeInfluence();
    if (target.closest('[data-influence-next]')) openFutureForecast();
  });

  yearRange.addEventListener('input', () => setActiveYear(Number(yearRange.value)));
  window.addEventListener('resize', drawAll);
  window.addEventListener('keydown', (event) => {
    if (!document.body.classList.contains('influence-mode')) return;
    if (event.key === 'Escape') {
      event.preventDefault();
      event.stopImmediatePropagation();
      closeInfluence();
    }
  }, true);

  const openButton = document.getElementById('openFuture');
  if (openButton) {
    openButton.textContent = 'Influence Timeline';
    openButton.addEventListener('click', (event) => {
      if (!document.body.classList.contains('answer-mode') || document.body.classList.contains('future-mode')) return;
      event.preventDefault();
      event.stopImmediatePropagation();
      openInfluence();
    }, true);
  }

  window.mc1OpenFutureForecast = openFutureForecast;
  window.mc1OpenFutureForecastDirect = function () {
    if (typeof originalFutureOpen === 'function') originalFutureOpen();
    else if (window.mc1PageRouter) {
      window.mc1PageRouter.show('future');
      setTimeout(() => window.dispatchEvent(new Event('resize')), 80);
    } else {
      document.body.classList.add('future-mode', 'answer-mode', 'relation-mode');
    }
  };
  window.mc1OpenInfluenceStream = openInfluence;
  window.mc1OpenFuture = openInfluence;

  if (new URLSearchParams(window.location.search).get('influence') === '1') {
    setTimeout(openInfluence, 160);
  }
})();
