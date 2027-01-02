// Explainer moments: visuals that appear on the word the narrator says and leave when the next one takes their place,
// so every sentence is seen as well as heard (a name becomes a profile card, a "no" gets stamped, a number counts up,
// a share fills a map). Each one has its own sound (Sfx). Drawn from plain shapes in our palette.
import React from 'react';
import {interpolate, spring, useCurrentFrame, useVideoConfig} from 'remotion';
import {geoContains, geoEqualEarth, geoMercator, geoPath, type GeoPermissibleObjects} from 'd3-geo';
import {feature} from 'topojson-client';
import world from 'world-atlas/countries-110m.json';
import {aquarelle, C, EASE_IN_OUT, EASE_OUT, FONT, ON_STAGE, rich, SHADOW, watercolor} from '../theme';
import {FocusLines, Sparkles} from './Watercolor';
import {ImpactBurst, InkSplatter, PaintBloom, punch, shake, squash} from './Motion';
import {deckle, LIFT, paperCard, POOLED, texture, tornBottom} from '../look-kit';
import type {Moment, MomentSlot} from '../types';
import type {ScenePlan} from '../lib/plan';
import {cueAt, wordFrames} from '../scenes/common';
import {usePortrait} from './ui';
import {PeopleGrid} from './Silhouettes';
import {Sfx, type SfxName} from './Sfx';
import {Avatar, blot, CARD, clamp, counted, DEEP, LTR, numDir, PIGMENT, ramp, Tape, TONE, type Clock} from './moment-kit';
import * as K from './MomentKinds';

export {TONE};

const SLOTS: Record<MomentSlot, [number, number]> = {
  'top-right': [1440, 280],
  top: [960, 280],
  'top-left': [480, 280],
  right: [1440, 540],
  center: [960, 540],
  left: [480, 540],
  'bottom-right': [1440, 800],
  bottom: [960, 800],
  'bottom-left': [480, 800],
  floor: [960, 975],
  stage: [960, 540],
};
// Shorts (9:16): one column, three bands.
const SLOTS_PORTRAIT: Record<MomentSlot, [number, number]> = {
  'top-right': [540, 560],
  top: [540, 560],
  'top-left': [540, 560],
  right: [540, 960],
  center: [540, 960],
  left: [540, 960],
  'bottom-right': [540, 1380],
  bottom: [540, 1380],
  'bottom-left': [540, 1380],
  floor: [540, 1640],
  stage: [540, 960],
};

// ------------------------------------------------------------------ date: a calendar page (and years flipping)
const STEP = 7; // frames per year when the years flip
const FLIP_MAX = 30; // a long range (1955 → 2025) counts up within this many frames: at 7 a year, 70 years took 16 s

const DateCard: React.FC<{m: Extract<Moment, {kind: 'date'}>; c: Clock}> = ({m, c}) => {
  const from = parseInt(m.year, 10);
  const to = m.to ? parseInt(m.to, 10) : from;
  const toAt = m.to ? c.at(m.toCue, 0.5) : Infinity;
  const steps = Math.abs(to - from);
  // frames per year: 7 for a few years; a long range flips faster (no slide per year) and lands within FLIP_MAX frames
  const per = steps > 0 ? Math.min(STEP, FLIP_MAX / steps) : STEP;
  const k = c.f < toAt ? 0 : Math.min(steps, Math.floor((c.f - toAt) / per) + 1);
  const year = from + Math.sign(to - from) * k;
  const slide = c.f < toAt || per < 3 || (k === steps && c.f > toAt + steps * per) ? 1 : interpolate((c.f - toAt) % per, [0, per * 0.7], [0, 1], clamp);
  const every = Math.max(1, Math.ceil(steps / 8)); // a tick a year; a long range ticks about 8 times
  const noteAt = m.note ? c.at(m.noteCue, 0.8) : Infinity;
  const note = ramp(c.f, noteAt, 12);
  const done = k === steps && steps > 0;
  return (
    <div style={{position: 'relative'}}>
      <div style={{...CARD, width: 360, overflow: 'hidden', borderRadius: 34}}>
        <div
          style={{
            // the pure watercolor look: the band is paint on the paper's grain, its bottom edge torn
            background: aquarelle() ? `url("${texture('paper-tile.jpg')}") 0 0 / 512px 512px repeat, ${done ? C.green : C.red}` : done ? C.green : C.red,
            backgroundBlendMode: aquarelle() ? 'multiply' : undefined,
            clipPath: aquarelle() ? tornBottom(from) : undefined,
            color: '#fff',
            fontSize: 48,
            fontWeight: 700,
            padding: aquarelle() ? '30px 0 24px' : '24px 0 18px',
            minHeight: aquarelle() ? 84 : undefined,
            boxSizing: 'border-box',
            textAlign: 'center',
            position: 'relative',
          }}
        >
          {[0, 1].map((r) => (
            <div key={r} style={{position: 'absolute', top: -10, [r ? 'left' : 'right']: 76, width: 18, height: 38, borderRadius: 9, background: C.ink, opacity: 0.8}} />
          ))}
          {m.month ?? ''}
        </div>
        <div style={{height: 210, display: 'flex', alignItems: 'center', justifyContent: 'center', overflow: 'hidden'}}>
          <span style={{...LTR, fontSize: 134, fontWeight: 700, color: C.ink, display: 'inline-block', transform: `translateY(${(1 - slide) * 60}px)`, opacity: 0.3 + 0.7 * slide}}>{year}</span>
        </div>
      </div>
      {note > 0 ? (
        <div style={{position: 'absolute', top: '100%', left: '50%', marginTop: 22, transform: `translate(-50%, ${(1 - note) * 16}px)`, opacity: note, whiteSpace: 'nowrap', fontSize: 34, fontWeight: 700, background: C.yellowSoft, color: C.ink, borderRadius: 999, padding: '10px 28px', boxShadow: DEEP}}>
          {m.note}
        </div>
      ) : null}
      <Sfx at={c.inAt} name="paper" />
      {Array.from({length: steps}, (_, s) => s)
        .filter((s) => s % every === 0 || s === steps - 1)
        .map((s) => <Sfx key={s} at={Math.round(toAt + s * per)} name="tick" volume={0.8} />)}
      {Number.isFinite(noteAt) ? <Sfx at={noteAt} name="pop" /> : null}
    </div>
  );
};

