// Text on top of text, text cut by its card, text off the screen: found by measuring, not by eye.
//
//   npm run layout -- EP005                    every half second of the episode
//   npm run layout -- EP005 --from=400 --until=420 --step=5    a window, every 5 frames
//   npm run layout -- EP005 --step=5 --save=/tmp/before.json      where every text sits now; after a fix, the same with
//   npm run layout -- EP005 --step=5 --changed=/tmp/before.json   --changed prints the seconds that look different: only
//                                                                 those need rendering again
//
// It opens the real composition in the browser (no picture is rendered, so 13 minutes take about one), moves through it
// and measures every piece of text that can be read (opacity over 60%). Written on 28 Dec 2026: EP005's approved render
// had three cards whose value sat on its label, and a check of 12 frames by eye had missed them.
import fs from 'fs';
import http from 'http';
import path from 'path';
import {createRequire} from 'module';
import {fileURLToPath} from 'url';
import {bundle} from '@remotion/bundler';
import {drawPages} from './storyboard.mjs';
import {selectComposition} from '@remotion/renderer';

const studio = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const episodes = path.resolve(studio, '../03-episodes');
const args = process.argv.slice(2);
const episodeId = args.find((a) => !a.startsWith('--')) || 'EP005';
const option = (name) => args.find((a) => a.startsWith(`--${name}=`))?.split('=')[1];
const num = (name, fallback) => Number(option(name) ?? fallback);
const browserExecutable = process.env.REMOTION_BROWSER || null;

// Playwright drives the browser: this project's own copy if it has one, else the one installed on the machine
const load = () => {
  for (const from of [studio + '/', '/opt/node22/lib/node_modules/', '/usr/lib/node_modules/', '/usr/local/lib/node_modules/']) {
    try {
      return createRequire(from)('playwright');
    } catch {}
  }
  console.error('Playwright is not installed: npm install --no-save playwright');
  process.exit(1);
};
const {chromium} = load();

const TYPES = {html: 'text/html', js: 'text/javascript', css: 'text/css', json: 'application/json', svg: 'image/svg+xml', png: 'image/png', jpg: 'image/jpeg', woff2: 'font/woff2', woff: 'font/woff', mp3: 'audio/mpeg', wav: 'audio/wav'};
const serve = (root) =>
  new Promise((done) => {
    const server = http.createServer((req, res) => {
      const file = path.join(root, decodeURIComponent(new URL(req.url, 'http://x').pathname));
      const target = fs.existsSync(file) && fs.statSync(file).isFile() ? file : path.join(root, 'index.html');
      res.writeHead(200, {'content-type': TYPES[path.extname(target).slice(1)] || 'application/octet-stream', 'access-control-allow-origin': '*'});
      fs.createReadStream(target).pipe(res);
    });
    server.listen(0, '127.0.0.1', () => done(server));
  });

// after a reset the voice is gone but its timing is in sync/: lend it to audio/ for this run (as `render --captions` does)
const audioTimings = path.join(episodes, episodeId, 'audio', 'timings.json');
const syncTimings = path.join(episodes, episodeId, 'sync', 'timings.json');
if (!fs.existsSync(audioTimings) && fs.existsSync(syncTimings)) {
  fs.mkdirSync(path.dirname(audioTimings), {recursive: true});
  fs.copyFileSync(syncTimings, audioTimings);
  process.on('exit', () => fs.rmSync(audioTimings, {force: true}));
}
drawPages(episodes, episodeId);
const bundled = await bundle({entryPoint: path.join(studio, 'src/index.ts'), publicDir: episodes, symlinkPublicDir: true});
process.on('exit', () => fs.rmSync(bundled, {recursive: true, force: true}));
// captions are drawn on the picture only while an episode has no voice: the finished video doesn't show them
const inputProps = {episodeId, showCaptions: false};
const comp = await selectComposition({serveUrl: bundled, id: 'Episode', inputProps, browserExecutable});
const server = await serve(bundled);
const url = `http://127.0.0.1:${server.address().port}/index.html`;

const step = num('step', Math.round(comp.fps / 2));
const first = Math.round(num('from', 0) * comp.fps);
const last = Math.min(comp.durationInFrames - 1, Math.round(num('until', 1e9) * comp.fps));
const frames = [];
for (let f = first; f <= last; f += step) frames.push(f);

