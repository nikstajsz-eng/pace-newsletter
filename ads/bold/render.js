// PACE bold-type still ads with a detail block. Run: node ads/bold/render.js
// Full-bleed photo, two huge lowercase lines in one pastel, then a short detail block + CTA.
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const DIR = __dirname;
const PHOTOS = path.join(DIR, '..', 'stills', 'photos');
const SIZES = { feed: [1080, 1350], story: [1080, 1920] };

const C = { blue: '#BFE4FF', cream: '#FFF1DC', pink: '#FFD3DD', white: '#FFFFFF' };

// y: vertical center of [top, bottom] headline line, % of height.
const ADS = [
  { id: '01-get-off-the-apps', img: 'table-b', color: C.blue,
    lines: ['get off', 'the apps'], pos: { feed: '50% 50%', story: '52% 50%' },
    y: { feed: [20, 56], story: [22, 56] },
    kicker: 'rooftop dinner · venice',
    detail: 'Runs, rooftop dinners, beach yoga and coffee meetups across Venice + Santa Monica. See who\'s going. RSVP in one tap.',
    cta: 'See what\'s on this week' },
  { id: '02-show-up', img: 'convo', color: C.cream,
    lines: ['show', 'up'], pos: { feed: '36% 50%', story: '62% 50%' },
    y: { feed: [20, 52], story: [22, 52] },
    kicker: 'rooftop social · venice',
    detail: 'See who\'s going before you get there and message them first. Nobody walks in a stranger.',
    cta: 'See who\'s going' },
  { id: '03-less-scroll', img: 'pov', color: C.white,
    lines: ['less scroll', 'more table'], pos: { feed: '50% 27%', story: '50% 0%' },
    y: { feed: [13, 58], story: [15, 56] },
    kicker: 'rooftop dinner · venice',
    detail: 'One tap to RSVP. One long table of people who live ten minutes from you.',
    cta: 'Find your next table' },
  { id: '04-say-yes', img: 'balcony', color: C.pink,
    lines: ['say', 'yes'], pos: { feed: '65% 20%', story: '68% 30%' },
    y: { feed: [30, 56], story: [32, 54] },
    kicker: 'this week on PACE',
    detail: 'Coffee & Chill in Venice. Sunset Sounds at HUME. Beach yoga on Ocean Front Walk. The next one is near you.',
    cta: 'See what\'s on' },
  { id: '05-be-in-the-room', img: 'table-a', color: C.cream,
    lines: ['be in', 'the room'], pos: { feed: '55% 50%', story: '55% 50%' },
    y: { feed: [18, 58], story: [20, 56] },
    kicker: 'venice · santa monica',
    detail: 'Venice has a second calendar: rooftop dinners, Mobbin Wednesdays, sunset sets at HUME. It\'s all on PACE.',
    cta: 'Get on the list' },
  { id: '06-plans-not-goals', img: 'table-a', color: C.blue,
    lines: ['plans,', 'not goals'], pos: { feed: '20% 50%', story: '30% 50%' },
    y: { feed: [18, 58], story: [20, 56] },
    kicker: 'set a date, not a resolution',
    detail: 'Pick one event this week. We\'ll show you who else is going, so Saturday actually happens.',
    cta: 'Pick your first event' },
  { id: '07-go-tonight', img: 'convo', color: C.pink,
    lines: ['go', 'tonight'], pos: { feed: '80% 50%', story: '70% 50%' },
    y: { feed: [14, 54], story: [19, 54] },
    kicker: 'happening near you',
    detail: 'Something\'s on near you tonight. Open the map, tap RSVP, go. Venice + Santa Monica.',
    cta: 'See tonight\'s events' },

  // ---- round 2: new messages ----
  { id: '08-go-alone', img: 'convo', color: C.cream,
    lines: ['go alone', 'leave with friends'], pos: { feed: '36% 50%', story: '62% 50%' },
    y: { feed: [18, 56], story: [20, 56] },
    kicker: 'rooftop social · venice',
    detail: 'See who\'s going before you get there, say hi first, and walk out with people you\'ll see next week.',
    cta: 'See who\'s going' },
  { id: '09-not-on-your-feed', img: 'table-b', color: C.blue,
    lines: ['it\'s not on', 'your feed'], pos: { feed: '50% 50%', story: '52% 50%' },
    y: { feed: [18, 56], story: [20, 56] },
    kicker: 'venice · santa monica',
    detail: 'Rooftop dinners, sunset sets at HUME, Mobbin Wednesdays. The good stuff isn\'t posted. It\'s on PACE.',
    cta: 'See what you\'re missing' },
  { id: '10-fewer-swipes', img: 'pov', color: C.white,
    lines: ['fewer swipes', 'more sunsets'], pos: { feed: '50% 27%', story: '50% 0%' },
    y: { feed: [13, 58], story: [15, 56] },
    kicker: 'rooftop dinner · venice',
    detail: 'Meet people the old way: same table, same sunset, same city. One tap to RSVP.',
    cta: 'Find your next table' },
  { id: '11-new-in-la', img: 'balcony', color: C.pink,
    lines: ['new in LA?', 'start here'], pos: { feed: '65% 20%', story: '68% 30%' },
    y: { feed: [50, 63], story: [46, 56] },
    kicker: 'venice · santa monica',
    detail: 'Runs, beach yoga, coffee meetups and rooftop dinners near you. Show up knowing at least one name.',
    cta: 'See what\'s near me' },
  { id: '12-group-chat', img: 'table-a', color: C.cream,
    lines: ['your group chat', 'won\'t plan it'], pos: { feed: '55% 50%', story: '55% 50%' },
    y: { feed: [18, 58], story: [20, 56] },
    kicker: 'this week on PACE',
    detail: 'Stop waiting on "we should hang soon." Something\'s on this week, and people are already going.',
    cta: 'Pick a plan' },
  { id: '13-skip-small-talk', img: 'convo', color: C.pink,
    lines: ['skip the', 'small talk'], pos: { feed: '80% 50%', story: '70% 50%' },
    y: { feed: [14, 54], story: [19, 54] },
    kicker: 'see who\'s going',
    detail: 'Check who RSVP\'d, message them before you show up, and walk in mid-conversation.',
    cta: 'See who\'s going' },
  { id: '14-saturday-sorted', img: 'table-a', color: C.blue,
    lines: ['saturday,', 'sorted'], pos: { feed: '20% 50%', story: '30% 50%' },
    y: { feed: [18, 58], story: [20, 56] },
    kicker: 'venice · santa monica',
    detail: 'Long run at 8:30. Beach yoga at 10:30. Rooftop dinner at sunset. Pick one or do all three.',
    cta: 'Plan your saturday' },
  { id: '15-one-tap', img: 'table-b', color: C.pink,
    lines: ['one tap', 'you\'re in'], pos: { feed: '50% 50%', story: '52% 50%' },
    y: { feed: [18, 56], story: [20, 56] },
    kicker: 'rooftop dinner · venice',
    detail: 'No DMs to strangers, no waitlist forms. Find it on the map, tap RSVP, show up.',
    cta: 'Open PACE' },
];

