// Renders an episode and everything needed to publish it, into 03-episodes/<EP>/out/:
//   <EP>.mp4            the video (1080p, or 720p with --preview), mastered to -14 LUFS
//   thumbnail.png/.jpg  only with --thumb or --thumb-only: the studio's own thumbnail (1280×720). Thumbnails are made
//                       from the publish kit's image prompts now (CLAUDE.md rule 13), so a render no longer makes one.
//   subtitles.ar.srt    Arabic captions to upload to YouTube (better SEO + accessibility)
//   chapters.txt        timestamps to paste into the description
//
//   node scripts/render.mjs EP001              full quality
//   node scripts/render.mjs EP001 --preview    fast 720p check
//   node scripts/render.mjs EP001 --thumb-only
//   node scripts/render.mjs EP005 --captions   only subtitles.ar.srt + chapters.txt (seconds; from audio/timings.json,
//                                              or sync/timings.json when the audio folder is gone)
//   node scripts/render.mjs EP001 --shorts     vertical Shorts listed in episode.json "shorts" → out/short-N.mp4
//   node scripts/render.mjs EP001 --short=2    only Short number 2
//   node scripts/render.mjs EP001 --audio      only the soundtrack → out/<EP>.wav (fast: to compare backgrounds);
//                                              with --from= and --until= only that window of it
//   node scripts/render.mjs EP003 --until=30   only the first 30 seconds (a new look's test, CLAUDE.md rule 9)
//                                              → out/<EP>-first30s.mp4
//   (an episode of drawn pages is rendered page by page into out/parts/, and a page that didn't change since the
//   last render is taken from there: after a fix, only its page is rendered again)
//   node scripts/render.mjs EP006 --pages=hook,door2   only the pictures of these pages, into out/parts/: the full render
//                                              then takes them from there
//   node scripts/render.mjs EP003 --from=461 --until=521   a window from second 461 to 521 → out/<EP>-461s-521s.mp4
//   node scripts/render.mjs EP003 --remaster   the sound again, mastered onto the picture of the existing out/<EP>.mp4
//                                              (after a change to the mix or the mastering; the picture isn't redrawn)
//   --background=<name>                        a file in _assets/music/ (no .mp3), or none: overrides channel.json
import crypto from 'node:crypto';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import {execFileSync, spawnSync} from 'node:child_process';
import {fileURLToPath} from 'node:url';
import {bundle} from '@remotion/bundler';
import {fileCaptions} from './captions.mjs';
import {drawPages} from './storyboard.mjs';
import {renderMedia, renderStill, selectComposition} from '@remotion/renderer';
import {toChapters, toSrt} from '../src/lib/plan.js';

const here = path.dirname(fileURLToPath(import.meta.url));
const studio = path.resolve(here, '..');
const episodes = path.resolve(studio, '../03-episodes');
const args = process.argv.slice(2);
const episodeId = args.find((a) => !a.startsWith('--')) || 'EP001';
const preview = args.includes('--preview');
const thumbOnly = args.includes('--thumb-only');
const withThumb = thumbOnly || args.includes('--thumb');
const captionsOnly = args.includes('--captions');
const shortArg = args.find((a) => a.startsWith('--short='));
const onlyShort = shortArg ? Number(shortArg.split('=')[1]) : null;
const shortsOnly = args.includes('--shorts') || onlyShort !== null;
const audioOnly = args.includes('--audio');
const remaster = args.includes('--remaster');
const bgArg = args.find((a) => a.startsWith('--background='));
const untilArg = args.find((a) => a.startsWith('--until='));
const untilSeconds = untilArg ? Number(untilArg.split('=')[1]) : null;
const fromArg = args.find((a) => a.startsWith('--from='));
const fromSeconds = fromArg ? Number(fromArg.split('=')[1]) : 0;
const pagesArg = args.find((a) => a.startsWith('--pages='));
const onlyPages = pagesArg ? pagesArg.split('=')[1].split(',') : null;
const outDir = path.join(episodes, episodeId, 'out');
fs.mkdirSync(outDir, {recursive: true});