// ------------------------------------------------------------------ profile: who (or what) is this, in numbers
const ProfileCard: React.FC<{m: Extract<Moment, {kind: 'profile'}>; c: Clock}> = ({m, c}) => {
  const tone = TONE[m.tone ?? 'accent'];
  const titleAt = m.titleCue ? c.at(m.titleCue, 0.2) : c.inAt;
  const typed = Math.round(m.title.length * interpolate(c.f, [titleAt, titleAt + 14], [0, 1], clamp));
  const fields = m.fields ?? [];
  const compact = fields.length === 0;
  return (
    <div style={{...CARD, width: compact ? 640 : 600, padding: compact ? '26px 32px' : '32px 36px', display: 'flex', flexDirection: 'column', gap: 18}}>
      <div style={{display: 'flex', alignItems: 'center', gap: 24}}>
        <Avatar icon={m.icon ?? 'person'} size={compact ? 104 : 120} tone={tone} pigment={PIGMENT[m.tone ?? 'accent']} />
        <div style={{display: 'flex', flexDirection: 'column', gap: 6, minWidth: 0}}>
          {m.tag ? <div style={{alignSelf: 'flex-start', fontSize: 24, fontWeight: 600, color: tone.main, background: tone.soft, borderRadius: 999, padding: '4px 16px'}}>{m.tag}</div> : null}
          <div style={{fontSize: 48, fontWeight: 700, lineHeight: 1.2, minHeight: 58, position: 'relative'}}>
            {typed > 0 ? m.title.slice(0, typed) : <div style={{width: 230, height: 30, marginTop: 14, borderRadius: 12, background: C.line}} />}
          </div>
          {m.en ? <div style={{...LTR, fontSize: 27, fontWeight: 500, color: C.ink3, letterSpacing: 0.3, textAlign: 'right', opacity: ramp(c.f, titleAt + 12, 12)}}>{m.en}</div> : null}
          {m.subtitle ? <div style={{fontSize: 30, fontWeight: 500, color: C.ink2}}>{m.subtitle}</div> : null}
        </div>
      </div>
      {fields.map((fd, i) => {
        const at = c.at(fd.cue, 0.3 + i * 0.2);
        const p = interpolate(c.f, [at, at + 12], [0, 1], {...clamp, easing: EASE_OUT});
        const noteAt = fd.note ? c.at(fd.noteCue, 0.9) : Infinity;
        const note = ramp(c.f, noteAt, 12);
        return (
          <div key={i} style={{borderTop: `2px solid ${C.line}`, paddingTop: 14, opacity: c.f < at ? 0.35 : 1}}>
            {/* a value too long to sit beside its label goes under it; `min-content` is the label's longest word */}
            <div style={{display: 'flex', flexWrap: 'wrap', alignItems: 'baseline', justifyContent: 'space-between', columnGap: 20}}>
              <div style={{fontSize: 28, fontWeight: 500, color: C.ink3, flex: '1 1 0', minWidth: 'min-content'}}>{fd.label}</div>
              {c.f >= at ? (
                <div style={{fontSize: 40, fontWeight: 700, color: tone.main, flex: '0 0 auto', maxWidth: '100%', textWrap: 'balance', transform: `translateX(${(1 - p) * -30}px)`, opacity: p}}>{counted(fd.value, interpolate(c.f, [at, at + 18], [0, 1], clamp))}</div>
              ) : (
                <div style={{width: 170, height: 24, borderRadius: 10, background: C.line}} />
              )}
            </div>
            {note > 0 ? (
              <div style={{marginTop: 10, fontSize: 26, fontWeight: 600, background: C.yellowSoft, borderRadius: 16, padding: '8px 16px', opacity: note, transform: `translateY(${(1 - note) * 10}px)`}}>{fd.note}</div>
            ) : null}
            <Sfx at={at} name="tick" />
            {Number.isFinite(noteAt) ? <Sfx at={noteAt} name="pop" volume={0.8} /> : null}
          </div>
        );
      })}
      <Sfx at={c.inAt} name="pop" />
      {m.titleCue ? <Sfx at={titleAt} name="type" /> : null}
      {m.titleCue ? <Sfx at={titleAt + 5} name="type2" /> : null}
    </div>
  );
};

// ------------------------------------------------------------------ stamp: slammed onto what's under it
const StampMark: React.FC<{m: Extract<Moment, {kind: 'stamp'}>; c: Clock}> = ({m, c}) => {
  const {fps} = useVideoConfig();
  const p = spring({frame: c.f - c.inAt, fps, config: {damping: 9, stiffness: 190, mass: 0.6}});
  const tone = TONE[m.tone ?? 'neg'];
  // rich motion: the hit throws ink and shakes the stamp
  return (
    <div style={{position: 'relative', transform: rich() && !aquarelle() ? shake(c.f, c.inAt + 3) : undefined}}>
    {rich() ? <InkSplatter at={c.inAt + 3} color={tone.main} /> : null}
    <div
      style={{
        border: `${m.small ? 7 : 9}px solid ${tone.main}`,
        color: tone.main,
        borderRadius: m.small ? 18 : 22,
        padding: m.small ? '2px 28px 6px' : '4px 40px 10px',
        fontFamily: FONT,
        fontSize: m.small ? 60 : 92,
        fontWeight: 700,
        whiteSpace: 'nowrap',
        background: 'rgba(255,255,255,0.82)',
        transform: `rotate(-11deg) scale(${2.3 - 1.3 * p})`,
        opacity: Math.min(1, (c.f - c.inAt) / 4),
        boxShadow: `0 0 0 6px rgba(255,255,255,0.6)`,
      }}
    >
      {m.text}
      <Sfx at={c.inAt + 3} name="stamp" />
    </div>
    </div>
  );
};

