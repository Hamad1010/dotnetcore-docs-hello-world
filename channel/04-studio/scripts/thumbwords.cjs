// The five thumbnails of an episode: the artwork, and our 2–4 Arabic words on it in the channel's font.
//   node scripts/thumbwords.cjs EP002-short          → ../03-episodes/EP002-short/out/thumbnails/1.jpg … 5.jpg (1920×1080, under YouTube's 2 MB)
// It reads thumbnails/thumbnails.json beside the artworks (thumbnails/art-1.jpg …, no words, no faces, no logos):
//   [{ "art": "art-1.jpg", "lines": ["شقّوا", "*كرتها*"], "x": 470, "y": 400, "size": 230, "rot": -2, "shade": "left" }, …]
//   *word* = the highlighted word · x, y = the middle of the words · shade = a soft dark side under them ("left", "right", "top", "bottom")
// The picture generator is never asked for letters: it gets Arabic wrong, and the words can change without a new picture.
const fs = require('fs'), path = require('path');
const { chromium } = require('playwright');
const ep = process.argv[2], only = process.argv.slice(3).map(Number);
const dir = path.resolve(__dirname, '../../03-episodes', ep, 'thumbnails'), out = path.resolve(dir, '../out/thumbnails');
const b64 = (f) => fs.readFileSync(f).toString('base64');
const fontDir = path.resolve(__dirname, '../node_modules/@fontsource/marhey/files');
const face = (set) => `@font-face{font-family:M;font-weight:700;src:url(data:font/woff2;base64,${b64(path.join(fontDir, `marhey-${set}-700-normal.woff2`))})${set === 'arabic' ? ';unicode-range:U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF' : ''}}`;
const SHADE = { left: 'to right', right: 'to left', top: 'to bottom', bottom: 'to top' };
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');

(async () => {
  const list = JSON.parse(fs.readFileSync(path.join(dir, 'thumbnails.json'), 'utf8'));
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  for (const [i, t] of list.entries()) {
    if (only.length && !only.includes(i + 1)) continue;
    const words = t.lines.map((l) => `<div>${esc(l).replace(/\*([^*]+)\*/g, '<b>$1</b>')}</div>`).join('');
    await page.setContent(`<style>${face('arabic')}${face('latin')}
      body{margin:0;width:1920px;height:1080px;overflow:hidden;position:relative}
      img{position:absolute;inset:0;width:1920px;height:1080px;object-fit:cover}
      .s{position:absolute;inset:0;background:linear-gradient(${SHADE[t.shade] || 'to right'},rgba(18,16,30,${t.dark ?? 0.62}),rgba(18,16,30,0) 62%)}
      .w{position:absolute;left:${t.x}px;top:${t.y}px;transform:translate(-50%,-50%) rotate(${t.rot ?? -2}deg);direction:rtl;text-align:center;white-space:nowrap;
         font:700 ${t.size}px/1.22 M;color:#fffaf0;-webkit-text-stroke:${Math.round(t.size * 0.13)}px #17142a;paint-order:stroke fill;filter:drop-shadow(0 ${Math.round(t.size * 0.04)}px ${Math.round(t.size * 0.06)}px rgba(0,0,0,.45))}
      b{font-weight:700;color:#ffd23f}</style>
      <img src="data:image/jpeg;base64,${b64(path.join(dir, t.art))}">${t.shade ? '<div class="s"></div>' : ''}<div class="w">${words}</div>`);
    await page.evaluate(() => document.fonts.ready);
    const box = await page.locator('.w').boundingBox();
    const f = path.join(out, `${i + 1}.jpg`);
    await page.screenshot({ path: f, type: 'jpeg', quality: 90 });
    const bad = box.x < 40 || box.y < 20 || box.x + box.width > 1880 || box.y + box.height > 1060;
    console.log(`${ep} ${i + 1}: «${t.lines.join(' ').replace(/\*/g, '')}» ${Math.round(box.x)}–${Math.round(box.x + box.width)} × ${Math.round(box.y)}–${Math.round(box.y + box.height)}, ${Math.round(fs.statSync(f).size / 1024)} KB${bad ? '  ✗ too close to the edge' : ''}`);
  }
  await browser.close();
})();