const browserExecutable = process.env.REMOTION_BROWSER || null;
const inputProps = bgArg ? {episodeId, background: bgArg.split('=')[1]} : {episodeId};
// --captions after a reset of the session's machine: the voice (audio/, git-ignored) is gone, but sync/timings.json
// (committed by clean_recording.py) still has the timing plan; lend it to audio/ for this run only
const audioTimings = path.join(episodes, episodeId, 'audio', 'timings.json');
const syncTimings = path.join(episodes, episodeId, 'sync', 'timings.json');
if (captionsOnly && !fs.existsSync(audioTimings) && fs.existsSync(syncTimings)) {
  fs.mkdirSync(path.dirname(audioTimings), {recursive: true});
  fs.copyFileSync(syncTimings, audioTimings);
  process.on('exit', () => fs.rmSync(audioTimings, {force: true}));
  console.log('timings from sync/timings.json');
}
console.log('Bundling…');
drawPages(episodes, episodeId);
const serveUrl = await bundle({entryPoint: path.join(studio, 'src/index.ts'), publicDir: episodes, symlinkPublicDir: true});
// the bundle links 03-episodes instead of copying it (a copy was 1–2 GB, and a crash left it in /tmp): delete the
// small rest however the script ends (removing the bundle removes the link, never the episodes)
process.on('exit', () => fs.rmSync(serveUrl, {recursive: true, force: true}));

// Thumbnail: only when asked for (rule 13: thumbnails come from the publish kit's image prompts)
if (withThumb) {
  const thumb = await selectComposition({serveUrl, id: 'Thumbnail', inputProps, browserExecutable});
  const thumbPng = path.join(outDir, 'thumbnail.png');
  await renderStill({composition: thumb, serveUrl, output: thumbPng, inputProps, browserExecutable});
  try {
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-i', thumbPng, '-q:v', '3', path.join(outDir, 'thumbnail.jpg')]);
  } catch {
    execFileSync('npx', ['remotion', 'ffmpeg', '-y', '-loglevel', 'error', '-i', thumbPng, '-q:v', '3', path.join(outDir, 'thumbnail.jpg')], {cwd: studio});
  }
  console.log('✓ thumbnail');
  if (thumbOnly) process.exit(0);
}

// ffmpeg from the system, else the one that ships with Remotion.
const ffmpeg = (args) => {
  const sys = spawnSync('ffmpeg', args, {encoding: 'utf8'});
  if (!sys.error) return sys;
  return spawnSync('npx', ['remotion', 'ffmpeg', ...args], {encoding: 'utf8', cwd: studio});
};

// Integrated loudness (and true peak) of a file's sound; framelog=quiet keeps ffmpeg's output short for long videos.
const loudness = (file, options = '') => {
  const out = ffmpeg(['-hide_banner', '-nostats', '-i', file, '-vn', '-af', `ebur128=framelog=quiet${options}`, '-f', 'null', '-']).stderr || '';
  const s = out.slice(out.lastIndexOf('Summary:'));
  return {i: s.match(/I:\s+(-?[\d.]+) LUFS/)?.[1], tp: s.match(/Peak:\s+(-?[\d.]+)/)?.[1]};
};