// ------------------------------------------------------------------ quote: typed word by word as it is read
const QuoteCard: React.FC<{m: Extract<Moment, {kind: 'quote'}>; c: Clock; plan: ScenePlan; narration: string}> = ({m, c, plan, narration}) => {
  const words = m.text.split(' ');
  const said = wordFrames(plan, narration, m.textCue ?? words.slice(0, 2).join(' '), words.length);
  const frames = said.length ? said : words.map((_, k) => c.inAt + 20 + k * 8);
  const lastAt = frames[frames.length - 1];
  const dots = c.f < frames[0];
  const orig = interpolate(c.f, [lastAt + 12, lastAt + 26], [0, 1], clamp);
  return (
    <div style={{...CARD, width: 760, padding: '30px 38px 34px', display: 'flex', flexDirection: 'column', gap: 18}}>
      <div style={{display: 'flex', alignItems: 'center', gap: 18}}>
        <Avatar icon="person" size={78} tone={TONE.accent} />
        <div style={{display: 'flex', flexDirection: 'column'}}>
          <div style={{fontSize: 34, fontWeight: 700}}>{m.who}</div>
          {m.whoEn ? <div style={{...LTR, fontSize: 22, fontWeight: 500, color: C.ink3, textAlign: 'right'}}>{m.whoEn}</div> : null}
          {m.meta ? <div style={{fontSize: 24, color: C.ink3}}>{m.meta}</div> : null}
        </div>
      </div>
      <div style={{fontSize: 44, fontWeight: 600, lineHeight: 1.5, minHeight: 66}}>
        {dots ? (
          <div style={{display: 'flex', gap: 12, padding: '22px 4px'}}>
            {[0, 1, 2].map((k) => (
              <div key={k} style={{width: 16, height: 16, borderRadius: 99, background: C.ink3, transform: `translateY(${Math.sin((c.f - c.inAt) / 4 - k) * 6}px)`}} />
            ))}
          </div>
        ) : (
          words.map((w, k) => {
            const p = interpolate(c.f, [frames[k], frames[k] + 6], [0, 1], clamp);
            return (
              <span key={k} style={{opacity: p, display: 'inline-block', transform: `translateY(${(1 - p) * 10}px)`, marginLeft: 12}}>
                {w}
              </span>
            );
          })
        )}
      </div>
      {m.original ? <div style={{...LTR, fontSize: 24, color: C.ink3, fontStyle: 'italic', opacity: orig, textAlign: 'left'}}>{m.original}</div> : null}
      <Sfx at={c.inAt} name="pop" />
      {frames.map((at, k) => <Sfx key={k} at={at} name={k % 2 ? 'type2' : 'type'} />)}
    </div>
  );
};

// ------------------------------------------------------------------ count: one big number
const CountCard: React.FC<{m: Extract<Moment, {kind: 'count'}>; c: Clock}> = ({m, c}) => {
  const tone = TONE[m.tone ?? 'accent'];
  const p = interpolate(c.f, [c.inAt, c.inAt + 26], [0, 1], {...clamp, easing: EASE_OUT});
  // rich motion: the number lands with an impact frame and swells for a third of a second
  const land = c.inAt + 26;
  return (
    <div style={{position: 'relative'}}>
    {rich() && !aquarelle() ? <ImpactBurst at={land} color={tone.main} /> : null}
    <div style={{...CARD, padding: '28px 44px', display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 6}}>
      <div style={{display: 'flex', alignItems: 'baseline', gap: 14, color: tone.main, transform: rich() ? `scale(${1 + 0.14 * punch(c.f, land)})` : undefined}}>
        <span style={{...numDir(m.value), fontSize: 110, fontWeight: 700, lineHeight: 1}}>{counted(m.value, p)}</span>
        {m.unit ? <span style={{fontSize: 42, fontWeight: 700}}>{m.unit}</span> : null}
      </div>
      {m.label ? <div style={{fontSize: 32, color: C.ink2, fontWeight: 500}}>{m.label}</div> : null}
      <Sfx at={c.inAt} name="pop" />
      <Sfx at={c.inAt + 2} name="roll" />
    </div>
    </div>
  );
};

// ------------------------------------------------------------------ question: a pause for the viewer to guess
const QuestionMark: React.FC<{m: Extract<Moment, {kind: 'question'}>; c: Clock}> = ({m, c}) => {
  const pulse = 1 + 0.06 * Math.sin((c.f - c.inAt) / 5);
  return (
    <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 16, fontFamily: FONT}}>
      <div style={{width: 210, height: 210, borderRadius: 999, background: aquarelle() ? blot('gold', '150%') : C.yellow, color: C.ink, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 150, fontWeight: 700, transform: `scale(${pulse})`, boxShadow: aquarelle() ? 'none' : watercolor() ? SHADOW : '0 20px 50px rgba(201,138,0,0.35)'}}>
        ؟
      </div>
      {m.text ? (
        <div style={{filter: aquarelle() ? LIFT : undefined}}>
          <div style={{fontSize: 48, fontWeight: 700, color: C.ink, background: aquarelle() ? paperCard() : C.surface, borderRadius: aquarelle() ? 16 : 999, padding: aquarelle() ? '14px 44px' : '8px 34px', boxShadow: aquarelle() ? POOLED : DEEP, textAlign: 'center', textWrap: 'balance', ...deckle(30)}}>{m.text}</div>
        </div>
      ) : null}
      <Sfx at={c.inAt} name="question" />
    </div>
  );
};

