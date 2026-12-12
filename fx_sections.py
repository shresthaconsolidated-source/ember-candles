"""New creative sections for EMBER: one distinct effect per scroll section."""

FX_HTML = {}

FX_HTML['light'] = '''
<section class="fx" id="light" style="height:230vh"><div class="pin">
  <div class="lq-dark"></div>
  <canvas class="lq-cv"></canvas>
  <div class="lq-copy">
    <div class="kicker">02 · Light it</div>
    <h2 class="mega">It's dark<br>in here.</h2>
    <p>Drag your cursor (or finger) through the room. Keep scrolling and the whole room catches.</p>
  </div>
</div></section>'''

FX_HTML['dust'] = '''
<section class="fx" id="dust" style="height:340vh"><div class="pin">
  <canvas class="pt-cv"></canvas>
  <div class="pt-cap"><div class="kicker">03 · Particle assembly</div><div class="pt-line" id="ptline">Wax dust, floating.</div></div>
</div></section>'''

FX_HTML['flip'] = '''
<section class="fx light" id="flip" style="height:320vh"><div class="pin">
  <div class="fl-bgword" id="flword">AMBER</div>
  <div class="fl-stage">
    <div class="fl-card" id="flcard">
      <div class="fl-face fl-front" id="flfront"></div>
      <div class="fl-face fl-back" id="flback"></div>
    </div>
    <div class="fl-shadow" id="flshadow"></div>
  </div>
  <div class="fl-meta"><div class="kicker">05 · 3D product flip</div><div id="flcount">01 / 03</div></div>
</div></section>'''

FX_HTML['tunnel'] = '''
<section class="fx" id="tunnel" style="height:520vh"><div class="pin">
  <canvas class="tn-cv"></canvas>
  <div class="tn-view"><div class="tn-world" id="tnworld"></div></div>
  <div class="tn-meta"><div class="kicker">06 · Hyperspace flythrough</div><div class="tn-hint">How a candle is made — fly through it</div></div>
</div></section>'''

FX_HTML['story'] = '''
<section class="fx" id="story" style="height:240vh"><div class="pin">
  <div class="gr-wrap">
    <canvas class="gr-cv" id="grcv"></canvas>
    <div class="gr-copy">
      <div class="kicker">07 · Grain dissolve</div>
      <h2 class="mega small gr-t">Poured slow,<br><em>burned slower.</em></h2>
      <p class="gr-t">Every EMBER candle is poured by hand in batches of forty: 100% soy wax, cotton wicks, phthalate-free oils.</p>
      <p class="gr-t">Each jar cures for two weeks before it ships, so it melts evenly and fills the room without shouting.</p>
      <div class="gr-facts gr-t"><b>50h</b> burn · <b>40</b> a batch · <b>14d</b> cure</div>
    </div>
  </div>
</div></section>'''

FX_HTML['gift'] = '''
<section class="fx" id="gift" style="height:260vh"><div class="pin">
  <svg class="br-svg" viewBox="0 0 1600 900" preserveAspectRatio="xMidYMid slice">
    <defs>
      <filter id="rough" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="4" seed="3"/><feDisplacementMap in="SourceGraphic" scale="55"/></filter>
      <mask id="brmask" maskUnits="userSpaceOnUse" x="0" y="0" width="1600" height="900">
        <g filter="url(#rough)" fill="none" stroke="#fff" stroke-linecap="round" stroke-linejoin="round" id="brpaths">
          <path stroke-width="250" d="M-120 170 C 300 60, 700 260, 1000 140 S 1500 120, 1720 210"/>
          <path stroke-width="270" d="M1720 400 C 1300 330, 1000 520, 640 420 S 150 360, -120 470"/>
          <path stroke-width="250" d="M-120 700 C 260 600, 620 820, 980 690 S 1460 640, 1720 760"/>
          <path stroke-width="320" d="M300 -100 C 420 300, 220 600, 420 1000"/>
          <path stroke-width="320" d="M1250 -100 C 1120 300, 1360 600, 1180 1000"/>
        </g>
      </mask>
    </defs>
    <rect width="1600" height="900" fill="#1a120d"/>
    <image href="img/p7407308.jpg" x="0" y="0" width="1600" height="900" preserveAspectRatio="xMidYMid slice" mask="url(#brmask)"/>
  </svg>
  <div class="br-copy" id="brcopy">
    <div class="kicker">08 · Brushstroke reveal</div>
    <h2 class="mega">Gift sets,<br><em>painted in.</em></h2>
    <div class="br-revs">
      <div class="rv"><div class="st">★★★★★</div>“The only candle that doesn't give me a headache.”<span>Priya, London</span></div>
      <div class="rv"><div class="st">★★★★★</div>“Amber Hour smells like a hotel lobby in the best way.”<span>Jonah, Austin</span></div>
      <div class="rv"><div class="st">★★★★★</div>“Burned for weeks. Even melt every time.”<span>Ines, Lisbon</span></div>
    </div>
  </div>
</div></section>'''

