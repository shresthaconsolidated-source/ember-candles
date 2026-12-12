"""Builds index.html: hero (object click momentum) + every section assembled by 20 cursors on scroll."""
import html

HERO_CSS = open('hero_css.txt').read()
HERO_HTML = open('hero_html.txt').read()
HERO_JS = open('hero_js.txt').read()

CANDLES_1 = [
    ("p12349435.jpg", "Linen Morning", "White tea · cotton · musk", "$28"),
    ("amber.jpg", "Amber Hour", "Amber · vanilla · smoked oud", "$32"),
    ("p6255810.jpg", "Quiet Room", "Unscented · pure soy", "$22"),
    ("p7796988.jpg", "Cedar No.3", "Cedar · pine · fireside", "$30"),
]
CANDLES_2 = [
    ("p7407308.jpg", "Night Library", "Leather · tobacco · old paper", "$34"),
    ("p7815071.jpg", "Rose Ember", "Rose · pink pepper · smoke", "$34"),
    ("p19202515.jpg", "Harvest", "Apple · clove · brown sugar", "$30"),
    ("p7004682.jpg", "Desert Dusk", "Sandalwood · fig · sage", "$32"),
]


def piece(inner, cls, label, extra=""):
    return f'<div class="pc {cls}" data-label="{html.escape(label)}"{extra}>{inner}</div>'


def shop_scene(sid, eyebrow, title, sub, candles):
    cards = []
    for img, name, notes, price in candles:
        cards.append(
            '<div class="card">'
            + piece(f'<div class="ph" style="background-image:url(img/{img})"></div>', "c-ph", f"{name} photo")
            + piece(f'<h3>{name}</h3><p>{notes}</p>', "c-tx", f"{name} name")
            + piece(f'{price}', "c-pr", f"{name} price")
            + piece('Add to cart', "c-btn", f"{name} button")
            + '</div>')
    return (f'<section class="scene light" id="{sid}"><div class="stick"><div class="wrap">'
            + piece(eyebrow, "eyebrow", "label")
            + piece(title, "h2", "headline")
            + piece(sub, "sub", "subtitle")
            + f'<div class="grid4">{"".join(cards)}</div>'
            + '</div></div></section>')


INTRO = ('<section class="scene dark" id="studio"><div class="stick"><div class="wrap center">'
         + piece('The studio', 'eyebrow', 'label')
         + '<div class="bigline">'
         + ''.join(piece(w, 'word' + (' em' if w in ('candle', 'hand.') else ''), f'word "{w}"')
                   for w in ['Every', 'candle', 'on', 'this', 'page', 'is', 'placed', 'by', 'hand.'])
         + '</div>'
         + piece('Keep scrolling. Twenty makers build the whole shop in front of you.', 'sub', 'subtitle')
         + '<div class="badges">'
         + ''.join(piece(b, 'badge', b) for b in ['100% soy wax', 'Cotton wicks', '50 hour burn', 'Small batch'])
         + '</div></div></div></section>')

STORY = ('<section class="scene dark" id="story"><div class="stick"><div class="wrap story">'
         + piece('', 'st-ph', 'story photo')
         + '<div>'
         + piece('Our story', 'eyebrow', 'label')
         + piece('Poured slow, <em>burned slower.</em>', 'h2', 'headline')
         + piece('<p>Every EMBER candle is poured by hand in batches of forty: 100% soy wax, cotton wicks, phthalate-free oils.</p>', 'para', 'paragraph 1')
         + piece('<p>Each jar cures for two weeks before it ships, for an even melt and a scent that fills the room without shouting.</p>', 'para', 'paragraph 2')
         + '<div class="facts">'
         + piece('<b>50h</b><span>burn time</span>', 'fact', 'fact 50h')
         + piece('<b>40</b><span>jars a batch</span>', 'fact', 'fact 40')
         + piece('<b>14d</b><span>cure time</span>', 'fact', 'fact 14d')
         + '</div></div></div></div></section>')

STEPS = [("01", "Melt", "Soy flakes melted low and slow at 80°C."),
         ("02", "Scent", "Oils folded in by hand at exactly 85°C."),
         ("03", "Pour", "Poured into warmed amber glass, wick centred."),
         ("04", "Cure", "Two weeks on the shelf before it's yours.")]