// ------------------------------------------------------------------ share: a map made of dots, a part of it filling
// eslint-disable-next-line @typescript-eslint/no-explicit-any
const topo = world as any;
type Dots = {pts: [number, number][]; outline: string};
const dotCache: Record<string, Dots> = {};

const dotsFor = (shape: 'saudi' | 'world', w: number, h: number): Dots => {
  const key = `${shape}-${w}-${h}`;
  if (dotCache[key]) return dotCache[key];
  // eslint-disable-next-line @typescript-eslint/no-explicit-any
  const geo: GeoPermissibleObjects =
    shape === 'saudi'
      ? // eslint-disable-next-line @typescript-eslint/no-explicit-any
        ((feature(topo, topo.objects.countries) as any).features.find((x: {id?: string}) => x.id === '682') as GeoPermissibleObjects)
      : (feature(topo, topo.objects.land) as unknown as GeoPermissibleObjects);
  const projection = shape === 'saudi' ? geoMercator().fitExtent([[10, 10], [w - 10, h - 10]], geo) : geoEqualEarth().fitExtent([[6, 6], [w - 6, h - 6]], {type: 'Sphere'});
  const step = shape === 'saudi' ? 13 : 9;
  const pts: [number, number][] = [];
  for (let y = step / 2; y < h; y += step) {
    for (let x = step / 2; x < w; x += step) {
      const ll = projection.invert?.([x, y]);
      if (ll && geoContains(geo, ll)) pts.push([x, y]);
    }
  }
  pts.sort((a, b) => b[0] - a[0] || a[1] - b[1]); // fill from the right, like Arabic reading
  const outline = geoPath(projection)(shape === 'saudi' ? geo : {type: 'Sphere'}) ?? '';
  dotCache[key] = {pts, outline};
  return dotCache[key];
};

const ShareCard: React.FC<{m: Extract<Moment, {kind: 'share'}>; c: Clock}> = ({m, c}) => {
  const tone = TONE[m.tone ?? (m.shape === 'world' ? 'pos' : 'accent')];
  const W = 440;
  const H = m.shape === 'world' ? 230 : 250;
  const {pts, outline} = dotsFor(m.shape, W, H);
  const fillAt = c.at(m.fillCue, 0.6);
  const fill = interpolate(c.f, [fillAt, fillAt + 30], [0, 1], {...clamp, easing: EASE_IN_OUT});
  const lit = Math.round(pts.length * (m.part / m.whole) * fill);
  const appear = interpolate(c.f, [c.inAt, c.inAt + 20], [0, 1], clamp);
  return (
    <div style={{...CARD, width: 540, padding: '24px 30px 26px', display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 8}}>
      {m.title ? <div style={{fontSize: 28, fontWeight: 600, color: C.ink2}}>{m.title}</div> : null}
      <svg width={W} height={H}>
        <path d={outline} fill={m.shape === 'world' ? '#F3F6FB' : 'none'} stroke={C.landStroke} strokeWidth={2} opacity={0.8} />
        {pts.map(([x, y], i) => (
          <circle key={i} cx={x} cy={y} r={m.shape === 'saudi' ? 4.6 : 3.3} fill={i < lit ? tone.main : C.landStroke} opacity={i < lit ? 1 : 0.55 * Math.min(1, appear * 1.5 - (i / pts.length) * 0.5)} />
        ))}
      </svg>
      {m.value ? (
        <div style={{display: 'flex', alignItems: 'baseline', gap: 12}}>
          <span style={{fontSize: 60, fontWeight: 700, color: tone.main}}>{m.value}</span>
        </div>
      ) : null}
      <div style={{fontSize: 32, fontWeight: 600, color: C.ink, opacity: interpolate(c.f, [fillAt, fillAt + 16], [0.25, 1], clamp)}}>{m.label}</div>
      <Sfx at={c.inAt} name="swish" />
      <Sfx at={fillAt} name="roll" />
      <Sfx at={fillAt + 30} name="ping" />
    </div>
  );
};

// ------------------------------------------------------------------ chips: a short list, things crossed out
// The row's place: a side slot shares the screen with another card, the others have the whole width.
const chipRoom = (slot: MomentSlot | undefined, portrait: boolean) => (portrait ? 980 : /left|right/.test(slot ?? '') ? 900 : 1800);
const ChipRow: React.FC<{m: Extract<Moment, {kind: 'chips'}>; c: Clock}> = ({m, c}) => (
  <div style={{display: 'flex', flexWrap: 'wrap', alignItems: 'center', justifyContent: 'center', gap: 20, width: 'max-content', maxWidth: chipRoom(m.slot, usePortrait()), direction: 'rtl', fontFamily: FONT}}>
    {m.title ? <div style={{fontSize: 38, fontWeight: 700, color: ON_STAGE.ink, whiteSpace: 'nowrap'}}>{m.title}</div> : null}
    {m.items.map((it, i) => {
      const at = c.at(it.cue, 0.3 + i * 0.2);
      if (c.f < at) return null;
      const p = interpolate(c.f, [at, at + 10], [0, 1], {...clamp, easing: EASE_OUT});
      const cross = it.crossed ? interpolate(c.f, [at + 8, at + 16], [0, 1], {...clamp, easing: EASE_OUT}) : 0;
      return (
        <div key={i} style={{filter: aquarelle() ? LIFT : undefined, opacity: p, transform: `scale(${0.8 + 0.2 * p}) rotate(${aquarelle() ? (i % 2 ? 1.2 : -1.2) * (2 - p) : 0}deg)`}}>
        <div style={{position: 'relative', fontSize: m.big ? 54 : 38, fontWeight: 700, color: cross > 0.5 ? C.ink3 : C.ink, background: aquarelle() ? paperCard() : C.surface, borderRadius: aquarelle() ? 14 : 999, padding: m.big ? '18px 50px' : '12px 36px', boxShadow: aquarelle() ? POOLED : DEEP, whiteSpace: 'nowrap', ...deckle(30)}}>
          {it.text}
          {cross > 0 ? <div style={{position: 'absolute', right: 14, top: '52%', height: 7, width: `calc(${cross} * (100% - 28px))`, background: C.red, borderRadius: 4, transform: 'rotate(-6deg)'}} /> : null}
          <Sfx at={at} name="tick" />
          {it.crossed ? <Sfx at={at + 8} name="strike" /> : null}
        </div>
        </div>
      );
    })}
  </div>
);