// Final loudness: YouTube plays everything at about -14 LUFS and never turns a quiet video up, so the finished mix is
// brought to -14 LUFS under a limiter at -2 dBFS, and encoded once to AAC at 256k (at 192k one sharp click in EP002 came
// out 3 dB over the limiter). YouTube wants true peaks under -1 dB, so we aim for -1.5: the limiter runs at 4× the sample
// rate, so it sees the peaks between samples, and the encoded file is measured; if a click still comes out over -1.5 dB
// (EP003: an effect on a word, +0.3 dB with the old limiter, -1.0 with this one at -2) the ceiling drops by the overshoot
// and the mastering runs again. The picture is copied untouched.
// `sound` is the episode's separate WAV; without it the file's own sound is used (a Short).
const master = (picture, output, sound = null) => {
  const {i} = loudness(sound ?? picture);
  const gain = i ? -14 - parseFloat(i) : 0;
  const tmp = output.replace(/\.mp4$/, '.master.mp4');
  const inputs = sound ? ['-i', picture, '-i', sound, '-map', '0:v', '-map', '1:a'] : ['-i', picture];
  const target = -1.5;
  let ceiling = -2.5;
  let after = {};
  for (let pass = 1; pass <= 3; pass++) {
    const limiter = `aresample=192000,alimiter=limit=${(10 ** (ceiling / 20)).toFixed(3)}:attack=5:release=60:level=false,aresample=48000`;
    const filter = i ? ['-af', `volume=${(gain + 0.1).toFixed(2)}dB,${limiter}`] : [];
    const r = ffmpeg(['-y', '-loglevel', 'error', ...inputs, '-c:v', 'copy', ...filter, '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', tmp]);
    if (r.status !== 0) return console.log('  (mastering failed)', r.stderr);
    if (!i) break;
    after = loudness(tmp, ':peak=true');
    const tp = parseFloat(after.tp);
    if (!(tp > target)) break;
    ceiling -= tp - target + 0.2;
  }
  fs.renameSync(tmp, output);
  if (!i) return console.log('  (loudness not measured, sound left as rendered)');
  console.log(`✓ loudness ${i} → ${after.i ?? '?'} LUFS (${gain >= 0 ? '+' : ''}${gain.toFixed(1)} dB), true peak ${after.tp ?? '?'} dB (limiter at ${ceiling.toFixed(1)} dB)`);
};

const progress = (label) => {
  const t0 = Date.now();
  let last = -1;
  return ({progress: p}) => {
    const pct = Math.floor(p * 100);
    if (pct >= last + 10) {
      last = pct;
      process.stdout.write(`  ${label} ${pct}% (${Math.round((Date.now() - t0) / 1000)}s)\n`);
    }
  };
};

if (shortsOnly) {
  const ep = JSON.parse(fs.readFileSync(path.join(episodes, episodeId, 'episode.json'), 'utf8'));
  const list = ep.shorts && ep.shorts.length ? ep.shorts : ep.scenes.filter((s) => s.type === 'story').slice(0, 3).map((s) => [s.id]);
  // an entry is a list of scene ids, or {scenes, title} (the title is read from episode.json by the composition)
  for (const [i, sceneIds] of list.map((e) => (Array.isArray(e) ? e : e.scenes)).entries()) {
    if (onlyShort !== null && i + 1 !== onlyShort) continue;
    const props = {episodeId, sceneIds};
    const short = await selectComposition({serveUrl, id: 'Short', inputProps: props, browserExecutable});
    const out = path.join(outDir, `short-${i + 1}-${sceneIds.join('-')}.mp4`);
    await renderMedia({
      composition: short,
      serveUrl,
      codec: 'h264',
      crf: 20,
      audioCodec: 'aac',
      outputLocation: out,
      inputProps: props,
      browserExecutable,
      concurrency: Math.max(1, os.cpus().length),
      imageFormat: 'jpeg',
      jpegQuality: 90,
      onProgress: progress(`short ${i + 1}`),
    });
    console.log(`✓ ${path.relative(process.cwd(), out)} (${(short.durationInFrames / short.fps).toFixed(1)} s)`);
    master(out, out);
  }
  process.exit(0);
}

const comp = await selectComposition({serveUrl, id: 'Episode', inputProps, browserExecutable});
const {episode, plan} = comp.props.data;
// the sound's own pass doesn't draw the pages (Episode.tsx, soundOnly)
const hear = {
  composition: {...comp, props: {...comp.props, soundOnly: true}},
  inputProps: {...inputProps, soundOnly: true},
  serveUrl,
  codec: 'wav',
  browserExecutable,
  concurrency: Math.max(1, os.cpus().length),
};

