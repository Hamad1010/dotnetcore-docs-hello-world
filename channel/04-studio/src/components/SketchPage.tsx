// The «sketchbook» look (framework v7, from EP006): one scene is one page of a notebook that draws itself while the owner
// talks. The drawings are made by 06-tools/sketch (graphite and watercolour, as pictures) from the episode's
// storyboard.py; this file plays them: the pencil follows each line, the colour spreads after it, words are written from
// right to left, plain stick people act, and the camera travels over the page. Everything lands on a spoken word.
import React from 'react';
import {AbsoluteFill, Easing, Img, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import type {ScenePlan} from '../lib/plan';
import type {Brand, Episode} from '../types';
import {cueAt, episodeTag} from '../scenes/common';
import {ChannelAvatar} from './ui';
import {Sfx} from './Sfx';

import {NASKH_FONT, QURAN_FONT} from '../theme';

const clamp = {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'} as const;
export const INK = 'rgb(63,52,45)';
const PAPER = 'rgb(246,238,223)';
export const FONTS = {
  hand: '"Marhey", "Readex Pro", sans-serif',
  note: '"Playpen Sans Arabic", "Readex Pro", sans-serif',
  ruqaa: '"Aref Ruqaa", "Amiri", serif',
  latin: '"Caveat", "Playpen Sans Arabic", sans-serif',
  quran: QURAN_FONT,
  naskh: NASKH_FONT,
} as const;

type On = {cue?: string | null; dt?: number};
type Move = On & {x?: number; y?: number; s?: number; r?: number; a?: number; d?: number};
type Common = On & {z?: number; until?: string | null; untilDt?: number; moves?: Move[]};
type Pic = {f: string; x: number; y: number; w: number; h: number};
type ArtItem = Common & {
  k: 'art'; x: number; y: number; d: number; name: string;
  line?: Pic; strokes?: {d: string; w: number; a: number; b: number}[];
  washes: (Pic & {i: number; late?: boolean})[];
  washCue?: string | null; washDt?: number | null; washD: number; frm: [number, number];
  /** a leaf that swings on its hinge (a door): open on `cue`, shut on `shut` */
  swing?: {hinge: 'left' | 'right'; w: number; h: number; angle?: number; steps: (On & {to: number; d?: number})[]};
  /** turns round its own origin (a clock's hand): full turns between two words */
  spin?: {cue: string; end: string; turns: number};
  pop?: boolean; quiet?: boolean; sound?: 'pencil' | 'brush' | 'thud' | 'paper' | 'none';
  /** uncovered from one side instead of drawn (a bar that grows, a thermometer) */
  grow?: 'up' | 'left' | 'right';
};
type TextItem = Common & {
  k: 'text'; x: number; y: number; text: string; size: number; d: number; font: keyof typeof FONTS; weight: number; c: string;
  mark?: string | null; under?: boolean; align: 'center' | 'right' | 'left'; width?: number | null; rot: number; en: boolean; halo: boolean; lh: number;
  /** a number that counts from one value to another in d seconds: {from, to, pre, post} */
  count?: {from: number; to: number; pre?: string; post?: string};
};
type Pose = keyof typeof POSES;
type PersonItem = Common & {k: 'person'; x: number; y: number; h: number; d: number; c?: string | null; tone?: string | null; flip?: boolean; /** sitting behind a table: no legs */ bust?: boolean; /** a long dress and a scarf in this colour */ cloak?: string | null; tie?: boolean; poses: (On & {pose: Pose; dx: number; d?: number})[]};
type Item = ArtItem | TextItem | PersonItem;
type Shot = On & {x: number; y: number; z: number; r: number; d: number; drift: number};
/** `night`: from this word the page is lit by one lamp (the dark teaser); `note`: a paper note in the corner, «فيه مشهد في النهاية» */
export type SketchData = {scene: string; items: Item[]; shots: Shot[]; night?: (On & {d?: number}) | null; note?: (On & {until?: string; untilDt?: number; text: string; plain?: boolean}) | null};

// ------------------------------------------------------------------ data: one JSON per page, fetched once
const cache = new Map<string, SketchData>();
const useSketch = (url: string) => {
  const [data, setData] = React.useState<SketchData | null>(cache.get(url) ?? null);
  const [handle] = React.useState(() => (cache.has(url) ? null : delayRender(`sketch ${url}`)));
  React.useEffect(() => {
    if (cache.has(url)) return;
    fetch(staticFile(url))
      .then((r) => r.json())
      .then((d: SketchData) => {
        cache.set(url, d);
        setData(d);
        if (handle !== null) continueRender(handle);
      });
  }, [url, handle]);
  return data;
};

const GESTURE = Easing.bezier(0.45, 0.02, 0.12, 1);
const SETTLE = Easing.bezier(0.2, 0.75, 0.2, 1);

type Clock = {f: number; fps: number; at: (o: On, fallback?: number) => number};

/** Where an item is after its moves: each glides from wherever the last one left it. */
const place = (c: Clock, moves: Move[] | undefined) => {
  const now = {x: 0, y: 0, s: 1, r: 0, a: 1};
  for (const m of moves ?? []) {
    const at = c.at(m);
    const p = interpolate(c.f, [at, at + (m.d ?? 0.6) * c.fps], [0, 1], {...clamp, easing: GESTURE});
    if (p <= 0) continue;
    for (const k of ['x', 'y', 's', 'r', 'a'] as const) if (m[k] !== undefined) now[k] += ((m[k] as number) - now[k]) * p;
  }
  return now;
};

/** The colour spreads from where the brush touched the paper. */
const spread = (p: number, w: number, h: number, [fx, fy]: [number, number]): React.CSSProperties => {
  if (p >= 1) return {};
  const far = Math.hypot(Math.max(fx, 1 - fx) * w, Math.max(fy, 1 - fy) * h);
  const r = p * (far + 60);
  const g = `radial-gradient(circle at ${fx * 100}% ${fy * 100}%, #000 ${Math.max(0, r - 60)}px, rgba(0,0,0,0.45) ${Math.max(1, r - 18)}px, transparent ${Math.max(2, r)}px)`;
  return {WebkitMaskImage: g, maskImage: g};
};

const Art: React.FC<{it: ArtItem; c: Clock; dir: string; id: string}> = ({it, c, dir, id}) => {
  const at = c.at(it);
  if (c.f < at) return null;
  const end = it.until ? c.at({cue: it.until, dt: it.untilDt}) : 1e9;
  if (c.f >= end + 9) return null;
  const g = it.grow ? interpolate(c.f, [at, at + it.d * c.fps], [0, 1], {...clamp, easing: SETTLE}) : 1;
  const clip: React.CSSProperties = g >= 1 ? {} : {clipPath: it.grow === 'up' ? `inset(${(1 - g) * 100}% 0 0 0)` : it.grow === 'left' ? `inset(0 0 0 ${(1 - g) * 100}%)` : `inset(0 ${(1 - g) * 100}% 0 0)`};
  const p = it.d <= 0 || it.grow ? 1 : interpolate(c.f, [at, at + it.d * c.fps], [0, 1], clamp);
  const washAt = it.grow ? at - 1e6 : it.washCue ? c.at({cue: it.washCue, dt: it.washDt ?? 0}) : at + ((it.washDt ?? 0) + it.d * 0.55) * c.fps;
  const m = place(c, it.moves);
  const pop = it.pop ? spring({frame: c.f - at, fps: c.fps, config: {damping: 11, stiffness: 170, mass: 0.6}}) : 1;
  let turn = '';
  if (it.swing) {
    let a = 0;
    for (const s of it.swing.steps) a += (s.to - a) * interpolate(c.f, [c.at(s), c.at(s) + (s.d ?? 0.6) * c.fps], [0, 1], {...clamp, easing: s.to > 0 ? SETTLE : Easing.in(Easing.quad)});
    turn = `perspective(${it.swing.w * 5}px) rotateY(${(it.swing.hinge === 'right' ? 1 : -1) * a * (it.swing.angle ?? 78)}deg)`;
  }
  if (it.spin) {
    const [a, b] = [c.at({cue: it.spin.cue}), c.at({cue: it.spin.end})];
    turn = `rotate(${interpolate(c.f, [a, b], [0, 360 * it.spin.turns], clamp)}deg)`;
  }
  const origin = it.swing ? `${it.swing.hinge === 'right' ? it.swing.w : 0}px ${it.swing.h / 2}px` : it.pop && it.line ? `${it.line.x + it.line.w / 2}px ${it.line.y + it.line.h / 2}px` : '0 0';
  return (
    <div style={{position: 'absolute', left: it.x + m.x, top: it.y + m.y, width: 0, height: 0, zIndex: it.z ?? 2, opacity: m.a * interpolate(c.f, [end, end + 8], [1, 0], clamp), transform: `scale(${m.s * pop}) rotate(${m.r}deg) ${turn}`, transformOrigin: origin}}>
      {it.washes.map((w) => {
        const wp = interpolate(c.f, [washAt + w.i * 3 + (w.late ? 10 : 0), washAt + w.i * 3 + (w.late ? 10 : 0) + it.washD * c.fps], [0, 1], {...clamp, easing: Easing.out(Easing.quad)});
        return wp > 0 ? <Img key={w.f} src={staticFile(`${dir}/${w.f}`)} style={{position: 'absolute', left: w.x, top: w.y, width: w.w, height: w.h, maxWidth: 'none', ...clip, ...spread(wp, w.w, w.h, it.frm)}} /> : null;
      })}
      {it.line ? (
        p >= 1 ? (
          <Img src={staticFile(`${dir}/${it.line.f}`)} style={{position: 'absolute', left: it.line.x, top: it.line.y, width: it.line.w, height: it.line.h, maxWidth: 'none', ...clip}} />
        ) : (
          <svg style={{position: 'absolute', left: it.line.x, top: it.line.y, overflow: 'visible'}} width={it.line.w} height={it.line.h}>
            <defs>
              <mask id={id} maskUnits="userSpaceOnUse" x={0} y={0} width={it.line.w} height={it.line.h}>
                {(it.strokes ?? []).map((s, i) => {
                  const q = interpolate(p, [s.a, s.b], [0, 1], clamp);
                  return q > 0 ? <path key={i} d={s.d} pathLength={1} fill="none" stroke="#fff" strokeWidth={s.w} strokeLinecap="round" strokeLinejoin="round" strokeDasharray={`${q} 2`} /> : null;
                })}
              </mask>
            </defs>
            <SvgImage src={staticFile(`${dir}/${it.line.f}`)} w={it.line.w} h={it.line.h} mask={`url(#${id})`} />
          </svg>
        )
      ) : null}
    </div>
  );
};

/** An <image> inside an SVG that holds the frame until its file has loaded. */
const SvgImage: React.FC<{src: string; w: number; h: number; mask: string}> = ({src, w, h, mask}) => {
  const [handle] = React.useState(() => delayRender(`svg image ${src}`));
  React.useEffect(() => {
    const im = new Image();
    im.onload = im.onerror = () => {
      (im.decode ? im.decode() : Promise.resolve()).catch(() => undefined).then(() => continueRender(handle));
    };
    im.src = src;
  }, [src, handle]);
  return <image href={src} width={w} height={h} preserveAspectRatio="none" mask={mask} />;
};

/** One line of hand lettering, uncovered in the direction it is written. */
const Written: React.FC<{p: number; ltr: boolean; children: React.ReactNode}> = ({p, ltr, children}) => {
  const at = -8 + p * 116;
  const g = `linear-gradient(to ${ltr ? 'right' : 'left'}, #000 ${at - 8}%, transparent ${at}%)`;
  return <div style={{display: 'inline-block', padding: '0.28em 0.3em', margin: '-0.28em -0.3em', whiteSpace: 'nowrap', ...(p >= 1 ? {} : {WebkitMaskImage: g, maskImage: g})}}>{children}</div>;
};

const Lettering: React.FC<{it: TextItem; c: Clock}> = ({it, c}) => {
  const at = c.at(it);
  if (c.f < at) return null;
  const end = it.until ? c.at({cue: it.until, dt: it.untilDt}) : 1e9;
  if (c.f >= end + 9) return null;
  const lines = it.count
    ? [`${it.count.pre ?? ''}${Math.round(interpolate(c.f, [at, at + it.d * c.fps], [it.count.from, it.count.to], {...clamp, easing: Easing.out(Easing.quad)}))}${it.count.post ?? ''}`]
    : it.text.split('\n');
  const chars = lines.map((l) => l.length + 4);
  const sum = chars.reduce((a, b) => a + b, 0);
  const m = place(c, it.moves);
  let before = 0;
  return (
    <div
      data-sketch={c.f < at + (it.d + 1.1) * c.fps && c.f < end ? 'fresh' : 'old'}
      style={{
        position: 'absolute', left: it.x + m.x, top: it.y + m.y, width: 0, height: 0, zIndex: it.z ?? 5, opacity: m.a * interpolate(c.f, [end, end + 8], [1, 0], clamp),
        transform: `scale(${m.s}) rotate(${it.rot + m.r}deg)`,
      }}
    >
      <div
        style={{
          position: 'absolute', width: 'max-content', direction: it.en ? 'ltr' : 'rtl', textAlign: it.align, fontFamily: FONTS[it.font], fontWeight: it.weight, fontSize: it.size, lineHeight: it.lh, color: it.c,
          transform: `translate(${it.align === 'center' ? '-50%' : it.align === 'right' ? '-100%' : '0'}, -50%)`,
          ...(it.halo ? {WebkitTextStroke: `${Math.max(6, it.size * 0.16)}px ${PAPER}`, paintOrder: 'stroke fill'} : {}),
        }}
      >
        {lines.map((l, i) => {
          const a = at + (before / sum) * it.d * c.fps;
          before += chars[i];
          const b = at + (before / sum) * it.d * c.fps;
          const p = it.count ? 1 : interpolate(c.f, [a, b], [0, 1], clamp);
          const [head, tail] = it.mark && l.includes(it.mark) ? [l.slice(0, l.indexOf(it.mark)), l.slice(l.indexOf(it.mark) + it.mark.length)] : [l, null];
          const mp = interpolate(c.f, [b + 1, b + 11], [0, 1], {...clamp, easing: SETTLE});
          return (
            <div key={i}>
              <Written p={p} ltr={it.en}>
                {tail === null ? (
                  l
                ) : (
                  <>
                    {head}
                    <span style={{position: 'relative', display: 'inline-block', whiteSpace: 'nowrap'}}>
                      {mp > 0 ? (
                        <span style={{position: 'absolute', right: '-0.22em', left: '-0.22em', top: '10%', bottom: '4%', overflow: 'hidden', clipPath: `inset(0 0 0 ${(1 - mp) * 100}%)`, zIndex: -1}}>
                          <Img src={staticFile('_assets/sketch/marker.webp')} style={{width: '100%', height: '100%', maxWidth: 'none'}} />
                        </span>
                      ) : null}
                      <span style={{WebkitTextStroke: '0'}}>{it.mark}</span>
                    </span>
                    {tail}
                  </>
                )}
              </Written>
            </div>
          );
        })}
      </div>
    </div>
  );
};

// ------------------------------------------------------------------ stick people
// A body 100 units tall with its feet at (0, 0): head centre, hip, and for each limb the joint and the tip. Limbs are one
// smooth curve from root to tip, bending towards the joint (no corners at elbows and knees), no faces, no hands.
type Body = {head: number[]; neck: number[]; hip: number[]; la: number[]; ra: number[]; ll: number[]; rl: number[]};
const B = (head: number[], neck: number[], hip: number[], la: number[], ra: number[], ll: number[], rl: number[]): Body => ({head, neck, hip, la, ra, ll, rl});
export const POSES = {
  stand: B([0, -87], [0, -74], [0, -40], [-10, -58, -12, -40], [10, -58, 12, -40], [-4, -20, -8, 0], [4, -20, 8, 0]),
  hold: B([0, -87], [0, -74], [0, -40], [-9, -58, -13, -42], [12, -58, 21, -44], [-4, -20, -8, 0], [4, -20, 8, 0]),
  ask: B([3, -87], [2, -74], [0, -40], [-10, -58, -12, -41], [15, -66, 26, -72], [-4, -20, -9, 0], [5, -20, 9, 0]),
  talk: B([0, -87], [0, -74], [0, -40], [-14, -62, -22, -68], [14, -60, 23, -62], [-4, -20, -8, 0], [4, -20, 8, 0]),
  point: B([2, -87], [1, -74], [0, -40], [-10, -58, -11, -41], [18, -72, 36, -74], [-5, -20, -10, 0], [5, -20, 9, 0]),
  think: B([2, -86], [1, -74], [0, -40], [-12, -56, 2, -52], [13, -60, 5, -76], [-4, -20, -8, 0], [4, -20, 8, 0]),
  shrug: B([0, -86], [0, -73], [0, -40], [-15, -58, -25, -67], [15, -58, 25, -67], [-4, -20, -8, 0], [4, -20, 8, 0]),
  sad: B([5, -82], [3, -71], [0, -39], [-6, -54, -8, -36], [9, -54, 10, -36], [-4, -20, -7, 0], [4, -20, 7, 0]),
  cheer: B([0, -88], [0, -75], [0, -41], [-14, -78, -20, -98], [14, -78, 20, -98], [-5, -21, -10, 0], [5, -21, 10, 0]),
  wave: B([1, -87], [0, -74], [0, -40], [-10, -58, -12, -41], [17, -74, 21, -95], [-4, -20, -8, 0], [4, -20, 8, 0]),
  // hand in hand: with neighbours 72% of a body's height apart, the two arms meet as one curve
  hands: B([0, -87], [0, -74], [0, -40], [-20, -44, -36, -46], [20, -44, 36, -46], [-4, -20, -8, 0], [4, -20, 8, 0]),
  look: B([7, -85], [3, -74], [0, -40], [-9, -57, -11, -40], [10, -57, 11, -40], [-5, -20, -9, 0], [5, -20, 9, 0]),
  sit: B([0, -87], [0, -74], [0, -46], [-9, -60, -4, -50], [9, -60, 4, -50], [-6, -40, -8, -30], [6, -40, 8, -30]),
  walk: B([3, -87], [2, -74], [0, -40], [-8, -58, -10, -44], [9, -58, 14, -46], [-4, -20, -11, 0], [6, -21, 11, 0]),
};
const mix = (a: Body, b: Body, p: number): Body => Object.fromEntries(Object.keys(a).map((k) => [k, a[k as keyof Body].map((v, i) => v + (b[k as keyof Body][i] - v) * p)])) as Body;

const Person: React.FC<{it: PersonItem; c: Clock}> = ({it, c}) => {
  const at = c.at(it);
  if (c.f < at) return null;
  const end = it.until ? c.at({cue: it.until, dt: it.untilDt}) : 1e9;
  if (c.f >= end + 9) return null;
  const up = spring({frame: c.f - at, fps: c.fps, config: {damping: 12, stiffness: 140, mass: 0.7}, durationInFrames: Math.round(it.d * 2.2 * c.fps)});
  let body: Body = POSES.stand;
  let dx = 0;
  let stride = 0;
  for (const [i, q] of it.poses.entries()) {
    const a = i === 0 && !q.cue ? at : c.at(q);
    if (c.f < a) continue;
    const go = q.dx - dx;
    const d = q.d ?? (go ? Math.max(0.6, Math.abs(go) / 330) : 0.45);
    const p = interpolate(c.f, [a, a + d * c.fps], [0, 1], {...clamp, easing: go ? Easing.inOut(Easing.quad) : undefined});
    const sp = go ? Math.min(1, p * 6) : spring({frame: c.f - a, fps: c.fps, config: {damping: 13, stiffness: 150, mass: 0.6}});
    if (go && p < 1) {
      body = mix(body, POSES.walk, sp);
      stride = Math.sin((Math.abs(go) * p) / (it.h * 0.105)) * Math.min(1, p * 8, (1 - p) * 8);
    } else body = mix(body, POSES[q.pose], go ? 1 : sp);
    dx += go * p;
  }
  if (stride) body = {...body, ll: [-4 - 7 * stride, -20, -2 - 14 * stride, stride > 0 ? 0 : -3 * -stride], rl: [4 + 7 * stride, -20, 2 + 14 * stride, stride < 0 ? 0 : -3 * stride], la: [-6 + 8 * stride, -58, -3 + 15 * stride, -44], ra: [6 - 8 * stride, -58, 3 - 15 * stride, -44]};
  const breathe = Math.sin((c.f + it.x) / 17) * 0.35;
  const k = it.h / 100;
  const m = place(c, it.moves);
  const w = 2.75;
  const s = (b: number[]) => [b[0], b[1] + breathe];
  const [head, neck] = [s(body.head), s(body.neck)];
  const shoulder = [neck[0], neck[1] + 3.4];
  // from root to tip, the joint pulling the curve towards it
  const limb = (root: number[], l: number[], q: number) => {
    const mx = (root[0] + l[2]) / 2;
    const my = (root[1] + l[3]) / 2;
    return `M${root[0].toFixed(2)} ${root[1].toFixed(2)} Q${(mx + (l[0] - mx) * 2 * q).toFixed(2)} ${(my + (l[1] - my) * 2 * q).toFixed(2)} ${l[2].toFixed(2)} ${l[3].toFixed(2)}`;
  };
  const lines = [`M${neck[0]} ${neck[1] - 1} Q${(neck[0] + body.hip[0]) / 2 + 1.2} ${(neck[1] + body.hip[1]) / 2} ${body.hip[0]} ${body.hip[1]}`, limb(shoulder, body.la, 0.8), limb(shoulder, body.ra, 0.8), ...(it.bust || it.cloak ? [] : [limb(body.hip, body.ll, 0.75), limb(body.hip, body.rl, 0.75)])];
  const ink = it.tone ?? INK;
  const n = neck;
  const h = body.hip;
  const sway = stride * 1.6;
  return (
    <div style={{position: 'absolute', left: it.x + dx + m.x, top: it.y + m.y, width: 0, height: 0, zIndex: it.z ?? 3, opacity: m.a * interpolate(c.f, [end, end + 8], [1, 0], clamp), transform: `scale(${m.s})`}}>
      <svg width={1} height={1} style={{position: 'absolute', overflow: 'visible', transform: `scale(${(it.flip ? -1 : 1) * (0.3 + 0.7 * up)}, ${0.3 + 0.7 * up})`, transformOrigin: '0 0', opacity: Math.min(1, up * 2)}}>
        <g transform={`scale(${k})`} fill="none" stroke={ink} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round">
          {it.cloak ? (
            <path
              d={`M${n[0] - 6} ${n[1] + 1} Q${n[0] - 12} ${n[1] + 14} ${n[0] - 12.5} ${it.bust ? h[1] : -34} T${-14 + sway} ${it.bust ? h[1] + 4 : -2} Q${sway} ${it.bust ? h[1] + 7 : 1.5} ${14 + sway} ${it.bust ? h[1] + 4 : -2} Q${n[0] + 13} ${it.bust ? h[1] : -30} ${n[0] + 12} ${n[1] + 16} T${n[0] + 6} ${n[1] + 1} Z`}
              fill={it.c ?? it.cloak} fillOpacity={0.86} strokeWidth={w * 0.8}
            />
          ) : it.c ? (
            <path
              d={`M${n[0] - 7} ${n[1] + 2.5} Q${n[0]} ${n[1] - 1.5} ${n[0] + 8} ${n[1] + 2} Q${n[0] + 10.5} ${(n[1] + h[1]) / 2 + 1} ${h[0] + 8.5} ${h[1] + 2.5} Q${h[0] + 1} ${h[1] + 5} ${h[0] - 6.5} ${h[1] + 2} Q${n[0] - 9} ${(n[1] + h[1]) / 2 - 1} ${n[0] - 7} ${n[1] + 2.5} Z`}
              transform="translate(1.6 1.2)" fill={it.c} fillOpacity={0.78} stroke={it.c} strokeOpacity={0.55} strokeWidth={1.1}
            />
          ) : null}
          {lines.map((d, i) => (
            <path key={`b${i}`} d={d} opacity={0.35} strokeWidth={w * 0.5} transform="translate(0.9 -0.7)" />
          ))}
          {lines.map((d, i) => (
            <path key={i} d={d} />
          ))}
          {it.cloak ? (
            <path
              d={`M${head[0] - 13.4} ${head[1] + 1} A13.4 13.6 0 1 1 ${head[0] + 13.4} ${head[1] + 1} Q${head[0] + 14} ${head[1] + 13} ${n[0] + 7} ${n[1] + 7} Q${n[0]} ${n[1] + 10} ${n[0] - 7} ${n[1] + 7} Q${head[0] - 14} ${head[1] + 13} ${head[0] - 13.4} ${head[1] + 1} Z`}
              fill={it.cloak} fillOpacity={1} strokeWidth={w * 0.8}
            />
          ) : null}
          {it.tie ? <path d={`M${n[0] - 1.6} ${n[1] + 3.5} L${n[0] + 1.9} ${n[1] + 3.5} L${n[0] + 3.4} ${n[1] + 17} L${n[0] + 0.6} ${n[1] + 21.5} L${n[0] - 2.2} ${n[1] + 17} Z`} fill="rgb(214,98,70)" strokeWidth={1.3} /> : null}
          <circle cx={head[0] + (it.cloak ? 0.8 : 0)} cy={head[1] + (it.cloak ? 0.6 : 0)} r={it.cloak ? 8.4 : 11} fill={PAPER} strokeWidth={it.cloak ? w * 0.7 : w} />
          <path display={it.cloak ? 'none' : undefined} d={`M${head[0] + 7.4} ${head[1] - 9.2} A11.8 11.8 0 1 0 ${head[0] + 9.6} ${head[1] - 6.6}`} opacity={0.35} strokeWidth={w * 0.5} />
        </g>
      </svg>
    </div>
  );
};

// ------------------------------------------------------------------ the page
const Header: React.FC<{episode: Episode; brand: Brand; still: boolean; night?: number}> = ({episode, brand, still, night = 0}) => {
  const f = useCurrentFrame();
  const p = still ? 1 : interpolate(f, [4, 18], [0, 1], clamp);
  return (
    <div style={{position: 'absolute', top: 40, right: 60, display: 'flex', alignItems: 'center', gap: 18, direction: 'rtl', opacity: p, fontFamily: FONTS.hand, color: INK}}>
      <div style={{borderRadius: 99, padding: 5, border: `4px solid ${INK}`, background: PAPER}}>
        <ChannelAvatar size={62} />
      </div>
      <div style={{fontSize: 33, fontWeight: 700, ...(night > 0.5 ? {color: PAPER} : {WebkitTextStroke: `7px ${PAPER}`, paintOrder: 'stroke fill'})}}>{brand.name}</div>
      <div style={{position: 'relative', fontSize: 26, fontWeight: 500, fontFamily: FONTS.note, padding: '5px 20px 7px', background: 'rgba(252,247,236,0.94)', borderRadius: '14px 18px 12px 20px / 18px 12px 20px 14px', border: `3px solid ${INK}`, whiteSpace: 'nowrap'}}>
        {episodeTag(episode, brand)} · {episode.title}
      </div>
    </div>
  );
};

/** The camera: two fingers on the sheet. Each stop is reached with a gesture that settles, then the page drifts slowly. */
const camera = (c: Clock, shots: Shot[]) => {
  let v = {x: 960, y: 540, z: 1, r: 0};
  shots.forEach((s, i) => {
    const at = i === 0 ? -1 : c.at(s);
    const t = Math.max(0, (c.f - Math.max(0, at)) / c.fps);
    const to = {x: s.x + Math.sin(t * 0.55 + i) * 7 * s.drift, y: s.y + Math.cos(t * 0.43 + i) * 5 * s.drift, z: Math.log(s.z) + Math.min(0.09, 0.011 * t) * s.drift, r: s.r + Math.sin(t * 0.3 + i * 2) * 0.22 * s.drift};
    const p = i === 0 ? 1 : interpolate(c.f, [at, at + s.d * c.fps], [0, 1], {...clamp, easing: GESTURE});
    const from = {x: v.x, y: v.y, z: Math.log(v.z), r: v.r};
    v = {x: from.x + (to.x - from.x) * p, y: from.y + (to.y - from.y) * p, z: Math.exp(from.z + (to.z - from.z) * p), r: from.r + (to.r - from.r) * p};
  });
  return v;
};

/** «فيه مشهد في النهاية»: a scrap of paper that slides in at the corner and leaves when the last scene starts. */
const CornerNote: React.FC<{note: NonNullable<SketchData['note']>; c: Clock}> = ({note, c}) => {
  const a = c.at(note);
  const b = note.until ? c.at({cue: note.until, dt: note.untilDt}) : 1e9;
  if (c.f < a || c.f > b + 14) return null;
  const p = spring({frame: c.f - a, fps: c.fps, config: {damping: 15, stiffness: 110, mass: 0.8}}) * interpolate(c.f, [b, b + 12], [1, 0], {...clamp, easing: Easing.in(Easing.quad)});
  return (
    <div style={{position: 'absolute', left: 64, bottom: 74, transform: `translateX(${(1 - p) * -620}px) rotate(${-2.4 + Math.sin(c.f / 24) * 0.5}deg)`, display: 'flex', alignItems: 'center', gap: 20, direction: 'rtl', padding: '16px 30px 20px 26px', background: 'rgb(253,249,239)', border: `4px solid ${INK}`, borderRadius: '14px 20px 12px 22px / 20px 12px 22px 14px', boxShadow: '7px 9px 0 rgba(90,72,52,0.20)', fontFamily: FONTS.note, fontSize: note.plain ? 32 : 40, fontWeight: 700, color: INK, whiteSpace: 'nowrap'}}>
      <svg width={62} height={54} viewBox="0 0 62 54" display={note.plain ? 'none' : undefined} fill="none" stroke={INK} strokeWidth={4} strokeLinejoin="round" strokeLinecap="round">
        <path d="M4 20 H58 V50 H4 Z" fill="rgb(250,214,110)" />
        <path d="M4 18 L56 6 L54 -1 L2 11 Z" transform="translate(0 2)" fill="#fff" />
        <path d="M14 15 L20 8 M28 12 L34 5 M42 9 L48 2" />
      </svg>
      {note.text}
      <div style={{position: 'absolute', top: -20, left: '42%', width: 120, height: 34, background: 'rgba(222,196,140,0.75)', transform: 'rotate(-3deg)'}} />
    </div>
  );
};

const BIG = 30000;
type Way = 'slide' | 'light' | 'none';
export const SketchPage: React.FC<{sceneId: string; plan: ScenePlan; narration: string; episode: Episode; brand: Brand; folder: string; enter: Way; exit: Way; soundOnly?: boolean}> = ({sceneId, plan, narration, episode, brand, folder, enter, exit, soundOnly}) => {
  const f = useCurrentFrame();
  const {fps, width, height} = useVideoConfig();
  const data = useSketch(`${folder}/${sceneId}.json`);
  if (!data) return <AbsoluteFill style={{background: PAPER}} />;
  // a cue the narration doesn't have would silently land somewhere else: it stops the render instead (check_cues.py too)
  const c: Clock = {f, fps, at: (o) => (o.cue ? cueAt(plan, narration, o.cue, 0.5) : plan.speechStart) + (o.dt ?? 0) * fps};
  if (soundOnly) return <Sounds data={data} c={c} />;
  const v = camera(c, data.shots);
  // from page to page the sheet slides along in one move (the pages follow each other to the left, as Arabic is read), or
  // the camera goes through a door's light
  const into = interpolate(f, [0, 15], [1, 0], {...clamp, easing: Easing.out(Easing.cubic)});
  const away = interpolate(f, [plan.frames - 9, plan.frames], [0, 1], {...clamp, easing: Easing.in(Easing.quad)});
  if (enter === 'slide') v.x += (into * width * 1.05) / v.z;
  if (exit === 'slide') v.x -= (away * width * 0.95) / v.z;
  const dusk = data.night ? c.at(data.night) : 0;
  const dark = data.night ? interpolate(f, [dusk, dusk + (data.night.d ?? 1.1) * fps], [0, 1], {...clamp, easing: Easing.inOut(Easing.quad)}) : 0;
  const glow = Math.max(enter === 'light' ? interpolate(f, [0, 20], [1, 0], clamp) : 0, exit === 'light' ? interpolate(f, [plan.frames - 12, plan.frames - 1], [0, 1], clamp) : 0);
  const reach = Math.hypot(width, height) / 2 / v.z + 60;
  const near = (x: number, y: number, r: number) => Math.hypot(x - v.x, y - v.y) < reach + r;
  return (
    <AbsoluteFill style={{background: PAPER, overflow: 'hidden'}}>
      <div style={{position: 'absolute', left: width / 2, top: height / 2, width: 0, height: 0, transform: `scale(${v.z}) rotate(${v.r}deg) translate(${-v.x}px, ${-v.y}px)`, transformOrigin: '0 0'}}>
        <div style={{position: 'absolute', left: -BIG / 2, top: -BIG / 2, width: BIG, height: BIG, backgroundImage: `radial-gradient(circle, rgba(120,98,74,0.26) 1.8px, transparent 2.4px), url(${staticFile('_assets/sketch/paper.jpg')})`, backgroundSize: '42px 42px, 1024px 1024px'}} />
        {data.items.map((it, i) => {
          const m = it.moves ? 1400 : 0;
          if (it.k === 'art') {
            const box = it.line ?? it.washes[0];
            if (box && !near(it.x + box.x + box.w / 2, it.y + box.y + box.h / 2, Math.hypot(box.w, box.h) / 2 + 60 + m)) return null;
            return <Art key={i} it={it} c={c} dir={folder} id={`m-${sceneId}-${i}`} />;
          }
          if (it.k === 'text') return near(it.x, it.y, it.text.length * it.size * 0.6 + 200 + m) ? <Lettering key={i} it={it} c={c} /> : null;
          return near(it.x, it.y, 1600 + m) ? <Person key={i} it={it} c={c} /> : null;
        })}
        <div style={{position: 'absolute', left: -BIG / 2, top: -BIG / 2, width: BIG, height: BIG, zIndex: 50, backgroundImage: `url(${staticFile('_assets/sketch/tooth.png')})`, backgroundSize: '1024px 1024px', pointerEvents: 'none'}} />
      </div>
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 46%, transparent 62%, rgba(92,70,46,0.13) 100%)'}} />
      {glow > 0 ? <AbsoluteFill style={{background: `radial-gradient(circle at 50% 52%, rgba(255,232,160,${glow}) ${glow * 90}%, rgba(255,244,214,${glow * glow}) 100%)`}} /> : null}
      {dark > 0 ? <AbsoluteFill style={{mixBlendMode: 'multiply', opacity: dark, background: 'radial-gradient(ellipse 62% 74% at 50% 50%, rgb(255,240,206) 0%, rgb(250,222,178) 42%, rgb(150,128,128) 70%, rgb(52,48,74) 92%, rgb(34,32,54) 100%)'}} /> : null}
      <Header episode={episode} brand={brand} still={enter !== 'none'} night={dark} />
      {data.note ? <CornerNote note={data.note} c={c} /> : null}
      <Sounds data={data} c={c} />
    </AbsoluteFill>
  );
};

/** The pencil, the brush and the sheet of paper: quiet, and never two of a kind at once. */
const Sounds: React.FC<{data: SketchData; c: Clock}> = ({data, c}) => {
  const out: {at: number; name: 'pencil1' | 'pencil2' | 'pencil3' | 'write1' | 'write2' | 'brush1' | 'brush2' | 'slide' | 'step' | 'door' | 'shut'; v: number}[] = [];
  const last: Record<string, number> = {};
  const add = (at: number, name: (typeof out)[number]['name'], v: number, gap: number) => {
    const kind = name.replace(/\d/, '');
    if (last[kind] !== undefined && Math.abs(at - last[kind]) < gap * c.fps) return;
    last[kind] = at;
    out.push({at, name, v});
  };
  const items = [...data.items].map((it) => ({it, at: c.at(it)})).sort((a, b) => a.at - b.at);
  for (const {it, at} of items) {
    if (it.k === 'art' && it.sound !== 'none') {
      if (it.strokes && it.d > 0) add(at, it.d > 1.1 ? 'pencil3' : it.d > 0.5 ? 'pencil2' : 'pencil1', it.quiet ? 0.5 : 1, 0.28);
      if (it.washes.some((w) => w.w * w.h > 60000)) add(it.washCue ? c.at({cue: it.washCue, dt: it.washDt ?? 0}) : at + ((it.washDt ?? 0) + it.d * 0.55) * c.fps, it.washD > 0.8 ? 'brush2' : 'brush1', 0.9, 0.7);
      for (const s of it.swing?.steps ?? []) add(c.at(s) + (s.to > 0 ? 0 : (s.d ?? 0.6) * c.fps * 0.8), s.to > 0 ? 'door' : 'shut', 1, 0.2);
    }
    if (it.k === 'text') add(at, it.d > 0.7 ? 'write2' : 'write1', 0.8, 0.45);
    if (it.k === 'person') for (const q of it.poses) if (q.dx) add(c.at(q), 'step', 0.7, 1.2);
  }
  data.shots.slice(1).forEach((s, i) => {
    const p = data.shots[i];
    if (Math.hypot(s.x - p.x, s.y - p.y) * Math.min(s.z, p.z) > 700 || Math.abs(Math.log(s.z / p.z)) > 0.55) add(c.at(s), 'slide', 1, 0.8);
  });
  return (
    <>
      {out.map((o, i) => (
        <Sfx key={i} at={o.at} name={o.name} volume={o.v} />
      ))}
    </>
  );
};
