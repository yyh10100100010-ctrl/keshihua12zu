(function () {
  const page = document.getElementById('q2AnalysisPage');
  if (!page) return;

  const colors = {
    blue: '#26a9ff',
    orange: '#ff9f28',
    teal: '#12dfbb',
    purple: '#b56bff',
  };

  const charts = {
    genresOut: {
      title: 'Genres Influenced by Oceanus Folk',
      color: colors.blue,
      type: 'genre',
      direction: 'influenced by Oceanus Folk',
      items: [
        ['Oceanus Folk', 129], ['Desert Rock', 40], ['Dream Pop', 35], ['Indie Folk', 31],
        ['Space Rock', 29], ['Synthwave', 14], ['Americana', 10], ['Doom Metal', 7],
        ['Jazz Surf Rock', 7], ['Indie Rock', 3], ['Synthpop', 3], ['Alternative Rock', 2],
      ],
    },
    genresIn: {
      title: 'Genres Influencing Oceanus Folk',
      color: colors.orange,
      type: 'genre',
      direction: 'influencing Oceanus Folk',
      items: [
        ['Indie Folk', 82], ['Synthwave', 15], ['Dream Pop', 15], ['Doom Metal', 12],
        ['Synthpop', 9], ['Desert Rock', 8], ['Psychedelic Rock', 7], ['Indie Rock', 7],
        ['Alternative Rock', 5], ['Americana', 4], ['Space Rock', 4], ['Symphonic Metal', 3],
      ],
    },
    artistsOut: {
      title: 'Top Artists Influenced by Oceanus Folk',
      color: colors.teal,
      type: 'artist',
      direction: 'influenced by Oceanus Folk',
      items: [
        ['Min He', 8], ['Xia Cui', 7], ['Gang Lin', 7], ['Qiang Cui', 7],
        ['Xiuying Li', 7], ['Qiang Yuan', 6], ['Min Fu', 6], ['Tao Liang', 6],
        ['Zacharie Martins', 6], ['Yan Zou', 6], ['Lei Jin', 6], ['Guiying Liao', 6],
      ],
    },
    artistsIn: {
      title: 'Top Artists Influencing Oceanus Folk',
      color: colors.purple,
      type: 'artist',
      direction: 'influencing Oceanus Folk',
      items: [
        ['Min Tao', 62], ['Guiying Lu', 62], ['Juan Gao', 62], ['Chao Tan', 62],
        ['Ping Ding', 6], ['Na Mao', 6], ['Xiuying Zhu', 6], ['Midnight Protocol', 6],
        ['Qiang Dong', 6], ['Qiang Yuan', 3], ['Tao Xu', 3], ['Xiuying Cai', 3],
      ],
    },
  };

  const years = [
    [2004, 1], [2007, 3], [2009, 1], [2010, 7], [2012, 1], [2013, 7],
    [2016, 1], [2017, 18], [2018, 4], [2019, 3], [2021, 4], [2022, 12],
    [2023, 45], [2025, 11], [2026, 40], [2027, 42], [2028, 23], [2029, 45], [2030, 13],
  ];

  let activeChart = 'genresOut';
  let activeIndex = 2;
  let activeYear = 2023;
  let group = 'all';
  let metric = 'count';
  let range = 'all';
  let playing = false;
  let timer = 0;
  let ready = false;

  page.innerHTML = `
    <div class="q2a-shell">
      <header class="q2a-top">
        <div class="q2a-logo">OF</div>
        <div class="q2a-title">
          <h2>Oceanus Folk Influence Analysis</h2>
          <p>Genres and artists, bidirectional influence overview</p>
        </div>
        <div class="q2a-tools">
          <label>Time Range
            <select id="q2aRange">
              <option value="all">All Time</option>
              <option value="early">2004 - 2022</option>
              <option value="peak">2023 - 2030</option>
            </select>
          </label>
          <label>Group By
            <select id="q2aGroup">
              <option value="all">All</option>
              <option value="genre">Genre</option>
              <option value="artist">Artist</option>
            </select>
          </label>
          <label>Metric
            <select id="q2aMetric">
              <option value="count">Influence Count</option>
              <option value="share">Share %</option>
            </select>
          </label>
          <button type="button" data-q2a-back>back</button>
          <button type="button" data-q2a-next>next</button>
        </div>
      </header>

      <section class="q2a-metrics">
        <article style="--accent:${colors.blue}"><i>G+</i><small>Genres Influenced</small><b>10</b><span>Total genres</span></article>
        <article style="--accent:${colors.orange}"><i>G-</i><small>Genres Influencing</small><b>19</b><span>Task2.3 upstream genres</span></article>
        <article style="--accent:${colors.teal}"><i>A+</i><small>Top Artists Influenced</small><b>12</b><span>Highlighted artists</span></article>
        <article style="--accent:${colors.purple}"><i>A-</i><small>Top Artists Influencing</small><b>12</b><span>Highlighted artists</span></article>
      </section>

      <main class="q2a-main">
        <section class="q2a-grid" id="q2aGrid"></section>
        <aside class="q2a-side">
          <section class="q2a-side-card">
            <h3>AI Insights</h3>
            <div id="q2aInsights"></div>
          </section>
          <section class="q2a-side-card">
            <h3>Influence Distribution</h3>
            <div class="q2a-donut-row"><canvas id="q2aDonut"></canvas><div id="q2aDonutLegend"></div></div>
          </section>
          <section class="q2a-side-card">
            <h3>Top Genres Combined</h3>
            <div class="q2a-cloud" id="q2aCloud"></div>
          </section>
          <section class="q2a-side-card">
            <h3>Data Overview</h3>
            <div class="q2a-overview" id="q2aOverview"></div>
          </section>
        </aside>
      </main>

      <footer class="q2a-timeline">
        <button type="button" id="q2aPlay">PLAY</button>
        <div class="q2a-track" id="q2aTrack"></div>
        <div class="q2a-status" id="q2aStatus"></div>
        <button type="button" class="q2a-next" data-q2a-next>next</button>
      </footer>
    </div>
  `;

  function chartEntries() {
    const entries = Object.entries(charts);
    if (group === 'genre') return entries.filter(([, chart]) => chart.type === 'genre');
    if (group === 'artist') return entries.filter(([, chart]) => chart.type === 'artist');
    return entries;
  }

  function visibleYears() {
    if (range === 'early') return years.filter(([year]) => year <= 2022);
    if (range === 'peak') return years.filter(([year]) => year >= 2023);
    return years;
  }

  function ensureActiveVisible() {
    const keys = chartEntries().map(([key]) => key);
    if (!keys.includes(activeChart)) {
      activeChart = keys[0] || 'genresOut';
      activeIndex = 0;
    }
  }

  function selectBar(key, index) {
    activeChart = key;
    activeIndex = Number(index);
    render();
  }

  function activeData() {
    ensureActiveVisible();
    const chart = charts[activeChart];
    const item = chart.items[activeIndex] || chart.items[0];
    const total = chart.items.reduce((sum, row) => sum + row[1], 0);
    return { chart, name: item[0], count: item[1], total, share: item[1] / total * 100 };
  }

  function renderCharts() {
    const grid = document.getElementById('q2aGrid');
    grid.innerHTML = chartEntries().map(([key, chart]) => {
      const max = Math.max(...chart.items.map((item) => item[1]));
      const total = chart.items.reduce((sum, item) => sum + item[1], 0);
      return `
        <article class="q2a-card" style="--accent:${chart.color}">
          <h3>${chart.title}</h3>
          <div class="q2a-bars">
            ${chart.items.map(([name, count], index) => {
              const value = metric === 'share' ? count / total * 100 : count;
              const maxValue = metric === 'share' ? Math.max(...chart.items.map((item) => item[1] / total * 100)) : max;
              const width = Math.max(2, value / maxValue * 100);
              const active = key === activeChart && index === activeIndex;
              return `
                <button type="button" class="q2a-bar ${active ? 'active' : ''}" data-q2a-bar="${key}:${index}">
                  <span class="q2a-bar-name">${name}</span>
                  <span class="q2a-bar-track"><i style="width:${width}%"></i></span>
                  <b>${metric === 'share' ? `${value.toFixed(1)}%` : count}</b>
                </button>
              `;
            }).join('')}
          </div>
        </article>
      `;
    }).join('');
  }

  function renderPanels() {
    const { chart, name, count, total, share } = activeData();
    document.getElementById('q2aInsights').innerHTML = `
      <article><b>${name}</b><p>Selected item is ${chart.direction}. Influence count is ${count}, representing ${share.toFixed(1)}% of this chart.</p></article>
      <article><b>${metric === 'share' ? 'Share Mode' : 'Count Mode'}</b><p>Bars currently show ${metric === 'share' ? 'relative percentage' : 'raw influence counts'}; dropdown changes redraw all four charts.</p></article>
      <article><b>${activeYear}</b><p>The timeline is focused on ${activeYear}. Click any year or PLAY to update the highlighted data automatically.</p></article>
    `;
    document.getElementById('q2aOverview').innerHTML = `
      <div><span>Total Genres</span><b>21</b></div>
      <div><span>Total Artists</span><b>22</b></div>
      <div><span>Total Influences</span><b>510</b></div>
      <div><span>Selected Count</span><b>${count}</b></div>
      <div><span>Selected Share</span><b>${share.toFixed(1)}%</b></div>
      <div><span>Chart Total</span><b>${total}</b></div>
    `;
    renderCloud(name);
    drawDonut();
    setStatus(`${name}: count ${count}, share ${share.toFixed(1)}%, ${chart.direction}.`);
  }

  function renderCloud(selected) {
    const words = [
      ['Oceanus Folk', 34, 50, 45, colors.blue], ['Indie Folk', 24, 28, 30, colors.orange],
      ['Synthwave', 22, 58, 68, colors.teal], ['Dream Pop', 20, 38, 76, colors.purple],
      ['Desert Rock', 17, 70, 36, colors.blue], ['Doom Metal', 17, 70, 72, colors.purple],
      ['Space Rock', 14, 26, 62, '#ff66d5'], ['Indie Rock', 13, 82, 56, colors.orange],
      ['Americana', 12, 18, 84, '#ffb74f'], ['Psychedelic Rock', 11, 52, 88, '#ff66d5'],
    ];
    document.getElementById('q2aCloud').innerHTML = words.map(([word, size, left, top, color]) => {
      return `<span style="left:${left}%;top:${top}%;font-size:${word === selected ? size + 6 : size}px;--cloud:${word === selected ? '#fff' : color}">${word}</span>`;
    }).join('');
  }

  function drawDonut() {
    const canvas = document.getElementById('q2aDonut');
    const rect = canvas.getBoundingClientRect();
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.max(1, Math.floor(rect.width * dpr));
    canvas.height = Math.max(1, Math.floor(rect.height * dpr));
    const ctx = canvas.getContext('2d');
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    const data = [
      ['Indie Folk', 82, colors.orange], ['Synthwave', 15, colors.teal],
      ['Dream Pop', 15, colors.blue], ['Doom Metal', 12, colors.purple], ['Others', 59, '#9aa9c9'],
    ];
    const sum = data.reduce((acc, row) => acc + row[1], 0);
    let start = -Math.PI / 2;
    ctx.clearRect(0, 0, rect.width, rect.height);
    data.forEach(([, value, color]) => {
      const angle = value / sum * Math.PI * 2;
      ctx.beginPath();
      ctx.moveTo(rect.width / 2, rect.height / 2);
      ctx.arc(rect.width / 2, rect.height / 2, Math.min(rect.width, rect.height) * .47, start, start + angle);
      ctx.closePath();
      ctx.fillStyle = color;
      ctx.shadowColor = color;
      ctx.shadowBlur = 10;
      ctx.fill();
      start += angle;
    });
    ctx.globalCompositeOperation = 'destination-out';
    ctx.beginPath();
    ctx.arc(rect.width / 2, rect.height / 2, Math.min(rect.width, rect.height) * .25, 0, Math.PI * 2);
    ctx.fill();
    ctx.globalCompositeOperation = 'source-over';
    ctx.fillStyle = '#fff';
    ctx.font = '800 17px Inter, system-ui, sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText('19', rect.width / 2, rect.height / 2 + 4);
    document.getElementById('q2aDonutLegend').innerHTML = data.map(([name, value, color]) => {
      return `<span style="--dot:${color}">${name} (${(value / sum * 100).toFixed(1)}%)</span>`;
    }).join('');
  }

  function renderTimeline() {
    const track = document.getElementById('q2aTrack');
    const list = visibleYears();
    if (!list.some(([year]) => year === activeYear)) activeYear = list[0]?.[0] || 2023;
    const min = list[0][0];
    const max = list[list.length - 1][0];
    track.innerHTML = list.map(([year, value]) => {
      const left = max === min ? 0 : (year - min) / (max - min) * 100;
      const color = value >= 40 ? '#ff6c56' : value >= 18 ? '#ff9f28' : value >= 7 ? '#12dfbb' : '#26a9ff';
      return `<button type="button" class="${year === activeYear ? 'active' : ''}" data-q2a-year="${year}" style="left:${left}%;--dot:${color}" title="${year}: ${value}"><span>${year}</span></button>`;
    }).join('');
  }

  function setYear(year) {
    activeYear = Number(year);
    const timelineIndex = Math.max(0, years.findIndex(([entryYear]) => entryYear >= activeYear));
    const visibleKeys = chartEntries().map(([key]) => key);
    activeChart = visibleKeys[timelineIndex % visibleKeys.length] || activeChart;
    activeIndex = timelineIndex % charts[activeChart].items.length;
    render();
  }

  function setStatus(text) {
    const status = document.getElementById('q2aStatus');
    if (status) status.textContent = text;
  }

  function render() {
    ensureActiveVisible();
    renderCharts();
    renderPanels();
    renderTimeline();
  }

  function togglePlay() {
    playing = !playing;
    const button = document.getElementById('q2aPlay');
    button.textContent = playing ? 'PAUSE' : 'PLAY';
    clearInterval(timer);
    if (!playing) return;
    timer = setInterval(() => {
      const list = visibleYears();
      const index = list.findIndex(([year]) => year === activeYear);
      setYear(list[(index + 1) % list.length][0]);
    }, 800);
  }

  function openPage() {
    document.body.classList.remove('future-mode', 'future-two-mode', 'future-analysis-mode', 'influence-mode', 'q2-genre-radial-mode');
    document.body.classList.add('launched', 'relation-mode', 'answer-mode', 'q2-analysis-mode');
    page.setAttribute('aria-hidden', 'false');
    document.getElementById('q2GenreRadialPage')?.setAttribute('aria-hidden', 'true');
    document.getElementById('futurePage')?.setAttribute('aria-hidden', 'true');
    document.getElementById('influencePage')?.setAttribute('aria-hidden', 'true');
    ready = true;
    render();
  }

  function closeToInfluence() {
    clearInterval(timer);
    playing = false;
    document.body.classList.remove('q2-analysis-mode');
    page.setAttribute('aria-hidden', 'true');
    if (window.mc1OpenInfluenceStream) window.mc1OpenInfluenceStream();
    else if (window.mc1PageRouter) window.mc1PageRouter.show('answer');
  }

  function openNext() {
    clearInterval(timer);
    playing = false;
    document.body.classList.remove('q2-analysis-mode');
    page.setAttribute('aria-hidden', 'true');
    if (window.mc1OpenQ2GenreRadial) window.mc1OpenQ2GenreRadial();
    else if (window.mc1OpenFutureForecastDirect) window.mc1OpenFutureForecastDirect();
  }

  function handleAction(event) {
    if (!ready || !document.body.classList.contains('q2-analysis-mode')) return;
    const target = event.target instanceof Element ? event.target : null;
    if (!target || !target.closest('#q2AnalysisPage')) return;
    const bar = target.closest('[data-q2a-bar]');
    if (bar) {
      event.preventDefault();
      event.stopImmediatePropagation();
      const [key, index] = bar.dataset.q2aBar.split(':');
      selectBar(key, index);
      return;
    }
    const year = target.closest('[data-q2a-year]');
    if (year) {
      event.preventDefault();
      event.stopImmediatePropagation();
      setYear(year.dataset.q2aYear);
      return;
    }
    if (target.closest('#q2aPlay')) {
      event.preventDefault();
      event.stopImmediatePropagation();
      togglePlay();
      return;
    }
    if (target.closest('[data-q2a-back]')) {
      event.preventDefault();
      event.stopImmediatePropagation();
      closeToInfluence();
      return;
    }
    if (target.closest('[data-q2a-next]')) {
      event.preventDefault();
      event.stopImmediatePropagation();
      openNext();
    }
  }

  function handleChange(event) {
    if (!ready || !document.body.classList.contains('q2-analysis-mode')) return;
    const target = event.target;
    if (!(target instanceof HTMLSelectElement) || !target.closest('#q2AnalysisPage')) return;
    event.stopImmediatePropagation();
    if (target.id === 'q2aGroup') group = target.value;
    if (target.id === 'q2aMetric') metric = target.value;
    if (target.id === 'q2aRange') range = target.value;
    render();
  }

  page.addEventListener('click', handleAction, true);
  page.addEventListener('pointerup', handleAction, true);
  page.addEventListener('change', handleChange, true);
  window.addEventListener('resize', () => {
    if (document.body.classList.contains('q2-analysis-mode')) render();
  });
  window.addEventListener('keydown', (event) => {
    if (!document.body.classList.contains('q2-analysis-mode')) return;
    if (event.key === 'Escape') {
      event.preventDefault();
      closeToInfluence();
    }
  }, true);

  window.mc1OpenQ2Analysis = openPage;
})();
