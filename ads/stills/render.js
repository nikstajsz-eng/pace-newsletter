// Renders PACE still ads to PNG. Run: node ads/stills/render.js
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const DIR = __dirname;
const photo = (n) => 'file://' + path.join(DIR, 'photos', n + '.jpg');

const SIZES = { feed: [1080, 1350], story: [1080, 1920] };

// pos: object-position per size. hl: headline (use <em> for orange accent).
const ADS = [
  {
    id: '01-off-the-apps', img: 'table-b', pos: { feed: '50% 50%', story: '52% 50%' },
    tag: 'rooftop dinner · venice',
    hl: 'the app that gets you <em>off the apps.</em>',
    sub: 'runs, rooftop dinners, beach yoga, coffee. see what\'s on near you and who\'s going.',
    cta: 'See what\'s on this week',
  },
  {
    id: '02-an-hour-ago', img: 'convo', pos: { feed: '36% 50%', story: '62% 50%' },
    tag: 'rooftop social · venice',
    hl: 'an hour ago, you didn\'t know <em>anyone&nbsp;here.</em>',
    sub: 'see who\'s going before you show up. message them first. leave with a crew.',
    cta: 'See who\'s going',
  },
  {
    id: '03-pov', img: 'pov', layout: 'top-light', pos: { feed: '50% 27%', story: '50% 0%' },
    hl: 'pov: you tapped <em>RSVP</em> on tuesday.',
    sub: 'rooftop dinner, venice. one tap on PACE.',
    cta: 'Find your next table',
  },
  {
    id: '04-wrong-app', img: 'balcony', pos: { feed: '65% 20%', story: '68% 30%' },
    hl: 'no plans tonight? you\'re on <em>the&nbsp;wrong&nbsp;app.</em>',
    sub: 'PACE shows you what\'s happening near you tonight, and who\'s going.',
    cta: 'See what\'s on tonight',
  },
  {
    id: '05-second-calendar', img: 'table-a', layout: 'top-light', pos: { feed: '55% 50%', story: '55% 50%' },
    hl: 'venice has a <em>second calendar.</em>',
    sub: 'rooftop dinners. sunset sets. run clubs. beach yoga. most people never see it.',
    cta: 'It\'s on PACE',
  },
  {
    id: '06-host', img: 'table-a', layout: 'top-light', pos: { feed: '20% 50%', story: '30% 50%' },
    tag: 'for hosts',
    hl: 'you set the table. <em>we fill the seats.</em>',
    sub: 'dinners, runs, classes, sunset sets. post it in seconds. people nearby see it on the map and RSVP in one tap.',
    cta: 'Host an event',
  },
  {
    id: '07-same-saturday', layout: 'split', imgs: ['balcony', 'table-b'],
    posSplit: { feed: ['60% 22%', '50% 55%'], story: ['62% 25%', '50% 55%'] },
    labels: ['10:00am · coffee', '7:30pm · rooftop dinner'],
    hl: 'same saturday. <em>more of it.</em>',
    cta: 'Plan your saturday',
  },
];