REVIEWS = [("“The only candle that doesn't give me a headache.”", "Priya, London"),
           ("“Amber Hour smells like a hotel lobby in the best way.”", "Jonah, Austin"),
           ("“Burned for weeks. Even melt every time.”", "Ines, Lisbon")]
MADE = ('<section class="scene light" id="made"><div class="stick"><div class="wrap">'
        + piece('How it is made', 'eyebrow', 'label')
        + piece('Four steps. <em>No shortcuts.</em>', 'h2', 'headline')
        + '<div class="steps">' + ''.join(piece(f'<i>{n}</i><b>{t}</b><span>{d}</span>', 'step', f'step {t}') for n, t, d in STEPS) + '</div>'
        + '<div class="reviews">' + ''.join(piece(f'<div class="stars">★★★★★</div><p>{q}</p><span>{a}</span>', 'review', f'review {a}') for q, a in REVIEWS) + '</div>'
        + '</div></div></section>')

FOOT = ('<section class="scene dark" id="join"><div class="stick"><div class="wrap center">'
        + piece('Join the list', 'eyebrow', 'label')
        + piece('First pick of every <em>new batch.</em>', 'h2', 'headline')
        + '<div class="form">' + piece('<span>your@email.com</span>', 'inp', 'email box') + piece('Join', 'jbtn', 'join button') + '</div>'
        + '<div class="giant">' + ''.join(piece(ch, 'gl', f'letter {ch}') for ch in 'EMBER') + '</div>'
        + '<div class="flinks">' + ''.join(piece(x, 'fl', x) for x in ['Instagram', 'TikTok', 'Pinterest', 'Ships worldwide', '© 2026 EMBER']) + '</div>'
        + piece('Photos: Pexels &amp; Unsplash (free licence). Demo site.', 'credit', 'credits')
        + '</div></div></section>')

