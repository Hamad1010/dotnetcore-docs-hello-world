// The caption file (subtitles.ar.srt). The plan attaches a short chunk to the caption before it, so a caption could end
// with the first words of the next sentence («… قبل ما تعطش». ماجد…), seconds before the voice says them. Here a short
// start moves to its own sentence, and a word that only flashes («طيب،», a quarter of a second) joins what it opens.
// Only the file changes: the picture keeps the plan, so no finished page is drawn again.
import {displayToSpoken} from '../src/lib/plan.js';

const ENDS = /[.!؟?]["»”)]*$/u; // a word that closes a sentence
const START = 24; // the longest start that moves, in characters
const LINE = 76; // the longest caption the plan makes (64 + 12)
const FLASH = 0.8; // seconds: a caption shorter than this can't be read alone

export function fileCaptions(episode, plan) {
  const scenes = plan.scenes.map((sc, i) => {
    if (!sc.marks) return sc;
    const said = displayToSpoken(episode.scenes[i].narration);
    let at = 0;
    const caps = sc.captions.map((c) => {
      const words = c.text.split(' ').filter(Boolean);
      const cap = {...c, words, at};
      at += words.length;
      return cap;
    });
    if (at !== said.length) return sc;
    for (let k = caps.length - 2; k >= 0; k--) {
      const [here, next] = [caps[k], caps[k + 1]];
      let j = here.words.length - 1;
      while (j >= 0 && !ENDS.test(here.words[j])) j -= 1;
      const start = here.words.slice(j + 1);
      if (j < 0 || !start.length || start.every((w) => w === '…')) continue;
      const line = [...start, ...next.words].join(' ');
      if (start.join(' ').length > START || line.length > LINE) continue;
      here.words = here.words.slice(0, j + 1);
      next.words = [...start, ...next.words];
      next.at -= start.length;
      next.start = Math.max(here.start + 6, sc.marks[said[next.at]]);
      here.end = next.start;
    }
    for (let k = caps.length - 2; k >= 0; k--) {
      const [here, next] = [caps[k], caps[k + 1]];
      const line = [...here.words, ...next.words].join(' ');
      if (here.end - here.start >= FLASH * plan.fps || ENDS.test(here.words[here.words.length - 1]) || line.length > LINE) continue;
      caps.splice(k, 2, {...here, words: [...here.words, ...next.words], end: next.end});
    }
    return {...sc, captions: caps.map((c) => ({text: c.words.join(' '), start: c.start, end: c.end}))};
  });
  return {...plan, scenes};
}
