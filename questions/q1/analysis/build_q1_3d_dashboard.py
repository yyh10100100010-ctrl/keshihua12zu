import base64
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / "analysis" / "q1_interactive_data.json").read_text(encoding="utf-8"))
three_uri = "data:text/javascript;base64," + base64.b64encode((ROOT / "vendor" / "three.module.min.js").read_bytes()).decode("ascii")
out_dir = ROOT / "outputs" / "html"
out_dir.mkdir(parents=True, exist_ok=True)
primary = out_dir / "Sailor Shift Q1 Interactive.html"
copy = out_dir / "Sailor Shift Q1 3D Command Center.html"

html = r"""<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Sailor Shift 3D Command Center</title>
  <style>
    :root {
      --bg: #050b0e;
      --panel: rgba(7, 17, 20, .72);
      --panel2: rgba(11, 25, 30, .86);
      --line: rgba(127, 245, 229, .16);
      --text: #edf7f4;
      --muted: #93a9a4;
      --cyan: #54f0df;
      --gold: #ffd15a;
      --coral: #ff7768;
      --green: #8ee39b;
      --violet: #a88cff;
      --blue: #62a8ff;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      height: 100vh;
      overflow: hidden;
      color: var(--text);
      background:
        radial-gradient(circle at 50% 45%, rgba(26, 122, 133, .22), transparent 32%),
        radial-gradient(circle at 78% 20%, rgba(255, 119, 104, .14), transparent 28%),
        linear-gradient(120deg, #05080b 0%, #071316 55%, #020405 100%);
      font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
      letter-spacing: 0;
    }
    #app {
      position: fixed;
      inset: 0;
      opacity: 0;
      transform: scale(1.035);
      filter: blur(8px);
      pointer-events: none;
      transition: opacity .9s ease, transform 1s cubic-bezier(.2,.8,.2,1), filter .9s ease;
    }
    body.launched #app {
      opacity: 1 !important;
      transform: scale(1) !important;
      filter: none !important;
      pointer-events: auto;
    }
    #three { position: absolute; inset: 0; display: block; width: 100vw; height: 100vh; }
    .scan {
      position: absolute;
      inset: 0;
      pointer-events: none;
      background:
        linear-gradient(rgba(255,255,255,.035) 1px, transparent 1px),
        linear-gradient(90deg, rgba(255,255,255,.025) 1px, transparent 1px);
      background-size: 42px 42px;
      mask-image: radial-gradient(circle at 50% 48%, black, transparent 78%);
      opacity: .45;
    }
    .topbar {
      position: absolute;
      left: 24px;
      right: 24px;
      top: 18px;
      display: grid;
      grid-template-columns: minmax(0, 1fr) auto;
      gap: 18px;
      align-items: start;
      pointer-events: none;
    }
    h1 {
      margin: 0;
      font-size: clamp(28px, 3.3vw, 48px);
      line-height: .92;
      letter-spacing: 0;
      text-shadow: 0 0 24px rgba(84, 240, 223, .22);
    }
    .subtitle {
      width: min(610px, 43vw);
      margin-top: 12px;
      color: var(--muted);
      font-size: 14px;
      line-height: 1.55;
    }
    .hud {
      display: grid;
      grid-template-columns: repeat(4, 108px);
      gap: 8px;
      pointer-events: auto;
    }
    .metric, .panel, .chip, .timeline {
      border: 1px solid var(--line);
      background: linear-gradient(180deg, rgba(12, 31, 36, .86), rgba(4, 10, 12, .70));
      box-shadow: 0 18px 70px rgba(0,0,0,.36), inset 0 0 26px rgba(84,240,223,.045);
      backdrop-filter: blur(18px);
      border-radius: 8px;
    }
    .metric { padding: 12px 13px; min-height: 78px; }
    .metric b { display: block; font-size: 28px; line-height: 1; }
    .metric span { display: block; color: var(--muted); font-size: 12px; margin-top: 7px; }
    .left-copy {
      position: absolute;
      left: 24px;
      top: 205px;
      width: 350px;
      color: #d7e3df;
      font-size: 15px;
      line-height: 1.65;
      pointer-events: none;
    }
    .controls {
      position: absolute;
      left: 24px;
      bottom: 24px;
      display: grid;
      gap: 10px;
      width: min(680px, calc(100vw - 48px));
      pointer-events: auto;
    }
    .row { display: flex; gap: 8px; align-items: center; flex-wrap: wrap; }
    button, input, select {
      min-height: 36px;
      border: 1px solid var(--line);
      background: rgba(6, 17, 21, .82);
      color: var(--text);
      border-radius: 8px;
      font: inherit;
      outline: none;
    }
    button {
      padding: 8px 11px;
      cursor: pointer;
      transition: transform .16s ease, border .16s ease, background .16s ease;
    }
    button:hover { transform: translateY(-1px); border-color: rgba(84,240,223,.55); }
    button.active { background: rgba(84,240,223,.16); border-color: rgba(84,240,223,.72); color: #eafffb; }
    input[type="search"] { width: 230px; padding: 8px 11px; }
    input[type="range"] { width: 180px; accent-color: var(--cyan); }
    select { padding: 7px 10px; min-width: 150px; }
    .timeline { padding: 10px 12px; }
    .small { color: var(--muted); font-size: 12px; }
    .side {
      position: absolute;
      right: 24px;
      top: 128px;
      width: 330px;
      display: grid;
      gap: 10px;
      pointer-events: auto;
    }
    .panel { padding: 14px; }
    .panel h2 { margin: 0 0 10px; font-size: 14px; color: #fff; }
    .focus-title { font-size: 24px; line-height: 1.05; font-weight: 850; margin-bottom: 8px; }
    .focus-sub { color: var(--muted); font-size: 13px; line-height: 1.45; }
    .chips { display: flex; gap: 6px; flex-wrap: wrap; margin: 10px 0; }
    .chip { padding: 4px 8px; color: #dffbf6; font-size: 12px; }
    .list { display: grid; gap: 7px; max-height: 270px; overflow: auto; padding-right: 4px; }
    .item {
      border-left: 3px solid var(--cyan);
      background: rgba(255,255,255,.045);
      border-radius: 0 7px 7px 0;
      padding: 8px 9px;
      font-size: 12.5px;
      line-height: 1.35;
      cursor: pointer;
    }
    .item:hover { background: rgba(84,240,223,.08); }
    .item b { display: block; color: white; }
    .label {
      position: absolute;
      transform: translate(-50%, -50%);
      padding: 4px 7px;
      border: 1px solid rgba(255,255,255,.18);
      background: rgba(4, 8, 10, .78);
      border-radius: 5px;
      color: #f4fbfa;
      font-size: 11px;
      font-weight: 760;
      white-space: nowrap;
      pointer-events: none;
      text-shadow: 0 0 12px rgba(0,0,0,.8);
      box-shadow: 0 8px 26px rgba(0,0,0,.25);
    }
    #labels { position: absolute; inset: 0; pointer-events: none; overflow: hidden; }
    #toast {
      position: absolute;
      left: 50%;
      bottom: 132px;
      transform: translateX(-50%);
      padding: 10px 18px;
      border: 1px solid var(--line);
      background: rgba(4, 8, 10, .78);
      border-radius: 999px;
      color: #eaf7f3;
      font-size: 14px;
      pointer-events: none;
      box-shadow: 0 18px 50px rgba(0,0,0,.28);
    }
    .intro {
      position: fixed;
      inset: 0;
      z-index: 20;
      overflow: hidden;
      color: var(--text);
      background:
        radial-gradient(circle at 50% 46%, rgba(84,240,223,.18), transparent 30%),
        radial-gradient(circle at 68% 26%, rgba(255,119,104,.16), transparent 24%),
        linear-gradient(120deg, #020406 0%, #07161a 52%, #030506 100%);
      transition: opacity .85s ease, transform 1.05s cubic-bezier(.2,.8,.2,1), filter .85s ease;
    }
    .intro.out {
      opacity: 0;
      transform: scale(1.12);
      filter: blur(14px);
      pointer-events: none;
    }
    .intro-grid {
      position: absolute;
      inset: 0;
      background-image:
        linear-gradient(rgba(84,240,223,.08) 1px, transparent 1px),
        linear-gradient(90deg, rgba(84,240,223,.06) 1px, transparent 1px);
      background-size: 46px 46px;
      mask-image: radial-gradient(circle at 50% 58%, black, transparent 76%);
      opacity: .7;
    }
    .intro-light {
      position: absolute;
      width: 34vw;
      height: 120vh;
      top: -20vh;
      left: 22vw;
      background: linear-gradient(90deg, transparent, rgba(84,240,223,.18), transparent);
      transform-origin: top center;
      transform: rotate(-22deg);
      animation: lightSweep 4.4s ease-in-out infinite alternate;
      mix-blend-mode: screen;
    }
    .intro-light:nth-child(3) {
      left: 54vw;
      background: linear-gradient(90deg, transparent, rgba(255,207,88,.16), transparent);
      animation-delay: -.8s;
      transform: rotate(19deg);
    }
    .intro-stage {
      position: absolute;
      left: 50%;
      top: 50%;
      width: min(860px, 78vw);
      height: min(520px, 62vh);
      transform: translate(-50%, -50%);
    }
    .record {
      position: absolute;
      left: 50%;
      top: 51%;
      width: min(330px, 36vw);
      aspect-ratio: 1;
      transform: translate(-50%, -50%);
      border-radius: 50%;
      background:
        radial-gradient(circle, #071014 0 9%, var(--cyan) 10% 12%, #111 13% 19%, transparent 20%),
        repeating-radial-gradient(circle, rgba(255,255,255,.18) 0 1px, transparent 1px 16px),
        radial-gradient(circle at 35% 28%, rgba(84,240,223,.25), transparent 18%),
        #050607;
      border: 1px solid rgba(84,240,223,.22);
      box-shadow: 0 0 70px rgba(84,240,223,.2), inset 0 0 50px rgba(0,0,0,.85);
      animation: spinRecord 8s linear infinite, recordArrive 1.2s cubic-bezier(.2,.8,.2,1) both;
    }
    .record::after {
      content: "";
      position: absolute;
      inset: 45%;
      border-radius: 50%;
      background: var(--gold);
      box-shadow: 0 0 24px rgba(255,207,88,.7);
    }
    .strings {
      position: absolute;
      left: 4%;
      right: 4%;
      top: 48%;
      display: grid;
      gap: 14px;
      opacity: .72;
    }
    .strings i {
      display: block;
      height: 1px;
      background: linear-gradient(90deg, transparent, rgba(255,255,255,.56), transparent);
      transform-origin: center;
      animation: stringPulse 1.1s ease-in-out infinite;
    }
    .strings i:nth-child(2) { animation-delay: .12s; }
    .strings i:nth-child(3) { animation-delay: .24s; }
    .strings i:nth-child(4) { animation-delay: .36s; }
    .eq {
      position: absolute;
      left: 8%;
      right: 8%;
      bottom: 7%;
      height: 120px;
      display: flex;
      align-items: end;
      justify-content: center;
      gap: 8px;
    }
    .eq i {
      display: block;
      width: 10px;
      height: 24px;
      border-radius: 999px;
      background: linear-gradient(180deg, var(--cyan), var(--gold));
      box-shadow: 0 0 18px rgba(84,240,223,.45);
      animation: barBeat 1.25s ease-in-out infinite;
    }
    .intro-nodes span {
      position: absolute;
      width: 12px;
      height: 12px;
      border-radius: 50%;
      background: var(--coral);
      box-shadow: 0 0 18px rgba(255,119,104,.85);
      animation: nodePop 2.6s ease-in-out infinite;
    }
    .intro-nodes span:nth-child(1) { left: 24%; top: 30%; animation-delay: .2s; background: var(--gold); }
    .intro-nodes span:nth-child(2) { left: 68%; top: 24%; animation-delay: .5s; background: var(--cyan); }
    .intro-nodes span:nth-child(3) { left: 74%; top: 58%; animation-delay: .8s; background: var(--green); }
    .intro-nodes span:nth-child(4) { left: 29%; top: 64%; animation-delay: 1.1s; background: var(--violet); }
    .intro-nodes span:nth-child(5) { left: 51%; top: 22%; animation-delay: 1.4s; background: var(--coral); }
    .intro-title {
      position: absolute;
      left: 32px;
      top: 28px;
      max-width: 720px;
    }
    .intro-title b {
      display: block;
      font-size: clamp(34px, 5vw, 76px);
      line-height: .9;
      text-shadow: 0 0 28px rgba(84,240,223,.28);
      animation: titleIn 1s cubic-bezier(.2,.8,.2,1) both .25s;
    }
    .intro-title span {
      display: block;
      margin-top: 13px;
      color: var(--muted);
      font-size: 15px;
      animation: titleIn 1s cubic-bezier(.2,.8,.2,1) both .6s;
    }
    .enter-3d {
      position: absolute;
      left: 50%;
      bottom: 42px;
      transform: translateX(-50%) translateY(14px);
      min-width: 210px;
      border-color: rgba(84,240,223,.55);
      background: rgba(84,240,223,.12);
      box-shadow: 0 0 46px rgba(84,240,223,.20);
      opacity: .92;
      pointer-events: auto;
      animation: enterGlow 1.8s ease-in-out infinite;
    }
    .intro.ready .enter-3d {
      opacity: 1;
      pointer-events: auto;
      transform: translateX(-50%) translateY(0);
      transition: opacity .6s ease, transform .6s cubic-bezier(.2,.8,.2,1);
    }
    .wipe {
      position: fixed;
      inset: 0;
      z-index: 25;
      pointer-events: none;
      opacity: 0;
      background: radial-gradient(circle at 50% 50%, rgba(84,240,223,.55), rgba(255,255,255,.18) 8%, transparent 28%);
      transform: scale(.2);
    }
    .wipe.go {
      animation: jumpWipe 1s cubic-bezier(.2,.8,.2,1) forwards;
    }
    @keyframes lightSweep { from { transform: rotate(-28deg) translateX(-8%); } to { transform: rotate(22deg) translateX(10%); } }
    @keyframes spinRecord { to { rotate: 360deg; } }
    @keyframes recordArrive { from { opacity: 0; scale: .72; } to { opacity: 1; scale: 1; } }
    @keyframes stringPulse { 0%,100% { transform: scaleX(.88); opacity: .32; } 50% { transform: scaleX(1.04); opacity: .9; } }
    @keyframes barBeat { 0%,100% { height: 24px; opacity: .58; } 35% { height: calc(36px + var(--h, 40px)); opacity: 1; } 70% { height: 42px; } }
    @keyframes nodePop { 0%,100% { transform: scale(.7); opacity: .4; } 45% { transform: scale(1.75); opacity: 1; } }
    @keyframes titleIn { from { opacity: 0; transform: translateY(18px); } to { opacity: 1; transform: translateY(0); } }
    @keyframes jumpWipe { 0% { opacity: 0; transform: scale(.18); } 35% { opacity: 1; } 100% { opacity: 0; transform: scale(4); } }
    @keyframes enterGlow { 0%,100% { box-shadow: 0 0 28px rgba(84,240,223,.14); } 50% { box-shadow: 0 0 52px rgba(84,240,223,.34); } }
    .intro.hero-concept {
      background:
        radial-gradient(circle at 50% 40%, rgba(102, 43, 255, .24), transparent 34%),
        radial-gradient(circle at 22% 64%, rgba(0, 198, 255, .18), transparent 28%),
        linear-gradient(135deg, #03040d 0%, #08051a 48%, #03040a 100%);
    }
    .intro.full-hero .intro-grid,
    .intro.full-hero .hero-lines,
    .intro.full-hero .hero-kicker,
    .intro.full-hero .callouts,
    .intro.full-hero .preview-row,
    .intro.full-hero .tech-card {
      display: none;
    }
    .intro.full-hero .browser-hero {
      left: 0;
      top: 0;
      width: 100vw;
      height: 100vh;
      transform: none;
      border: none;
      border-radius: 0;
      box-shadow: none;
    }
    .intro.full-hero .browser-hero::before {
      transform: scale(1.02);
      animation: visualPushFull 8s ease-in-out infinite alternate, heroHue 7s ease-in-out infinite;
    }
    .intro.full-hero .browser-hero::after {
      background:
        linear-gradient(180deg, rgba(2,3,10,.32), rgba(2,3,10,.1) 38%, rgba(2,3,10,.46)),
        radial-gradient(circle at 50% 72%, rgba(222,52,255,.25), transparent 38%);
    }
    .intro.full-hero .hero-nav {
      left: clamp(24px, 4vw, 70px);
      right: clamp(24px, 4vw, 70px);
      top: clamp(22px, 4vh, 48px);
    }
    .intro.full-hero .hero-logo {
      font-size: clamp(24px, 2.2vw, 42px);
    }
    .intro.full-hero .hero-menu {
      gap: clamp(18px, 3vw, 46px);
      font-size: clamp(11px, 1vw, 15px);
    }
    .intro.full-hero .hero-wordmark {
      font-size: clamp(76px, 12vw, 210px);
      top: 52%;
      text-shadow: 0 0 36px rgba(162,72,255,.76), 0 0 6px #fff;
      animation: wordmarkRise 1.05s cubic-bezier(.2,.8,.2,1) both, wordmarkPulse 2.2s ease-in-out infinite 1.05s;
    }
    .intro.full-hero .hero-wordmark::before,
    .intro.full-hero .hero-wordmark::after {
      content: "SAILOR SHIFT";
      position: absolute;
      inset: 0;
      opacity: .55;
      mix-blend-mode: screen;
      pointer-events: none;
    }
    .intro.full-hero .hero-wordmark::before {
      color: #2be7ff;
      transform: translate(-6px, -2px);
      animation: glitchA 3.2s steps(2,end) infinite;
    }
    .intro.full-hero .hero-wordmark::after {
      color: #ff42dd;
      transform: translate(6px, 2px);
      animation: glitchB 2.7s steps(2,end) infinite;
    }
    .intro.full-hero .hero-tagline {
      top: 68%;
      font-size: clamp(11px, 1vw, 16px);
    }
    .intro.full-hero .hero-actions {
      bottom: clamp(110px, 14vh, 150px);
    }
    .intro.full-hero .enter-3d {
      bottom: clamp(118px, 15vh, 156px);
      min-width: 260px;
      min-height: 44px;
      font-size: 15px;
      transform: translateX(-50%);
      animation: enterGlow 1.35s ease-in-out infinite, buttonBreathe 2.4s ease-in-out infinite;
    }
    .intro.full-hero .hero-logo {
      animation: logoSlash 1.15s cubic-bezier(.2,.8,.2,1) both .15s;
    }
    .intro.full-hero .hero-menu span {
      animation: navDrop .85s cubic-bezier(.2,.8,.2,1) both;
    }
    .intro.full-hero .hero-menu span:nth-child(1) { animation-delay: .18s; }
    .intro.full-hero .hero-menu span:nth-child(2) { animation-delay: .26s; }
    .intro.full-hero .hero-menu span:nth-child(3) { animation-delay: .34s; }
    .intro.full-hero .hero-menu span:nth-child(4) { animation-delay: .42s; }
    .intro.full-hero .hero-menu span:nth-child(5) { animation-delay: .50s; }
    .cover-fx {
      position: absolute;
      inset: 0;
      z-index: 3;
      pointer-events: none;
      overflow: hidden;
    }
    .cover-fx .beam {
      position: absolute;
      width: 34vw;
      height: 140vh;
      top: -22vh;
      left: 8vw;
      transform-origin: top center;
      background: linear-gradient(90deg, transparent, rgba(44,183,255,.28), transparent);
      mix-blend-mode: screen;
      filter: blur(2px);
      animation: beamSweep 4s ease-in-out infinite alternate;
    }
    .cover-fx .beam.b2 {
      left: 56vw;
      background: linear-gradient(90deg, transparent, rgba(255,66,221,.24), transparent);
      animation-delay: -1.4s;
      animation-duration: 5.1s;
    }
    .cover-fx .beam.b3 {
      left: 33vw;
      background: linear-gradient(90deg, transparent, rgba(255,209,90,.16), transparent);
      animation-delay: -2.2s;
      animation-duration: 6s;
    }
    .cover-fx .streak {
      position: absolute;
      width: 180px;
      height: 3px;
      border-radius: 999px;
      background: linear-gradient(90deg, transparent, #2be7ff, #ff42dd, transparent);
      box-shadow: 0 0 18px rgba(255,66,221,.75);
      transform: rotate(-24deg);
      animation: streakFly 3.2s linear infinite;
    }
    .cover-fx .streak:nth-child(4) { top: 15%; animation-delay: -.2s; }
    .cover-fx .streak:nth-child(5) { top: 38%; animation-delay: -.9s; width: 260px; }
    .cover-fx .streak:nth-child(6) { top: 62%; animation-delay: -1.6s; }
    .cover-fx .streak:nth-child(7) { top: 80%; animation-delay: -2.2s; width: 220px; }
    .cover-fx .particle {
      position: absolute;
      width: 6px;
      height: 6px;
      border-radius: 50%;
      background: #ff42dd;
      box-shadow: 0 0 16px currentColor;
      animation: particleFall 4.5s linear infinite;
    }
    .cover-fx .particle:nth-child(8) { left: 18%; animation-delay: -.3s; color: #2be7ff; }
    .cover-fx .particle:nth-child(9) { left: 31%; animation-delay: -1.1s; color: #ff42dd; }
    .cover-fx .particle:nth-child(10) { left: 46%; animation-delay: -2s; color: #ffd15a; }
    .cover-fx .particle:nth-child(11) { left: 62%; animation-delay: -2.8s; color: #2be7ff; }
    .cover-fx .particle:nth-child(12) { left: 78%; animation-delay: -3.5s; color: #ff42dd; }
    .cover-fx .scanline {
      position: absolute;
      left: 0;
      right: 0;
      height: 2px;
      top: 0;
      background: linear-gradient(90deg, transparent, rgba(84,240,223,.46), transparent);
      box-shadow: 0 0 20px rgba(84,240,223,.55);
      animation: scanDrop 4.8s ease-in-out infinite;
      opacity: .42;
    }
    .cover-fx .sound-ring {
      position: absolute;
      left: 50%;
      top: 52%;
      width: 38vw;
      aspect-ratio: 1;
      border: 1px solid rgba(255,66,221,.28);
      border-radius: 50%;
      transform: translate(-50%, -50%) scale(.6);
      animation: ringExpand 2.2s ease-out infinite;
    }
    .cover-fx .sound-ring.r2 {
      animation-delay: .75s;
      border-color: rgba(43,231,255,.28);
    }
    .cover-fx .sound-ring.r3 {
      animation-delay: 1.45s;
      border-color: rgba(255,209,90,.24);
    }
    .cover-fx .laser-web {
      position: absolute;
      inset: 0;
      background:
        linear-gradient(18deg, transparent 0 43%, rgba(43,231,255,.28) 43.2%, transparent 43.7%),
        linear-gradient(151deg, transparent 0 52%, rgba(255,66,221,.24) 52.2%, transparent 52.7%),
        linear-gradient(105deg, transparent 0 62%, rgba(255,209,90,.16) 62.2%, transparent 62.5%);
      mix-blend-mode: screen;
      opacity: .5;
      animation: laserWeb 5.8s ease-in-out infinite alternate;
    }
    .cover-fx .vignette-pulse {
      position: absolute;
      inset: -12%;
      background:
        radial-gradient(circle at 50% 52%, rgba(255,255,255,.16), rgba(84,240,223,.10) 9%, transparent 24%),
        radial-gradient(circle at 50% 52%, transparent 45%, rgba(3,4,13,.52) 82%);
      mix-blend-mode: screen;
      animation: vignetteBeat 2.6s ease-in-out infinite;
    }
    .cover-fx .equalizer-wall {
      position: absolute;
      left: 0;
      right: 0;
      bottom: 2%;
      height: 18vh;
      display: flex;
      justify-content: center;
      align-items: end;
      gap: 8px;
      opacity: .26;
      mix-blend-mode: screen;
      mask-image: linear-gradient(90deg, transparent, black 16%, black 84%, transparent);
    }
    .cover-fx .equalizer-wall i {
      display: block;
      width: 5px;
      height: 32px;
      border-radius: 999px;
      background: linear-gradient(180deg, #2be7ff, #ff42dd);
      box-shadow: 0 0 16px rgba(43,231,255,.65);
      animation: eqWall 1.1s ease-in-out infinite;
    }
    .cover-fx .equalizer-wall i:nth-child(3n) { animation-delay: -.18s; background: linear-gradient(180deg, #ff42dd, #ffd15a); }
    .cover-fx .equalizer-wall i:nth-child(4n) { animation-delay: -.36s; height: 48px; }
    .cover-fx .equalizer-wall i:nth-child(5n) { animation-delay: -.52s; height: 64px; }
    .cover-fx .shards span {
      position: absolute;
      width: 9px;
      height: 28px;
      border-radius: 2px;
      background: linear-gradient(180deg, rgba(255,255,255,.9), rgba(255,66,221,.6));
      box-shadow: 0 0 18px rgba(255,66,221,.72);
      transform: rotate(28deg);
      animation: shardSpin 4.6s linear infinite;
    }
    .cover-fx .shards span:nth-child(1) { left: 14%; top: 18%; animation-delay: -.4s; }
    .cover-fx .shards span:nth-child(2) { left: 32%; top: 10%; animation-delay: -1.2s; background: linear-gradient(180deg, #2be7ff, #7c4dff); }
    .cover-fx .shards span:nth-child(3) { left: 74%; top: 22%; animation-delay: -1.9s; }
    .cover-fx .shards span:nth-child(4) { left: 86%; top: 66%; animation-delay: -2.5s; background: linear-gradient(180deg, #ffd15a, #ff42dd); }
    .cover-fx .shards span:nth-child(5) { left: 22%; top: 72%; animation-delay: -3.1s; background: linear-gradient(180deg, #2be7ff, #ffffff); }
    .cover-fx .electric-frame {
      position: absolute;
      inset: 22px;
      border-radius: 22px;
      border: 1px solid rgba(43,231,255,.26);
      box-shadow: inset 0 0 32px rgba(43,231,255,.10), 0 0 38px rgba(255,66,221,.15);
      animation: frameFlicker 2.1s steps(2,end) infinite;
    }
    .cover-fx .electric-frame::before,
    .cover-fx .electric-frame::after {
      content: "";
      position: absolute;
      height: 2px;
      width: 18%;
      background: linear-gradient(90deg, transparent, #2be7ff, #ff42dd, transparent);
      filter: drop-shadow(0 0 8px #2be7ff);
      animation: borderRun 2.8s linear infinite;
    }
    .cover-fx .electric-frame::before { top: -1px; left: 0; }
    .cover-fx .electric-frame::after { bottom: -1px; right: 0; animation-delay: -1.4s; }
    .hero-lines {
      position: absolute;
      inset: 0;
      background:
        linear-gradient(125deg, transparent 0 23%, rgba(41,120,255,.26) 24%, transparent 25% 42%, rgba(225,55,255,.22) 43%, transparent 44%),
        radial-gradient(circle at 48% 34%, rgba(156,80,255,.28), transparent 42%);
      opacity: .72;
      animation: heroDrift 9s linear infinite;
    }
    .hero-kicker {
      position: absolute;
      left: 22px;
      top: 22px;
      z-index: 3;
    }
    .hero-kicker b {
      display: block;
      font-size: 28px;
      line-height: 1;
      background: linear-gradient(90deg, #2be7ff, #c456ff, #ff42dd);
      -webkit-background-clip: text;
      color: transparent;
      letter-spacing: 0;
    }
    .hero-kicker span {
      display: block;
      margin-top: 7px;
      color: rgba(238,244,255,.62);
      font-size: 14px;
      text-transform: uppercase;
    }
    .browser-hero {
      position: absolute;
      left: 50%;
      top: 50%;
      z-index: 2;
      width: min(980px, 66vw);
      height: min(480px, 58vh);
      transform: translate(-50%, -52%);
      border: 1px solid rgba(201,83,255,.65);
      border-radius: 18px;
      overflow: hidden;
      background: #070713;
      box-shadow: 0 0 0 1px rgba(47,156,255,.35), 0 0 64px rgba(173,58,255,.32), 0 24px 100px rgba(0,0,0,.52);
    }
    .browser-hero::before {
      content: "";
      position: absolute;
      inset: 0;
      background:
        linear-gradient(180deg, rgba(6,8,20,.24), rgba(2,3,10,.28)),
        url("assets/intro-band-hero.png") center / cover no-repeat;
      transform: scale(1.06);
      animation: visualPush 9s ease-in-out infinite alternate;
    }
    .browser-hero::after {
      content: "";
      position: absolute;
      inset: 0;
      background:
        linear-gradient(90deg, rgba(3,4,13,.28), transparent 38%, rgba(3,4,13,.20)),
        radial-gradient(circle at 50% 75%, rgba(222,52,255,.28), transparent 38%);
      pointer-events: none;
    }
    .hero-nav {
      position: absolute;
      z-index: 4;
      left: 34px;
      right: 34px;
      top: 24px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      color: #fff;
      font-size: 12px;
      font-weight: 800;
      text-transform: uppercase;
      text-shadow: 0 0 16px rgba(0,0,0,.9);
    }
    .hero-logo {
      font-size: 22px;
      font-style: italic;
      letter-spacing: .02em;
      transform: rotate(-7deg);
    }
    .hero-menu {
      display: flex;
      gap: 34px;
      align-items: center;
    }
    .hero-menu span:first-child {
      color: #fff;
      text-shadow: 0 0 14px rgba(255,72,245,.9);
      border-bottom: 2px solid #ff42dd;
      padding-bottom: 7px;
    }
    .hero-wordmark {
      position: absolute;
      z-index: 4;
      left: 50%;
      top: 54%;
      transform: translate(-50%, -50%) skew(-8deg);
      font-size: clamp(58px, 8vw, 132px);
      line-height: .82;
      font-weight: 950;
      color: #fff;
      white-space: nowrap;
      text-shadow: 0 0 24px rgba(162,72,255,.7), 0 0 4px #fff;
    }
    .hero-tagline {
      position: absolute;
      z-index: 4;
      left: 50%;
      top: 70%;
      transform: translateX(-50%);
      letter-spacing: .58em;
      color: rgba(255,255,255,.86);
      font-size: 12px;
      white-space: nowrap;
    }
    .hero-actions {
      position: absolute;
      z-index: 4;
      left: 50%;
      bottom: 58px;
      transform: translateX(-50%);
      display: flex;
      gap: 22px;
    }
    .hero-actions button {
      min-width: 205px;
      border-radius: 7px;
      font-weight: 850;
      letter-spacing: .03em;
      background: rgba(9,9,25,.62);
    }
    .hero-actions .primary {
      border-color: rgba(255,70,244,.9);
      box-shadow: 0 0 34px rgba(255,70,244,.55), inset 0 0 16px rgba(47,156,255,.25);
      background: rgba(36,17,72,.72);
    }
    .callouts {
      position: absolute;
      inset: 0;
      z-index: 5;
      pointer-events: none;
    }
    .callout {
      position: absolute;
      width: 205px;
      min-height: 86px;
      padding: 16px 18px;
      border: 1px solid rgba(200,72,255,.5);
      border-radius: 13px;
      background: rgba(13,15,36,.76);
      box-shadow: 0 0 30px rgba(161,64,255,.28), inset 0 0 20px rgba(56,108,255,.08);
      color: #dfe8ff;
      backdrop-filter: blur(14px);
    }
    .callout b { display: block; color: #fff; font-size: 16px; margin-bottom: 8px; }
    .callout span { display: block; color: rgba(224,230,255,.72); font-size: 12.5px; line-height: 1.45; }
    .callout::after {
      content: "";
      position: absolute;
      top: 50%;
      width: 82px;
      border-top: 3px dotted rgba(255,85,245,.85);
      filter: drop-shadow(0 0 8px rgba(255,85,245,.9));
    }
    .callout.left::after { left: 100%; }
    .callout.right::after { right: 100%; }
    .c1 { left: 24px; top: 136px; }
    .c2 { left: 24px; top: 292px; }
    .c3 { left: 24px; top: 450px; }
    .c4 { right: 28px; top: 80px; }
    .c5 { right: 28px; top: 232px; }
    .c6 { right: 28px; top: 386px; }
    .preview-row {
      position: absolute;
      left: 195px;
      right: 235px;
      bottom: 28px;
      z-index: 6;
      display: grid;
      grid-template-columns: repeat(5, minmax(0, 1fr));
      gap: 10px;
      padding: 10px;
      border: 1px solid rgba(72,122,255,.28);
      border-radius: 12px;
      background: rgba(9,10,27,.68);
      backdrop-filter: blur(12px);
    }
    .preview-card {
      min-height: 112px;
      border: 1px solid rgba(98,126,255,.26);
      border-radius: 8px;
      background:
        linear-gradient(145deg, rgba(30,18,68,.78), rgba(7,9,24,.84)),
        radial-gradient(circle at 70% 22%, rgba(255,71,244,.22), transparent 40%);
      padding: 10px;
      overflow: hidden;
    }
    .preview-card b { display: block; color: #ff4af2; font-size: 14px; margin-bottom: 8px; }
    .preview-card span { display: block; color: rgba(225,232,255,.74); font-size: 11.5px; line-height: 1.45; }
    .preview-viz {
      height: 42px;
      margin-bottom: 8px;
      border-radius: 6px;
      background:
        repeating-linear-gradient(90deg, rgba(59,220,255,.9) 0 3px, transparent 3px 12px),
        linear-gradient(90deg, rgba(255,66,221,.36), rgba(30,98,255,.28));
      box-shadow: inset 0 0 24px rgba(255,67,244,.18);
      animation: previewPulse 1.5s ease-in-out infinite;
    }
    .tech-card {
      position: absolute;
      right: 22px;
      bottom: 48px;
      z-index: 7;
      width: 190px;
      padding: 16px;
      border: 1px solid rgba(72,122,255,.35);
      border-radius: 11px;
      background: rgba(10,14,34,.78);
      box-shadow: 0 0 36px rgba(47,156,255,.18);
    }
    .tech-card b { display: block; color: #7fe7ff; margin-bottom: 12px; }
    .tech-card span { display: block; color: rgba(223,232,255,.75); font-size: 12px; line-height: 1.6; }
    .intro.hero-concept .enter-3d {
      bottom: 260px;
      z-index: 8;
      background: rgba(28,12,62,.80);
      border-color: rgba(255,70,244,.85);
      box-shadow: 0 0 42px rgba(255,70,244,.55), 0 0 18px rgba(58,201,255,.35);
      color: #fff;
    }
    .intro.hero-concept .enter-3d::before {
      content: "";
      position: absolute;
      inset: -10px -18px;
      border-radius: 999px;
      border: 1px solid rgba(43,231,255,.35);
      opacity: .9;
      animation: buttonRing 1.8s ease-out infinite;
      pointer-events: none;
    }
    @keyframes heroDrift { to { background-position: 240px 120px, 0 0; } }
    @keyframes visualPush { from { transform: scale(1.06) translateY(0); } to { transform: scale(1.12) translateY(-10px); } }
    @keyframes visualPushFull { from { transform: scale(1.02) translateY(0); } to { transform: scale(1.08) translateY(-12px); } }
    @keyframes heroHue { 0%,100% { filter: saturate(1.08) contrast(1.05); } 50% { filter: saturate(1.34) contrast(1.14) hue-rotate(10deg); } }
    @keyframes previewPulse { 50% { filter: hue-rotate(36deg) brightness(1.25); } }
    @keyframes wordmarkRise { from { opacity: 0; transform: translate(-50%, -42%) skew(-8deg) scale(.9); filter: blur(10px); } to { opacity: 1; transform: translate(-50%, -50%) skew(-8deg) scale(1); filter: blur(0); } }
    @keyframes wordmarkPulse { 0%,100% { text-shadow: 0 0 30px rgba(162,72,255,.68), 0 0 6px #fff; } 50% { text-shadow: 0 0 54px rgba(255,66,221,.9), 0 0 14px #fff; } }
    @keyframes glitchA { 0%,88%,100% { clip-path: inset(0 0 0 0); transform: translate(-5px,-1px); } 90% { clip-path: inset(12% 0 64% 0); transform: translate(-13px,-2px); } 94% { clip-path: inset(64% 0 16% 0); transform: translate(8px,1px); } }
    @keyframes glitchB { 0%,84%,100% { clip-path: inset(0 0 0 0); transform: translate(5px,2px); } 86% { clip-path: inset(42% 0 32% 0); transform: translate(12px,2px); } 92% { clip-path: inset(8% 0 72% 0); transform: translate(-8px,-2px); } }
    @keyframes logoSlash { from { opacity: 0; transform: translateX(-28px) rotate(-12deg); } to { opacity: 1; transform: translateX(0) rotate(-7deg); } }
    @keyframes navDrop { from { opacity: 0; transform: translateY(-14px); } to { opacity: 1; transform: translateY(0); } }
    @keyframes beamSweep { from { transform: rotate(-28deg) translateX(-10%); } to { transform: rotate(24deg) translateX(12%); } }
    @keyframes streakFly { from { left: -18vw; opacity: 0; } 15% { opacity: 1; } 85% { opacity: 1; } to { left: 110vw; opacity: 0; } }
    @keyframes particleFall { from { top: -5%; transform: translateX(0) scale(.6); opacity: 0; } 15% { opacity: 1; } to { top: 105%; transform: translateX(70px) scale(1.3); opacity: 0; } }
    @keyframes scanDrop { 0% { top: -4%; opacity: 0; } 20% { opacity: .8; } 100% { top: 104%; opacity: 0; } }
    @keyframes ringExpand { 0% { opacity: .7; transform: translate(-50%, -50%) scale(.42); } 100% { opacity: 0; transform: translate(-50%, -50%) scale(1.45); } }
    @keyframes buttonBreathe { 0%,100% { transform: translateX(-50%) scale(1); } 50% { transform: translateX(-50%) scale(1.045); } }
    @keyframes laserWeb { from { opacity: .25; filter: hue-rotate(0deg); } to { opacity: .62; filter: hue-rotate(32deg); } }
    @keyframes vignetteBeat { 0%,100% { opacity: .34; transform: scale(1); } 50% { opacity: .66; transform: scale(1.04); } }
    @keyframes eqWall { 0%,100% { height: 18px; opacity: .26; } 45% { height: 76px; opacity: .64; } 70% { height: 38px; } }
    @keyframes shardSpin { 0% { transform: translateY(-20px) rotate(28deg); opacity: 0; } 20% { opacity: .85; } 100% { transform: translateY(80px) rotate(388deg); opacity: 0; } }
    @keyframes frameFlicker { 0%,100% { opacity: .42; } 50% { opacity: .86; } }
    @keyframes borderRun { from { transform: translateX(0); } to { transform: translateX(460%); } }
    @keyframes buttonRing { from { transform: scale(.82); opacity: .8; } to { transform: scale(1.18); opacity: 0; } }
    .legend { display: grid; gap: 7px; }
    .legend-row { display: grid; grid-template-columns: 10px 1fr auto; gap: 8px; align-items: center; font-size: 12px; color: var(--muted); }
    .dot { width: 10px; height: 10px; border-radius: 50%; }
    @media (max-width: 1050px) {
      body { overflow: auto; height: auto; }
      #app { position: relative; min-height: 100vh; }
      .topbar, .left-copy, .controls, .side { position: relative; left: auto; right: auto; top: auto; bottom: auto; width: auto; margin: 14px; }
      .topbar { grid-template-columns: 1fr; }
      .hud { grid-template-columns: repeat(2, minmax(0,1fr)); }
      .subtitle { width: auto; }
      #three { position: relative; height: 620px; }
      #labels { display: none; }
    }
  </style>
</head>
<body>
<section class="intro hero-concept full-hero" id="intro">
  <div class="intro-grid"></div>
  <div class="hero-lines"></div>
  <div class="hero-kicker">
    <b>BAND VISUAL ANALYTICS HERO</b>
    <span>Interactive concept design</span>
  </div>
  <div class="browser-hero">
    <div class="cover-fx">
      <span class="laser-web"></span><span class="vignette-pulse"></span><span class="electric-frame"></span>
      <span class="beam"></span><span class="beam b2"></span><span class="beam b3"></span>
      <span class="streak"></span><span class="streak"></span><span class="streak"></span><span class="streak"></span>
      <span class="particle"></span><span class="particle"></span><span class="particle"></span><span class="particle"></span><span class="particle"></span>
      <span class="scanline"></span><span class="sound-ring"></span><span class="sound-ring r2"></span><span class="sound-ring r3"></span>
      <span class="shards"><span></span><span></span><span></span><span></span><span></span></span>
      <span class="equalizer-wall">
        <i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i>
        <i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i>
        <i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i>
      </span>
    </div>
    <div class="hero-nav">
      <div class="hero-logo">Sailor Shift</div>
      <div class="hero-menu"><span>Home</span><span>Music</span><span>Influence</span><span>Tour</span><span>About</span></div>
    </div>
    <div class="hero-wordmark">SAILOR SHIFT</div>
    <div class="hero-tagline">SOUND . INFLUENCE . CONNECTION</div>
    <div class="hero-actions">
      <button class="primary" type="button">LISTEN NOW</button>
      <button type="button">VIEW NETWORK</button>
    </div>
  </div>
  <div class="callouts">
    <div class="callout left c1"><b>Visual Scroll</b><span>Multi-layer parallax depth and stage motion.</span></div>
    <div class="callout left c2"><b>Particle Soundwave</b><span>Live rhythm pulses mapped to influence activity.</span></div>
    <div class="callout left c3"><b>Hero Loop</b><span>Concert video mood with immersive neon atmosphere.</span></div>
    <div class="callout right c4"><b>Logo Entrance</b><span>Title arrives with glow and impact timing.</span></div>
    <div class="callout right c5"><b>Hover Glow</b><span>Navigation and labels react with light displacement.</span></div>
    <div class="callout right c6"><b>Scene Transfer</b><span>Click transition opens the 3D influence field.</span></div>
  </div>
  <div class="preview-row">
    <div class="preview-card"><b>01 Hero Button</b><div class="preview-viz"></div><span>Magnetic neon feedback on hover.</span></div>
    <div class="preview-card"><b>02 Scroll Cut</b><div class="preview-viz"></div><span>Stage layers reveal the next view.</span></div>
    <div class="preview-card"><b>03 Loading Ring</b><div class="preview-viz"></div><span>Logo contracts into the 3D field.</span></div>
    <div class="preview-card"><b>04 Music Pulse</b><div class="preview-viz"></div><span>Equalizer responds to the dataset rhythm.</span></div>
    <div class="preview-card"><b>05 Nav Glow</b><div class="preview-viz"></div><span>Current tab has flowing neon light.</span></div>
  </div>
  <div class="tech-card"><b>Build Direction</b><span>Three.js / WebGL<br>Canvas particles<br>Audio-style pulses<br>3D graph transfer</span></div>
  <button class="enter-3d" id="enter3d">ENTER 3D FIELD</button>
</section>
<div class="wipe" id="wipe"></div>
<div id="app">
  <canvas id="three"></canvas>
  <div id="labels"></div>
  <div class="scan"></div>

  <section class="topbar">
    <div>
      <h1>Sailor Shift<br>Influence Command Center</h1>
      <div class="subtitle">将作品、风格、影响源和外溢方向投射到三维声场中。拖拽旋转，滚轮缩放，点击节点锁定证据。</div>
    </div>
    <div class="hud">
      <div class="metric"><b id="mWorks">0</b><span>Oceanus 作品</span></div>
      <div class="metric"><b id="mEdges">0</b><span>影响链路</span></div>
      <div class="metric"><b id="mGenres">0</b><span>外溢风格</span></div>
      <div class="metric"><b id="mYear">ALL</b><span>当前年份</span></div>
    </div>
  </section>

  <div class="left-copy">中心球体代表 Sailor Shift 的 Oceanus Folk 创作核心；金色节点是她的作品，紫色/青色节点是合作网络，珊瑚色节点是被她影响后继续扩散的艺人和作品。</div>

  <section class="side">
    <div class="panel">
      <h2>实时读数</h2>
      <div class="legend" id="legend"></div>
    </div>
    <div class="panel">
      <h2>锁定对象</h2>
      <div class="focus-title" id="focusTitle">Sailor Shift</div>
      <div class="focus-sub" id="focusSub">点击任意节点查看作品、角色、年份和扩散证据。</div>
      <div class="chips" id="focusChips"><span class="chip">Oceanus Folk</span><span class="chip">Ivy Echos</span><span class="chip">2024-2040</span></div>
      <div class="list" id="detailList"></div>
    </div>
  </section>

  <section class="controls">
    <div class="row">
      <button data-layer="all" class="active">全景</button>
      <button data-layer="works">作品星球</button>
      <button data-layer="collab">合作轨道</button>
      <button data-layer="spread">影响外溢</button>
      <button id="autoBtn" class="active">自动旋转</button>
      <button id="resetBtn">重置视角</button>
    </div>
    <div class="row timeline">
      <span class="small">年份</span>
      <input id="yearRange" type="range">
      <span class="small" id="yearText">ALL</span>
      <input id="search" type="search" placeholder="搜索作品 / 艺人 / 风格">
      <select id="genreSelect"></select>
    </div>
  </section>
  <div id="toast">Sailor Shift · Oceanus Folk · 3D influence field</div>
</div>

<script id="data" type="application/json">__DATA__</script>
<script type="module">
import * as THREE from '__THREE_URI__';

const DATA = JSON.parse(document.getElementById('data').textContent);
const canvas = document.getElementById('three');
const labels = document.getElementById('labels');
const focusTitle = document.getElementById('focusTitle');
const focusSub = document.getElementById('focusSub');
const focusChips = document.getElementById('focusChips');
const detailList = document.getElementById('detailList');
const toast = document.getElementById('toast');
const state = { layer: 'all', auto: true, year: 'ALL', genre: 'All', query: '', selected: null };
const intro = document.getElementById('intro');
const wipe = document.getElementById('wipe');
const enter3d = document.getElementById('enter3d');
let introReady = false;
const colorMap = {
  work: 0xffcf58,
  collab: 0xa88cff,
  actor: 0x54f0df,
  spread: 0xff7768,
  genre: 0x8ee39b,
  label: 0xffffff
};

setTimeout(() => {
  introReady = true;
  intro.classList.add('ready');
}, 4300);
function launch3d() {
  if (document.body.classList.contains('launched')) return;
  introReady = true;
  wipe.classList.add('go');
  intro.classList.add('out');
  setTimeout(() => {
    document.body.classList.add('launched');
    resize();
  }, 280);
  setTimeout(() => {
    intro.style.display = 'none';
    wipe.style.display = 'none';
  }, 1100);
}
enter3d.addEventListener('click', launch3d);
intro.addEventListener('click', () => {
  if (introReady) launch3d();
});
const skipIntro = new URLSearchParams(location.search).get('skipIntro') === '1';

const years = Array.from(new Set([...DATA.careerWorks, ...DATA.actorWorks].map(d => d.year))).sort((a,b)=>a-b);
const allGenres = ['All', ...Array.from(new Set([...DATA.careerWorks, ...DATA.actorWorks].map(d => d.genre).filter(Boolean))).sort()];
const yearRange = document.getElementById('yearRange');
yearRange.min = 0; yearRange.max = years.length; yearRange.value = years.length;
document.getElementById('genreSelect').innerHTML = allGenres.map(g => `<option>${escapeHtml(g)}</option>`).join('');
document.getElementById('mWorks').textContent = DATA.careerWorks.filter(d => d.genre === 'Oceanus Folk').length;
document.getElementById('mEdges').textContent = DATA.upstream.length + DATA.directlyInfluencedActors.length;
document.getElementById('mGenres').textContent = DATA.downstreamGenres.length;
document.getElementById('legend').innerHTML = [
  ['#ffd15a','Sailor 作品', DATA.careerWorks.length],
  ['#a88cff','合作节点', DATA.collaborators.length],
  ['#54f0df','直接受影响者', DATA.directlyInfluencedActors.length],
  ['#ff7768','外溢作品', DATA.actorWorks.length],
  ['#8ee39b','风格锚点', DATA.downstreamGenres.length]
].map(r => `<div class="legend-row"><i class="dot" style="background:${r[0]}"></i><span>${r[1]}</span><b>${r[2]}</b></div>`).join('');

const scene = new THREE.Scene();
scene.fog = new THREE.FogExp2(0x050b0e, 0.032);
const camera = new THREE.PerspectiveCamera(48, 1, 0.1, 120);
camera.position.set(0, 3.2, 13.2);
camera.lookAt(0, 0, 0);
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true });
renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
const raycaster = new THREE.Raycaster();
const pointer = new THREE.Vector2();
const root = new THREE.Group();
scene.add(root);
const interactives = [];
const labelItems = [];

scene.add(new THREE.AmbientLight(0x7ff5e5, .58));
const key = new THREE.PointLight(0x54f0df, 2.2, 40);
key.position.set(5, 7, 8);
scene.add(key);
const warm = new THREE.PointLight(0xff7768, 1.4, 34);
warm.position.set(-6, 2, 6);
scene.add(warm);

const globe = new THREE.Mesh(
  new THREE.SphereGeometry(2.55, 56, 32),
  new THREE.MeshStandardMaterial({ color: 0x075f7a, transparent: true, opacity: .25, roughness: .35, metalness: .18, emissive: 0x062f3a, emissiveIntensity: .55 })
);
root.add(globe);
const wire = new THREE.Mesh(
  new THREE.SphereGeometry(2.59, 36, 18),
  new THREE.MeshBasicMaterial({ color: 0x54f0df, wireframe: true, transparent: true, opacity: .13 })
);
root.add(wire);
for (let i=0; i<5; i++) {
  const ring = new THREE.Mesh(
    new THREE.TorusGeometry(3.0 + i*.45, .004, 8, 160),
    new THREE.MeshBasicMaterial({ color: i%2 ? 0xffcf58 : 0x54f0df, transparent: true, opacity: .13 })
  );
  ring.rotation.x = Math.PI/2 + i*.18;
  ring.rotation.y = i*.33;
  root.add(ring);
}

function escapeHtml(s) { return String(s ?? '').replace(/[&<>"']/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c])); }
function spherical(radius, theta, phi) {
  return new THREE.Vector3(radius*Math.sin(phi)*Math.cos(theta), radius*Math.cos(phi), radius*Math.sin(phi)*Math.sin(theta));
}
function makeNode(row, kind, position, size, color, label = true) {
  const mat = new THREE.MeshStandardMaterial({ color, emissive: color, emissiveIntensity: .32, roughness: .28, metalness: .12 });
  const mesh = new THREE.Mesh(new THREE.SphereGeometry(size, 18, 14), mat);
  mesh.position.copy(position);
  mesh.userData = { row, kind, baseSize: size, color };
  root.add(mesh);
  interactives.push(mesh);
  if (label) addLabel(mesh, row.name || row.work || row.genre || row.actor);
  return mesh;
}
function addLabel(mesh, text) {
  const el = document.createElement('div');
  el.className = 'label';
  el.textContent = text.length > 26 ? text.slice(0, 25) + '...' : text;
  labels.appendChild(el);
  labelItems.push({ mesh, el });
}
function makeCurve(a, b, color, opacity=.32) {
  const mid = a.clone().add(b).multiplyScalar(.5);
  mid.normalize().multiplyScalar(Math.max(a.length(), b.length()) + 1.2);
  const curve = new THREE.QuadraticBezierCurve3(a, mid, b);
  const line = new THREE.Line(
    new THREE.BufferGeometry().setFromPoints(curve.getPoints(38)),
    new THREE.LineBasicMaterial({ color, transparent: true, opacity })
  );
  root.add(line);
  return line;
}

const centerNode = makeNode({ name: 'Sailor Shift', genre: 'Oceanus Folk', year: '2024-2040', roles: ['center'] }, 'center', new THREE.Vector3(0,0,0), .22, 0x54f0df, true);
centerNode.material.emissiveIntensity = .9;

const workMeshes = [];
DATA.careerWorks.forEach((d, i) => {
  const theta = i * 2.399;
  const phi = .55 + (i % 17) / 16 * 2.05;
  const pos = spherical(2.9 + (d.notable ? .22 : 0), theta, phi);
  const showLabel = (d.notable && (i % 4 === 0 || d.upstreamCount > 1)) || i % 14 === 0;
  const mesh = makeNode(d, 'work', pos, d.notable ? .105 : .075, d.genre === 'Oceanus Folk' ? colorMap.work : 0x62a8ff, showLabel);
  workMeshes.push(mesh);
  makeCurve(centerNode.position, pos, 0xffcf58, d.notable ? .24 : .11);
});

DATA.collaborators.slice(0, 20).forEach((d, i) => {
  const a = i / 20 * Math.PI * 2;
  const pos = new THREE.Vector3(Math.cos(a)*4.4, -1.2 + Math.sin(i*.9)*.85, Math.sin(a)*4.4);
  const mesh = makeNode(d, 'collab', pos, .075 + Math.min(d.count, 8)*.012, colorMap.collab, i < 5);
  makeCurve(centerNode.position, pos, colorMap.collab, .18);
});

DATA.directlyInfluencedActors.forEach((d, i) => {
  const a = -0.8 + i / Math.max(1, DATA.directlyInfluencedActors.length-1) * 1.6;
  const pos = new THREE.Vector3(4.2 + Math.cos(a)*1.35, .9 + Math.sin(i)*.55, Math.sin(a)*2.6);
  const mesh = makeNode(d, 'actor', pos, .13, colorMap.actor, true);
  makeCurve(centerNode.position, pos, colorMap.actor, .35);
});

DATA.actorWorks.forEach((d, i) => {
  const actorIndex = DATA.directlyInfluencedActors.findIndex(a => a.name === d.actor);
  const base = actorIndex < 0 ? 0 : actorIndex;
  const a = base / Math.max(1, DATA.directlyInfluencedActors.length) * Math.PI * 2 + (i % 7) * .12;
  const r = 5.1 + (i % 5) * .22;
  const pos = new THREE.Vector3(Math.cos(a)*r, -1.4 + (i % 9)*.28, Math.sin(a)*r);
  makeNode({ ...d, name: d.work }, 'spread', pos, d.notable ? .075 : .052, colorMap.spread, d.notable && i % 6 === 0);
});

DATA.downstreamGenres.forEach((d, i) => {
  const a = .25 + i / DATA.downstreamGenres.length * Math.PI * 2;
  const pos = new THREE.Vector3(Math.cos(a)*6.4, -2.6, Math.sin(a)*6.4);
  makeNode({ ...d, name: d.genre }, 'genre', pos, .095 + d.count*.006, colorMap.genre, i < 4);
});

const starGeo = new THREE.BufferGeometry();
const starVerts = [];
for (let i=0; i<1200; i++) {
  starVerts.push((Math.random()-.5)*42, (Math.random()-.5)*24, (Math.random()-.5)*36);
}
starGeo.setAttribute('position', new THREE.Float32BufferAttribute(starVerts, 3));
scene.add(new THREE.Points(starGeo, new THREE.PointsMaterial({ color: 0x7ff5e5, size: .016, transparent: true, opacity: .48 })));

function visibleByFilter(mesh) {
  const d = mesh.userData.row || {};
  if (state.layer !== 'all' && mesh.userData.kind !== state.layer && !(state.layer === 'spread' && (mesh.userData.kind === 'actor' || mesh.userData.kind === 'genre'))) return false;
  if (state.year !== 'ALL' && d.year && Number(d.year) !== Number(state.year)) return false;
  if (state.genre !== 'All' && d.genre !== state.genre) return false;
  if (state.query) {
    const text = Object.values(d).flat().join(' ').toLowerCase();
    if (!text.includes(state.query)) return false;
  }
  return true;
}
function applyFilters() {
  let visibleCount = 0;
  interactives.forEach(m => {
    const show = m.userData.kind === 'center' || visibleByFilter(m);
    m.visible = show;
    if (show && m.userData.kind !== 'center') visibleCount++;
  });
  document.getElementById('mYear').textContent = state.year;
  toast.textContent = `${visibleCount} visible nodes · ${state.layer.toUpperCase()} · ${state.genre}`;
}
function setFocus(mesh) {
  state.selected = mesh;
  const d = mesh.userData.row || {};
  const title = d.name || d.work || d.actor || d.genre || 'Node';
  const sub = [mesh.userData.kind, d.year, d.genre, d.edge].filter(Boolean).join(' · ');
  focusTitle.textContent = title;
  focusSub.textContent = sub || 'Sailor Shift influence node';
  const chips = [d.type, ...(d.roles || []), d.notable ? 'notable' : null].filter(Boolean);
  focusChips.innerHTML = chips.map(c => `<span class="chip">${escapeHtml(c)}</span>`).join('') || '<span class="chip">selected</span>';
  let items = [];
  if (mesh.userData.kind === 'actor') items = DATA.actorWorks.filter(w => w.actor === d.name).map(w => ({ title: w.work, text: `${w.year} · ${w.genre}` }));
  else if (mesh.userData.kind === 'collab') items = Object.entries(d.roles || {}).map(([k,v]) => ({ title: k, text: `${v} shared credit(s)` }));
  else if (mesh.userData.kind === 'work') items = DATA.upstream.filter(u => u.sourceWork === d.name).map(u => ({ title: u.target, text: `${u.edge} · ${u.targetGenre || ''}` }));
  else if (mesh.userData.kind === 'genre') items = DATA.actorWorks.filter(w => w.genre === d.genre).map(w => ({ title: w.work, text: `${w.actor} · ${w.year}` }));
  detailList.innerHTML = items.slice(0, 16).map(i => `<div class="item"><b>${escapeHtml(i.title)}</b>${escapeHtml(i.text)}</div>`).join('') || '<div class="item"><b>No linked rows</b>Use filters or select another node.</div>';
}
function onPointerMove(event) {
  const rect = canvas.getBoundingClientRect();
  pointer.x = ((event.clientX - rect.left) / rect.width) * 2 - 1;
  pointer.y = -((event.clientY - rect.top) / rect.height) * 2 + 1;
}
function pick() {
  raycaster.setFromCamera(pointer, camera);
  const hits = raycaster.intersectObjects(interactives.filter(m => m.visible), false);
  document.body.style.cursor = hits.length ? 'pointer' : 'default';
  return hits[0]?.object;
}
canvas.addEventListener('pointermove', onPointerMove);
canvas.addEventListener('click', () => { const hit = pick(); if (hit) setFocus(hit); });

let dragging = false, lastX = 0, lastY = 0, rotX = 0, rotY = 0;
canvas.addEventListener('pointerdown', e => { dragging = true; lastX = e.clientX; lastY = e.clientY; });
window.addEventListener('pointerup', () => dragging = false);
window.addEventListener('pointermove', e => {
  if (!dragging) return;
  rotY += (e.clientX - lastX) * .006;
  rotX += (e.clientY - lastY) * .004;
  lastX = e.clientX; lastY = e.clientY;
});
canvas.addEventListener('wheel', e => {
  e.preventDefault();
  camera.position.z = Math.min(18, Math.max(7, camera.position.z + e.deltaY * .006));
}, { passive: false });

document.querySelectorAll('button[data-layer]').forEach(btn => btn.addEventListener('click', () => {
  state.layer = btn.dataset.layer;
  document.querySelectorAll('button[data-layer]').forEach(b => b.classList.toggle('active', b === btn));
  applyFilters();
}));
document.getElementById('autoBtn').addEventListener('click', e => {
  state.auto = !state.auto;
  e.currentTarget.classList.toggle('active', state.auto);
});
document.getElementById('resetBtn').addEventListener('click', () => {
  state.layer = 'all'; state.year = 'ALL'; state.genre = 'All'; state.query = ''; rotX = 0; rotY = 0; camera.position.set(0,4.2,12.5);
  yearRange.value = years.length; document.getElementById('yearText').textContent = 'ALL';
  document.getElementById('search').value = ''; document.getElementById('genreSelect').value = 'All';
  document.querySelectorAll('button[data-layer]').forEach(b => b.classList.toggle('active', b.dataset.layer === 'all'));
  applyFilters();
});
yearRange.addEventListener('input', () => {
  state.year = Number(yearRange.value) === years.length ? 'ALL' : years[Number(yearRange.value)];
  document.getElementById('yearText').textContent = state.year;
  applyFilters();
});
document.getElementById('search').addEventListener('input', e => { state.query = e.target.value.trim().toLowerCase(); applyFilters(); });
document.getElementById('genreSelect').addEventListener('change', e => { state.genre = e.target.value; applyFilters(); });

function resize() {
  const w = window.innerWidth;
  const h = window.innerHeight;
  renderer.setSize(w, h, false);
  camera.aspect = w / h;
  camera.updateProjectionMatrix();
}
window.addEventListener('resize', resize);
resize();

function updateLabels() {
  const w = window.innerWidth;
  const h = window.innerHeight;
  labelItems.forEach(({ mesh, el }) => {
    if (!mesh.visible) { el.style.display = 'none'; return; }
    const p = mesh.getWorldPosition(new THREE.Vector3()).project(camera);
    const visible = p.z < 1 && p.z > -1 && p.x > -1.03 && p.x < 1.03 && p.y > -1.03 && p.y < 1.03;
    el.style.display = visible ? 'block' : 'none';
    el.style.left = `${(p.x * .5 + .5) * w}px`;
    el.style.top = `${(-p.y * .5 + .5) * h}px`;
  });
}
function animate(t) {
  requestAnimationFrame(animate);
  if (state.auto && !dragging) rotY += .0022;
  root.rotation.y = rotY;
  root.rotation.x = rotX + Math.sin(t*.00035)*.04;
  camera.lookAt(0, 0, 0);
  globe.rotation.y += .0009;
  wire.rotation.y -= .0007;
  const hit = pick();
  interactives.forEach(m => {
    const target = m === hit || m === state.selected ? m.userData.baseSize * 1.5 : m.userData.baseSize;
    const s = m.scale.x + (target / m.userData.baseSize - m.scale.x) * .12;
    m.scale.setScalar(s);
  });
  renderer.render(scene, camera);
  updateLabels();
}
applyFilters();
setFocus(centerNode);
requestAnimationFrame(animate);
if (skipIntro) {
  introReady = true;
  document.body.classList.add('launched');
  intro.style.display = 'none';
  wipe.style.display = 'none';
  resize();
}
</script>
</body>
</html>
"""

payload = html.replace("__DATA__", json.dumps(data, ensure_ascii=False)).replace("__THREE_URI__", three_uri)
primary.write_text(payload, encoding="utf-8")
copy.write_text(payload, encoding="utf-8")
print(primary)
print(copy)