CSS = r"""
:root{--bg:#120d0a;--ink:#f6ead8;--wax:#efe2cc;--flame:#ff9a3c;--amber:#e0782a;--muted:#a8957f}
*{box-sizing:border-box;margin:0;padding:0}
body{background:var(--bg);color:var(--ink);font-family:Inter,system-ui,sans-serif;overflow-x:hidden}
a{color:inherit;text-decoration:none}
nav{position:fixed;top:0;left:0;right:0;z-index:60;display:flex;justify-content:space-between;align-items:center;padding:18px 4vw;mix-blend-mode:difference;color:#fff;font-size:14px;letter-spacing:.04em}
nav .logo{font-family:Fraunces,serif;font-weight:900;font-size:20px;letter-spacing:.12em}
nav .links{display:flex;gap:28px}
nav .btn{border:1px solid currentColor;border-radius:99px;padding:8px 16px}
@media(max-width:700px){nav .links a:not(.btn){display:none}}
""" + HERO_CSS + r"""
/* ---------- SCENES (built by cursors) ---------- */
.scene{position:relative}
.scene .stick{position:sticky;top:0;height:100vh;overflow:hidden;display:flex;align-items:center;justify-content:center}
.scene.light{background:#f3ede4;color:#20170f}
.scene.light .stick{background-image:linear-gradient(#e9e1d5 1px,transparent 1px),linear-gradient(90deg,#e9e1d5 1px,transparent 1px);background-size:44px 44px}
.scene.dark .stick{background:radial-gradient(ellipse at 50% 40%,#24170f,#120d0a 70%)}
.wrap{width:min(1180px,92vw);padding-top:56px}
.center{text-align:center}
.pc{position:relative;will-change:transform,opacity}
.pc .sel{position:absolute;inset:-5px;border:1.5px solid var(--c);border-radius:5px;pointer-events:none;opacity:0;z-index:3}
.pc .sel i{position:absolute;width:7px;height:7px;background:#fff;border:1.5px solid var(--c)}
.pc .sel i:nth-child(1){left:-4px;top:-4px}.pc .sel i:nth-child(2){right:-4px;top:-4px}.pc .sel i:nth-child(3){left:-4px;bottom:-4px}.pc .sel i:nth-child(4){right:-4px;bottom:-4px}
.cur{position:absolute;left:0;top:0;z-index:40;pointer-events:none;will-change:transform;opacity:0}
.cur svg{width:20px;height:20px;display:block;filter:drop-shadow(0 1px 2px rgba(0,0,0,.35))}
.cur span{position:absolute;left:14px;top:16px;background:var(--c);color:#fff;font-size:11px;font-weight:600;padding:3px 7px;border-radius:5px 5px 5px 0;white-space:nowrap}
.log{position:absolute;bottom:22px;left:50%;transform:translateX(-50%);font-size:12px;letter-spacing:.06em;padding:7px 14px;border-radius:99px;background:rgba(0,0,0,.55);color:#f6ead8;white-space:nowrap;z-index:50;font-variant-numeric:tabular-nums}
.eyebrow{font-size:12px;letter-spacing:.2em;text-transform:uppercase;color:var(--muted);margin-bottom:12px;display:inline-block}
.h2{font-family:Fraunces,serif;font-weight:700;font-size:clamp(30px,4.6vw,64px);line-height:1.02;letter-spacing:-.02em;margin-bottom:12px}
.h2 em,.word.em{color:var(--amber);font-style:italic}
.sub{font-size:clamp(14px,1.3vw,17px);color:var(--muted);margin-bottom:26px;max-width:560px}
.center .sub{margin-left:auto;margin-right:auto}
.scene.light .sub,.scene.light .eyebrow{color:#7d6c5a}
.bigline{display:flex;flex-wrap:wrap;justify-content:center;gap:0 .28em;font-family:Fraunces,serif;font-weight:900;font-size:clamp(40px,8vw,118px);line-height:1.02;letter-spacing:-.02em;margin:6px 0 22px}
.badges{display:flex;flex-wrap:wrap;gap:10px;justify-content:center}
.badge{border:1px solid #4a372a;border-radius:99px;padding:9px 16px;font-size:13px;color:#e8d8c2}
.grid4{display:grid;grid-template-columns:repeat(4,1fr);gap:18px}
.card{display:flex;flex-direction:column;gap:8px;position:relative}
.c-ph .ph{aspect-ratio:4/5;border-radius:14px;background-size:cover;background-position:center;box-shadow:0 16px 40px rgba(60,40,20,.18)}
.c-tx h3{font-family:Fraunces,serif;font-size:20px;font-weight:700}
.c-tx p{font-size:12.5px;color:#7d6c5a;margin-top:2px}
.c-pr{position:absolute;top:12px;left:12px;background:#fff;border-radius:99px;padding:5px 12px;font-family:Fraunces,serif;font-weight:700;font-size:16px;box-shadow:0 4px 14px rgba(0,0,0,.12);z-index:2}
.c-btn{align-self:flex-start;background:#20170f;color:#f3ede4;border-radius:99px;padding:8px 15px;font-size:12.5px;font-weight:600}
.story{display:grid;grid-template-columns:1fr 1.05fr;gap:5vw;align-items:center}
.st-ph{aspect-ratio:4/5;max-height:70vh;border-radius:18px;background:url(img/story.jpg) center/cover}
.para p{font-size:clamp(14px,1.25vw,17px);line-height:1.65;color:#d6c6b0;margin-bottom:12px}
.facts{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:14px}
.fact{border-top:1px solid #3a2b20;padding-top:12px}
.fact b{font-family:Fraunces,serif;font-size:clamp(28px,3vw,40px);color:var(--flame);display:block}
.fact span{font-size:12.5px;color:var(--muted)}
.steps{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin:18px 0 18px}
.step{background:#fff;border-radius:14px;padding:18px;box-shadow:0 10px 30px rgba(60,40,20,.08)}
.step i{font-style:normal;font-family:Fraunces,serif;color:var(--amber);font-size:14px;font-weight:700}
.step b{display:block;font-family:Fraunces,serif;font-size:22px;margin:4px 0}
.step span{font-size:13px;color:#7d6c5a;line-height:1.5}
.reviews{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.review{background:#20170f;color:#f3ede4;border-radius:14px;padding:18px}
.review .stars{color:var(--flame);letter-spacing:2px;font-size:14px}
.review p{font-family:Fraunces,serif;font-size:17px;line-height:1.35;margin:6px 0}
.review span{font-size:12px;color:#a8957f}
.form{display:flex;gap:10px;justify-content:center;margin:6px 0 10px}
.inp{width:min(340px,60vw);text-align:left;border:1px solid #4a372a;border-radius:99px;padding:13px 18px;color:#8a7a68;font-size:14px}
.jbtn{background:var(--amber);color:#1a0f08;border-radius:99px;padding:13px 24px;font-weight:600}
.giant{display:flex;justify-content:center;font-family:Fraunces,serif;font-weight:900;font-size:clamp(80px,19vw,260px);line-height:.95;color:#2e2118;letter-spacing:.04em}
.flinks{display:flex;flex-wrap:wrap;gap:10px 26px;justify-content:center;font-size:13px;color:var(--muted)}
.credit{font-size:11px;color:#5d4d40;margin-top:12px;display:inline-block}
@media(max-width:800px){
 .wrap{padding-top:64px}
 .grid4{grid-template-columns:repeat(2,1fr);gap:12px}
 .c-ph .ph{aspect-ratio:1/1}
 .c-tx h3{font-size:16px}.c-tx p{display:none}
 .c-btn{padding:6px 11px;font-size:11px}
 .c-pr{font-size:13px;padding:3px 9px}
 .h2{font-size:30px}.sub{margin-bottom:14px}
 .story{grid-template-columns:1fr;gap:16px}.st-ph{aspect-ratio:16/9;max-height:26vh}
 .steps{grid-template-columns:repeat(2,1fr);gap:10px;margin:10px 0}.step{padding:12px}.step b{font-size:17px}.step span{font-size:11.5px}
 .reviews{grid-template-columns:1fr;gap:8px}.review{padding:10px 14px}.review p{font-size:14px}
 .reviews .review:nth-child(3){display:none}
}
@media(max-height:760px) and (min-width:801px){.c-ph .ph{aspect-ratio:1/1}.h2{font-size:44px}}
"""