FX_HTML['flood'] = '''
<section class="fx" id="flood" style="height:240vh"><div class="pin">
  <div class="fd-dot" id="fddot"></div>
  <div class="fd-fill" id="fdfill"></div>
  <div class="fd-ripples" id="fdrip"></div>
  <div class="fd-copy" id="fdcopy">
    <div class="kicker">09 · Colour flood — tap anywhere</div>
    <h2 class="mega">First pick of<br>every new batch.</h2>
    <div class="fd-form"><span>your@email.com</span><b>Join</b></div>
    <div class="fd-giant">EMBER</div>
    <div class="fd-links">Instagram · TikTok · Pinterest · Ships worldwide · © 2026 EMBER</div>
    <div class="fd-credit">Photos: Pexels &amp; Unsplash (free licence). Demo site.</div>
  </div>
</div></section>'''

FX_CSS = r'''
.fx{position:relative;background:#0e0a08}
.fx.light{background:#f3ede4;color:#20170f}
.fx .pin{position:sticky;top:0;height:100vh;overflow:hidden}
.kicker{font-size:11px;letter-spacing:.24em;text-transform:uppercase;color:#c9a77a;margin-bottom:14px}
.fx.light .kicker{color:#9a7a55}
.mega{font-family:Fraunces,serif;font-weight:900;font-size:clamp(46px,8.5vw,140px);line-height:.92;letter-spacing:-.03em}
.mega.small{font-size:clamp(40px,5.6vw,92px)}
.mega em{font-style:italic;color:#ff9a3c}
/* liquid reveal */
.lq-dark{position:absolute;inset:0;background:url(img/p7407308.jpg) center/cover;filter:brightness(.16) grayscale(.85) contrast(1.1)}
.lq-cv{position:absolute;inset:0;width:100%;height:100%;cursor:crosshair;touch-action:pan-y}
.lq-copy{position:absolute;left:5vw;bottom:9vh;max-width:620px;pointer-events:none;mix-blend-mode:difference;color:#fff}
.lq-copy p{font-size:15px;line-height:1.55;margin-top:18px;max-width:380px;opacity:.85}
.lq-copy .kicker{color:#fff;opacity:.7}
/* particles */
.pt-cv{position:absolute;inset:0;width:100%;height:100%}
.pt-cap{position:absolute;left:5vw;bottom:8vh;pointer-events:none}
.pt-line{font-family:Fraunces,serif;font-size:clamp(22px,2.6vw,34px);font-style:italic;color:#f6ead8;transition:opacity .4s}
/* 3D flip */
.fl-bgword{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);font-family:Fraunces,serif;font-weight:900;font-size:clamp(90px,24vw,380px);color:#e8dccb;letter-spacing:-.04em;white-space:nowrap;transition:color .4s}
.fl-stage{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;perspective:1400px}
.fl-card{position:relative;width:min(380px,70vw);aspect-ratio:3/4.1;transform-style:preserve-3d;will-change:transform}
.fl-face{position:absolute;inset:0;border-radius:22px;backface-visibility:hidden;-webkit-backface-visibility:hidden;overflow:hidden;box-shadow:0 40px 90px rgba(60,40,20,.28)}
.fl-front{background-size:cover;background-position:center}
.fl-front .tag{position:absolute;left:18px;bottom:18px;background:#fff;border-radius:99px;padding:8px 14px;font-family:Fraunces,serif;font-weight:700;font-size:18px;color:#20170f}
.fl-back{transform:rotateY(180deg);background:#20170f;color:#f3ede4;padding:34px 30px;display:flex;flex-direction:column}
.fl-back i{font-style:normal;font-size:11px;letter-spacing:.22em;color:#ff9a3c}
.fl-back h3{font-family:Fraunces,serif;font-size:40px;line-height:1;margin:10px 0 14px}
.fl-back .notes{display:grid;gap:10px;margin:8px 0 auto}
.fl-back .notes div{display:flex;justify-content:space-between;border-bottom:1px solid #3a2b20;padding-bottom:8px;font-size:14px}
.fl-back .notes span{color:#a8957f}
.fl-back .buy{display:flex;justify-content:space-between;align-items:center;margin-top:18px}
.fl-back .buy b{font-family:Fraunces,serif;font-size:30px}
.fl-back .buy span{background:#e0782a;color:#1a0f08;border-radius:99px;padding:10px 18px;font-weight:600;font-size:14px}
.fl-shadow{position:absolute;left:50%;top:calc(50% + min(260px,48vw));width:min(300px,56vw);height:30px;transform:translateX(-50%);background:radial-gradient(ellipse,rgba(60,40,20,.35),transparent 70%)}
.fl-meta{position:absolute;left:5vw;bottom:7vh;font-size:13px;color:#7d6c5a;font-variant-numeric:tabular-nums}
/* tunnel */
.tn-cv{position:absolute;inset:0;width:100%;height:100%}
.tn-view{position:absolute;inset:0;perspective:700px;perspective-origin:50% 50%}
.tn-world{position:absolute;left:50%;top:50%;transform-style:preserve-3d;will-change:transform}
.tn-p{position:absolute;transform-style:preserve-3d}
.tn-card{width:440px;margin-left:-220px;margin-top:-160px;display:grid;grid-template-columns:170px 1fr;gap:20px;align-items:center;background:rgba(20,13,9,.78);border:1px solid rgba(255,154,60,.35);border-radius:18px;padding:16px;backdrop-filter:blur(6px);color:#f6ead8}
.tn-card .ph{width:170px;height:210px;border-radius:12px;background-size:cover;background-position:center}
.tn-card i{font-style:normal;font-family:Fraunces,serif;color:#ff9a3c;font-size:46px;font-weight:900;line-height:1}
.tn-card b{display:block;font-family:Fraunces,serif;font-size:34px;margin:4px 0 8px}
.tn-card span{font-size:14px;line-height:1.5;color:#cdbba4}
.tn-ring{width:1400px;height:1400px;margin:-700px 0 0 -700px;border-radius:50%;border:2px solid rgba(255,154,60,.18);box-shadow:0 0 60px rgba(255,120,40,.08) inset}
.tn-word{font-family:Fraunces,serif;font-weight:900;font-size:220px;color:rgba(255,154,60,.9);white-space:nowrap;transform:translate(-50%,-50%)}
.tn-meta{position:absolute;left:5vw;bottom:7vh;color:#cdbba4;font-size:13px}
@media(max-width:700px){.tn-card{width:300px;margin-left:-150px;grid-template-columns:1fr;gap:10px}.tn-card .ph{width:100%;height:150px}.tn-card b{font-size:26px}.tn-card i{font-size:34px}}
/* grain */
.gr-wrap{position:absolute;inset:0;display:grid;grid-template-columns:1.05fr 1fr;align-items:center;gap:5vw;padding:70px 5vw 40px}
.gr-cv{width:100%;height:min(78vh,760px);border-radius:20px;display:block}
.gr-copy p{font-size:clamp(15px,1.3vw,18px);line-height:1.65;color:#d6c6b0;margin-top:16px;max-width:520px}
.gr-facts{margin-top:22px;color:#a8957f;font-size:15px}.gr-facts b{font-family:Fraunces,serif;color:#ff9a3c;font-size:28px}
.gr-t .ch{opacity:0;transition:opacity .12s}
@media(max-width:800px){.gr-wrap{grid-template-columns:1fr;gap:16px;padding-top:70px}.gr-cv{height:34vh}}
/* brushstroke */
.br-svg{position:absolute;inset:0;width:100%;height:100%}
.br-copy{position:absolute;left:5vw;bottom:7vh;right:5vw;color:#fff;text-shadow:0 2px 30px rgba(0,0,0,.6)}
.br-revs{display:flex;gap:14px;margin-top:22px;flex-wrap:wrap}
.rv{background:rgba(20,13,9,.78);backdrop-filter:blur(8px);border-radius:14px;padding:14px 16px;max-width:300px;font-family:Fraunces,serif;font-size:16px;line-height:1.35;text-shadow:none;opacity:0;transform:translateY(20px);transition:.5s}
.rv.on{opacity:1;transform:none}
.rv .st{color:#ff9a3c;font-size:13px;letter-spacing:2px;margin-bottom:4px}
.rv span{display:block;font-family:Inter;font-size:12px;color:#a8957f;margin-top:6px}
@media(max-width:700px){.rv{max-width:none;font-size:14px;padding:10px 12px}.br-revs .rv:nth-child(3){display:none}}
/* colour flood */
.fd-dot{position:absolute;left:50%;top:50%;width:14px;height:14px;margin:-7px;border-radius:50%;background:#ffb35a;box-shadow:0 0 30px 10px rgba(255,150,60,.6),0 0 120px 40px rgba(255,120,40,.25);animation:pulse 1.4s infinite}
@keyframes pulse{50%{transform:scale(1.4)}}
.fd-fill{position:absolute;inset:0;background:#e0782a;clip-path:circle(0% at 50% 50%)}
.fd-ripples{position:absolute;inset:0;overflow:hidden}
.fd-ripples i{position:absolute;border-radius:50%;transform:translate(-50%,-50%) scale(0);animation:flood 1.1s cubic-bezier(.6,0,.3,1) forwards}
@keyframes flood{to{transform:translate(-50%,-50%) scale(1)}}
.fd-copy{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;color:#1a0f08;opacity:0;padding:70px 5vw 30px;pointer-events:none}
.fd-copy .kicker{color:#1a0f08;opacity:.6}
.fd-form{display:flex;gap:10px;margin:28px 0 10px;pointer-events:auto}
.fd-form span{border:1.5px solid #1a0f08;border-radius:99px;padding:13px 20px;width:min(320px,58vw);text-align:left;opacity:.7}
.fd-form b{background:#1a0f08;color:#f6ead8;border-radius:99px;padding:13px 24px}
.fd-giant{font-family:Fraunces,serif;font-weight:900;font-size:clamp(90px,22vw,330px);line-height:.9;letter-spacing:.02em;margin-top:2vh;mix-blend-mode:multiply;opacity:.25}
.fd-links{font-size:13px;margin-top:10px}.fd-credit{font-size:11px;opacity:.5;margin-top:8px}
'''