// ------------------------------------------------------------------ people: a whole team, counted
const PeopleCard: React.FC<{m: Extract<Moment, {kind: 'people'}>; c: Clock}> = ({m, c}) => {
  const tone = TONE[m.tone ?? 'accent'];
  const p = interpolate(c.f, [c.inAt, c.inAt + 30], [0, 1], {...clamp, easing: EASE_OUT});
  const cols = m.cols ?? 11;
  const fadeAt = m.fade ? c.at(m.fadeCue, 0.7) : Infinity;
  const fade = ramp(c.f, fadeAt, 14);
  const hiAt = m.highlightCue ? c.at(m.highlightCue, 0.5) : Infinity;
  const hi = ramp(c.f, hiAt, 10);
  return (
    <div style={{...CARD, padding: '24px 40px', display: 'flex', alignItems: 'center', gap: 36}}>
      {m.value || m.label ? (
        <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center'}}>
          {m.value ? <span style={{...numDir(m.value), fontSize: 104, fontWeight: 700, lineHeight: 1, color: tone.main}}>{counted(m.value, p)}</span> : null}
          {m.label ? <span style={{fontSize: 34, fontWeight: 700, color: C.ink, whiteSpace: 'nowrap'}}>{m.label}</span> : null}
        </div>
      ) : null}
      <PeopleGrid count={m.count} cols={cols} cell={m.count <= 8 ? 70 : m.count <= 12 ? 54 : 32} progress={p} color={tone.main} highlight={hi}
        subs={m.subs} fade={m.fade} fadeProgress={fade} />
      <Sfx at={c.inAt} name="pop" />
      <Sfx at={c.inAt + 3} name="roll" />
      {Number.isFinite(fadeAt) ? <Sfx at={fadeAt} name="strike" /> : null}
      {Number.isFinite(hiAt) ? <Sfx at={hiAt} name="ping" /> : null}
    </div>
  );
};

// ------------------------------------------------------------------ tally: "count it one riyal a second…"
const big = (v: number) =>
  v >= 1e9 ? `${Math.round(v / 1e9)} مليار` : v >= 1e6 ? `${Math.round(v / 1e6)} مليون` : Math.round(v).toLocaleString('en-US');

const TallyCard: React.FC<{m: Extract<Moment, {kind: 'tally'}>; c: Clock}> = ({m, c}) => {
  const startAt = c.at(m.startCue, 0.3);
  const fastAt = Math.max(startAt + 30, c.at(m.fastCue, 0.6));
  const resultAt = Math.max(fastAt + 20, c.at(m.resultCue, 0.85));
  const ticks = Math.floor((fastAt - startAt) / 30) + 1;
  let value = 0;
  if (c.f >= resultAt) value = m.total;
  else if (c.f >= fastAt) {
    const u = (c.f - fastAt) / (resultAt - fastAt);
    value = ticks * Math.pow(m.total / ticks, Math.pow(u, 1.6));
  } else if (c.f >= startAt) value = Math.floor((c.f - startAt) / 30) + 1;
  const coinAge = c.f >= startAt && c.f < fastAt ? (c.f - startAt) % 30 : 99;
  // the sun and the moon cross a small sky: one turn = one day, slow at first, racing once the years fly by
  const turn = c.f < fastAt ? (c.f - c.inAt) / 240 : (fastAt - c.inAt) / 240 + Math.pow(Math.max(0, c.f - fastAt), 1.6) / 40;
  const a = 2 * Math.PI * turn;
  const sunUp = Math.cos(a);
  const sky = interpolate(sunUp, [-0.3, 0.3], [0, 1], clamp);
  const result = interpolate(c.f, [resultAt, resultAt + 14], [0, 1], {...clamp, easing: EASE_OUT});
  const words = value >= 1e6;
  return (
    <div style={{...CARD, width: 1180, height: 250, padding: '0 44px', display: 'flex', alignItems: 'center', justifyContent: 'space-between', gap: 30}}>
      <div style={{display: 'flex', alignItems: 'center', gap: 24}}>
        <div style={{position: 'relative', width: 100, height: 100}}>
          <div style={{position: 'absolute', inset: 0, borderRadius: 999, background: '#F1C24B', border: '6px solid #C98A00', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 44, fontWeight: 700, color: '#8A5E00', transform: `translateY(${coinAge < 8 ? (8 - coinAge) * -9 : 0}px)`}}>
            1
          </div>
        </div>
        <div style={{display: 'flex', flexDirection: 'column', minWidth: 300}}>
          <span style={{...(words ? {} : LTR), fontSize: 76, fontWeight: 700, lineHeight: 1.05, color: '#C98A00', textAlign: 'right'}}>{big(value)}</span>
          <span style={{fontSize: 30, fontWeight: 600, color: C.ink2}}>
            {m.unit} · {m.per}
          </span>
        </div>
      </div>
      <svg width={220} height={130} viewBox="-110 -110 220 130">
        <defs>
          <clipPath id="tally-sky">
            <path d="M-100 0 A100 100 0 0 1 100 0 Z" />
          </clipPath>
        </defs>
        <g clipPath="url(#tally-sky)">
          <rect x={-110} y={-110} width={220} height={110} fill={C.ink} />
          <rect x={-110} y={-110} width={220} height={110} fill="#BFD6FA" opacity={sky} />
          {[[-60, -40], [-25, -75], [30, -55], [62, -30], [5, -25]].map(([x, y], k) => (
            <circle key={k} cx={x} cy={y} r={3} fill="#fff" opacity={1 - sky} />
          ))}
          <circle cx={Math.sin(a) * 70} cy={-Math.cos(a) * 70} r={20} fill={C.yellow} />
          <g transform={`translate(${-Math.sin(a) * 70} ${Math.cos(a) * 70})`}>
            <circle r={16} fill="#F5F7FB" />
            <circle cx={7} cy={-5} r={14} fill={C.ink} opacity={1 - sky} />
            <circle cx={7} cy={-5} r={14} fill="#BFD6FA" opacity={sky} />
          </g>
        </g>
        <rect x={-108} y={-2} width={216} height={6} rx={3} fill={C.landStroke} />
      </svg>
      <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', minWidth: 330, opacity: result, transform: `scale(${0.8 + 0.2 * result})`}}>
        <div style={{display: 'flex', alignItems: 'baseline', gap: 12, color: C.red}}>
          <span style={{...LTR, fontSize: 96, fontWeight: 700, lineHeight: 1}}>{m.result}</span>
          <span style={{fontSize: 44, fontWeight: 700}}>{m.resultUnit}</span>
        </div>
        {m.note ? <div style={{fontSize: 26, color: C.ink2, marginTop: 8, whiteSpace: 'nowrap'}}>{m.note}</div> : null}
      </div>
      <Sfx at={c.inAt} name="pop" />
      {Array.from({length: ticks}, (_, k) => <Sfx key={k} at={startAt + k * 30} name="coin" />)}
      <Sfx at={fastAt} name="swish" />
      <Sfx at={fastAt + 2} name="roll" />
      <Sfx at={resultAt} name="thud" />
    </div>
  );
};