// Runs in the page: what is wrong in the frame on screen now?
const probe = ({width, height}) => {
  const all = [];
  const seen = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  while (seen.nextNode()) {
    const node = seen.currentNode;
    const text = node.textContent.replace(/\s+/g, ' ').trim();
    if (!text || !node.parentElement || /^(STYLE|SCRIPT|TITLE)$/i.test(node.parentElement.tagName)) continue;
    let opacity = 1;
    let clip = null;
    for (let el = node.parentElement; el; el = el.parentElement) {
      const s = getComputedStyle(el);
      if (s.display === 'none' || s.visibility === 'hidden') opacity = 0;
      opacity *= parseFloat(s.opacity);
      if (!clip && el !== document.body && el !== document.documentElement && (s.clipPath !== 'none' || s.overflow === 'hidden')) clip = el;
    }
    if (opacity < 0.01) continue;
    const range = document.createRange();
    range.selectNodeContents(node);
    const lines = [...range.getClientRects()].filter((r) => r.width > 3 && r.height > 3);
    if (!lines.length) continue;
    // on a sketchbook page the camera moves on, so older words may leave the screen; a word must be whole while it is new
    const page = node.parentElement.closest('[data-sketch]');
    all.push({text, lines, opacity, old: page && page.dataset.sketch === 'old', clip: clip && clip.getBoundingClientRect(), parent: node.parentElement});
  }
  const texts = all.filter((t) => t.opacity >= 0.6); // the ones a viewer reads; a fading one only counts as a change
  const found = [];
  const box = (r) => ({l: r.left, r: r.right, t: r.top, b: r.bottom});
  const name = (el) => el.textContent.replace(/\s+/g, ' ').trim() || el.dataset.moment;
  const cards = [...document.querySelectorAll('[data-moment]')].filter((el) => parseFloat(getComputedStyle(el).opacity) >= 0.95);
  // a row of papers is as wide as its papers, not as the box that holds them (wider once the row has wrapped)
  const room = (el) => {
    const inner = el.dataset.moment === 'chips' ? [...el.querySelectorAll('div')].filter((d) => getComputedStyle(d).whiteSpace === 'nowrap') : [];
    const rects = (inner.length ? inner : [el]).map((d) => box(d.getBoundingClientRect()));
    return {l: Math.min(...rects.map((r) => r.l)), r: Math.max(...rects.map((r) => r.r)), t: Math.min(...rects.map((r) => r.t)), b: Math.max(...rects.map((r) => r.b))};
  };
  for (const [i, a] of cards.entries()) {
    const p = room(a);
    if (p.l < 16 || p.r > width - 16) found.push(['paper', name(a), '', Math.round(Math.max(16 - p.l, p.r - (width - 16)))]);
    for (const b of cards.slice(i + 1)) {
      const q = room(b);
      const w = Math.min(p.r, q.r) - Math.max(p.l, q.l);
      const h = Math.min(p.b, q.b) - Math.max(p.t, q.t);
      if (w > 12 && h > 12 && !a.dataset.over && !b.dataset.over) found.push(['covers', name(b), name(a), Math.round(Math.min(w, h))]);
    }
  }
  for (const [i, a] of texts.entries()) {
    for (const la of a.lines) {
      const p = box(la);
      if (!a.old && (p.l < 10 || p.r > width - 10 || p.t < 4 || p.b > height - 4)) {
        const off = Math.round(Math.max(10 - p.l, p.r - (width - 10), 4 - p.t, p.b - (height - 4)));
        if (p.r > 0 && p.l < width && p.b > 0 && p.t < height) found.push(['edge', a.text, '', off]);
      }
      // a card wider than the screen's own frame is not a card: only clips smaller than the screen count
      if (a.clip && a.clip.width < width - 20 && (p.l < a.clip.left - 3 || p.r > a.clip.right + 3)) {
        found.push(['cut', a.text, '', Math.round(Math.max(a.clip.left - p.l, p.r - a.clip.right))]);
      }
      for (const b of texts.slice(i + 1)) {
        if (a.parent === b.parent || a.parent.contains(b.parent) || b.parent.contains(a.parent)) continue;
        for (const lb of b.lines) {
          const q = box(lb);
          const w = Math.min(p.r, q.r) - Math.max(p.l, q.l);
          const h = Math.min(p.b, q.b) - Math.max(p.t, q.t);
          // a line box is taller than its letters: count an overlap over 40% of the smaller line's height
          if (w > 8 && h > 0.4 * Math.min(la.height, lb.height)) found.push(['overlap', a.text, b.text, Math.round(w)]);
        }
      }
    }
  }
  const at = (r) => [r.left, r.top, r.width, r.height].map(Math.round).join(',');
  const places = all.map((t) => `${t.text}@${t.lines.map(at).join(';')}~${Math.round(t.opacity * 50)}`).join('|');
  return {found, places};
};

