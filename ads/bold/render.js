// PACE bold-type still ads. Run: node ads/bold/render.js
// Style: full-bleed photo, two huge lowercase lines, one flat pastel color, no UI.
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const DIR = __dirname;
const PHOTOS = path.join(DIR, '..', 'stills', 'photos');
const SIZES = { feed: [1080, 1350], story: [1080, 1916] };

const C = { blue: '#BFE4FF', cream: '#FFF1DC', pink: '#FFD3DD', white: '#FFFFFF' };

// lines: [top, bottom]. y: vertical center of each line as % of height, per size.
const ADS = [
  { id: '01-get-off-the-apps', img: 'table-b', color: C.blue,
    lines: ['get off', 'the apps'], pos: { feed: '50% 50%', story: '52% 50%' },
    y: { feed: [22, 80], story: [24, 72] } },
  { id: '02-show-up', img: 'convo', color: C.cream,
    lines: ['show', 'up'], pos: { feed: '36% 50%', story: '62% 50%' },
    y: { feed: [24, 78], story: [26, 70] } },
  { id: '03-less-scroll', img: 'pov', color: C.white,
    lines: ['less scroll', 'more table'], pos: { feed: '50% 27%', story: '50% 0%' },
    y: { feed: [14, 84], story: [16, 76] } },
  { id: '04-say-yes', img: 'balcony', color: C.pink,
    lines: ['say', 'yes'], pos: { feed: '65% 20%', story: '68% 30%' },
    y: { feed: [44, 80], story: [46, 72] } },
  { id: '05-be-in-the-room', img: 'table-a', color: C.cream,
    lines: ['be in', 'the room'], pos: { feed: '55% 50%', story: '55% 50%' },
    y: { feed: [20, 82], story: [22, 74] } },
  { id: '06-plans-not-goals', img: 'table-a', color: C.blue,
    lines: ['plans,', 'not goals'], pos: { feed: '20% 50%', story: '30% 50%' },
    y: { feed: [20, 82], story: [22, 74] } },
  { id: '07-go-tonight', img: 'convo', color: C.pink,
    lines: ['go', 'tonight'], pos: { feed: '80% 50%', story: '70% 50%' },
    y: { feed: [15, 80], story: [20, 72] } },
];

function html(ad, size) {
  const [w, h] = SIZES[size];
  const img = 'file://' + path.join(PHOTOS, ad.img + '.jpg');
  const ys = ad.y[size];
  return `<!doctype html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:${w}px;height:${h}px;overflow:hidden;background:#000}
img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:${ad.pos[size]};filter:brightness(.86)}
.l{position:absolute;left:0;right:0;text-align:center;transform:translateY(-50%);
  font-family:'Inter Display','Inter',sans-serif;font-weight:700;color:${ad.color};
  letter-spacing:-0.045em;line-height:1;white-space:nowrap;text-shadow:0 2px 40px rgba(0,0,0,.28),0 1px 6px rgba(0,0,0,.12)}
.brand{position:absolute;left:0;right:0;bottom:${size === 'story' ? 220 : 40}px;text-align:center;
  font-family:'Inter Display','Inter',sans-serif;font-weight:800;font-size:30px;letter-spacing:-0.5px;color:#fff;opacity:.85}
</style></head><body>
<img src="${img}">
<div class="l" style="top:${ys[0]}%">${ad.lines[0]}</div>
<div class="l" style="top:${ys[1]}%">${ad.lines[1]}</div>
<div class="brand">PACE.</div>
<script>
  // Same font size for both lines; the longer line fills 86% of the width (capped).
  const ls=[...document.querySelectorAll('.l')];
  ls.forEach(l=>l.style.fontSize='100px');
  const maxW=Math.max(...ls.map(l=>{const r=document.createRange();r.selectNodeContents(l);return r.getBoundingClientRect().width}));
  const fs=Math.min(100*${w}*0.86/maxW, ${size === 'story' ? 420 : 380});
  ls.forEach(l=>l.style.fontSize=fs+'px');
</script></body></html>`;
}

(async () => {
  const browser = await chromium.launch();
  const out = path.join(DIR, 'out');
  fs.mkdirSync(out, { recursive: true });
  const tmp = path.join(DIR, '.tmp.html');
  for (const size of Object.keys(SIZES)) {
    const [w, h] = SIZES[size];
    const page = await browser.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    for (const ad of ADS) {
      fs.writeFileSync(tmp, html(ad, size));
      await page.goto('file://' + tmp, { waitUntil: 'load' });
      await page.evaluate(() => document.fonts.ready);
      await page.screenshot({ path: path.join(out, `${ad.id}-${size}.png`) });
    }
    await page.close();
  }
  fs.unlinkSync(tmp);
  await browser.close();
  console.log('done');
})();
