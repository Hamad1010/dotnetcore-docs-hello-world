#!/usr/bin/env python3
"""One script, one file (framework §3.22): the draft fills everything that is read or cut from it.

    python3 channel/06-tools/build_booth.py EP006 EP007 …      the Recording Booth → 03-episodes/EP006/out/booth.html
    python3 channel/06-tools/build_booth.py --json EP006 …     each EP00N/episode.json, for clean_recording.py and the studio

It reads 03-episodes/EP00N/script-draft.md. From a draft:
    a plain line            → a line to read                  ⟪مساحتك: …⟫      → the owner's own space, in its place
    ⟪بصوت …⟫                → how the next line is said        > **انتبه:** …   → the warning on top of the part
    > **وسّعها:** a · b     → true facts to explain with, under the part (not read)
    every other ⟪…⟫ and > … → a screen note: left out

The Booth page (05-templates/recording-booth.html) is then put over the owner's private one (its link is in
01-plan/10-voice-guide.md); the first episode named is «next to record», the others are drafts to read. `--json` writes
the numbers as {display|spoken}, one scene per part; once a recording is cut, episode.json is the source and is not
written again (--force to do it anyway).
"""
import csv
import json
import os
import re
import sys

CHANNEL = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IDS = {'الممر': 'corridor', 'النمط': 'pattern', 'جرّبها': 'practice', '3 خطوات': 'actions', 'الدليل': 'guide', 'وقفة': 'faith',
       'الحلقة المقفلة': 'close'}

ONES = ' واحد اثنين ثلاثة أربعة خمسة ستة سبعة ثمانية تسعة عشرة احدعش اثنعش ثلاطعش أربعطعش خمسطعش ستطعش سبعطعش ثمنطعش تسعطعش'.split(' ')
SHORT = ['', '', '', 'ثلاث', 'أربع', 'خمس', 'ست', 'سبع', 'ثمان', 'تسع', 'عشر']  # before what is counted: ست دقايق
TENS = ' عشرة عشرين ثلاثين أربعين خمسين ستين سبعين ثمانين تسعين'.split(' ')
HUNDREDS = ' مية ميتين ثلاثمية أربعمية خمسمية ستمية سبعمية ثمنمية تسعمية'.split(' ')
NOT_COUNTED = {'من', 'إلى', 'لين', 'بالكثير', 'يمكن', 'بس', 'على', 'في'}


