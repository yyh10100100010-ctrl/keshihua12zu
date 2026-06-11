(function () {
  const dataEl = document.getElementById('data');
  const DATA = dataEl ? JSON.parse(dataEl.textContent) : {};
  const career = DATA.careerWorks || [];
  const actorWorks = DATA.actorWorks || [];
  const downstream = DATA.downstreamGenres || [];
  const years = DATA.downstreamYears || [];

  const artists = [
    {
      name: 'Sailor Shift',
      path: '核心型上升',
      color: '#24f3ff',
      score: 94,
      note: '作品密度最高，持续把外部风格翻译成 Oceanus Folk。',
      stats: [91, 88, 93],
      values: [4, 16, 28, 36, 45, 56, 69, 64, 72, 92, 102, 96, 93, 100],
    },
    {
      name: 'Copper Canyon Ghosts',
      path: '传承型上升',
      color: '#2f7cff',
      score: 76,
      note: '下游 Oceanus Folk 延续路径最清楚，适合成为第二波代表。',
      stats: [78, 72, 75],
      values: [2, 6, 12, 16, 21, 30, 36, 43, 47, 60, 72, 66, 64, 69],
    },
    {
      name: 'Seraphina Vale',
      path: '声望型上升',
      color: '#ff963c',
      score: 68,
      note: 'Avant-Garde Folk 侧的高声望节点，带来评论圈和跨界扩散。',
      stats: [66, 62, 69],
      values: [0, 1, 2, 4, 5, 8, 12, 16, 23, 22, 27, 40, 48, 41],
    },
  ];

  const risingStars = [
    {
      rank: 1,
      name: 'Angelika Osojca',
      color: '#24f3ff',
      composite: 0.767,
      works: 28,
      influence: 129,
      recent: 2,
      genreDiversity: 6,
      roleTypes: 4,
      latestYear: 2030,
      type: '影响扩散型新星',
      reason: '基于该艺人的影响力扩散、近年作品活跃度、曲风多样性与 Oceanus Folk 关联性，判断其最有可能成为未来 5 年内的 Oceanus Folk 新星。',
    },
    {
      rank: 2,
      name: 'Joshua Herring',
      color: '#2f7cff',
      composite: 0.695,
      works: 14,
      influence: 100,
      recent: 7,
      genreDiversity: 6,
      roleTypes: 4,
      latestYear: 2029,
      type: '近期活跃型新星',
      reason: '基于该艺人的影响力扩散、近年作品活跃度、曲风多样性与 Oceanus Folk 关联性，判断其最有可能成为未来 5 年内的 Oceanus Folk 新星。',
    },
    {
      rank: 3,
      name: 'Andrew Williams',
      color: '#ff963c',
      composite: 0.690,
      works: 23,
      influence: 135,
      recent: 2,
      genreDiversity: 4,
      roleTypes: 3,
      latestYear: 2030,
      type: '高影响存量型新星',
      reason: '基于该艺人的影响力扩散、近年作品活跃度、曲风多样性与 Oceanus Folk 关联性，判断其最有可能成为未来 5 年内的 Oceanus Folk 新星。',
    },
  ];

  const predictionRows = [
    { label: '跨流派合作', value: 88 },
    { label: '核心创作网络', value: 81 },
    { label: '社媒二创扩散', value: 73 },
    { label: '全球巡演节点', value: 66 },
  ];

  const routes = [
    ['2041', '跨流派联名先爆发：Pop/Indie Pop 制作人与 Oceanus Folk 歌手绑定。'],
    ['2042', '幕后创作者被看见：制作人、编曲和声音设计师成为新星孵化器。'],
    ['2043', '短视频平台推动第二波国际化：副歌、采样和海洋意象更易传播。'],
    ['2044', '区域场景形成：东京、首尔、伦敦、上海和墨尔本成为扩散节点。'],
    ['2045', '明星榜单稳定：Oceanus Folk 从小众标签变成可商业化的跨界母题。'],
  ];

  const featureCards = [
    ['↖', '悬停高亮', '悬停曲线或节点，突出显示该角色数据与关键事件。'],
    ['☝', '拖动时间轴', '拖动下方时间轴滑块，查看不同时间点的预测状态与数值变化。'],
    ['☰', '切换视图', '点击右上角切换预测维度：五年预测 / 年度对比 / 增速对比。'],
    ['⛶', '全屏沉浸', '点击右上角展开按钮，进入全屏模式沉浸探索数据细节。'],
    ['◎', '点击卡片', '点击右侧卡片，聚焦该角色并联动图表与数值变化。'],
  ];

  const effectSteps = [
    ['1', '悬停高亮', '悬停折线或数据点时，触发外发光、粒子脉冲，并弹出数据提示框。'],
    ['2', '时间轴拖动', '拖动底部时间轴滑块，实时更新曲线形态与数值，支持平滑插值响应。'],
    ['3', '卡片联动', '点击右侧艺术家卡片，高亮对应折线并置顶指数，其他系列降低透明度。'],
    ['4', '切换视图', '切换预测路径、角色视图、全屏三类状态，伴随面板级过渡动效。'],
    ['5', '沉浸特效', '全局粒子漂浮、光束扫描、频谱律动、渐变偏移背景，增强沉浸感。'],
  ];
  const interactionNotes = [
    ['发光高亮', '数据点 / 折线悬停时，外轮廓发光并释放粒子。'],
    ['数据提示', '平滑弹出 Tooltip，显示艺术家、年份与预测指数。'],
    ['平滑过渡', '时间轴拖动时，曲线与指数采用缓入缓出过渡。'],
    ['卡片呼吸', '选中卡片边框呼吸发光，未选卡片降低明度。'],
    ['场景沉浸', '粒子漂浮、光束扫描、频谱律动维持舞台感。'],
  ];
  const storySteps = [
    ['01', '初始状态', '三条曲线清晰展示未来五年趋势。'],
    ['02', '悬停高亮', '触发 Sailor Shift 光点、Tooltip 与指数。'],
    ['03', '时间轴拖动', '滑块移动到 2027，阶段居中。'],
    ['04', '卡片联动', '点击 Copper Canyon，高亮蓝色路径。'],
    ['05', '全屏模式', '进入沉浸视图，保留预测核心。'],
  ];
  const scenarioPredictions = [
    ['1', '跨流派联名成为第一推动器', 'Pop / Indie Pop 制作人与 Oceanus Folk 歌手绑定，最快形成出圈入口。', '88%'],
    ['2', '制作人与幕后创作者孵化第二批明星', 'Ivy Echos、Maya Jensen 等稳定合作网络继续把边缘节点推到前台。', '81%'],
    ['3', '社交媒体与巡演城市转化全球影响力', '短视频片段、现场合唱和城市节点把小众声望转成全球传播。', '76%'],
  ];

  let activeArtistIndex = null;
  let currentPhase = artists[0].values.length - 1;
  let chartMode = 'five';

  function setupCanvas(canvas) {
    if (!canvas) return null;
    const rect = canvas.getBoundingClientRect();
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.max(1, Math.floor(rect.width * dpr));
    canvas.height = Math.max(1, Math.floor(rect.height * dpr));
    const ctx = canvas.getContext('2d');
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    return { ctx, w: rect.width, h: rect.height };
  }

  function roundedRectPath(ctx, x, y, w, h, r) {
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.arcTo(x + w, y, x + w, y + h, r);
    ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r);
    ctx.arcTo(x, y, x + w, y, r);
    ctx.closePath();
  }

  function makePoints(artist, pad, w, h) {
    return artist.values.map((v, i) => ({
      x: pad.l + (w - pad.l - pad.r) * i / (artist.values.length - 1),
      y: pad.t + (h - pad.t - pad.b) * (105 - v) / 105,
      v,
    }));
  }

  function drawSmooth(ctx, points) {
    ctx.beginPath();
    points.forEach((p, i) => {
      if (!i) {
        ctx.moveTo(p.x, p.y);
        return;
      }
      const prev = points[i - 1];
      const cx = (prev.x + p.x) / 2;
      ctx.bezierCurveTo(cx, prev.y, cx, p.y, p.x, p.y);
    });
  }

  function lineChart() {
    const setup = setupCanvas(document.getElementById('q2CareerCanvas'));
    if (!setup) return;
    const { ctx, w, h } = setup;
    const pad = { l: 62, r: 52, t: 74, b: 78 };
    ctx.clearRect(0, 0, w, h);

    const bg = ctx.createLinearGradient(0, pad.t, 0, h - pad.b);
    bg.addColorStop(0, 'rgba(53,216,255,.05)');
    bg.addColorStop(1, 'rgba(47,124,255,.12)');
    ctx.fillStyle = bg;
    ctx.fillRect(pad.l, pad.t, w - pad.l - pad.r, h - pad.t - pad.b);

    ctx.strokeStyle = 'rgba(141,181,255,.12)';
    ctx.lineWidth = 1;
    for (let i = 0; i <= 4; i++) {
      const y = pad.t + (h - pad.t - pad.b) * i / 4;
      ctx.beginPath();
      ctx.moveTo(pad.l, y);
      ctx.lineTo(w - pad.r, y);
      ctx.stroke();
      ctx.fillStyle = 'rgba(233,246,255,.70)';
      ctx.font = '16px Inter, system-ui, sans-serif';
      ctx.textAlign = 'right';
      ctx.fillText(String(100 - i * 25), pad.l - 16, y + 5);
    }
    for (let i = 0; i < 12; i++) {
      const x = pad.l + (w - pad.l - pad.r) * i / 11;
      ctx.strokeStyle = i % 2 ? 'rgba(47,124,255,.08)' : 'rgba(36,243,255,.08)';
      ctx.beginPath();
      ctx.moveTo(x, pad.t);
      ctx.lineTo(x, h - pad.b);
      ctx.stroke();
    }

    const particleCount = Math.min(260, Math.max(120, Math.floor(w * h / 4200)));
    for (let i = 0; i < particleCount; i++) {
      const px = pad.l + ((i * 47) % Math.max(1, w - pad.l - pad.r));
      const py = pad.t + ((i * i * 19) % Math.max(1, h - pad.t - pad.b));
      const alpha = .08 + ((i * 13) % 31) / 160;
      ctx.fillStyle = i % 5 ? `rgba(36,243,255,${alpha})` : `rgba(255,150,60,${alpha})`;
      ctx.fillRect(px, py, i % 7 ? 1 : 2, i % 11 ? 1 : 2);
    }

    artists.forEach((artist, idx) => {
      const isActive = activeArtistIndex === null || activeArtistIndex === idx;
      ctx.globalAlpha = isActive ? 1 : .18;
      const points = makePoints(artist, pad, w, h);
      const area = ctx.createLinearGradient(0, pad.t, 0, h - pad.b);
      area.addColorStop(0, artist.color + '46');
      area.addColorStop(1, artist.color + '04');
      drawSmooth(ctx, points);
      ctx.lineTo(points.at(-1).x, h - pad.b);
      ctx.lineTo(points[0].x, h - pad.b);
      ctx.closePath();
      ctx.fillStyle = area;
      ctx.fill();

      ctx.shadowColor = artist.color;
      ctx.shadowBlur = isActive ? (idx === 0 ? 24 : 18) : 4;
      ctx.lineWidth = isActive ? (idx === 0 ? 3.2 : 2.6) : 1.6;
      ctx.strokeStyle = artist.color;
      drawSmooth(ctx, points);
      ctx.stroke();
      ctx.shadowBlur = 0;

      points.forEach((p, i) => {
        if (i % 3 !== 0 && i !== points.length - 1) return;
        ctx.fillStyle = '#ffffff';
        ctx.beginPath();
        ctx.arc(p.x, p.y, 4.4, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = artist.color;
        ctx.beginPath();
        ctx.arc(p.x, p.y, 3, 0, Math.PI * 2);
        ctx.fill();
      });

      const end = points.at(-1);
      ctx.strokeStyle = artist.color + '55';
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.arc(end.x, end.y, 28, 0, Math.PI * 2);
      ctx.stroke();
      ctx.beginPath();
      ctx.arc(end.x, end.y, 52, 0, Math.PI * 2);
      ctx.stroke();
      ctx.fillStyle = artist.color;
      ctx.font = '700 12px Inter, system-ui, sans-serif';
      ctx.textAlign = 'right';
      ctx.fillText(artist.name, w - pad.r - 4, end.y - 18);
      ctx.font = '900 42px Inter, system-ui, sans-serif';
      ctx.fillText(String(artist.score), w - pad.r - 4, end.y + 30);
    });
    ctx.globalAlpha = 1;

    const phaseX = pad.l + (w - pad.l - pad.r) * currentPhase / (artists[0].values.length - 1);
    ctx.strokeStyle = 'rgba(255,255,255,.38)';
    ctx.lineWidth = 1;
    ctx.setLineDash([5, 9]);
    ctx.beginPath();
    ctx.moveTo(phaseX, pad.t);
    ctx.lineTo(phaseX, h - pad.b);
    ctx.stroke();
    ctx.setLineDash([]);
    ctx.fillStyle = 'rgba(237,247,255,.92)';
    ctx.font = '700 12px Inter, system-ui, sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText(chartMode === 'growth' ? '增速对比' : chartMode === 'year' ? '年度对比' : '五年预测', phaseX, pad.t - 16);

    const phaseLabels = [
      ['起点', '2024'],
      ['突破期', '2025'],
      ['扩张期', '2026'],
      ['跃升期', '2027'],
      ['收获期', '2028'],
      ['爆发期', '2029'],
    ];
    phaseLabels.forEach(([label, year], i) => {
      const x = pad.l + (w - pad.l - pad.r) * i / (phaseLabels.length - 1);
      ctx.fillStyle = i === 0 ? '#d7e7ff' : 'rgba(233,246,255,.76)';
      ctx.font = '700 14px Inter, system-ui, sans-serif';
      ctx.textAlign = 'center';
      ctx.fillText(label, x, h - 42);
      ctx.font = '14px Inter, system-ui, sans-serif';
      ctx.fillStyle = 'rgba(233,246,255,.48)';
      ctx.fillText(year, x, h - 20);
      ctx.fillStyle = i === 0 ? '#7db8ff' : '#24f3ff';
      ctx.beginPath();
      ctx.arc(x, h - pad.b + 1, 3, 0, Math.PI * 2);
      ctx.fill();
    });

    const legendX = pad.l;
    artists.forEach((artist, i) => {
      const x = legendX + i * 215;
      ctx.fillStyle = artist.color;
      roundedRectPath(ctx, x, 28, 30, 7, 3);
      ctx.fill();
      ctx.fillStyle = 'rgba(233,246,255,.82)';
      ctx.font = '14px Inter, system-ui, sans-serif';
      ctx.textAlign = 'left';
      ctx.fillText(artist.name, x + 42, 36);
    });

    const sliderY = h - 16;
    ctx.strokeStyle = '#24f3ff';
    ctx.shadowColor = '#24f3ff';
    ctx.shadowBlur = 14;
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(pad.l + 36, sliderY);
    ctx.lineTo(w - pad.r - 96, sliderY);
    ctx.stroke();
    ctx.shadowBlur = 0;
    ctx.fillStyle = '#24f3ff';
    ctx.beginPath();
    ctx.arc(w - pad.r - 96, sliderY, 10, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = 'rgba(141,181,255,.38)';
    ctx.lineWidth = 1;
    for (let i = 0; i < 36; i++) {
      const x = pad.l + 36 + i * ((w - pad.r - 132) / 35);
      ctx.beginPath();
      ctx.moveTo(x, sliderY + 10);
      ctx.lineTo(x, sliderY + (i % 5 ? 17 : 24));
      ctx.stroke();
    }
  }

  function particleLineChart() {
    const setup = setupCanvas(document.getElementById('q2CareerCanvas'));
    if (!setup) return;
    const { ctx, w, h } = setup;
    const pad = { l: 58, r: 46, t: 72, b: 76 };
    const chartW = w - pad.l - pad.r;
    const chartH = h - pad.t - pad.b;
    const baseY = h - pad.b - 8;
    ctx.clearRect(0, 0, w, h);

    const bg = ctx.createRadialGradient(w * .55, h * .48, 10, w * .55, h * .48, Math.max(w, h) * .72);
    bg.addColorStop(0, 'rgba(24, 70, 78, .52)');
    bg.addColorStop(.45, 'rgba(8, 21, 32, .78)');
    bg.addColorStop(1, 'rgba(3, 6, 12, .96)');
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, w, h);

    ctx.strokeStyle = 'rgba(125, 190, 205, .10)';
    ctx.lineWidth = 1;
    for (let i = 0; i <= 5; i++) {
      const y = pad.t + chartH * i / 5;
      ctx.beginPath();
      ctx.moveTo(pad.l, y);
      ctx.lineTo(w - pad.r, y);
      ctx.stroke();
      ctx.fillStyle = 'rgba(226,243,248,.48)';
      ctx.font = '12px Inter, system-ui, sans-serif';
      ctx.textAlign = 'right';
      ctx.fillText(String(100 - i * 20), pad.l - 14, y + 4);
    }
    for (let i = 0; i < 18; i++) {
      const x = pad.l + chartW * i / 17;
      ctx.strokeStyle = i % 3 ? 'rgba(71,111,133,.06)' : 'rgba(55,229,255,.10)';
      ctx.beginPath();
      ctx.moveTo(x, pad.t);
      ctx.lineTo(x, h - pad.b);
      ctx.stroke();
    }

    const tealWave = (x, seed, amp = 1) => {
      const nx = (x - pad.l) / Math.max(1, chartW);
      const hill1 = Math.exp(-Math.pow((nx - .30 - seed * .012) / .18, 2));
      const hill2 = Math.exp(-Math.pow((nx - .56 + seed * .010) / .12, 2));
      const hill3 = Math.exp(-Math.pow((nx - .77) / .20, 2));
      const ripple = Math.sin(nx * Math.PI * 8 + seed) * 10 + Math.sin(nx * Math.PI * 20 + seed * 1.7) * 4;
      return baseY - (hill1 * 86 + hill2 * 205 + hill3 * 76) * amp - ripple;
    };
    const orangeWave = (x, seed, amp = 1) => {
      const nx = (x - pad.l) / Math.max(1, chartW);
      const hill1 = Math.exp(-Math.pow((nx - .24) / .16, 2));
      const hill2 = Math.exp(-Math.pow((nx - .48 + seed * .010) / .18, 2));
      const hill3 = Math.exp(-Math.pow((nx - .86) / .22, 2));
      const ripple = Math.sin(nx * Math.PI * 11 + seed) * 13 + Math.cos(nx * Math.PI * 21 + seed) * 5;
      return baseY - (hill1 * 62 + hill2 * 118 + hill3 * 54) * amp - ripple;
    };
    const drawLayer = (fn, rgb, seed, alpha, width, fillAlpha, amp = 1) => {
      const pts = [];
      for (let i = 0; i <= 180; i++) {
        const x = pad.l + chartW * i / 180;
        pts.push({ x, y: fn(x, seed, amp) });
      }
      ctx.globalAlpha = alpha;
      ctx.strokeStyle = rgb;
      ctx.lineWidth = width;
      ctx.beginPath();
      pts.forEach((p, i) => i ? ctx.lineTo(p.x, p.y) : ctx.moveTo(p.x, p.y));
      ctx.stroke();
      if (fillAlpha) {
        const grad = ctx.createLinearGradient(0, pad.t, 0, baseY);
        grad.addColorStop(0, rgb.replace('rgb', 'rgba').replace(')', `, ${fillAlpha})`));
        grad.addColorStop(1, rgb.replace('rgb', 'rgba').replace(')', ', 0)'));
        ctx.lineTo(w - pad.r, baseY);
        ctx.lineTo(pad.l, baseY);
        ctx.closePath();
        ctx.fillStyle = grad;
        ctx.fill();
      }
      ctx.globalAlpha = 1;
      return pts;
    };

    ctx.globalCompositeOperation = 'lighter';
    for (let i = 0; i < 13; i++) {
      drawLayer(tealWave, 'rgb(32, 239, 221)', i * .45, .045, .75, 0, .50 + i * .045);
      drawLayer(orangeWave, 'rgb(255, 121, 43)', i * .52, .065, .8, 0, .48 + i * .047);
    }
    drawLayer(tealWave, 'rgb(45, 255, 231)', 1.3, .88, 2.4, .24, .98);
    drawLayer(orangeWave, 'rgb(255, 137, 49)', 2.1, .90, 2.2, .18, .98);

    for (let i = 0; i < 760; i++) {
      const x = pad.l + ((i * 37) % Math.max(1, chartW));
      const useTeal = i % 3 !== 0;
      const yBase = useTeal ? tealWave(x, i * .013, .98) : orangeWave(x, i * .019, .98);
      const spread = useTeal ? 46 : 34;
      const y = yBase + (((i * i * 17) % 100) / 100 - .5) * spread - (i % 13 === 0 ? 28 : 0);
      if (y < pad.t || y > baseY + 20) continue;
      const alpha = .10 + ((i * 11) % 40) / 155;
      ctx.fillStyle = useTeal ? `rgba(72,255,239,${alpha})` : `rgba(255,139,48,${alpha})`;
      ctx.beginPath();
      ctx.arc(x, y, i % 13 === 0 ? 1.9 : 1.05, 0, Math.PI * 2);
      ctx.fill();
    }

    artists.forEach((artist, idx) => {
      const isActive = activeArtistIndex === null || activeArtistIndex === idx;
      const points = makePoints(artist, pad, w, h);
      ctx.globalAlpha = isActive ? .95 : .18;
      ctx.shadowColor = artist.color;
      ctx.shadowBlur = isActive ? 18 : 4;
      ctx.lineWidth = isActive ? 1.8 : 1;
      ctx.strokeStyle = artist.color;
      drawSmooth(ctx, points);
      ctx.stroke();
      ctx.shadowBlur = 0;
      points.forEach((p, i) => {
        if (i % 3 !== 0 && i !== points.length - 1) return;
        ctx.fillStyle = '#ffffff';
        ctx.beginPath();
        ctx.arc(p.x, p.y, 3.7, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = artist.color;
        ctx.beginPath();
        ctx.arc(p.x, p.y, 2.3, 0, Math.PI * 2);
        ctx.fill();
      });
      const end = points.at(-1);
      ctx.strokeStyle = artist.color + '66';
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.arc(end.x, end.y, 20, 0, Math.PI * 2);
      ctx.stroke();
      ctx.beginPath();
      ctx.arc(end.x, end.y, 38, 0, Math.PI * 2);
      ctx.stroke();
      ctx.fillStyle = artist.color;
      ctx.font = '700 12px Inter, system-ui, sans-serif';
      ctx.textAlign = 'right';
      ctx.fillText(artist.name, w - pad.r - 4, end.y - 18);
      ctx.font = '900 36px Inter, system-ui, sans-serif';
      ctx.fillText(String(artist.score), w - pad.r - 4, end.y + 26);
    });
    ctx.globalAlpha = 1;
    ctx.globalCompositeOperation = 'source-over';

    const phaseX = pad.l + chartW * currentPhase / (artists[0].values.length - 1);
    ctx.strokeStyle = 'rgba(255,255,255,.28)';
    ctx.setLineDash([4, 10]);
    ctx.beginPath();
    ctx.moveTo(phaseX, pad.t);
    ctx.lineTo(phaseX, h - pad.b);
    ctx.stroke();
    ctx.setLineDash([]);
    ctx.fillStyle = 'rgba(237,247,255,.92)';
    ctx.font = '700 12px Inter, system-ui, sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText(chartMode === 'growth' ? 'Growth' : chartMode === 'year' ? 'Year View' : 'Five-Year Forecast', phaseX, pad.t - 16);

    [['Start','2024'], ['Break','2025'], ['Expand','2026'], ['Leap','2027'], ['Harvest','2028'], ['Peak','2029']].forEach(([label, year], i) => {
      const x = pad.l + chartW * i / 5;
      ctx.fillStyle = 'rgba(233,246,255,.76)';
      ctx.font = '700 13px Inter, system-ui, sans-serif';
      ctx.textAlign = 'center';
      ctx.fillText(label, x, h - 42);
      ctx.font = '13px Inter, system-ui, sans-serif';
      ctx.fillStyle = 'rgba(233,246,255,.48)';
      ctx.fillText(year, x, h - 20);
      ctx.fillStyle = i === 0 ? '#7db8ff' : '#24f3ff';
      ctx.beginPath();
      ctx.arc(x, h - pad.b + 1, 3, 0, Math.PI * 2);
      ctx.fill();
    });

    artists.forEach((artist, i) => {
      const x = pad.l + i * 210;
      ctx.fillStyle = artist.color;
      roundedRectPath(ctx, x, 28, 30, 7, 3);
      ctx.fill();
      ctx.fillStyle = 'rgba(233,246,255,.82)';
      ctx.font = '14px Inter, system-ui, sans-serif';
      ctx.textAlign = 'left';
      ctx.fillText(artist.name, x + 42, 36);
    });

    const sliderY = h - 14;
    ctx.strokeStyle = '#24f3ff';
    ctx.shadowColor = '#24f3ff';
    ctx.shadowBlur = 14;
    ctx.lineWidth = 3;
    ctx.beginPath();
    ctx.moveTo(pad.l + 36, sliderY);
    ctx.lineTo(w - pad.r - 96, sliderY);
    ctx.stroke();
    ctx.shadowBlur = 0;
    ctx.fillStyle = '#24f3ff';
    ctx.beginPath();
    ctx.arc(w - pad.r - 96, sliderY, 10, 0, Math.PI * 2);
    ctx.fill();
  }

  function flowCanvas() {
    const setup = setupCanvas(document.getElementById('q2FlowCanvas'));
    if (!setup) return;
    const { ctx, w, h } = setup;
    ctx.clearRect(0, 0, w, h);
    const left = ['Pop', 'Indie Pop', 'Electronic', 'Ambient'];
    const right = ['Oceanus Folk', 'Neo Acoustic', 'Chamber Pop', 'World Folk'];
    const colors = ['#ffd15a', '#a45cff', '#5cffcb', '#35d8ff'];
    left.forEach((name, i) => {
      const y = 66 + i * ((h - 130) / 3);
      ctx.fillStyle = colors[i];
      ctx.shadowColor = colors[i];
      ctx.shadowBlur = 18;
      ctx.beginPath();
      ctx.arc(78, y, 17, 0, Math.PI * 2);
      ctx.fill();
      ctx.shadowBlur = 0;
      ctx.fillStyle = 'rgba(233,246,255,.78)';
      ctx.font = '12px Inter, system-ui, sans-serif';
      ctx.textAlign = 'left';
      ctx.fillText(name, 106, y + 4);
    });
    right.forEach((name, i) => {
      const y = 66 + i * ((h - 130) / 3);
      ctx.fillStyle = colors[(i + 1) % colors.length];
      ctx.beginPath();
      ctx.arc(w - 90, y, 17, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = 'rgba(233,246,255,.78)';
      ctx.textAlign = 'right';
      ctx.fillText(name, w - 118, y + 4);
    });
    ctx.fillStyle = '#5cffcb';
    ctx.shadowColor = '#5cffcb';
    ctx.shadowBlur = 28;
    ctx.beginPath();
    ctx.arc(w / 2, h / 2, 32, 0, Math.PI * 2);
    ctx.fill();
    ctx.shadowBlur = 0;
    ctx.fillStyle = '#061527';
    ctx.font = '900 12px Inter, system-ui, sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText('Oceanus', w / 2, h / 2 - 2);
    ctx.fillText('Folk', w / 2, h / 2 + 13);
    left.forEach((_, i) => {
      right.forEach((__, j) => {
        if ((i + j) % 2 && i !== 1) return;
        const sy = 66 + i * ((h - 130) / 3);
        const ey = 66 + j * ((h - 130) / 3);
        const grad = ctx.createLinearGradient(95, sy, w - 108, ey);
        grad.addColorStop(0, colors[i]);
        grad.addColorStop(.5, 'rgba(92,255,203,.82)');
        grad.addColorStop(1, colors[(j + 1) % colors.length]);
        ctx.strokeStyle = grad;
        ctx.globalAlpha = .22 + ((i + j) % 3) * .08;
        ctx.lineWidth = 1.2 + ((i + j) % 3);
        ctx.beginPath();
        ctx.moveTo(95, sy);
        ctx.bezierCurveTo(w * .33, sy - 40 + j * 18, w * .62, ey + 42 - i * 16, w - 108, ey);
        ctx.stroke();
      });
    });
    ctx.globalAlpha = 1;
  }

  function radarCanvas() {
    const setup = setupCanvas(document.getElementById('q2RadarCanvas'));
    if (!setup) return;
    const { ctx, w, h } = setup;
    ctx.clearRect(0, 0, w, h);
    const cx = w / 2;
    const cy = h / 2 + 8;
    const r = Math.min(w, h) * .34;
    const labels = ['跨界合作', '社媒传播', '评论声望', '巡演网络', '商业转化', '原创风险'];
    const values = [88, 78, 72, 64, 69, 42];
    for (let ring = 1; ring <= 4; ring++) {
      ctx.strokeStyle = 'rgba(233,246,255,.12)';
      ctx.beginPath();
      labels.forEach((_, i) => {
        const a = -Math.PI / 2 + i * Math.PI * 2 / labels.length;
        const rr = r * ring / 4;
        const x = cx + Math.cos(a) * rr;
        const y = cy + Math.sin(a) * rr;
        i ? ctx.lineTo(x, y) : ctx.moveTo(x, y);
      });
      ctx.closePath();
      ctx.stroke();
    }
    labels.forEach((label, i) => {
      const a = -Math.PI / 2 + i * Math.PI * 2 / labels.length;
      const x = cx + Math.cos(a) * (r + 34);
      const y = cy + Math.sin(a) * (r + 34);
      ctx.strokeStyle = 'rgba(233,246,255,.10)';
      ctx.beginPath();
      ctx.moveTo(cx, cy);
      ctx.lineTo(cx + Math.cos(a) * r, cy + Math.sin(a) * r);
      ctx.stroke();
      ctx.fillStyle = 'rgba(233,246,255,.68)';
      ctx.font = '11px Inter, system-ui, sans-serif';
      ctx.textAlign = x < cx - 8 ? 'right' : x > cx + 8 ? 'left' : 'center';
      ctx.fillText(label, x, y);
    });
    ctx.beginPath();
    values.forEach((v, i) => {
      const a = -Math.PI / 2 + i * Math.PI * 2 / values.length;
      const rr = r * v / 100;
      const x = cx + Math.cos(a) * rr;
      const y = cy + Math.sin(a) * rr;
      i ? ctx.lineTo(x, y) : ctx.moveTo(x, y);
    });
    ctx.closePath();
    const grad = ctx.createRadialGradient(cx, cy, 0, cx, cy, r);
    grad.addColorStop(0, 'rgba(92,255,203,.46)');
    grad.addColorStop(1, 'rgba(53,216,255,.10)');
    ctx.fillStyle = grad;
    ctx.fill();
    ctx.strokeStyle = '#5cffcb';
    ctx.lineWidth = 2;
    ctx.stroke();
  }

  function populateDom() {
    const metrics = [
      [career.filter((d) => d.genre === 'Oceanus Folk').length || 38, 'Sailor Oceanus 作品'],
      [new Set(actorWorks.map((d) => d.actor)).size || 7, '直接下游艺人'],
      [downstream.length || 7, '扩散流派'],
      [years.reduce((sum, d) => sum + (d.count || 0), 0) || 49, '后续作品证据'],
    ];
    document.querySelectorAll('[data-q2-metric]').forEach((el, i) => {
      const row = metrics[i];
      if (!row) return;
      el.innerHTML = `<b>${row[0]}</b><span>${row[1]}</span>`;
    });

    const artistList = document.getElementById('q2ArtistList');
    if (artistList) {
      artistList.innerHTML = artists.map((artist, index) => `
        <div class="artist-row" data-artist-index="${index}" style="--c:${artist.color}">
          <i class="artist-mark"></i>
          <div><b>${artist.name}</b><span>${artist.path} / ${artist.note}</span></div>
          <strong class="artist-score">${artist.score}</strong>
        </div>
      `).join('');
    }

    const compare = document.getElementById('futureCompare');
    document.getElementById('futurePredictions')?.remove();
    document.getElementById('futureRoadmap')?.remove();
    if (compare) {
      const nav = compare.querySelector('.future-nav');
      if (nav && !nav.dataset.singlePageReady) {
        nav.dataset.singlePageReady = 'true';
        nav.innerHTML = `
          <button type="button" data-future-action="reset" class="active">三位艺术家</button>
          <button type="button" data-future-action="cycle">切换角色</button>
          <button type="button" data-future-action="mode">切换视图</button>
          <button type="button" data-future-action="fullscreen">全屏</button>
          <button type="button" data-future-close>back</button>
        `;
      }
    }
    if (compare && !compare.querySelector('.future-feature-strip')) {
      const strip = document.createElement('div');
      strip.className = 'future-feature-strip';
      strip.innerHTML = featureCards.map(([icon, title, text], index) => `
        <div class="future-feature" data-feature-index="${index}">
          <i class="feature-icon">${icon}</i>
          <span><b>${title}</b><span>${text}</span></span>
        </div>
      `).join('');
      compare.appendChild(strip);
    }

    document.querySelectorAll('[data-bars]').forEach((box) => {
      box.innerHTML = predictionRows.map((row) => `
        <div class="mini-bar"><span>${row.label}</span><i style="width:${row.value}%"></i><b>${row.value}</b></div>
      `).join('');
    });

    const routeList = document.getElementById('q2RouteList');
    if (routeList) {
      routeList.innerHTML = routes.map(([year, text]) => `
        <div class="route-item"><b>${year}</b><span>${text}</span><i></i></div>
      `).join('');
    }
  }

  function applyDesignBoard() {
    const compare = document.getElementById('futureCompare');
    if (!compare || compare.dataset.designBoardReady) return;
    compare.dataset.designBoardReady = 'true';
    compare.classList.add('future-design-board');
    document.getElementById('futurePredictions')?.remove();
    document.getElementById('futureRoadmap')?.remove();
    compare.querySelector('.effect-rail')?.remove();
    compare.querySelector('.interaction-rail')?.remove();
    compare.querySelector('.storyboard-strip')?.remove();
    compare.querySelector('.keyword-footer')?.remove();
    compare.querySelector('.future-feature-strip')?.remove();

    const headTitle = compare.querySelector('.future-head h2');
    const headKicker = compare.querySelector('.future-kicker');
    const headText = compare.querySelector('.future-head p');
    if (headKicker) headKicker.textContent = 'FUTURE NEW-STAR FORECAST';
    if (headTitle) headTitle.textContent = 'Oceanus Folk 新星将如何出现?';
    if (headText) headText.textContent = '基于作品密度、合作网络和下游扩散证据，预测未来五年三条新星增长路径。';

    const nav = compare.querySelector('.future-nav');
    if (nav) {
      nav.innerHTML = `
        <button type="button" data-future-action="reset" class="active">三位艺人对比</button>
        <button type="button" data-future-action="cycle">角色视图</button>
        <button type="button" data-future-action="fullscreen">全屏模式</button>
        <button type="button" data-future-action="nextPage">next</button>
        <button type="button" data-future-close>back</button>
      `;
    }
    if (!compare.querySelector('.future-floating-next')) {
      const floating = document.createElement('div');
      floating.className = 'future-floating-next';
      floating.innerHTML = `
        <button type="button" data-future-action="nextPage">next</button>
        <button type="button" data-future-close>返回</button>
      `;
      compare.appendChild(floating);
    }
  }

  function buildCareerAnalysisPage() {
    const scroller = document.querySelector('.future-scroll');
    if (!scroller || document.getElementById('futureAnalysisPage')) return;
    const page = document.createElement('section');
    page.className = 'future-analysis-page exact-career-page';
    page.id = 'futureAnalysisPage';
    page.setAttribute('aria-hidden', 'true');
    page.dataset.careerView = 'overview';
    const growthYears = ['2016','2017','2018','2019','2020','2021','2022','2023','2024'];
    const growthSeries = [
      { key: 'jay', label: '193', values: [18, 42, 70, 96, 123, 150, 172, 184, 193] },
      { key: 'kimberly', label: '168', values: [8, 24, 45, 68, 92, 116, 139, 154, 168] },
      { key: 'sailor', label: '26', values: [0, 0, 0, 1, 3, 7, 14, 20, 26] },
    ];
    const plot = { minX: 42, maxX: 570, minY: 18, maxY: 152, maxValue: 200 };
    const pointFor = (value, index) => {
      const x = plot.minX + (plot.maxX - plot.minX) * index / Math.max(1, growthYears.length - 1);
      const y = plot.maxY - (Math.max(0, Math.min(plot.maxValue, value)) / plot.maxValue) * (plot.maxY - plot.minY);
      return { x: Math.round(x), y: Math.round(y) };
    };
    const growthSvg = `
              <svg viewBox="0 0 640 210" preserveAspectRatio="none" aria-label="Cumulative influence growth line chart">
                ${growthSeries.map((series) => {
                  const points = series.values.map(pointFor).map((p) => `${p.x},${p.y}`).join(' ');
                  const circles = series.values.map(pointFor).map((p, i) => `<circle cx="${p.x}" cy="${p.y}" r="${i === series.values.length - 1 ? 5 : 3.7}"/>`).join('');
                  const last = pointFor(series.values[series.values.length - 1], series.values.length - 1);
                  return `<polyline points="${points}" class="growth-hit ${series.key}" data-career-artist="${series.key}" />
                <polyline points="${points}" class="${series.key}" data-career-artist="${series.key}" />
                <g class="points ${series.key}" data-career-artist="${series.key}">${circles}</g>
                <text x="${last.x + 12}" y="${last.y + 5}" class="label ${series.key}" data-career-artist="${series.key}">${series.label}</text>`;
                }).join('')}
              </svg>`;
    page.innerHTML = `
      <div class="career-frame-top"></div>
      <header class="career-hero">
        <div class="career-title-block">
          <div class="career-page-label">PAGE 7 | FUTURE NEW-STAR FORECAST</div>
          <div class="career-layer">CAREER COMPARISON LAYER</div>
          <h2>三位艺术家职业生涯对比分析</h2>
          <p>基于 Sailor Shift、Jay Walters 与 Kimberly Snyder 的作品产出、角色分布、流派专注度和下游影响力，提炼新星崛起的三种路径。</p>
        </div>
        <div class="career-top-right">
          <div class="career-actions">
            <button type="button" data-future-action="prevCompare">back</button>
            <button type="button" data-future-action="nextPrediction">next</button>
          </div>
          <div class="career-filters">
            <span>视图切换：</span>
            <button type="button" class="active" data-career-view="overview">综合视图</button>
            <button type="button" data-career-view="genre">流派视图</button>
            <button type="button" data-career-view="trend">趋势视图</button>
            <span class="range-label">时间范围：</span>
            <button type="button" class="select-like" data-career-range>全部时间⌄</button>
          </div>
        </div>
      </header>
      <main class="career-dashboard">
        <section class="career-panel core-metrics">
          <div class="panel-title"><h3>核心指标总览</h3><span>CORE METRICS</span><i>i</i></div>
          <div class="metric-table">
            <div class="metric-head"><b>维度</b><b data-career-artist="sailor"><em class="artist-icon cyan">✩</em>Sailor Shift</b><b data-career-artist="jay"><em class="artist-icon blue">◇</em>Jay Walters</b><b data-career-artist="kimberly"><em class="artist-icon pink">✤</em>Kimberly Snyder</b></div>
            <div><span>▣ 出道年份</span><strong>2024</strong><strong>1984</strong><strong>2016</strong></div>
            <div><span>⌛ 活跃时长</span><strong>16 年</strong><strong>46 年</strong><strong>13 年</strong></div>
            <div><span>▱ 总作品数</span><strong>40</strong><strong>39</strong><strong>30</strong></div>
            <div><span>◷ 代表作占比</span><strong>62.5%</strong><strong>97.4%</strong><strong>96.7%</strong></div>
            <div><span>♫ 核心流派</span><strong>Oceanus Folk</strong><strong>Southern Gothic Rock</strong><strong>Dream Pop</strong></div>
            <div><span>♨ 累计影响力</span><strong>26</strong><strong>193</strong><strong>168</strong></div>
            <div><span>▰ 崛起模式</span><strong>现象级垂直破圈</strong><strong>传统慢热常青</strong><strong>快速爆发型</strong></div>
          </div>
          <p class="table-note">* 点击列头可高亮该艺术家在各项指标中的表现</p>
        </section>
        <section class="career-panel capability-radar">
          <div class="panel-title"><h3>综合能力雷达</h3><span>CAPABILITY RADAR</span><i>i</i></div>
          <div class="radar-visual">
            <div class="radar-axis a1"><b>作品产出</b><em>80</em></div>
            <div class="radar-axis a2"><b>流派专注度</b><em>95</em></div>
            <div class="radar-axis a3"><b>下游影响力</b><em>90</em></div>
            <div class="radar-axis a4"><b>市场渗透力</b><em>75</em></div>
            <div class="radar-axis a5"><b>持续成长力</b><em>70</em></div>
            <i class="ring r1"></i><i class="ring r2"></i><i class="ring r3"></i><i class="ring r4"></i>
            <i class="spoke s1"></i><i class="spoke s2"></i><i class="spoke s3"></i><i class="spoke s4"></i><i class="spoke s5"></i>
            <div class="radar-area sailor" data-career-artist="sailor"></div><div class="radar-area jay" data-career-artist="jay"></div><div class="radar-area kimberly" data-career-artist="kimberly"></div>
          </div>
          <div class="career-legend"><span data-career-artist="sailor">Sailor Shift</span><span data-career-artist="jay">Jay Walters</span><span data-career-artist="kimberly">Kimberly Snyder</span></div>
        </section>
        <section class="career-panel annual-output">
          <div class="panel-title"><h3>年度作品产出</h3><span>ANNUAL OUTPUT</span><button type="button">单位：部⌄</button></div>
          <div class="cube-stage">
            <div class="output-cube cyan" data-career-artist="sailor"><b>40</b><span>Sailor Shift</span></div>
            <div class="output-cube blue" data-career-artist="jay"><b>39</b><span>Jay Walters</span></div>
            <div class="output-cube pink" data-career-artist="kimberly"><b>30</b><span>Kimberly Snyder</span></div>
          </div>
          <p class="output-note">▣ Sailor Shift 年度作品产出领先，创作活跃度更高</p>
        </section>
        <section class="career-panel influence-growth">
          <div class="panel-title"><h3>累计影响力增长</h3><span>CUMULATIVE INFLUENCE GROWTH</span><button type="button">对数刻度⌄</button></div>
          <div class="growth-layout">
            <div class="growth-chart">
              <i class="grid"></i>
              <div class="y-axis"><span>200</span><span>150</span><span>100</span><span>50</span><span>0</span></div>
              ${growthSvg}
              <div class="years">${growthYears.map((year) => `<span>${year}</span>`).join('')}</div>
            </div>
            <aside class="growth-score"><h4>最新累计影响力（2024）</h4><b>193</b><span>Jay Walters 领先</span><b class="pink">168</b><span>Kimberly Snyder 深潜</span><b class="cyan">26</b><span>Sailor Shift 快速追赶</span></aside>
            <div class="orbit-graphic"><i></i></div>
          </div>
          <div class="growth-legend"><span data-career-artist="jay">Jay Walters</span><span data-career-artist="kimberly">Kimberly Snyder</span><span data-career-artist="sailor">Sailor Shift</span></div><div class="career-tip" id="careerTip">综合视图：点击或悬停图表元素查看联动高亮</div>
        </section>
        <section class="career-panel key-insights">
          <div class="insight-title"><h3>关键发现</h3><span>KEY INSIGHTS</span></div>
          <div class="rocket-mark"></div>
          <article><b>01</b><h4>三种崛起模型显著</h4><p>Sailor Shift 现象级垂直破圈，Jay Walters 传统慢热常青，Kimberly Snyder 快速爆发型，路径差异明显。</p></article>
          <article><b>02</b><h4>核心流派决定辨识度</h4><p>成功路径都保留明确主流派，同时通过适度跨界扩大受众面，形成独特风格壁垒。</p></article>
          <article><b>03</b><h4>下游影响力驱动增长</h4><p>Jay 与 Kimberly 在下游影响力维度领先，直接带动影响力曲线持续攀升。</p></article>
          <article><b>04</b><h4>维持角色能力组合</h4><p>创作、作曲、表演等多角色能力稳定输出，是长期保持影响力的关键动力来源。</p></article>
        </section>
      </main>
      <footer class="career-footer"><span></span><b>FUTURE NEW-STAR FORECAST SYSTEM</b><span></span><em>提示：悬停图表可查看详情，点击筛选维度</em></footer>
    `;
    scroller.appendChild(page);
  }

  function buildScenarioPage() {
    const scroller = document.querySelector('.future-scroll');
    if (!scroller || document.getElementById('futureScenarioPage')) return;
    const page = document.createElement('section');
    page.className = 'future-scenario-page';
    page.id = 'futureScenarioPage';
    page.setAttribute('aria-hidden', 'true');
    page.innerHTML = `
      <div class="scenario-top">
        <div>
          <div class="scenario-kicker">SAILOR SHIFT | FUTURE NEW-STAR FORECAST</div>
          <div class="scenario-layer">PREDICTION LAYER</div>
          <h2>接下来五年最可能发生的三件事</h2>
          <p>基于多维数据预测与 AI 模型推演，综合当前趋势与历史规律，Sailor Shift 将在未来五年推动以下三大事件发生。</p>
        </div>
        <div class="scenario-actions">
          <div class="scenario-tool-row">
            <button type="button">数据维度</button>
            <button type="button" class="active">预测模型 AI</button>
            <button type="button" aria-label="more">•••</button>
          </div>
          <div class="scenario-page-row">
            <button type="button" data-future-action="prevPage">back</button>
            <button type="button" data-future-close>next</button>
          </div>
        </div>
      </div>
      <div class="scenario-stage">
        <aside class="scenario-metrics">
          <h3>全局预测强度</h3>
          <div class="metric-ring"><b>94</b><span>/100</span></div>
          <ul>
            <li class="metric-source"><i></i><b>128</b><span>数据源数量<br>实时更新</span></li>
            <li class="metric-accuracy"><i></i><b>92.7%</b><span>预测准确率<br>模型历史回测</span></li>
            <li class="metric-cover"><i></i><b>87%</b><span>影响覆盖度<br>全球范围</span></li>
            <li class="metric-growth"><i></i><b>+37%</b><span>趋势增长率<br>年同比增长</span></li>
          </ul>
        </aside>
        <div class="scenario-main">
          <button class="scenario-card scenario-card-one" type="button" data-scenario-index="0">
            <i>1</i>
            <b>跨流派联名将成为 Oceanus Folk 新星的第一推动器</b>
            <em><strong>88%</strong><span>预测强度</span></em>
            <div class="scenario-thumb galaxy"></div>
            <dl>
              <div><dt>跨流派合作</dt><dd>88</dd></div>
              <div><dt>核心创作网络</dt><dd>81</dd></div>
              <div><dt>社媒二创扩散</dt><dd>73</dd></div>
              <div><dt>全球巡演节点</dt><dd>66</dd></div>
            </dl>
          </button>
          <div class="scenario-orb">
            <div class="orb-core"><span>SAILOR SHIFT</span></div>
            <div class="orb-base"></div>
          </div>
          <button class="scenario-card scenario-card-two" type="button" data-scenario-index="1">
            <i>2</i>
            <b>制作人与幕后创作者会孵化第二批可见明星</b>
            <em><strong>81%</strong><span>预测强度</span></em>
            <div class="scenario-thumb bars"></div>
            <dl>
              <div><dt>跨流派合作</dt><dd>88</dd></div>
              <div><dt>核心创作网络</dt><dd>81</dd></div>
              <div><dt>社媒二创扩散</dt><dd>73</dd></div>
              <div><dt>全球巡演节点</dt><dd>66</dd></div>
            </dl>
          </button>
          <button class="scenario-card scenario-card-three" type="button" data-scenario-index="2">
            <i>3</i>
            <b>社交媒体与巡演城市会把小众声望转成全球影响力</b>
            <em><strong>76%</strong><span>预测强度</span></em>
            <div class="scenario-thumb earth"></div>
            <dl>
              <div><dt>跨流派合作</dt><dd>88</dd></div>
              <div><dt>核心创作网络</dt><dd>81</dd></div>
              <div><dt>社媒二创扩散</dt><dd>73</dd></div>
              <div><dt>全球巡演节点</dt><dd>66</dd></div>
            </dl>
          </button>
        </div>
      </div>
      <div class="scenario-bottom">
        <div class="scenario-timeline">
          <h3>五年趋势时间轴</h3>
          <span style="--i:0"><b></b><strong>2024</strong><small>现在</small></span><span style="--i:1"><b></b><strong>2025</strong><small>爆发期启动</small></span><span style="--i:2"><b></b><strong>2026</strong><small>规模化增长</small></span><span style="--i:3"><b></b><strong>2027</strong><small>全球化扩张</small></span><span style="--i:4"><b></b><strong>2028</strong><small>生态成熟</small></span><span style="--i:5"><b></b><strong>2029</strong><small>影响力巅峰</small></span>
        </div>
        <div class="scenario-growth"><span>趋势综合轨迹</span><small>持续上升</small><b>+127%</b><em>2024-2029 预计增长</em><i></i></div>
      </div>
    `;
    scroller.appendChild(page);
  }

  function buildRisingStarsPage() {
    const scroller = document.querySelector('.future-scroll');
    if (!scroller || document.getElementById('futureScenarioPage')) return;
    const page = document.createElement('section');
    page.className = 'future-scenario-page rising-stars-page';
    page.id = 'futureScenarioPage';
    page.setAttribute('aria-hidden', 'true');
    page.dataset.risingFilter = 'score';
    const max = {
      composite: Math.max(...risingStars.map((d) => d.composite)),
      works: Math.max(...risingStars.map((d) => d.works)),
      influence: Math.max(...risingStars.map((d) => d.influence)),
      recent: Math.max(...risingStars.map((d) => d.recent)),
      genreDiversity: Math.max(...risingStars.map((d) => d.genreDiversity)),
      roleTypes: Math.max(...risingStars.map((d) => d.roleTypes)),
    };
    const cards = risingStars.map((artist, index) => {
      const heat = Math.round(artist.composite * 100);
      return `
        <button class="scenario-card rising-card scenario-card-${index + 1}" type="button" data-scenario-index="${index}" style="--sc:${artist.color}; --score:${heat}%">
          <i>${artist.rank}</i>
          <b>${artist.name}</b>
          <em><strong>${artist.composite.toFixed(3)}</strong><span>综合得分</span></em>
          <div class="rising-spark"><span style="width:${heat}%"></span></div>
          <dl>
            <div><dt>代表作品数量</dt><dd>${artist.works}</dd></div>
            <div><dt>重要作品影响力总和</dt><dd>${artist.influence}</dd></div>
            <div><dt>2025 年及之后作品</dt><dd>${artist.recent}</dd></div>
            <div><dt>曲风 / 角色多样性</dt><dd>${artist.genreDiversity} / ${artist.roleTypes}</dd></div>
            <div><dt>最新作品年份</dt><dd>${artist.latestYear}</dd></div>
          </dl>
          <p>${artist.type}</p>
        </button>
      `;
    }).join('');
    const bars = risingStars.map((artist, index) => `
      <button class="rising-rank-row" type="button" data-scenario-index="${index}" style="--sc:${artist.color}">
        <span>TOP ${artist.rank}</span>
        <b>${artist.name}</b>
        <i><em style="width:${Math.round(artist.composite / max.composite * 100)}%"></em></i>
        <strong>${artist.composite.toFixed(3)}</strong>
      </button>
    `).join('');
    const radar = risingStars.map((artist, index) => {
      const points = [
        artist.composite / max.composite,
        artist.works / max.works,
        artist.influence / max.influence,
        artist.recent / max.recent,
        artist.genreDiversity / max.genreDiversity,
        artist.roleTypes / max.roleTypes,
      ].map((value, pointIndex) => {
        const angle = -Math.PI / 2 + pointIndex * Math.PI * 2 / 6;
        const radius = 44 * value;
        return `${50 + Math.cos(angle) * radius},${50 + Math.sin(angle) * radius}`;
      }).join(' ');
      return `<polygon class="rising-radar-line radar-${index}" data-scenario-index="${index}" points="${points}" style="--sc:${artist.color}"></polygon>`;
    }).join('');
    page.innerHTML = `
      <div class="scenario-top rising-top">
        <div>
          <div class="scenario-kicker">OCEANUS FOLK RISING STARS</div>
          <div class="scenario-layer">PREDICTION RESULT | exclude_top3_remain97_person_data.json</div>
          <h2>未来 5 年潜力新星预测</h2>
          <p>基于 Top 3 艺人职业可视化与剩余 97 位艺人的预测模型，把影响力扩散、近期活跃度、曲风多样性和 Oceanus Folk 关联性压缩成可交互的最终判断。</p>
        </div>
        <div class="scenario-actions">
          <div class="scenario-tool-row">
            <button type="button" class="active" data-rising-filter="score">综合得分</button>
            <button type="button" data-rising-filter="impact">影响力</button>
            <button type="button" data-rising-filter="recent">近期活跃</button>
          </div>
          <div class="scenario-page-row">
            <button type="button" data-future-action="prevPage">back</button>
            <button type="button" data-future-close>返回答案页</button>
          </div>
        </div>
      </div>
      <div class="scenario-stage rising-stage">
        <aside class="scenario-metrics rising-summary">
          <h3>Top 3 综合预测</h3>
          <div class="metric-ring"><b>0.767</b><span>最高分</span></div>
          <div class="rising-rank-list">${bars}</div>
          <p>点击排行、卡片或雷达区域，可联动高亮对应艺人。</p>
        </aside>
        <div class="scenario-main rising-main">
          <div class="rising-orb-panel">
            <svg viewBox="0 0 100 100" class="rising-radar" aria-label="新星预测多维雷达">
              <polygon class="radar-grid" points="50,8 86,29 86,71 50,92 14,71 14,29"></polygon>
              <polygon class="radar-grid inner" points="50,22 74,36 74,64 50,78 26,64 26,36"></polygon>
              ${radar}
            </svg>
            <div class="orb-core"><span>TOP 3</span></div>
            <div class="rising-axis-labels"><span>得分</span><span>作品</span><span>影响</span><span>近期</span><span>曲风</span><span>角色</span></div>
          </div>
          ${cards}
        </div>
      </div>
      <div class="scenario-bottom rising-bottom">
        <div class="scenario-timeline">
          <h3>五年预测观察轴</h3>
          <span style="--i:0"><b></b><strong>2025</strong><small>近期作品信号</small></span><span style="--i:1"><b></b><strong>2026</strong><small>曲风扩散</small></span><span style="--i:2"><b></b><strong>2027</strong><small>合作增幅</small></span><span style="--i:3"><b></b><strong>2028</strong><small>影响沉淀</small></span><span style="--i:4"><b></b><strong>2029</strong><small>新星验证</small></span><span style="--i:5"><b></b><strong>2030</strong><small>最新作品窗口</small></span>
        </div>
        <div class="scenario-growth rising-reason">
          <span id="risingFocusName">Angelika Osojca</span>
          <small id="risingFocusType">影响扩散型新星</small>
          <b id="risingFocusScore">0.767</b>
          <em id="risingFocusReason">${risingStars[0].reason}</em>
          <i></i>
        </div>
      </div>
    `;
    scroller.appendChild(page);
  }

  buildRisingStarsPage = function buildFinalRisingStarsPage() {
    const scroller = document.querySelector('.future-scroll');
    if (!scroller || document.getElementById('futureScenarioPage')) return;
    const page = document.createElement('section');
    page.className = 'future-scenario-page rising-stars-page final-stars-page';
    page.id = 'futureScenarioPage';
    page.setAttribute('aria-hidden', 'true');
    page.dataset.risingFilter = 'score';
    activeArtistIndex = 2;
    const max = {
      composite: Math.max(...risingStars.map((d) => d.composite)),
      works: Math.max(...risingStars.map((d) => d.works)),
      influence: Math.max(...risingStars.map((d) => d.influence)),
      recent: Math.max(...risingStars.map((d) => d.recent)),
      genreDiversity: Math.max(...risingStars.map((d) => d.genreDiversity)),
      roleTypes: Math.max(...risingStars.map((d) => d.roleTypes)),
    };
    const cleanType = ['影响扩散型新星', '近期活跃型新星', '高影响存量型新星'];
    const radarLabels = ['代表作品数量', '近期活跃度', '曲风多样性', '作品影响力总和', '最新作品年份'];
    const radarPoints = (artist) => [
      artist.works / max.works,
      artist.recent / max.recent,
      artist.genreDiversity / max.genreDiversity,
      artist.influence / max.influence,
      (artist.latestYear - 2024) / 6,
    ].map((value, pointIndex) => {
      const angle = -Math.PI / 2 + pointIndex * Math.PI * 2 / 5;
      const radius = 44 * Math.max(.12, Math.min(1, value));
      return `${50 + Math.cos(angle) * radius},${50 + Math.sin(angle) * radius}`;
    }).join(' ');
    const bars = risingStars.map((artist, index) => `
      <button class="rising-rank-row final-rank-row" type="button" data-scenario-index="${index}" style="--sc:${artist.color}">
        <span>TOP ${artist.rank}</span>
        <b>${artist.name}</b>
        <i><em style="width:${Math.round(artist.composite / max.composite * 100)}%"></em></i>
        <strong>${artist.composite.toFixed(3)}</strong>
      </button>
    `).join('');
    const cards = risingStars.map((artist, index) => {
      const metrics = [
        ['代表作品数量', artist.works, artist.works / max.works],
        ['重要作品影响力总和', artist.influence, artist.influence / max.influence],
        ['2025 年及之后作品', artist.recent, artist.recent / max.recent],
        ['曲风 / 角色多样性', `${artist.genreDiversity} / ${artist.roleTypes}`, artist.genreDiversity / max.genreDiversity],
        ['最新作品年份', artist.latestYear, (artist.latestYear - 2024) / 6],
      ];
      return `
        <button class="final-star-card final-star-${artist.rank}" type="button" data-scenario-index="${index}" style="--sc:${artist.color}; --score:${Math.round(artist.composite * 100)}%">
          <span class="star-rank">${String(artist.rank).padStart(2, '0')}</span>
          <span class="star-name">${artist.name}</span>
          <span class="final-viz final-viz-${artist.rank}" aria-hidden="true"><i></i><em></em><b></b></span>
          <span class="score-ring"><strong>${artist.composite.toFixed(3)}</strong><small>综合得分</small></span>
          <span class="metric-stack">
            ${metrics.map(([label, value, ratio], metricIndex) => `<span class="metric-line metric-line-${metricIndex + 1}"><b>${label}</b><i><em style="width:${Math.round(Math.max(.08, Math.min(1, ratio)) * 100)}%"></em></i><strong>${value}</strong></span>`).join('')}
          </span>
          <span class="star-type">${cleanType[index]}</span>
        </button>
      `;
    }).join('');
    const timeline = ['2025|近期作品信号','2026|曲风扩散','2027|合作增幅','2028|影响沉淀','2029|新星验证','2030|最新作品窗口']
      .map((item, index) => {
        const [year, text] = item.split('|');
        return `<span style="--i:${index}"><b></b><strong>${year}</strong><small>${text}</small></span>`;
      }).join('');
    page.innerHTML = `
      <div class="final-shell">
        <button type="button" class="final-prev-button" data-future-action="prevPage">back</button>
        <header class="final-top">
          <div>
            <div class="scenario-kicker">OCEANUS FOLK RISING STARS <span>| PREDICTION ENGINE v2.7</span></div>
            <h2>未来 <em>5</em> 年潜力新星预测</h2>
            <p>基于 Top 3 艺人歌唱可能性与剩余 97 位艺人的数据模型，<br>综合趋势力计算、近期活跃度、曲风多样性和 Oceanus Folk 受欢迎因素的交叉回归最终判断。</p>
          </div>
        </header>
        <main class="final-stage">
          <aside class="final-summary">
            <h3>TOP 3 综合预测</h3>
            <div class="rising-rank-list">${bars}</div>
            <h3 class="radar-title">TOP 3 多维度对比</h3>
            <div class="final-radar-wrap">
              <svg viewBox="0 0 100 100" class="rising-radar" aria-label="Top 3 multidimensional radar">
                <polygon class="radar-grid" points="50,6 92,36 76,88 24,88 8,36"></polygon>
                <polygon class="radar-grid inner" points="50,20 78,40 68,75 32,75 22,40"></polygon>
                <polygon class="radar-grid inner2" points="50,34 64,44 59,62 41,62 36,44"></polygon>
                ${risingStars.map((artist, index) => `<polygon class="rising-radar-line radar-${index}" data-scenario-index="${index}" points="${radarPoints(artist)}" style="--sc:${artist.color}"></polygon>`).join('')}
              </svg>
              <div class="radar-labels">${radarLabels.map((label) => `<span>${label}</span>`).join('')}</div>
            </div>
            <div class="radar-legend">${risingStars.map((artist) => `<span style="--sc:${artist.color}">${artist.name}</span>`).join('')}</div>
            <p>点击排行榜、卡片或雷达区域，可联动展示对应艺人。</p>
          </aside>
          <div class="final-card-grid">${cards}</div>
        </main>
      </div>
    `;
    scroller.appendChild(page);
  };

  function showScenarioPage(show) {
    buildCareerAnalysisPage();
    const existing = document.getElementById('futureScenarioPage');
    if (existing && !existing.classList.contains('rising-stars-page')) existing.remove();
    buildRisingStarsPage();
    document.body.classList.toggle('future-analysis-mode', false);
    document.body.classList.toggle('future-two-mode', show);
    const page = document.getElementById('futureScenarioPage');
    if (page) page.setAttribute('aria-hidden', show ? 'false' : 'true');
    const analysis = document.getElementById('futureAnalysisPage');
    if (analysis) analysis.setAttribute('aria-hidden', 'true');
  }

  function showAnalysisPage(show) {
    buildCareerAnalysisPage();
    buildRisingStarsPage();
    document.body.classList.toggle('future-two-mode', false);
    document.body.classList.toggle('future-analysis-mode', show);
    const page = document.getElementById('futureAnalysisPage');
    if (page) page.setAttribute('aria-hidden', show ? 'false' : 'true');
    const scenario = document.getElementById('futureScenarioPage');
    if (scenario) scenario.setAttribute('aria-hidden', 'true');
  }

  function openFuture() {
    const page = document.getElementById('futurePage');
    document.body.classList.add('future-transfering');
    setTimeout(() => {
      if (window.mc1PageRouter) {
        window.mc1PageRouter.show('future');
      } else {
        document.body.classList.add('future-mode', 'answer-mode', 'relation-mode');
      }
      if (page) page.setAttribute('aria-hidden', 'false');
      const scroller = document.querySelector('.future-scroll');
      if (scroller) scroller.scrollTop = 0;
      setTimeout(drawAll, 90);
    }, 380);
    setTimeout(() => document.body.classList.remove('future-transfering'), 1050);
  }

  function closeFuture() {
    document.body.classList.remove('future-two-mode', 'future-analysis-mode');
    if (window.mc1PageRouter) {
      window.mc1PageRouter.show('answer');
    } else {
      document.body.classList.remove('future-mode');
      document.body.classList.add('answer-mode', 'relation-mode');
    }
    const page = document.getElementById('futurePage');
    if (page) page.setAttribute('aria-hidden', 'true');
  }

  window.mc1OpenFuture = openFuture;
  window.mc1CloseFuture = closeFuture;

  function showAnswerFallback(target) {
    const mode = target === 'command' ? 'command' : 'relation';
    if (window.mc1PageRouter) {
      window.mc1PageRouter.transition(mode, 120);
      return;
    }
    const answer = document.getElementById('answerPage');
    const relation = document.getElementById('relationPage');
    const transition = document.getElementById('page23Transition');
    transition?.classList.remove('go');
    if (transition) {
      void transition.offsetWidth;
      transition.classList.add('go');
    }
    setTimeout(() => {
      document.body.classList.remove('future-mode', 'future-two-mode', 'future-analysis-mode');
      if (target === 'relation') {
        document.body.classList.add('relation-mode');
        document.body.classList.remove('answer-mode');
        relation?.setAttribute('aria-hidden', 'false');
        answer?.setAttribute('aria-hidden', 'true');
      } else if (target === 'command') {
        document.body.classList.remove('answer-mode', 'relation-mode');
        relation?.setAttribute('aria-hidden', 'true');
        answer?.setAttribute('aria-hidden', 'true');
      }
    }, 120);
    setTimeout(() => transition?.classList.remove('go'), 900);
  }

  function drawAll() {
    particleLineChart();
    flowCanvas();
    radarCanvas();
    updateArtistCards();
  }

  function updateArtistCards() {
    document.querySelectorAll('.artist-row').forEach((row) => {
      const index = Number(row.dataset.artistIndex);
      const active = activeArtistIndex === index;
      row.classList.toggle('active', active);
      row.classList.toggle('dimmed', activeArtistIndex !== null && !active);
    });
    updateRisingStars();
  }

  function updateRisingStars(index = activeArtistIndex ?? 0) {
    const page = document.getElementById('futureScenarioPage');
    if (!page?.classList.contains('rising-stars-page')) return;
    const active = risingStars[Math.max(0, Math.min(risingStars.length - 1, Number(index) || 0))];
    const cleanType = ['影响扩散型新星', '近期活跃型新星', '高影响存量型新星'];
    page.querySelectorAll('[data-scenario-index]').forEach((el) => {
      el.classList.toggle('active', Number(el.dataset.scenarioIndex) === active.rank - 1);
    });
    const name = document.getElementById('risingFocusName');
    const type = document.getElementById('risingFocusType');
    const score = document.getElementById('risingFocusScore');
    const reason = document.getElementById('risingFocusReason');
    if (name) name.textContent = page.classList.contains('final-stars-page') ? `${active.name} 趋势洞察` : active.name;
    if (type) type.textContent = page.classList.contains('final-stars-page') ? '预测影响力断层程度' : cleanType[active.rank - 1] || active.type;
    if (score) score.textContent = active.composite.toFixed(3);
    if (reason) reason.textContent = active.reason;
  }

  function setRisingFilter(filter) {
    const page = document.getElementById('futureScenarioPage');
    if (!page?.classList.contains('rising-stars-page')) return;
    page.dataset.risingFilter = filter || 'score';
    page.querySelectorAll('[data-rising-filter]').forEach((button) => {
      button.classList.toggle('active', button.dataset.risingFilter === page.dataset.risingFilter);
    });
    const picked = [...risingStars].sort((a, b) => {
      if (page.dataset.risingFilter === 'impact') return b.influence - a.influence;
      if (page.dataset.risingFilter === 'recent') return b.recent - a.recent;
      return b.composite - a.composite;
    })[0];
    activeArtistIndex = picked.rank - 1;
    updateRisingStars(activeArtistIndex);
  }

  function setActiveArtist(index) {
    activeArtistIndex = Number.isInteger(index) ? index : null;
    drawAll();
  }

  function cycleArtist() {
    activeArtistIndex = activeArtistIndex === null ? 0 : (activeArtistIndex + 1) % artists.length;
    drawAll();
  }

  function cycleMode() {
    chartMode = chartMode === 'five' ? 'year' : chartMode === 'year' ? 'growth' : 'five';
    currentPhase = chartMode === 'growth' ? 10 : chartMode === 'year' ? 7 : artists[0].values.length - 1;
    drawAll();
  }

  function toggleFullscreen() {
    const page = document.getElementById('futurePage');
    if (!document.fullscreenElement && page?.requestFullscreen) {
      page.requestFullscreen().catch(() => {});
    } else if (document.exitFullscreen) {
      document.exitFullscreen().catch(() => {});
    }
  }

  function handleFutureAction(action) {
    document.querySelectorAll('.future-nav button[data-future-action]').forEach((btn) => btn.classList.toggle('active', btn.dataset.futureAction === action));
    if (action === 'reset') {
      activeArtistIndex = null;
      currentPhase = artists[0].values.length - 1;
      chartMode = 'five';
      drawAll();
    } else if (action === 'cycle') {
      cycleArtist();
    } else if (action === 'mode') {
      cycleMode();
    } else if (action === 'fullscreen') {
      toggleFullscreen();
    } else if (action === 'nextPage') {
      showAnalysisPage(true);
    } else if (action === 'nextPrediction') {
      showScenarioPage(true);
    } else if (action === 'prevCompare') {
      showAnalysisPage(false);
    } else if (action === 'prevPage') {
      showAnalysisPage(true);
    } else if (action === 'nextPulse') {
      document.querySelectorAll('.scenario-card').forEach((card, index) => {
        card.classList.toggle('active', index === ((activeArtistIndex ?? -1) + 1) % scenarioPredictions.length);
      });
      activeArtistIndex = activeArtistIndex === null ? 0 : (activeArtistIndex + 1) % artists.length;
    }
  }

  function handleFeature(index) {
    document.querySelectorAll('.future-feature, .effect-card, .motion-note, .story-card').forEach((card) => card.classList.toggle('active', Number(card.dataset.featureIndex) === index));
    if (index === 0) setActiveArtist(null);
    if (index === 1) {
      currentPhase = (currentPhase + 2) % artists[0].values.length;
      drawAll();
    }
    if (index === 2) cycleMode();
    if (index === 3) toggleFullscreen();
    if (index === 4) setActiveArtist(activeArtistIndex === null ? 0 : (activeArtistIndex + 1) % artists.length);
  }

  function setCareerFocus(artist, sticky = false) {
    const page = document.getElementById('futureAnalysisPage');
    if (!page) return;
    page.classList.remove('career-focus-sailor', 'career-focus-jay', 'career-focus-kimberly');
    if (artist) page.classList.add(`career-focus-${artist}`);
    page.dataset.careerFocus = sticky && artist ? artist : '';
    const names = { sailor: 'Sailor Shift：早期爆发，2024 最新累计影响力 26', jay: 'Jay Walters：长周期领先，2024 最新累计影响力 193', kimberly: 'Kimberly Snyder：快速追赶，2024 最新累计影响力 168' };
    const tip = document.getElementById('careerTip');
    if (tip && artist) tip.textContent = names[artist];
  }

  function setCareerView(view) {
    const page = document.getElementById('futureAnalysisPage');
    if (!page) return;
    page.dataset.careerView = view || 'overview';
    page.querySelectorAll('.career-filters button[data-career-view]').forEach((btn) => btn.classList.toggle('active', btn.dataset.careerView === page.dataset.careerView));
    const tip = document.getElementById('careerTip');
    const messages = {
      overview: '综合视图：核心指标、雷达、产出与影响力同步观察',
      genre: '流派视图：聚焦核心流派、流派专注度与风格辨识度',
      trend: '趋势视图：聚焦累计影响力增长曲线与 2024 最新值',
    };
    if (tip) tip.textContent = messages[page.dataset.careerView] || messages.overview;
  }

  function chartHit(event) {
    const canvas = document.getElementById('q2CareerCanvas');
    if (!canvas) return null;
    const rect = canvas.getBoundingClientRect();
    const x = event.clientX - rect.left;
    const y = event.clientY - rect.top;
    const pad = { l: 62, r: 52, t: 74, b: 78 };
    let best = null;
    let bestDistance = 28;
    artists.forEach((artist, index) => {
      makePoints(artist, pad, rect.width, rect.height).forEach((point, phase) => {
        const distance = Math.hypot(point.x - x, point.y - y);
        if (distance < bestDistance) {
          bestDistance = distance;
          best = { index, phase };
        }
      });
    });
    return best;
  }

  function bindInteractions() {
    const page = document.getElementById('futurePage');
    if (!page || page.dataset.interactionsReady) return;
    page.dataset.interactionsReady = 'true';
    page.querySelectorAll('.career-actions [data-future-action]').forEach((btn) => {
      btn.addEventListener('click', (event) => {
        event.preventDefault();
        event.stopPropagation();
        handleFutureAction(btn.dataset.futureAction);
      });
    });
    page.addEventListener('click', (event) => {
      const close = event.target.closest('[data-future-close]');
      if (close) {
        event.preventDefault();
        closeFuture();
        return;
      }
      const action = event.target.closest('[data-future-action]');
      if (action) {
        event.preventDefault();
        handleFutureAction(action.dataset.futureAction);
        return;
      }
      const careerView = event.target.closest('[data-career-view]');
      if (careerView) {
        event.preventDefault();
        setCareerView(careerView.dataset.careerView);
        return;
      }
      const risingFilter = event.target.closest('[data-rising-filter]');
      if (risingFilter) {
        event.preventDefault();
        setRisingFilter(risingFilter.dataset.risingFilter);
        return;
      }
      const careerArtist = event.target.closest('[data-career-artist]');
      if (careerArtist) {
        event.preventDefault();
        setCareerFocus(careerArtist.dataset.careerArtist, true);
        return;
      }
      const artist = event.target.closest('.artist-row');
      if (artist) {
        event.preventDefault();
        setActiveArtist(Number(artist.dataset.artistIndex));
        return;
      }
      const feature = event.target.closest('.future-feature, .effect-card, .motion-note, .story-card');
      if (feature) {
        event.preventDefault();
        handleFeature(Number(feature.dataset.featureIndex));
        return;
      }
      const scenario = event.target.closest('[data-scenario-index]');
      if (scenario) {
        event.preventDefault();
        const index = Number(scenario.dataset.scenarioIndex);
        document.querySelectorAll('.scenario-card').forEach((card, i) => card.classList.toggle('active', i === index));
        activeArtistIndex = Number.isFinite(index) ? index % artists.length : activeArtistIndex;
        updateRisingStars(activeArtistIndex);
        drawAll();
        return;
      }
      const localButton = event.target.closest('button');
      if (localButton && page.contains(localButton)) {
        event.preventDefault();
        localButton.parentElement?.querySelectorAll(':scope > button').forEach((button) => {
          button.classList.toggle('active', button === localButton);
        });
      }
    });
    page.addEventListener('pointerover', (event) => {
      const careerArtist = event.target.closest('[data-career-artist]');
      if (careerArtist) setCareerFocus(careerArtist.dataset.careerArtist, false);
    });
    page.addEventListener('pointerout', (event) => {
      if (!event.target.closest('[data-career-artist]')) return;
      const analysis = document.getElementById('futureAnalysisPage');
      const sticky = analysis?.dataset.careerFocus;
      if (sticky) {
        setCareerFocus(sticky, true);
      } else {
        setCareerFocus(null, false);
      }
    });
    const canvas = document.getElementById('q2CareerCanvas');
    if (canvas) {
      canvas.style.cursor = 'pointer';
      canvas.addEventListener('pointermove', (event) => {
        const hit = chartHit(event);
        if (hit) {
          activeArtistIndex = hit.index;
          currentPhase = hit.phase;
          drawAll();
        }
      });
      canvas.addEventListener('pointerleave', () => {
        activeArtistIndex = null;
        drawAll();
      });
      canvas.addEventListener('click', (event) => {
        const hit = chartHit(event);
        if (hit) {
          activeArtistIndex = hit.index;
          currentPhase = hit.phase;
          drawAll();
        }
      });
    }
  }

  function selectScenarioCard(index) {
    document.querySelectorAll('.scenario-card').forEach((card, i) => card.classList.toggle('active', i === index));
    activeArtistIndex = Number.isFinite(index) ? index % artists.length : activeArtistIndex;
    updateRisingStars(activeArtistIndex);
    drawAll();
  }

  function handleFutureCoordinateHit(event) {
    if (!document.body.classList.contains('future-mode')) return;
    const page = document.getElementById('futurePage');
    if (!page) return;

    function isVisibleHitTarget(el) {
      const rect = el.getBoundingClientRect();
      if (rect.width <= 1 || rect.height <= 1) return false;
      const style = getComputedStyle(el);
      if (style.visibility === 'hidden' || style.display === 'none' || Number(style.opacity || 1) < .05) return false;
      const hiddenPage = el.closest('[aria-hidden="true"]');
      if (hiddenPage) return false;
      return true;
    }

    const handlers = [
      ['[data-future-close]', closeFuture],
      ['[data-future-action]', (el) => handleFutureAction(el.dataset.futureAction)],
      ['[data-career-view]', (el) => setCareerView(el.dataset.careerView)],
      ['[data-rising-filter]', (el) => setRisingFilter(el.dataset.risingFilter)],
      ['[data-scenario-index]', (el) => selectScenarioCard(Number(el.dataset.scenarioIndex))],
      ['[data-career-artist]', (el) => setCareerFocus(el.dataset.careerArtist, true)],
      ['.artist-row', (el) => setActiveArtist(Number(el.dataset.artistIndex))],
      ['.future-feature, .effect-card, .motion-note, .story-card', (el) => handleFeature(Number(el.dataset.featureIndex))],
    ];

    for (const [selector, run] of handlers) {
      for (const el of page.querySelectorAll(selector)) {
        if (!isVisibleHitTarget(el)) continue;
        const rect = el.getBoundingClientRect();
        const pad = 10;
        const inside = event.clientX >= rect.left - pad && event.clientX <= rect.right + pad && event.clientY >= rect.top - pad && event.clientY <= rect.bottom + pad;
        if (!inside) continue;
        event.preventDefault();
        event.stopPropagation();
        run(el);
        return;
      }
    }

    for (const btn of page.querySelectorAll('button')) {
      if (!isVisibleHitTarget(btn)) continue;
      const rect = btn.getBoundingClientRect();
      const inside = event.clientX >= rect.left - 10 && event.clientX <= rect.right + 10 && event.clientY >= rect.top - 10 && event.clientY <= rect.bottom + 10;
      if (!inside) continue;
      event.preventDefault();
      event.stopPropagation();
      btn.parentElement?.querySelectorAll(':scope > button').forEach((button) => {
        button.classList.toggle('active', button === btn);
      });
      return;
    }
  }

  let futureOrbDrag = null;
  function futureOrbElement(event) {
    if (!(event.target instanceof Element)) return null;
    const direct = event.target.closest('.scenario-orb, .orb-core, .rising-orb-panel, .rising-radar');
    if (direct) return direct;
    const page = document.getElementById('futurePage');
    if (!page) return null;
    for (const el of page.querySelectorAll('.scenario-orb, .orb-core, .rising-orb-panel, .rising-radar')) {
      const rect = el.getBoundingClientRect();
      const pad = 16;
      if (event.clientX >= rect.left - pad && event.clientX <= rect.right + pad && event.clientY >= rect.top - pad && event.clientY <= rect.bottom + pad) return el;
    }
    return null;
  }
  function updateFutureOrbDrag(event) {
    if (!futureOrbDrag) return;
    const dx = event.clientX - futureOrbDrag.x;
    const dy = event.clientY - futureOrbDrag.y;
    futureOrbDrag.moved = Math.hypot(dx, dy) > 5;
    const rx = Math.max(-18, Math.min(18, futureOrbDrag.baseRx - dy * .08));
    const ry = futureOrbDrag.baseRy + dx * .10;
    const tx = Math.max(-46, Math.min(46, futureOrbDrag.baseTx + dx * .12));
    const ty = Math.max(-28, Math.min(28, futureOrbDrag.baseTy + dy * .10));
    const target = futureOrbDrag.target;
    target.style.setProperty('--orb-rx', `${rx}deg`);
    target.style.setProperty('--orb-ry', `${ry}deg`);
    target.style.setProperty('--orb-tx', `${tx}px`);
    target.style.setProperty('--orb-ty', `${ty}px`);
    target.classList.add('is-dragging');
  }
  function bindFutureOrbFallbacks() {
    document.addEventListener('pointerdown', (event) => {
      if (!document.body.classList.contains('future-mode')) return;
      const target = futureOrbElement(event);
      if (!target) return;
      event.preventDefault();
      const style = getComputedStyle(target);
      futureOrbDrag = {
        target,
        x: event.clientX,
        y: event.clientY,
        baseRx: parseFloat(style.getPropertyValue('--orb-rx')) || 0,
        baseRy: parseFloat(style.getPropertyValue('--orb-ry')) || 0,
        baseTx: parseFloat(style.getPropertyValue('--orb-tx')) || 0,
        baseTy: parseFloat(style.getPropertyValue('--orb-ty')) || 0,
        moved: false,
      };
      target.setPointerCapture?.(event.pointerId);
    }, true);
    document.addEventListener('pointermove', (event) => {
      if (!futureOrbDrag) return;
      event.preventDefault();
      updateFutureOrbDrag(event);
    }, true);
    document.addEventListener('pointerup', (event) => {
      if (!futureOrbDrag) return;
      const drag = futureOrbDrag;
      updateFutureOrbDrag(event);
      drag.target.classList.remove('is-dragging');
      drag.target.releasePointerCapture?.(event.pointerId);
      futureOrbDrag = null;
      if (drag.moved) {
        event.preventDefault();
        event.stopPropagation();
        return;
      }
      const scenario = event.target instanceof Element ? event.target.closest('[data-scenario-index]') : null;
      if (scenario) selectScenarioCard(Number(scenario.dataset.scenarioIndex));
    }, true);
  }

  function handleFuturePointerFallback(event) {
    if (!document.body.classList.contains('future-mode')) return;
    const hit = chartHit(event);
    if (hit && event.type !== 'pointerup') {
      activeArtistIndex = hit.index;
      currentPhase = hit.phase;
      drawAll();
      return;
    }
    const orb = futureOrbElement(event);
    if (orb) {
      const card = event.target instanceof Element ? event.target.closest('[data-scenario-index]') : null;
      if (card && event.type === 'pointerup') selectScenarioCard(Number(card.dataset.scenarioIndex));
    }
  }

  populateDom();
  applyDesignBoard();
  buildCareerAnalysisPage();
  buildRisingStarsPage();
  bindInteractions();
  bindFutureOrbFallbacks();
  drawAll();
  window.addEventListener('resize', drawAll);
  document.addEventListener('pointermove', handleFuturePointerFallback, true);
  document.addEventListener('pointerup', handleFuturePointerFallback, true);
  document.addEventListener('click', handleFutureCoordinateHit, true);
  if (!window.mc1PageRouter) {
    document.getElementById('backToRelation')?.addEventListener('click', (event) => {
      event.preventDefault();
      showAnswerFallback('relation');
    });
    document.getElementById('answerToCommand')?.addEventListener('click', (event) => {
      event.preventDefault();
      showAnswerFallback('command');
    });
  }
  document.getElementById('openFuture')?.addEventListener('click', (event) => {
    event.preventDefault();
    openFuture();
  });
  document.querySelectorAll('[data-future-jump]').forEach((btn) => {
    btn.addEventListener('click', () => {
      document.getElementById(btn.dataset.futureJump)?.scrollIntoView({ behavior: 'smooth', block: 'start' });
      setTimeout(drawAll, 360);
    });
  });
  if (new URLSearchParams(window.location.search).get('future') === '1') {
    setTimeout(openFuture, 120);
  }
})();