function html(ad, size) {
  const [w, h] = SIZES[size];
  const story = size === 'story';
  const img = 'file://' + path.join(PHOTOS, ad.img + '.jpg');
  const ys = ad.y[size];
  return `<!doctype html><html><head><meta charset="utf-8"><style>
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:${w}px;height:${h}px;overflow:hidden;background:#000}
body{font-family:'Inter',sans-serif;-webkit-font-smoothing:antialiased}
img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:${ad.pos[size]};filter:brightness(.86)}
.shade{position:absolute;left:0;right:0;bottom:0;height:${story ? 46 : 42}%;
  background:linear-gradient(180deg,rgba(0,0,0,0) 0%,rgba(0,0,0,.55) 45%,rgba(0,0,0,.82) 100%)}
.l{position:absolute;left:0;right:0;text-align:center;transform:translateY(-50%);
  font-family:'Inter Display','Inter',sans-serif;font-weight:700;color:${ad.color};
  letter-spacing:-0.045em;line-height:1;white-space:nowrap;
  text-shadow:0 2px 40px rgba(0,0,0,.28),0 1px 6px rgba(0,0,0,.12)}
.block{position:absolute;left:72px;right:72px;bottom:${story ? 250 : 64}px;color:#fff}
.kicker{font-weight:700;font-size:22px;letter-spacing:3px;text-transform:uppercase;color:${ad.color};margin-bottom:16px}
.detail{font-weight:500;font-size:${story ? 36 : 33}px;line-height:1.32;color:rgba(255,255,255,.94);max-width:900px}
.row{display:flex;align-items:center;justify-content:space-between;margin-top:34px}
.cta{background:${ad.color};color:#16161A;font-weight:700;font-size:30px;padding:22px 38px;border-radius:999px}
.brand{font-family:'Inter Display','Inter',sans-serif;font-weight:800;font-size:40px;letter-spacing:-1px;color:#fff}
</style></head><body>
<img src="${img}"><div class="shade"></div>
<div class="l" style="top:${ys[0]}%">${ad.lines[0]}</div>
<div class="l" style="top:${ys[1]}%">${ad.lines[1]}</div>
<div class="block">
  <div class="kicker">${ad.kicker}</div>
  <div class="detail">${ad.detail}</div>
  <div class="row"><div class="cta">${ad.cta} &rarr;</div><div class="brand">PACE.</div></div>
</div>
<script>
  // Same size for both lines; longer line fills 86% of width, capped so the detail block fits.
  const ls=[...document.querySelectorAll('.l')];
  ls.forEach(l=>l.style.fontSize='100px');
  const maxW=Math.max(...ls.map(l=>{const r=document.createRange();r.selectNodeContents(l);return r.getBoundingClientRect().width}));
  const fs=Math.min(100*${w}*0.86/maxW, ${story ? 360 : 300});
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