def say(n):
    """A whole number the way it is said in Saudi dialect: 1966 → ألف وتسعمية وستة وستين."""
    parts = []
    if n >= 1000:
        k = n // 1000
        parts.append('ألف' if k == 1 else 'ألفين' if k == 2 else f'{SHORT[k]} آلاف' if k <= 10 else f'{say(k)} ألف')
    n, h, t = n % 1000, n % 1000 // 100, n % 100
    if h:
        parts.append(HUNDREDS[h])
    if 0 < t < 20:
        parts.append(ONES[t])
    elif t:
        parts += [ONES[t % 10]] * (t % 10 > 0) + [TENS[t // 10]]
    return ' و'.join(parts)


def spoken(line):
    """The line with every number as {display|spoken}, for the captions (digits) and the voice (words)."""
    def one(m):
        n, after = int(m.group(1).replace(',', '')), line[m.end():].strip().split(' ')[0]
        if m.group(2):
            return f'{{{m.group(0)}|{say(n)} بالمية}}'
        counted = 3 <= n <= 10 and line[m.end():m.end() + 1] == ' ' and re.match(r'[ء-ي]', after) and re.sub(r'[^ء-ي]', '', after) not in NOT_COUNTED
        return f'{{{m.group(0)}|{SHORT[n] if counted else say(n)}}}'
    return re.sub(r'(\d[\d,]*\d|\d)(%?)', one, line)


def draft(ep):
    text = open(os.path.join(CHANNEL, '03-episodes', ep, 'script-draft.md'), encoding='utf-8').read()
    head = re.match(r'# (EP\d+) · (.+)', text)
    version = re.search(r'Draft (v\d+(?:\.\d+)?)', text).group(1)
    parts = []
    for n, block in enumerate(re.split(r'^## ', text, flags=re.M)[1:], 1):
        title, _, body = block.partition('\n')
        title = re.sub(r'^\d+ · ', '', title.strip())
        label = re.search(r'Booth part \d+ «([^»]*)»', body).group(1)
        doors = sum(1 for p in parts if p['id'].startswith('door'))
        part = {'id': IDS.get(label) or ('hook' if n == 1 else f'door{doors + 1}'), 'label': label, 'title': title, 'lines': []}
        for line in body.split('\n'):
            line = line.strip()
            note = re.match(r'> \*\*(انتبه|وسّعها):\*\* (.+)', line)
            if note and note.group(1) == 'انتبه':
                part['note'] = note.group(2)
            elif note:
                part['more'] = [x.strip() for x in note.group(2).split(' · ')]
            elif not line or line[0] == '>' or line == '---':
                continue
            elif line.startswith('⟪مساحتك'):
                part['lines'].append({'kind': 'space', 'text': re.sub(r'^⟪مساحتك: ?|⟫$', '', line)})
            elif line.startswith('⟪بصوت'):
                part['lines'].append({'kind': 'say', 'text': line.strip('⟪⟫')})
            elif line[0] != '⟪':
                part['lines'].append(re.sub(r'\[مثال توضيحي\] ?|\*\*', '', line))
        left = [x for x in part['lines'] if isinstance(x, str) and re.search(r'[⟪⟫>\[\]{}|]', x)]
        if left:
            sys.exit(f'{ep}: a note would be read aloud: {left[:3]}')
        parts.append(part)
    return {'episode': head.group(1), 'title': head.group(2), 'version': version, 'parts': parts}


def read(part):
    return [x for x in part['lines'] if isinstance(x, str)]


def booth(eps, out):
    data = [draft(e) for e in eps]
    page = open(os.path.join(CHANNEL, '05-templates', 'recording-booth.html'), encoding='utf-8').read()
    page = page.replace('/*DATA*/', json.dumps(data, ensure_ascii=False).replace('</', '<\\/'))
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    open(out, 'w', encoding='utf-8').write(page)
    for d in data:
        spaces = sum(1 for p in d['parts'] for x in p['lines'] if not isinstance(x, str) and x['kind'] == 'space')
        print(f"{d['episode']} {d['version']}: {len(d['parts'])} parts, {sum(len(read(p)) for p in d['parts'])} lines to read, {spaces} spaces for the owner")
    print(os.path.relpath(out))


def episode(ep, force):
    folder = os.path.join(CHANNEL, '03-episodes', ep)
    out = os.path.join(folder, 'episode.json')
    if os.path.exists(os.path.join(folder, 'sync')) and not force:
        sys.exit(f'{ep} has a recording already: its episode.json is the source now (--force to write it from the draft anyway)')
    d = draft(ep)
    row = next(r for r in csv.DictReader(open(os.path.join(CHANNEL, '02-lessons', 'lessons.csv'), encoding='utf-8')) if r['episode'] == ep)
    _, title, kicker = re.match(r'(الملف \d+): (.+?) · (.+)', d['title']).groups()
    scenes = [{'id': p['id'], 'type': 'sketch', 'chapter': p['title'], **({'quiet': True} if p['id'] == 'faith' else {}),
               'narration': spoken(' '.join(read(p)))} for p in d['parts']]
    json.dump({'id': ep, 'lesson': row['lesson'], 'season': int(row['season']), 'status': 'scripted', 'framework': 'v7.3',
               'note': f"From script-draft.md {d['version']} (06-tools/build_booth.py --json). The pages are drawn after the recording, on the owner's own words (storyboard.py, as in EP006-trial).",
               'title': title, 'kicker': kicker, 'look': 'sketchbook', 'sfx': 'sketch', 'scenes': scenes},
              open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print(f"{ep} {d['version']}: {len(scenes)} scenes, {sum(len(s['narration'].split()) for s in scenes)} words → {os.path.relpath(out)}")


def main():
    eps = [a for a in sys.argv[1:] if not a.startswith('--')]
    if not eps:
        sys.exit(__doc__)
    if '--json' in sys.argv:
        for ep in eps:
            episode(ep, '--force' in sys.argv)
    else:
        booth(eps, next((a[6:] for a in sys.argv[1:] if a.startswith('--out=')), os.path.join(CHANNEL, '03-episodes', eps[0], 'out', 'booth.html')))


if __name__ == '__main__':
    main()