const css = (w, h, story) => `
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:${w}px;height:${h}px;overflow:hidden;background:#16161A}
body{font-family:'Inter',sans-serif;color:#fff;position:relative;-webkit-font-smoothing:antialiased}
.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.shade{position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,10,12,.45) 0%,rgba(10,10,12,0) 22%,rgba(10,10,12,0) 40%,rgba(10,10,12,.78) 68%,rgba(10,10,12,.94) 100%)}
.top{position:absolute;left:64px;right:64px;top:${story ? 210 : 60}px;display:flex;justify-content:space-between;align-items:center}
.logo{font-family:'Inter Display','Inter',sans-serif;font-weight:800;font-size:46px;letter-spacing:-1.5px}
.logo i{font-style:normal;color:#FF5A1F}
.chip{font-weight:700;font-size:22px;letter-spacing:2px;text-transform:uppercase;background:rgba(22,22,26,.5);backdrop-filter:blur(10px);padding:12px 22px;border-radius:999px}
.block{position:absolute;left:64px;right:64px;bottom:${story ? 300 : 72}px}
.tag{font-weight:700;font-size:24px;letter-spacing:3px;text-transform:uppercase;color:#FF5A1F;margin-bottom:22px}
h1{font-family:'Inter Display','Inter',sans-serif;font-weight:800;font-size:${story ? 108 : 98}px;line-height:.98;letter-spacing:-4px}
h1 em{font-style:normal;color:#FF5A1F}
.sub{font-weight:500;font-size:32px;line-height:1.35;color:rgba(255,255,255,.86);margin-top:28px;max-width:900px}
.cta{display:inline-flex;align-items:center;gap:14px;margin-top:40px;background:#FF5A1F;color:#fff;font-weight:700;font-size:32px;padding:26px 44px;border-radius:999px}
.cta b{font-weight:700;font-size:34px}
/* top-light: text on bright sky */
.tl .shade{background:linear-gradient(180deg,rgba(248,244,238,.92) 0%,rgba(248,244,238,.75) 30%,rgba(248,244,238,0) 52%,rgba(10,10,12,0) 75%,rgba(10,10,12,.3) 100%)}
.tl .tag{color:#E04A12}
.tl .logo,.tl h1,.tl .sub{color:#16161A}
.tl .sub{color:rgba(22,22,26,.78)}
.tl .block{top:${story ? 330 : 170}px;bottom:auto}
/* split */
.half{position:absolute;left:0;right:0;height:50%;overflow:hidden}
.half img{width:100%;height:100%;object-fit:cover}
.h1{top:0}.h2{bottom:0}
.lab{position:absolute;left:64px;font-weight:700;font-size:26px;letter-spacing:2px;text-transform:uppercase;background:rgba(22,22,26,.72);backdrop-filter:blur(8px);padding:14px 24px;border-radius:999px}
.h1 .lab{bottom:36px}.h2 .lab{top:36px}
.split .shade{background:linear-gradient(180deg,rgba(10,10,12,.4) 0%,rgba(10,10,12,0) 18%,rgba(10,10,12,0) 60%,rgba(10,10,12,.85) 88%,rgba(10,10,12,.95) 100%)}
.split .h2 .lab{top:36px}
`;

function html(ad, size) {
  const [w, h] = SIZES[size];
  const story = size === 'story';
  const top = `<div class="top"><div class="logo">PACE<i>.</i></div><div class="chip">venice · santa monica</div></div>`;
  const cta = `<div class="cta">${ad.cta} <b>&rarr;</b></div>`;
  let body;
  if (ad.layout === 'split') {
    const p = ad.posSplit[size];
    body = `<div class="split">
      <div class="half h1"><img src="${photo(ad.imgs[0])}" style="object-position:${p[0]}"><div class="lab">${ad.labels[0]}</div></div>
      <div class="half h2"><img src="${photo(ad.imgs[1])}" style="object-position:${p[1]}"><div class="lab">${ad.labels[1]}</div></div>
      <div class="shade"></div>${top}
      <div class="block"><h1>${ad.hl}</h1>${cta}</div></div>`;
  } else {
    body = `<div class="${ad.layout === 'top-light' ? 'tl' : ''}">
      <img class="bg" src="${photo(ad.img)}" style="object-position:${ad.pos[size]}">
      <div class="shade"></div>${top}
      <div class="block">${ad.tag ? `<div class="tag">${ad.tag}</div>` : ''}<h1>${ad.hl}</h1>
      ${ad.sub ? `<div class="sub">${ad.sub}</div>` : ''}${cta}</div></div>`;
  }
  return `<!doctype html><html><head><meta charset="utf-8"><style>${css(w, h, story)}</style></head><body>${body}</body></html>`;
}

(async () => {
  const browser = await chromium.launch();
  const out = path.join(DIR, 'out');
  fs.mkdirSync(out, { recursive: true });
  for (const size of Object.keys(SIZES)) {
    const [w, h] = SIZES[size];
    const page = await browser.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    for (const ad of ADS) {
      const tmp = path.join(DIR, '.tmp.html');
      fs.writeFileSync(tmp, html(ad, size));
      await page.goto('file://' + tmp, { waitUntil: 'load' });
      await page.evaluate(() => document.fonts.ready);
      await page.screenshot({ path: path.join(out, `${ad.id}-${size}.png`) });
    }
    await page.close();
  }
  fs.unlinkSync(path.join(DIR, '.tmp.html'));
  await browser.close();
  console.log('done');
})();
