// Sound effects: each one marks something that appears, moves, lands or counts on screen. Levels sit well under the
// voice. Two sets with the same names and jobs: "foley" (03-episodes/_assets/sfx-foley/, cards, paper, books, wood and
// coins from Kenney's CC0 packs, 06-tools/sfx_foley.py; the channel's set from EP004) and "synth" (_assets/sfx/, made by
// scripts/music.mjs; EP001–EP003). channel.json "sfx" picks the set, an episode.json "sfx" keeps its own. A third,
// "sketch" (_assets/sfx-sketch/, 06-tools/sketch/sounds.py), goes with the «sketchbook» look: the foley set and a pencil.
import React from 'react';
import {Html5Audio, Sequence, staticFile, useVideoConfig} from 'remotion';

export type SfxName =
  | 'pop'
  | 'bubble'
  | 'tick'
  | 'type'
  | 'type2'
  | 'swish'
  | 'whoosh'
  | 'strike'
  | 'stamp'
  | 'impact'
  | 'riser'
  | 'shimmer'
  | 'paper'
  | 'roll'
  | 'ping'
  | 'coin'
  | 'thud'
  | 'question'
  | 'buzz'
  | 'click'
  // the «sketchbook» set only (06-tools/sketch/sounds.py): a pencil, lettering, a brush, the sheet, steps, a door
  | 'pencil1'
  | 'pencil2'
  | 'pencil3'
  | 'write1'
  | 'write2'
  | 'brush1'
  | 'brush2'
  | 'slide'
  | 'step'
  | 'door'
  | 'shut';

// seconds each lasts, the longer of the two sets
const SECONDS: Record<SfxName, number> = {
  pop: 0.21,
  bubble: 0.16,
  tick: 0.08,
  type: 0.16,
  type2: 0.17,
  swish: 0.6,
  whoosh: 0.74,
  strike: 0.21,
  stamp: 0.63,
  impact: 1.55,
  riser: 1.65,
  shimmer: 1.05,
  paper: 0.64,
  roll: 1.29,
  ping: 0.95,
  coin: 0.72,
  thud: 0.34,
  question: 0.42,
  buzz: 0.58,
  click: 0.1,
  pencil1: 0.3,
  pencil2: 0.66,
  pencil3: 1.4,
  write1: 0.54,
  write2: 1.04,
  brush1: 0.54,
  brush2: 1.04,
  slide: 0.66,
  step: 0.9,
  door: 0.66,
  shut: 0.46,
};

// Default level of each sound under a voice at -16 LUFS.
const LEVEL: Record<SfxName, number> = {
  pop: 0.32,
  bubble: 0.3,
  tick: 0.3,
  type: 0.34,
  type2: 0.34,
  swish: 0.26,
  whoosh: 0.34,
  strike: 0.3,
  stamp: 0.5,
  impact: 0.42,
  riser: 0.3,
  shimmer: 0.4,
  paper: 0.34,
  roll: 0.34,
  ping: 0.3,
  coin: 0.42,
  thud: 0.4,
  question: 0.2,
  buzz: 0.4,
  click: 0.45,
  pencil1: 0.16,
  pencil2: 0.16,
  pencil3: 0.16,
  write1: 0.12,
  write2: 0.12,
  brush1: 0.17,
  brush2: 0.17,
  slide: 0.24,
  step: 0.26,
  door: 0.34,
  shut: 0.5,
};

/** The folder of the episode's sound effects in 03-episodes (null: none, or a quiet scene); Episode.tsx provides it. */
export const SfxOn = React.createContext<string | null>(null);

/** One sound at frame `at` of the current scene. */
export const Sfx: React.FC<{at: number; name: SfxName; volume?: number}> = ({at, name, volume = 1}) => {
  const dir = React.useContext(SfxOn);
  const {fps} = useVideoConfig();
  if (!dir || !Number.isFinite(at)) return null;
  return (
    <Sequence from={Math.max(0, Math.round(at))} durationInFrames={Math.ceil(SECONDS[name] * fps) + 2} layout="none" name={`sfx ${name}`}>
      <Html5Audio src={staticFile(`${dir}/${name}.mp3`)} volume={LEVEL[name] * volume} />
    </Sequence>
  );
};