const executablePath = browserExecutable || undefined;
const browser = await chromium.launch({executablePath, args: ['--no-sandbox', '--mute-audio', '--autoplay-policy=no-user-gesture-required']});
const started = Date.now();
const results = [];
const places = {};
const workers = Math.min(4, Math.max(1, Math.ceil(frames.length / 40)));
await Promise.all(
  Array.from({length: workers}, async (_, w) => {
    const mine = frames.filter((_f, i) => Math.floor((i * workers) / frames.length) === w);
    const page = await browser.newPage({viewport: {width: comp.width, height: comp.height}});
    await page.addInitScript(
      ({props, frame}) => {
        Object.assign(window, {
          remotion_puppeteerTimeout: 60000, remotion_isMainTab: true, remotion_mediaCacheSizeInBytes: null, remotion_initialMemoryAvailable: 2e9,
          remotion_sampleRate: 48000, remotion_inputProps: props, remotion_initialFrame: frame, remotion_attempt: 1, remotion_proxyPort: 1,
          remotion_audioEnabled: false, remotion_videoEnabled: true, remotion_logLevel: 'error', remotion_envVariables: '{}',
          remotion_broadcastChannel: new BroadcastChannel('remotion-video-frame-extraction'),
        });
        window.process = {env: {NODE_ENV: 'production'}};
      },
      {props: JSON.stringify(inputProps), frame: mine[0]},
    );
    await page.goto(url);
    // paint costs time and changes no measure: no filters, no pictures
    await page.addStyleTag({content: '*{filter:none!important;background-image:none!important;mask-image:none!important;box-shadow:none!important}'});
    await page.waitForFunction(() => typeof window.remotion_setBundleMode === 'function');
    await page.evaluate(
      (c) =>
        window.remotion_setBundleMode({
          type: 'composition', compositionName: c.id, serializedResolvedPropsWithSchema: JSON.stringify(c.props), compositionDurationInFrames: c.durationInFrames,
          compositionFps: c.fps, compositionHeight: c.height, compositionWidth: c.width, compositionDefaultCodec: null, compositionDefaultOutName: null,
          compositionDefaultVideoImageFormat: null, compositionDefaultPixelFormat: null, compositionDefaultProResProfile: null, compositionDefaultSampleRate: null,
        }),
      comp,
    );
    const ready = () => page.waitForFunction(() => window.remotion_renderReady === true || window.remotion_cancelledError !== undefined, null, {timeout: 90000, polling: 15});
    await ready();
    for (const f of mine) {
      await page.evaluate(([frame, id]) => window.remotion_setFrame(frame, id, 1), [f, comp.id]);
      await ready();
      const error = await page.evaluate(() => window.remotion_cancelledError);
      if (error) throw new Error(`frame ${f}: ${error}`);
      const seen = await page.evaluate(probe, {width: comp.width, height: comp.height});
      places[f] = seen.places;
      for (const [kind, a, b, px] of seen.found) results.push({f, kind, a, b, px});
    }
  }),
);
await browser.close();
server.close();

// one line per problem, with the time it is on screen
const groups = new Map();
for (const r of results.sort((x, y) => x.f - y.f)) {
  const key = [r.kind, r.a, r.b].join('|');
  const g = groups.get(key);
  if (g && r.f - g.to <= step * 2) Object.assign(g, {to: r.f, px: Math.max(g.px, r.px), n: g.n + 1});
  else groups.set(g ? `${key}|${r.f}` : key, {...r, from: r.f, to: r.f, n: 1});
}
const clock = (f) => `${Math.floor(f / comp.fps / 60)}:${(f / comp.fps - 60 * Math.floor(f / comp.fps / 60)).toFixed(1).padStart(4, '0')}`;
if (option('save')) fs.writeFileSync(option('save'), JSON.stringify(places));
if (option('changed')) {
  const before = JSON.parse(fs.readFileSync(option('changed'), 'utf8'));
  const windows = [];
  for (const f of frames.filter((n) => before[n] !== undefined && before[n] !== places[n])) {
    const w = windows[windows.length - 1];
    if (w && f - w[1] <= comp.fps) w[1] = f;
    else windows.push([f, f]);
  }
  // a change can start or end between two samples: render from one step before to one step after
  for (const [a, b] of windows) console.log(`changed ${clock(a)}–${clock(b)}  frames ${Math.max(0, a - step)}-${Math.min(comp.durationInFrames - 1, b + step)}`);
  console.log(`${windows.length} window(s) changed`);
}
const WORDS = {edge: 'at the edge of the screen', cut: 'cut by its card', overlap: 'on top of', paper: '(its card) touches the edge of the screen', covers: '(its card) covers'};
// under 0.7 s it is one thing sliding past another, not something a viewer reads
const all = [...groups.values()].sort((x, y) => x.from - y.from);
const list = all.filter((g) => (g.to - g.from + step) / comp.fps >= 0.7);
for (const g of list) console.log(`${clock(g.from)}–${clock(g.to)}  «${g.a.slice(0, 60)}» ${WORDS[g.kind]}${g.b ? ` «${g.b.slice(0, 60)}»` : ''} (${g.px} px)`);
console.log(`${list.length ? `✗ ${list.length} problem(s)` : '✓ no text overlaps, is cut or leaves the screen'} in ${frames.length} frames of ${episodeId}${all.length > list.length ? `, ${all.length - list.length} passing in a transition` : ''} (${Math.round((Date.now() - started) / 1000)}s)`);
process.exit(list.length ? 1 : 0);
