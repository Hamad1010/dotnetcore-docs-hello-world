#!/usr/bin/env python3
"""How the owner said it, next to how it was written (framework v7.2, §3.22).

The owner explains more than the script, in their own way, and that is wanted. This compares a recording with the script
it was read from, so the next scripts come already in that voice:

    python3 channel/06-tools/how_said.py EP007                          the draft (script-draft.md) against the recording
    python3 channel/06-tools/how_said.py EP006-trial --script=EP006/script.md

It needs the recording's transcript (audio/work/stt.json, written by clean_recording.py; no new transcription is made).
Read its lists, add what is new to the table in 01-plan/11-video-framework.md §3.22, then carry it into the scripts that
are not recorded yet.
"""
import collections
import difflib
import json
import os
import re
import sys

EPISODES = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '03-episodes')
PAUSE = 0.30   # a silence this long ends a breath


def norm(w):
    w = re.sub(r'[ً-ٰٟۖ-ۭـ]', '', w)
    w = re.sub(r'[أإآ]', 'ا', w).replace('ى', 'ي').replace('ة', 'ه')
    return re.sub(r'[^\w]', '', w)


def written(path):
    """The script's spoken words, and for each one whether a stop is written after it («…», a full stop, a question)."""
    words, stop = [], []
    for line in open(path, encoding='utf-8'):
        line = line.strip()
        if not line or line[0] in '>|#⟪-' or line.startswith('**'):
            continue
        line = re.sub(r'\{[^{}|]*\|([^{}]*)\}', r'\1', line)
        line = re.sub(r'\[[^\]]*\]|⟪[^⟫]*⟫', ' ', line)
        for tok in re.findall(r'\S+', line):
            if norm(tok):
                words.append(tok)
                stop.append(bool(re.search(r'[…؟?!.:]', tok)))
            elif stop and re.search(r'[…؟?!.:]', tok):
                stop[-1] = True
        if stop:
            stop[-1] = True
    return words, stop


def runs(stops):
    out, n = [], 0
    for s in stops:
        n += 1
        if s:
            out.append(n)
            n = 0
    return out + ([n] if n else [])


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    opts = dict(a[2:].split('=', 1) for a in sys.argv[1:] if a.startswith('--') and '=' in a)
    if not args:
        sys.exit(__doc__)
    ep = args[0]
    heard = json.load(open(os.path.join(EPISODES, ep, 'audio', 'work', 'stt.json'), encoding='utf-8'))
    heard = [w for w in (heard['words'] if isinstance(heard, dict) else heard) if w.get('type', 'word') == 'word' and norm(w['text'])]
    words, stop = written(os.path.join(EPISODES, opts.get('script', f'{ep}/script-draft.md')))
    a, b = [norm(w) for w in words], [norm(w['text']) for w in heard]
    m = difflib.SequenceMatcher(None, a, b, autojunk=False)
    same = [x for x in m.get_matching_blocks() if x.size]
    if not same:
        sys.exit('the recording and the script share no words: is it the right script (--script=...)?')
    last = max((x for x in same if x.size > 1), key=lambda x: x.b, default=same[-1])
    end = last.a + last.size   # a trial may stop half way: compare only the part that was read
    kept = sum(x.size for x in same if x.a < end)
    gaps = [q['start'] - p['end'] for p, q in zip(heard, heard[1:])]
    speaking = heard[-1]['end'] - heard[0]['start'] - sum(g for g in gaps if g >= PAUSE)
    said, wrote = runs([g >= PAUSE for g in gaps] + [True]), runs(stop[:end])
    print(f'{ep}: {end} words written (of {len(words)}), {len(heard)} said; {100 * kept / len(heard):.0f}% of what they said is the script')
    print(f'  a breath: {sum(said) / len(said):.1f} words said, {sum(wrote) / len(wrote):.1f} written · {60 * len(heard) / speaking:.0f} words a minute while speaking')
    changed, added = [], []
    for op, i, j, k, n in m.get_opcodes():
        if i >= end:
            break
        old, new = ' '.join(words[i:j]), ' '.join(w['text'] for w in heard[k:n])
        if op == 'replace':
            changed.append((old, new, heard[k]['start']))
        elif op == 'insert':
            added.append((new, ' '.join(w['text'] for w in heard[max(0, k - 2):k]), heard[k]['start']))
    print(f'\nsaid differently ({len(changed)}):')
    for old, new, t in changed:
        print(f'  {t:6.1f}s  {old}  →  {new}')
    print(f'\nadded ({len(added)}):')
    for new, before, t in added:
        print(f'  {t:6.1f}s  … {before} [{new}]')
    often = collections.Counter(norm(w) for new, _, _ in added for w in new.split())
    print('\nadded often:', '، '.join(f'{w} ×{c}' for w, c in often.most_common(12) if c > 1) or 'nothing twice')


if __name__ == '__main__':
    main()