if (audioOnly) {
  const span = untilSeconds ? `-${fromSeconds}s-${untilSeconds}s` : '';
  const wav = path.join(outDir, `${episodeId}${bgArg ? `-${bgArg.split('=')[1]}` : ''}${span}.wav`);
  const frameRange = untilSeconds ? [Math.round(fromSeconds * plan.fps), Math.min(comp.durationInFrames, Math.round(untilSeconds * plan.fps)) - 1] : null;
  await renderMedia({...hear, frameRange, outputLocation: wav, onProgress: progress('audio')});
  console.log(`✓ ${path.relative(process.cwd(), wav)}`);
  process.exit(0);
}

// Subtitles + chapters (from the same timing plan the video uses)
fs.writeFileSync(path.join(outDir, 'subtitles.ar.srt'), toSrt(fileCaptions(episode, plan)));
fs.writeFileSync(path.join(outDir, 'chapters.txt'), toChapters(episode, plan) + '\n');
console.log('✓ subtitles.ar.srt + chapters.txt');
if (captionsOnly) process.exit(0);

// The sound first, in parts of about 3 minutes cut where a scene starts, joined into one WAV: Remotion mixes all of a
// render's sounds through full-length temporary files (about 10 GB at once for a 15-minute episode), more than a cloud
// session's disk holds. Then the picture without sound; master() puts the two together.
const window = untilSeconds ? (fromSeconds ? `-${fromSeconds}s-${untilSeconds}s` : `-first${untilSeconds}s`) : '';
const output = path.join(outDir, `${episodeId}${window}${preview ? '-preview' : ''}.mp4`);
if (remaster && !fs.existsSync(output)) {
  console.log(`no ${path.relative(process.cwd(), output)} to put the sound on: render the episode first`);
  process.exit(1);
}
const work = path.join(outDir, 'parts');
fs.mkdirSync(work, {recursive: true});
const total = untilSeconds ? Math.min(comp.durationInFrames, Math.round(untilSeconds * plan.fps)) : comp.durationInFrames;
const first = Math.min(total - 1, Math.round(fromSeconds * plan.fps));
const cuts = [first];
for (const sc of plan.scenes) if (sc.from > first && sc.from - cuts[cuts.length - 1] >= 180 * plan.fps && total - sc.from >= 60 * plan.fps) cuts.push(sc.from);
cuts.push(total);
const wavs = [];
for (let k = 0; k + 1 < cuts.length && !onlyPages; k++) {
  wavs.push(`sound-${k + 1}.wav`);
  await renderMedia({...hear, outputLocation: path.join(work, wavs[k]), frameRange: [cuts[k], cuts[k + 1] - 1]});
}
if (!onlyPages) fs.writeFileSync(path.join(work, 'sound.txt'), wavs.map((w) => `file '${w}'`).join('\n') + '\n');
const sound = path.join(work, 'sound.wav');
if (!onlyPages) ffmpeg(['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', path.join(work, 'sound.txt'), '-c', 'copy', sound]);
if (!onlyPages) console.log(`✓ sound (${wavs.length} parts)`);

if (remaster) {
  master(output, output, sound);
  for (const f of fs.readdirSync(work)) f.startsWith('page-') || fs.rmSync(path.join(work, f));
  console.log(`✓ ${path.relative(process.cwd(), output)}  (new sound, the same picture)`);
  process.exit(0);
}