FX_JS = r'''
/* ================= FX SECTIONS ================= */
(() => {
  const clamp = t => t < 0 ? 0 : t > 1 ? 1 : t;
  const ease = t => { t = clamp(t); return t < .5 ? 4*t*t*t : 1 - Math.pow(-2*t+2, 3)/2; };
  const prog = s => { const r = s.getBoundingClientRect(); return { p: clamp(-r.top / (s.offsetHeight - innerHeight)), vis: r.bottom > -50 && r.top < innerHeight + 50 }; };
  const load = src => new Promise(r => { const i = new Image(); i.onload = () => r(i); i.src = src; });
  const cover = (ctx, img, W, H) => { const s = Math.max(W / img.width, H / img.height), w = img.width * s, h = img.height * s; ctx.drawImage(img, (W - w) / 2, (H - h) / 2, w, h); };
  const DPR = Math.min(2, devicePixelRatio || 1), mobile = innerWidth < 700;
  const loops = [];
  let lastY = scrollY, vel = 0;

  /* ---------- 02 LIQUID CURSOR REVEAL ---------- */
  (async () => {
    const sec = document.getElementById('light'), cv = sec.querySelector('.lq-cv'), ctx = cv.getContext('2d');
    const img = await load('img/p7407308.jpg');
    const mc = document.createElement('canvas'), mx = mc.getContext('2d');
    let W, H, MW, MH, md; const S = 6;
    const size = () => { W = cv.clientWidth; H = cv.clientHeight; cv.width = W * DPR; cv.height = H * DPR; MW = Math.ceil(W / S); MH = Math.ceil(H / S); mc.width = MW; mc.height = MH; md = mx.createImageData(MW, MH); };
    size(); addEventListener('resize', size);
    const pts = []; let lastMove = 0, lp = null;
    const add = (x, y) => { const now = performance.now(); let sp = lp ? Math.hypot(x - lp.x, y - lp.y) : 0; lp = { x, y }; lastMove = now;
      pts.push({ x, y, r: 70 + Math.min(90, sp * 1.4), life: 1 }); if (pts.length > 46) pts.shift(); };
    cv.addEventListener('pointermove', e => { const r = cv.getBoundingClientRect(); add(e.clientX - r.left, e.clientY - r.top); });
    cv.addEventListener('pointerdown', e => { const r = cv.getBoundingClientRect(); for (let k = 0; k < 6; k++) add(e.clientX - r.left + (Math.random() - .5) * 60, e.clientY - r.top + (Math.random() - .5) * 60); });
    let t = 0;
    loops.push(dt => {
      const { p, vis } = prog(sec); if (!vis) return; t += dt;
      if (performance.now() - lastMove > 1400) { // idle: a wandering flame
        const x = W * (.5 + .32 * Math.sin(t * .7)), y = H * (.45 + .25 * Math.sin(t * 1.13 + 1)); pts.push({ x, y, r: 85, life: .9 }); if (pts.length > 46) pts.shift(); lp = null; }
      for (const q of pts) q.life -= dt * .45;
      while (pts.length && pts[0].life <= 0) pts.shift();
      const big = p > .35 ? Math.pow((p - .35) / .55, 1.6) * Math.hypot(W, H) : 0;
      const d = md.data; let i = 0;
      const P = pts.map(q => ({ x: q.x / S, y: q.y / S, r2: Math.pow(q.r * Math.max(0, q.life) / S, 2) }));
      const cx = MW / 2, cy = MH / 2, br2 = Math.pow(big / S, 2);
      for (let y = 0; y < MH; y++) for (let x = 0; x < MW; x++, i += 4) {
        let f = 0; for (let k = 0; k < P.length; k++) { const a = P[k], dx = x - a.x, dy = y - a.y; f += a.r2 / (dx * dx + dy * dy + 1); }
        if (br2) { const dx = x - cx, dy = y - cy; f += br2 / (dx * dx + dy * dy + 1); }
        const v = f < .55 ? 0 : f > 1 ? 255 : (f - .55) / .45 * 255; d[i + 3] = v;
      }
      mx.putImageData(md, 0, 0);
      ctx.setTransform(DPR, 0, 0, DPR, 0, 0); ctx.globalCompositeOperation = 'source-over'; ctx.clearRect(0, 0, W, H);
      ctx.filter = 'saturate(1.25) brightness(1.08)'; cover(ctx, img, W, H); ctx.filter = 'none';
      ctx.globalCompositeOperation = 'destination-in'; ctx.imageSmoothingEnabled = true; ctx.drawImage(mc, 0, 0, W, H);
      ctx.globalCompositeOperation = 'source-over';
    });
  })();

  /* ---------- 03 PARTICLE ASSEMBLY ---------- */
  (() => {
    const sec = document.getElementById('dust'), cv = sec.querySelector('.pt-cv'), ctx = cv.getContext('2d'), line = document.getElementById('ptline');
    const N = mobile ? 1400 : 2600; let W, H, A = [], B = [], C = [], P = [];
    const sample = (draw) => { const o = document.createElement('canvas'); o.width = W; o.height = H; const x = o.getContext('2d'); draw(x); const d = x.getImageData(0, 0, W, H).data; const pts = [];
      const step = Math.max(2, Math.round(Math.sqrt(W * H / 40000))); for (let y = 0; y < H; y += step) for (let xx = 0; xx < W; xx += step) { const a = d[(y * W + xx) * 4 + 3]; if (a > 128) pts.push([xx, y, d[(y * W + xx) * 4]]); }
      for (let i = pts.length - 1; i > 0; i--) { const j = Math.random() * (i + 1) | 0; [pts[i], pts[j]] = [pts[j], pts[i]]; } return pts; };
    const build = () => {
      W = cv.clientWidth; H = cv.clientHeight; cv.width = W * DPR; cv.height = H * DPR;
      const s = Math.min(W, H) / 900;
      A = sample(x => { // candle: jar + flame (flame drawn red=255 to tag)
        const cx = W / 2, cy = H / 2 + 60 * s; x.fillStyle = 'rgb(100,0,0)';
        x.beginPath(); x.roundRect(cx - 150 * s, cy - 120 * s, 300 * s, 330 * s, 40 * s); x.fill();
        x.fillStyle = 'rgb(255,0,0)'; x.beginPath(); x.moveTo(cx, cy - 360 * s); x.bezierCurveTo(cx + 70 * s, cy - 250 * s, cx + 60 * s, cy - 170 * s, cx, cy - 150 * s); x.bezierCurveTo(cx - 60 * s, cy - 170 * s, cx - 70 * s, cy - 250 * s, cx, cy - 360 * s); x.fill();
      });
      const txt = (t, fs) => sample(x => { x.fillStyle = 'rgb(100,0,0)'; x.font = `900 ${fs}px Fraunces, serif`; const mw = x.measureText(t).width; if (mw > W * .88) { fs *= W * .88 / mw; x.font = `900 ${fs}px Fraunces, serif`; } x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillText(t, W / 2, H / 2); });
      B = txt('EMBER', Math.min(W / 3.6, 300));
      C = txt('hand-poured.', Math.min(W / 6.3, 170));
      P = []; for (let i = 0; i < N; i++) { const a = Math.random() * Math.PI * 2, r = Math.sqrt(Math.random()) * Math.max(W, H) * .6;
        P.push({ x: W / 2 + Math.cos(a) * r, y: H / 2 + Math.sin(a) * r, vx: 0, vy: 0, sa: a, sr: r, d: Math.random(), z: .4 + Math.random() * .9 }); }
    };
    build(); addEventListener('resize', build); document.fonts && document.fonts.ready.then(build);
    let mxp = -1e4, myp = -1e4, t = 0;
    sec.addEventListener('pointermove', e => { const r = cv.getBoundingClientRect(); mxp = e.clientX - r.left; myp = e.clientY - r.top; });
    sec.addEventListener('pointerleave', () => { mxp = myp = -1e4; });
    const lines = ['Wax dust, floating.', '…finds its shape.', '…becomes a candle.', '…becomes a name.', '…and a promise.'];
    let li = -1;
    loops.push(dt => {
      const { p, vis } = prog(sec); if (!vis) return; t += dt;
      ctx.setTransform(DPR, 0, 0, DPR, 0, 0); ctx.globalCompositeOperation = 'source-over'; ctx.fillStyle = 'rgba(14,10,8,.55)'; ctx.fillRect(0, 0, W, H);
      ctx.globalCompositeOperation = 'lighter';
      const k = p < .4 ? 0 : p < .68 ? 1 : 2;
      const nl = p < .1 ? 0 : p < .3 ? 1 : p < .5 ? 2 : p < .75 ? 3 : 4; if (nl !== li) { li = nl; line.textContent = lines[nl]; }
      for (let i = 0; i < P.length; i++) {
        const q = P[i];
        const swirl = { x: W / 2 + Math.cos(q.sa + t * .15 * q.z) * q.sr, y: H / 2 + Math.sin(q.sa + t * .15 * q.z) * q.sr * .7 };
        const a = A[i % A.length], b = B[i % B.length], c = C[i % C.length];
        let tx, ty, hot = a[2] > 200;
        const m1 = ease((p - .06 - q.d * .14) / .2), m2 = ease((p - .42 - q.d * .1) / .16), m3 = ease((p - .7 - q.d * .1) / .16);
        tx = swirl.x + (a[0] - swirl.x) * m1; ty = swirl.y + (a[1] - swirl.y) * m1;
        if (m2 > 0) { tx += (b[0] - tx) * m2; ty += (b[1] - ty) * m2; hot = hot && m2 < .5; }
        if (m3 > 0) { tx += (c[0] - tx) * m3; ty += (c[1] - ty) * m3; }
        if (hot && m1 > .9) { ty += Math.sin(t * 9 + i) * 2.5; tx += Math.sin(t * 7 + i * 1.7) * 1.8; }
        const dx = q.x - mxp, dy = q.y - myp, dd = dx * dx + dy * dy; if (dd < 16000) { const f = (16000 - dd) / 16000 * 1400 * dt; const d = Math.sqrt(dd) || 1; q.vx += dx / d * f; q.vy += dy / d * f; }
        q.vx *= Math.pow(.02, dt); q.vy *= Math.pow(.02, dt);
        const k2 = Math.min(1, dt * 5.5); const ox = q.x, oy = q.y;
        q.x += (tx - q.x) * k2 + q.vx * dt; q.y += (ty - q.y) * k2 + q.vy * dt;
        const sp = Math.min(1, Math.hypot(q.x - ox, q.y - oy) / (dt * 400 + .01));
        ctx.fillStyle = hot ? `rgba(255,${200 + sp * 50 | 0},120,.95)` : `rgba(255,${118 + q.z * 50 + sp * 60 | 0},${45 + sp * 90 | 0},${.75 + q.z * .25})`;
        const s = hot ? 2.6 : 1.8 + q.z * 1.1; ctx.fillRect(q.x, q.y, s, s);
      }
    });
  })();

  /* ---------- 05 3D PRODUCT FLIP ---------- */
  (() => {
    const sec = document.getElementById('flip'), card = document.getElementById('flcard'), front = document.getElementById('flfront'), back = document.getElementById('flback');
    const word = document.getElementById('flword'), count = document.getElementById('flcount'), shadow = document.getElementById('flshadow');
    const PR = [
      { img: 'img/amber.jpg', name: 'Amber Hour', w: 'AMBER', price: '$32', n: [['Top', 'Bergamot'], ['Heart', 'Amber · vanilla'], ['Base', 'Smoked oud'], ['Burn', '50 hours']], col: '#e8dccb' },
      { img: 'img/p7796988.jpg', name: 'Cedar No.3', w: 'CEDAR', price: '$30', n: [['Top', 'Pine needle'], ['Heart', 'Cedarwood'], ['Base', 'Fireside smoke'], ['Burn', '50 hours']], col: '#dfe3d3' },
      { img: 'img/p7815071.jpg', name: 'Rose Ember', w: 'ROSE', price: '$34', n: [['Top', 'Pink pepper'], ['Heart', 'Damask rose'], ['Base', 'Smoke · musk'], ['Burn', '45 hours']], col: '#ecd6d3' },
    ];
    const setF = k => { const q = PR[k]; if (front.dataset.k == k) return; front.dataset.k = k; front.style.backgroundImage = `url(${q.img})`; front.innerHTML = `<div class="tag">${q.name} · ${q.price}</div>`; };
    const setB = k => { const q = PR[k]; if (back.dataset.k == k) return; back.dataset.k = k;
      back.innerHTML = `<i>No.0${k + 1} · Scent notes</i><h3>${q.name}</h3><div class="notes">${q.n.map(([a, b]) => `<div><span>${a}</span>${b}</div>`).join('')}</div><div class="buy"><b>${q.price}</b><span>Add to cart</span></div>`; };
    let mx = 0, my = 0; sec.addEventListener('pointermove', e => { mx = e.clientX / innerWidth - .5; my = e.clientY / innerHeight - .5; });
    loops.push(() => {
      const { p, vis } = prog(sec); if (!vis) return;
      const ang = ease(p) * 900; const face = Math.min(5, Math.floor((ang + 90) / 180)); const k = Math.floor(face / 2);
      if (face % 2 === 0) setF(k); else setB(k);
      if (front.dataset.k === undefined) setF(0); if (back.dataset.k === undefined) setB(0);
      const lift = Math.sin(ang / 180 * Math.PI) ** 2;
      card.style.transform = `translateY(${-lift * 40}px) rotateY(${ang + mx * 18}deg) rotateX(${-my * 14 + lift * 8}deg) rotateZ(${Math.sin(ang / 90 * Math.PI) * 3}deg)`;
      shadow.style.transform = `translateX(-50%) scale(${1 - lift * .35})`; shadow.style.opacity = 1 - lift * .5;
      word.textContent = PR[k].w; word.style.color = PR[k].col; word.style.transform = `translate(calc(-50% + ${(.5 - p) * 30}vw),-50%)`;
      count.textContent = `0${k + 1} / 03 · ${face % 2 ? 'scent notes' : 'the jar'}`;
    });
  })();

  /* ---------- 06 HYPERSPACE FLYTHROUGH ---------- */
  (() => {
    const sec = document.getElementById('tunnel'), cv = sec.querySelector('.tn-cv'), ctx = cv.getContext('2d'), world = document.getElementById('tnworld');
    const STEPS = [['01', 'Melt', 'Soy flakes melted low and slow at 80°C.', 'img/p12349435.jpg'], ['02', 'Scent', 'Oils folded in by hand at exactly 85°C.', 'img/p19202515.jpg'],
                   ['03', 'Pour', 'Poured into warmed amber glass, wick centred.', 'img/p6255810.jpg'], ['04', 'Cure', 'Two weeks on the shelf before it ships.', 'img/p7004682.jpg']];
    const GAP = 1500, els = [];
    const add = (html, cls, x, y, z) => { const d = document.createElement('div'); d.className = 'tn-p ' + cls; d.innerHTML = html; world.appendChild(d); els.push({ d, x, y, z }); return d; };
    add('MADE BY HAND', 'tn-word', 0, 0, -500);
    STEPS.forEach(([n, t, s, img], i) => {
      const side = i % 2 ? 1 : -1;
      add(`<div class="tn-card"><div class="ph" style="background-image:url(${img})"></div><div><i>${n}</i><b>${t}</b><span>${s}</span></div></div>`, '', side * (mobile ? 0 : 260), mobile ? 0 : (i % 2 ? 60 : -60), -(i + 1) * GAP - 500);
    });
    for (let r = 0; r < 14; r++) add('', 'tn-ring', 0, 0, -r * 520);
    add('LIGHT IT.', 'tn-word', 0, 0, -(STEPS.length + 1) * GAP - 600);
    const END = (STEPS.length + 1) * GAP + 600 - 400;
    let W, H; const size = () => { W = cv.clientWidth; H = cv.clientHeight; cv.width = W * DPR; cv.height = H * DPR; }; size(); addEventListener('resize', size);
    const ST = []; for (let i = 0; i < (mobile ? 350 : 700); i++) ST.push({ x: (Math.random() - .5) * 2, y: (Math.random() - .5) * 2, z: Math.random(), h: Math.random() });
    let cam = 0;
    loops.push(dt => {
      const { p, vis } = prog(sec); if (!vis) return;
      const target = p * END; const dv = target - cam; cam += dv * Math.min(1, dt * 12);
      world.style.transform = `translateZ(${cam}px)`;
      for (const e of els) { const z = e.z + cam; const o = z > 250 ? 0 : z > 0 ? 1 - z / 250 : z < -4200 ? 0 : z < -3000 ? (z + 4200) / 1200 : 1;
        e.d.style.transform = `translate3d(${e.x}px,${e.y}px,${e.z}px)`; e.d.style.opacity = o; e.d.style.visibility = o <= 0 ? 'hidden' : 'visible'; }
      const speed = Math.min(6, .15 + Math.abs(dv) / 120 + Math.abs(vel) / 900);
      ctx.setTransform(DPR, 0, 0, DPR, 0, 0); ctx.fillStyle = `rgba(14,10,8,${.35 + .4 / (1 + speed)})`; ctx.fillRect(0, 0, W, H);
      const cx = W / 2, cy = H / 2, F = Math.max(W, H) * .5;
      for (const s of ST) {
        const z0 = s.z; s.z -= dt * speed * .35; if (s.z <= .02) { s.z = 1; s.x = (Math.random() - .5) * 2; s.y = (Math.random() - .5) * 2; }
        const x1 = cx + s.x / s.z * F * .25, y1 = cy + s.y / s.z * F * .25, x0 = cx + s.x / z0 * F * .25 , y0 = cy + s.y / z0 * F * .25;
        const tail = Math.min(1, speed / 2); const xt = x1 - (x1 - x0) * (1 + 18 * tail), yt = y1 - (y1 - y0) * (1 + 18 * tail);
        ctx.strokeStyle = s.h > .7 ? `rgba(255,240,220,${1 - s.z})` : `rgba(255,${140 + s.h * 80 | 0},60,${1 - s.z})`; ctx.lineWidth = (1 - s.z) * 2.4;
        ctx.beginPath(); ctx.moveTo(xt, yt); ctx.lineTo(x1, y1); ctx.stroke();
      }
    });
  })();

  /* ---------- 07 GRAIN DISSOLVE ---------- */
  (async () => {
    const sec = document.getElementById('story'), cv = document.getElementById('grcv'), ctx = cv.getContext('2d');
    const img = await load('img/story.jpg');
    const G = 4; let W, H, NW, NH, noise, mc, mx, md;
    const size = () => { W = cv.clientWidth; H = cv.clientHeight; cv.width = W * DPR; cv.height = H * DPR; NW = Math.ceil(W / G); NH = Math.ceil(H / G);
      noise = new Float32Array(NW * NH); for (let y = 0; y < NH; y++) for (let x = 0; x < NW; x++) noise[y * NW + x] = Math.random() * .7 + (1 - y / NH) * .15 + (x / NW) * .15;
      mc = document.createElement('canvas'); mc.width = NW; mc.height = NH; mx = mc.getContext('2d'); md = mx.createImageData(NW, NH); };
    size(); addEventListener('resize', size);
    // split text into chars for a grain-like text dissolve
    const chars = []; sec.querySelectorAll('.gr-t').forEach(el => { const walk = n => { [...n.childNodes].forEach(c => { if (c.nodeType === 3) { const f = document.createDocumentFragment();
      [...c.textContent].forEach(ch => { const s = document.createElement('span'); s.className = 'ch'; s.textContent = ch; s.dataset.r = Math.random(); f.appendChild(s); chars.push(s); }); c.replaceWith(f); } else walk(c); }); }; walk(el); });
    loops.push(() => {
      const { p, vis } = prog(sec); if (!vis) return;
      const th = ease(p / .55) * 1.02, d = md.data;
      for (let i = 0, j = 3; i < noise.length; i++, j += 4) d[j] = noise[i] < th ? 255 : 0;
      mx.putImageData(md, 0, 0);
      ctx.setTransform(DPR, 0, 0, DPR, 0, 0); ctx.clearRect(0, 0, W, H); cover(ctx, img, W, H);
      ctx.globalCompositeOperation = 'destination-in'; ctx.imageSmoothingEnabled = false; ctx.drawImage(mc, 0, 0, W, H); ctx.globalCompositeOperation = 'source-over';
      const tp = clamp((p - .2) / .55); for (const s of chars) s.style.opacity = s.dataset.r < tp ? 1 : 0;
    });
  })();

  /* ---------- 08 BRUSHSTROKE ---------- */
  (() => {
    const sec = document.getElementById('gift'), paths = [...document.querySelectorAll('#brpaths path')], revs = [...sec.querySelectorAll('.rv')];
    paths.forEach(pth => { const L = pth.getTotalLength(); pth.dataset.l = L; pth.style.strokeDasharray = L; pth.style.strokeDashoffset = L; });
    loops.push(() => {
      const { p, vis } = prog(sec); if (!vis) return;
      paths.forEach((pth, i) => { const L = +pth.dataset.l, f = ease((p - i * .11) / .3); pth.style.strokeDashoffset = L * (1 - f); });
      revs.forEach((r, i) => r.classList.toggle('on', p > .62 + i * .08));
    });
  })();

  /* ---------- 09 COLOUR FLOOD ---------- */
  (() => {
    const sec = document.getElementById('flood'), fill = document.getElementById('fdfill'), copy = document.getElementById('fdcopy'), rip = document.getElementById('fdrip'), dot = document.getElementById('fddot');
    const COLS = ['#e0782a', '#d9a6a0', '#b9c4a5', '#f0c75e', '#c9a0d8'];
    let ci = 0;
    sec.querySelector('.pin').addEventListener('pointerdown', e => {
      if (prog(sec).p < .5) return; const r = sec.querySelector('.pin').getBoundingClientRect(); ci = (ci + 1) % COLS.length;
      const i = document.createElement('i'), R = Math.hypot(innerWidth, innerHeight) * 2.2; i.style.cssText = `left:${e.clientX - r.left}px;top:${e.clientY - r.top}px;width:${R}px;height:${R}px;background:${COLS[ci]}`;
      rip.appendChild(i); setTimeout(() => { fill.style.background = COLS[ci]; i.remove(); }, 1150);
    });
    loops.push(() => {
      const { p, vis } = prog(sec); if (!vis) return;
      const f = ease(p / .5); fill.style.clipPath = `circle(${f * 150}% at 50% 50%)`;
      dot.style.opacity = 1 - f; copy.style.opacity = clamp((p - .4) / .25); copy.style.transform = `translateY(${(1 - clamp((p - .4) / .25)) * 40}px)`;
    });
  })();

  window.__fxStep = n => { for (let i = 0; i < n; i++) loops.forEach(f => f(1 / 60)); };
  let last = performance.now();
  const tick = now => { const dt = Math.min(.05, (now - last) / 1000); last = now; vel = vel * .85 + (scrollY - lastY) / Math.max(dt, .001) * .15; lastY = scrollY; loops.forEach(f => f(dt)); requestAnimationFrame(tick); };
  requestAnimationFrame(tick);
})();
'''