JS_SCENES = r"""
/* ================= SCENES: everything carried in by 20 cursors ================= */
(() => {
  const NAMES = [['Maya','#e2552d'],['Leo','#2d7be2'],['Aarav','#16a37f'],['Sofia','#b03fd8'],['Kai','#e29a2d'],['Nora','#d83f7a'],['Ravi','#3fb8d8'],['Elena','#6b4fe2'],['Tomás','#2da34b'],['Yuki','#e2442d'],['Ines','#a37f16'],['Omar','#2d5ee2'],['Priya','#d8553f'],['Jonah','#119e9e'],['Lena','#c23fd8'],['Sam','#5e8f1a'],['Anika','#e2742d'],['Felix','#3f6bd8'],['Zara','#d83f9e'],['Theo','#7a5a3a']];
  const ease = t => t <= 0 ? 0 : t >= 1 ? 1 : 1 - Math.pow(1 - t, 3);
  const inout = t => t <= 0 ? 0 : t >= 1 ? 1 : t < .5 ? 4*t*t*t : 1 - Math.pow(-2*t+2, 3)/2;
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  let seed = 7; const rnd = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
  const scenes = [...document.querySelectorAll('.scene')].map((sec, si) => {
    const stick = sec.querySelector('.stick');
    const pcs = [...sec.querySelectorAll('.pc')];
    const log = document.createElement('div'); log.className = 'log'; stick.appendChild(log);
    sec.style.height = `calc(100vh + ${Math.max(10, pcs.length) * 16}vh)`;
    const items = pcs.map((el, i) => {
      const [name, c] = NAMES[(i + si * 7) % NAMES.length];
      el.style.setProperty('--c', c);
      const sel = document.createElement('div'); sel.className = 'sel'; sel.innerHTML = '<i></i><i></i><i></i><i></i>'; el.appendChild(sel);
      const cur = document.createElement('div'); cur.className = 'cur'; cur.style.setProperty('--c', c);
      cur.innerHTML = `<svg viewBox="0 0 20 20"><path d="M2 1 L2 16 L6 12 L9 19 L12 18 L9 11 L15 11 Z" fill="${c}" stroke="#fff" stroke-width="1.2"/></svg><span>${name}</span>`;
      stick.appendChild(cur);
      const side = Math.floor(rnd() * 4), u = rnd();
      return { el, sel, cur, name, label: el.dataset.label, side, u, rot: (rnd() - .5) * 26, gx: .25 + rnd() * .5, gy: .3 + rnd() * .4 };
    });
    return { sec, stick, items, log };
  });
  function measure() {
    scenes.forEach(S => {
      const W = S.stick.clientWidth, H = S.stick.clientHeight, sr = S.stick.getBoundingClientRect();
      S.items.forEach(it => {
        it.el.style.transform = 'none';
        const r = it.el.getBoundingClientRect();
        it.fx = r.left - sr.left; it.fy = r.top - sr.top; it.w = r.width; it.h = r.height;
        // start just outside one of the four edges
        const m = 80;
        it.sx = [it.u * W, W + m, it.u * W, -m - it.w][it.side];
        it.sy = [-m - it.h, it.u * H, H + m, it.u * H][it.side];
        // exit point: back toward its edge, but offset
        it.ex = [it.u * W * .8 + 40, W + 60, it.u * W * .8 + 40, -60][it.side];
        it.ey = [-60, it.u * H * .8 + 40, H + 60, it.u * H * .8 + 40][it.side];
      });
    });
  }
  measure(); addEventListener('resize', measure); document.fonts && document.fonts.ready.then(measure);
  addEventListener('load', measure);
  function frame() {
    const vh = innerHeight;
    scenes.forEach(S => {
      const r = S.sec.getBoundingClientRect();
      if (r.bottom < -50 || r.top > vh + 50) return;
      const p = reduce ? 1 : Math.min(1, Math.max(0, -r.top / (S.sec.offsetHeight - vh)));
      const N = S.items.length, span = 0.8, carry = Math.min(0.22, 2.6 / N * 0.8 + 0.08);
      let placed = 0, lastLabel = '', lastName = '';
      S.items.forEach((it, i) => {
        const t0 = (i / N) * (span - carry) + 0.02;        // pick-up time
        const f = inout((p - t0) / carry);                 // 0 → 1 while carried
        const lv = ease((p - t0 - carry - 0.01) / 0.1);    // cursor leaving
        const gx = it.w * it.gx, gy = it.h * it.gy;        // grab point on the piece
        const px = it.sx + (it.fx - it.sx) * f, py = it.sy + (it.fy - it.sy) * f;
        const dx = px - it.fx, dy = py - it.fy;
        if (f <= 0) { it.el.style.opacity = 0; it.el.style.transform = `translate(${it.sx - it.fx}px,${it.sy - it.fy}px)`; }
        else {
          it.el.style.opacity = 1;
          const sc = 0.82 + 0.18 * f, rot = it.rot * (1 - f);
          it.el.style.transform = f >= 1 ? 'none' : `translate(${dx}px,${dy}px) rotate(${rot}deg) scale(${sc})`;
        }
        it.sel.style.opacity = f > 0 && lv < 0.5 ? 1 : 0;
        it.el.style.zIndex = f > 0 && f < 1 ? 30 : '';
        // cursor: rides on the piece, then leaves
        let cx, cy;
        if (lv <= 0) { cx = px + gx; cy = py + gy; } else { cx = it.fx + gx + (it.ex - it.fx - gx) * lv; cy = it.fy + gy + (it.ey - it.fy - gy) * lv; }
        const vis = (f > 0 || p > t0 - 0.03) && lv < 1;
        it.cur.style.opacity = vis ? (f <= 0 ? 0.9 : 1) * (1 - lv) : 0;
        if (f <= 0) { cx = it.sx + gx; cy = it.sy + gy; }
        it.cur.style.transform = `translate(${cx}px,${cy}px)`;
        if (f >= 1) { placed++; lastLabel = it.label; lastName = it.name; }
      });
      S.log.textContent = placed === 0 ? `20 makers online · scroll to build` : placed < N ? `${lastName} placed ${lastLabel} · ${placed}/${N}` : `Built by 20 makers · ${N}/${N} pieces`;
      S.log.style.opacity = p > 0.98 ? 0.6 : 1;
    });
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
})();
"""

PAGE = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>EMBER — Hand-poured soy candles</title>
<meta name="description" content="Hand-poured soy candles. Small batches, clean burn.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,700;0,9..144,900;1,9..144,700&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<nav>
  <a class="logo" href="#">EMBER</a>
  <div class="links"><a href="#studio">Studio</a><a href="#shop">Shop</a><a href="#story">Story</a><a class="btn" href="#shop">Shop candles</a></div>
</nav>
{HERO_HTML}
{INTRO}
{shop_scene('shop', 'The everyday collection', 'Four scents. <em>One flame.</em>', 'Our bestsellers, each one carried in and set down by hand.', CANDLES_1)}
{shop_scene('evening', 'The evening collection', 'For after <em>dark.</em>', 'Deeper, smokier, poured in small runs of forty.', CANDLES_2)}
{STORY}
{MADE}
{FOOT}
<script>
{HERO_JS}
{JS_SCENES}
</script>
</body>
</html>
"""
open('index.html', 'w').write(PAGE)
print('written', len(PAGE))