const picture = path.join(work, 'picture.mp4');
const started = Date.now();
let last = -1;
let before = 0; // frames of the parts already done
const draw = (from, to, file, frames) =>
  renderMedia({
    composition: comp,
    serveUrl,
    codec: 'h264',
    // veryfast: a quarter faster than medium for these pages, the same size and look (30 Dec 2026: 13.9 against 10.8 frames a second)
    x264Preset: 'veryfast',
    crf: preview ? 26 : 17,
    muted: true,
    frameRange: [from, to],
    scale: preview ? 2 / 3 : 1,
    outputLocation: file,
    inputProps,
    browserExecutable,
    concurrency: Math.max(1, os.cpus().length),
    imageFormat: 'jpeg',
    jpegQuality: preview ? 80 : 92,
    onProgress: ({progress}) => {
      const pct = Math.floor(((before + progress * (to - from + 1)) / frames) * 100);
      if (pct >= last + 5) {
        last = pct;
        process.stdout.write(`  ${pct}% (${Math.round((Date.now() - started) / 1000)}s)\n`);
      }
    },
  });
// Drawn pages: one file a page, named after everything the page shows (its scene, timing and drawing, the studio's code
// and the paper), so a page that didn't change is taken as it is. A page's frames depend on nothing outside it.
const paged = !untilSeconds && episode.scenes.every((s) => s.type === 'sketch');
if (paged) {
  const files = (dir) => fs.readdirSync(dir, {withFileTypes: true}).flatMap((d) => (d.isDirectory() ? files(path.join(dir, d.name)) : [path.join(dir, d.name)])).sort();
  const common = crypto.createHash('sha1');
  for (const f of [...files(path.join(studio, 'src')), ...files(path.join(episodes, '_assets/sketch')), path.join(episodes, 'channel.json')]) common.update(f).update(fs.readFileSync(f));
  const {scenes, ...top} = episode;
  common.update(JSON.stringify([preview, top.id, top.title, top.number, top.tag, top.look, top.motion]));
  const base = common.digest('hex');
  const parts = plan.scenes.map((sp, i) => {
    const {from, ...timing} = sp;
    const page = fs.readFileSync(path.join(episodes, episodeId, 'sketch', `${scenes[i].id}.json`));
    const name = crypto.createHash('sha1').update(base).update(JSON.stringify([{...scenes[i], chapter: null}, timing, i === 0, i === scenes.length - 1])).update(page).digest('hex').slice(0, 12);
    return {from, frames: sp.frames, id: scenes[i].id, file: path.join(work, `page-${scenes[i].id}-${name}.mp4`)};
  });
  for (const f of fs.readdirSync(work)) if (f.startsWith('page-') && !parts.some((p) => path.basename(p.file) === f)) fs.rmSync(path.join(work, f));
  const todo = parts.filter((p) => !fs.existsSync(p.file) && (!onlyPages || onlyPages.includes(p.id)));
  if (todo.length < parts.length && !onlyPages) console.log(`  ${parts.length - todo.length} of ${parts.length} pages are as they were; to render: ${todo.map((p) => p.id).join(', ') || 'none'}`);
  const frames = todo.reduce((a, p) => a + p.frames, 0);
  for (const p of todo) {
    const tmp = p.file.replace('page-', 'new-');
    await draw(p.from, p.from + p.frames - 1, tmp, frames);
    fs.renameSync(tmp, p.file); // a page is there only when it is whole
    before += p.frames;
    console.log(`  ✓ ${p.id}`);
  }
  if (onlyPages) process.exit(0);
  fs.writeFileSync(path.join(work, 'pages.txt'), parts.map((p) => `file '${path.basename(p.file)}'`).join('\n') + '\n');
  ffmpeg(['-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', path.join(work, 'pages.txt'), '-c', 'copy', picture]);
} else {
  await draw(first, total - 1, picture, total - first);
}
const mins = ((total - first) / plan.fps / 60).toFixed(2);
master(picture, output, sound);
if (paged) for (const f of fs.readdirSync(work)) f.startsWith('page-') || fs.rmSync(path.join(work, f)); // the pages stay for the next render
else fs.rmSync(work, {recursive: true, force: true});
console.log(`✓ ${path.relative(process.cwd(), output)}  (${mins} min video, picture rendered in ${Math.round((Date.now() - started) / 1000)}s)`);