// ------------------------------------------------------------------ send: an item travels from one slot to another
const SendItem: React.FC<{m: Extract<Moment, {kind: 'send'}>; c: Clock; portrait: boolean}> = ({m, c, portrait}) => {
  const slots = portrait ? SLOTS_PORTRAIT : SLOTS;
  const [x0, y0] = slots[m.from];
  const [x1, y1] = slots[m.to];
  const [dx, dy] = m.nudge ?? [0, 0];
  const u = interpolate(c.f, [c.inAt, c.inAt + 24], [0, 1], {...clamp, easing: EASE_IN_OUT});
  const x = x0 + (x1 - x0) * u + dx;
  const y = y0 + (y1 - y0) * u - Math.sin(Math.PI * u) * 130 + dy;
  const tone = TONE[m.tone ?? 'accent'];
  return (
    <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%, -50%) rotate(${(1 - u) * (x1 < x0 ? 10 : -10)}deg) scale(${0.9 + 0.1 * Math.sin(Math.PI * u) + 0.05})`, zIndex: 3}}>
      <div style={{...CARD, borderRadius: 999, padding: '14px 30px', display: 'flex', alignItems: 'center', gap: 14, whiteSpace: 'nowrap', fontSize: 34, fontWeight: 700}}>
        <svg width={36} height={36} viewBox="0 0 24 24">
          <path d="M6 3h8l4 4v14H6z" fill={tone.soft} stroke={tone.main} strokeWidth={2} strokeLinejoin="round" />
          <path d="M9 12h6M9 16h6" stroke={tone.main} strokeWidth={2} strokeLinecap="round" />
        </svg>
        {m.item}
      </div>
      <Sfx at={c.inAt} name="swish" />
      <Sfx at={c.inAt + 22} name="thud" volume={0.7} />
    </div>
  );
};

// ------------------------------------------------------------------ mystery: something in your hand you haven't noticed
const MysteryHand: React.FC<{m: Extract<Moment, {kind: 'mystery'}>; c: Clock}> = ({m, c}) => {
  const float = Math.sin((c.f - c.inAt) / 9) * 5;
  const revealAt = m.revealCue ? c.at(m.revealCue, 0.5) : Infinity;
  const r = ramp(c.f, revealAt, 12);
  const glow = 0.16 + 0.08 * Math.sin((c.f - c.inAt) / 6) + 0.25 * r;
  return (
    <div style={{display: 'flex', alignItems: 'center', gap: 26, fontFamily: FONT, direction: 'rtl'}}>
      <svg width={190 + 70 * r} height={165 + 60 * r} viewBox="0 0 240 208" style={{overflow: 'visible', transform: `translateY(${float}px)`}}>
        <circle cx={120} cy={84} r={86} fill={r > 0.5 ? C.green : C.yellow} opacity={glow} />
        <g style={{filter: `blur(${3.5 * (1 - r)}px)`}}>
          <rect x={80} y={8} width={80} height={150} rx={16} fill={C.ink} />
          <rect x={88} y={22} width={64} height={118} rx={7} fill={r > 0 ? '#EAF1FF' : C.ink2} opacity={0.35 + 0.65 * r} />
          {r > 0
            ? [0, 1, 2, 3, 4, 5].map((k) => (
                <rect key={k} x={96 + (k % 2) * 26} y={34 + Math.floor(k / 2) * 30} width={20} height={20} rx={5} fill={[C.blue, C.green, C.yellow, C.red, C.blue, C.green][k]} opacity={r} />
              ))
            : null}
        </g>
        <path d="M58 208 C56 168 70 140 98 132 L146 132 C174 140 188 168 186 208 Z" fill={C.ink2} />
        {[0, 1, 2, 3].map((k) => <rect key={k} x={56} y={70 + k * 20} width={46} height={18} rx={9} fill={C.ink2} stroke={C.bg} strokeWidth={2} />)}
        <rect x={140} y={92} width={50} height={20} rx={10} fill={C.ink2} stroke={C.bg} strokeWidth={2} transform="rotate(-38 165 102)" />
        <g transform={`translate(${120 + 70 * r} ${74 - 80 * r})`}>
          <circle r={32} fill={r > 0.5 ? C.green : C.yellow} />
          <text y={15} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={44} fill={r > 0.5 ? '#fff' : C.ink}>
            {r > 0.5 ? '!' : '؟'}
          </text>
        </g>
      </svg>
      {m.label ? <div style={{fontSize: 40, fontWeight: 700, color: ON_STAGE.ink, whiteSpace: 'nowrap'}}>{m.label}</div> : null}
      <Sfx at={c.inAt} name="shimmer" />
      {Number.isFinite(revealAt) ? <Sfx at={revealAt} name="ping" /> : null}
    </div>
  );
};

// ------------------------------------------------------------------ the layer
type Timed = {m: Moment; inAt: number; outAt: number; moveAt: number};

/** The watercolor look's anime sparkles go on the big reveals: a number, a headline, a winning stamp. */
const sparkles = (m: Moment) => watercolor() && !aquarelle() && (m.kind === 'count' || m.kind === 'headline' || (m.kind === 'stamp' && (m.tone === 'pos' || m.tone === 'gold')));

/** The pure watercolor look's reveals: the same big moments, with a bloom of their tone's pigment behind them. */
const bloom = (m: Moment) =>
  aquarelle() && rich() && (m.kind === 'count' || m.kind === 'headline' || m.kind === 'question' || (m.kind === 'stamp' && (m.tone === 'pos' || m.tone === 'gold')))
    ? PIGMENT[m.kind === 'question' ? 'gold' : (m.tone ?? (m.kind === 'stamp' ? 'neg' : 'accent'))]
    : null;
/** Cards that sit on the page as torn paper: lifted by a soft shadow; the ones that name someone are taped down. */
const PAPER = new Set<Moment['kind']>(['date', 'profile', 'quote', 'count', 'share', 'people', 'tally', 'times', 'quiz', 'versus', 'math', 'steps', 'search', 'photo', 'evidence']);
const TAPED = new Set<Moment['kind']>(['profile', 'quote', 'photo', 'evidence']);

const schedule = (moments: Moment[], plan: ScenePlan, narration: string, fps: number): Timed[] => {
  const inAt = moments.map((m, i) => (m.at !== undefined ? Math.round(m.at * fps) : cueAt(plan, narration, m.cue, (i + 0.5) / Math.max(1, moments.length))));
  const until = moments.map((m) => (m.until ? cueAt(plan, narration, m.until, 1) : null));
  const slot = (m: Moment) => m.slot ?? 'stage';
  const out: number[] = moments.map((m, i) => {
    if (until[i] !== null) return until[i] as number;
    if (m.over) return plan.frames;
    // the pop-up and a travelling item never push a moment out of its slot
    const next = moments.findIndex((n, j) => j !== i && !n.over && n.kind !== 'send' && n.kind !== 'endscene' && slot(n) === slot(m) && inAt[j] > inAt[i]);
    return next >= 0 ? inAt[next] : plan.frames;
  });
  // a moment sitting on another one leaves with it
  moments.forEach((m, i) => {
    if (!m.over || until[i] !== null) return;
    const base = moments.map((n, j) => j).filter((j) => j !== i && !moments[j].over && slot(moments[j]) === slot(m) && inAt[j] <= inAt[i]).pop();
    if (base !== undefined) out[i] = out[base];
  });
  return moments.map((m, i) => ({m, inAt: inAt[i], outAt: out[i], moveAt: m.moveTo ? cueAt(plan, narration, m.moveCue, 0.5) : Infinity}));
};

export const Moments: React.FC<{moments?: Moment[]; plan: ScenePlan; narration: string}> = ({moments, plan, narration}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const portrait = usePortrait();
  if (!moments || moments.length === 0) return null;
  const slots = portrait ? SLOTS_PORTRAIT : SLOTS;
  return (
    <>
      {schedule(moments, plan, narration, fps).map(({m, inAt, outAt, moveAt}, i) => {
        const c: Clock = {f, inAt, at: (cue, fallback = 0.5) => cueAt(plan, narration, cue, fallback)};
        const shown = f >= inAt && f < outAt + 12;
        const sounds: SfxName | null = Number.isFinite(moveAt) ? 'swish' : null;
        if (m.kind === 'send') return shown ? <SendItem key={i} m={m} c={c} portrait={portrait} /> : null;
        if (m.kind === 'endscene') return shown ? <K.EndScene key={i} m={m} c={c} outAt={outAt} /> : null;
        let body: React.ReactNode = null;
        if (shown) {
          if (m.kind === 'date') body = <DateCard m={m} c={c} />;
          else if (m.kind === 'profile') body = <ProfileCard m={m} c={c} />;
          else if (m.kind === 'stamp') body = <StampMark m={m} c={c} />;
          else if (m.kind === 'quote') body = <QuoteCard m={m} c={c} plan={plan} narration={narration} />;
          else if (m.kind === 'count') body = <CountCard m={m} c={c} />;
          else if (m.kind === 'question') body = <QuestionMark m={m} c={c} />;
          else if (m.kind === 'share') body = <ShareCard m={m} c={c} />;
          else if (m.kind === 'chips') body = <ChipRow m={m} c={c} />;
          else if (m.kind === 'people') body = <PeopleCard m={m} c={c} />;
          else if (m.kind === 'tally') body = <TallyCard m={m} c={c} />;
          else if (m.kind === 'mystery') body = <MysteryHand m={m} c={c} />;
          else if (m.kind === 'headline') body = <K.Headline m={m} c={c} />;
          else if (m.kind === 'wrench') body = <K.Wrench m={m} c={c} />;
          else if (m.kind === 'clock') body = <K.DayClock m={m} c={c} />;
          else if (m.kind === 'times') body = <K.Times m={m} c={c} />;
          else if (m.kind === 'quiz') body = <K.Quiz m={m} c={c} />;
          else if (m.kind === 'versus') body = <K.Versus m={m} c={c} />;
          else if (m.kind === 'chat') body = <K.Chat m={m} c={c} />;
          else if (m.kind === 'math') body = <K.MathSum m={m} c={c} />;
          else if (m.kind === 'steps') body = <K.Steps m={m} c={c} />;
          else if (m.kind === 'alert') body = <K.Alert m={m} c={c} plan={plan} narration={narration} />;
          else if (m.kind === 'button') body = <K.PressButton m={m} c={c} />;
          else if (m.kind === 'globe') body = <K.PlaceGlobe m={m} c={c} />;
          else if (m.kind === 'search') body = <K.SearchTrend m={m} c={c} />;
          else if (m.kind === 'file') body = <K.CaseFile m={m} c={c} />;
          else if (m.kind === 'scripture') body = <K.Scripture m={m} c={c} plan={plan} narration={narration} />;
          else if (m.kind === 'photo') body = <K.PhotoCard m={m} c={c} />;
          else if (m.kind === 'whatif') body = <K.WhatIfFork m={m} c={c} />;
          else if (m.kind === 'evidence') body = <K.EvidenceCard m={m} c={c} />;
        }
        const [sx, sy] = slots[m.slot ?? 'stage'];
        const [mx, my] = m.moveTo ? slots[m.moveTo] : [sx, sy];
        const mv = ramp(f, moveAt, 20, EASE_IN_OUT);
        const [dx, dy] = m.nudge ?? [0, 0];
        const enter = m.kind === 'stamp' ? 1 : spring({frame: f - inAt, fps, config: {damping: 15, stiffness: 150, mass: 0.7}});
        const exit = interpolate(f, [outAt, outAt + 12], [0, 1], {...clamp, easing: EASE_OUT});
        const [qx, qy] = rich() && !aquarelle() && m.kind !== 'stamp' ? squash(f, inAt, fps) : [1, 1];
        // the pure watercolor look: a card is laid on the page like a sheet of paper, turning flat as it settles
        const settle = aquarelle() && m.kind !== 'stamp' ? ` rotate(${((i % 2 ? 1 : -1) * 2.4 * (1 - enter)).toFixed(2)}deg)` : '';
        const pigment = bloom(m);
        const paper = aquarelle() && PAPER.has(m.kind);
        return (
          <React.Fragment key={i}>
            {shown ? (
              <div
                data-moment={m.kind}
                data-over={m.over ? 1 : undefined}
                style={{
                  position: 'absolute',
                  left: sx + (mx - sx) * mv + dx,
                  top: sy + (my - sy) * mv + dy,
                  transform: `translate(-50%, -50%) translateY(${(1 - enter) * 40 - exit * 30}px) scale(${qx * (0.86 + 0.14 * enter) * (1 - 0.18 * mv) * (1 - 0.06 * exit)}, ${qy * (0.86 + 0.14 * enter) * (1 - 0.18 * mv) * (1 - 0.06 * exit)})${settle}`,
                  opacity: Math.min(1, enter * 1.3) * (1 - exit),
                  zIndex: m.over ? 6 : 2,
                }}
              >
                {watercolor() && !aquarelle() && m.kind === 'question' ? <FocusLines at={inAt} /> : null}
                {pigment ? <PaintBloom at={inAt} pigment={pigment} size={m.kind === 'headline' ? 1500 : 1000} /> : null}
                {paper ? (
                  <div style={{filter: LIFT}}>
                    {body}
                    {TAPED.has(m.kind) ? <Tape seed={i} /> : null}
                  </div>
                ) : (
                  body
                )}
                {sparkles(m) ? <Sparkles at={inAt} /> : null}
                {m.illustration ? (
                  <div style={{position: 'absolute', ...(m.kind === 'chat' ? {bottom: -22, left: '50%', transform: 'translateX(-50%)'} : {top: -22, left: 18}), fontFamily: FONT, fontSize: 24, fontWeight: 700, color: '#8A5E00', background: aquarelle() ? `${blot('gold', '260%')}, ${C.yellowSoft}` : C.yellowSoft, border: aquarelle() ? 'none' : `2px solid ${C.yellow}`, borderRadius: 999, padding: aquarelle() ? '6px 20px' : '4px 16px', whiteSpace: 'nowrap', zIndex: 5}}>
                    مثال توضيحي
                  </div>
                ) : null}
                {m.source ? (
                  <div style={{position: 'absolute', top: '100%', left: 0, right: 0, marginTop: 14, textAlign: 'center', fontFamily: FONT, direction: 'rtl', fontSize: 22, fontWeight: 500, color: ON_STAGE.ink3, whiteSpace: 'nowrap'}}>
                    المصدر: {m.source}
                  </div>
                ) : null}
              </div>
            ) : null}
            {sounds && f < outAt ? <Sfx at={moveAt} name={sounds} /> : null}
          </React.Fragment>
        );
      })}
    </>
  );
};
