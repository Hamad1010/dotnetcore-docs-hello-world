"""Check a script against the channel's format (framework v8): one story, nothing said twice, nothing about other episodes,
no question at the end.

    python3 06-tools/check_script.py EP001-short          (from channel/; reads the folder's episode.json)

It reports: a phrase of 3 words or more said twice · a phrase of 6 words or more already said in another episode · words about
other episodes or the season · asking to subscribe or like · the phrases the owner found cringe · a question as the last
sentence · sentences over 16 words · the length at the cloned voice's pace (12.1 spoken characters a second).
"""
import glob
import json
import os
import re
import sys
from collections import Counter

ROOT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '03-episodes')
OTHERS = r'الملف (?:الجاي|اللي فات|السادس|الخامس)|الحلقة (?:الجاية|اللي فاتت|الماضية)|الموسم|المرة اللي فاتت|نشوفك|وعدتك|في الفيديو الجاي'
ASKS = r'اشترك|\bلايك\b|فعّ?ل الجرس|اكتب(?:وا)? (?:لي )?(?:في )?التعليق'
CRINGE = r'غريب، صح|تخيل الإحراج|السالفة|يا صاحبي|يا خوي|حياته صارت فيلم|شي يحبه|حلوة صح|إنت متخيل|لهالدرجة'


def spoken(t):
    return re.sub(r'\s+', ' ', re.sub(r'\{[^|{}]*\|([^{}]*)\}', r'\1', t)).strip()


def words(t):
    return re.findall(r'[\u0621-\u0652\u0670]+', t)


def narration(ep):
    with open(os.path.join(ROOT, ep, 'episode.json'), encoding='utf-8') as f:
        return ' '.join(spoken(s.get('narration', '')) for s in json.load(f)['scenes'])


def main(ep):
    text, bad = narration(ep), []
    w = words(text)
    runs = Counter(tuple(w[i:i + 3]) for i in range(len(w) - 2))
    bad += [f'said twice: «{" ".join(k)}»' for k, v in runs.items() if v > 1]
    mine = {tuple(w[i:i + 6]) for i in range(len(w) - 5)}
    number = re.match(r'EP\d+', ep).group(0)
    for path in sorted(glob.glob(os.path.join(ROOT, 'EP*', 'episode.json'))):
        other = os.path.basename(os.path.dirname(path))
        if other.startswith(number):
            continue
        o = words(narration(other))
        bad += [f'already said in {other}: «{" ".join(k)}»' for k in sorted({tuple(o[i:i + 6]) for i in range(len(o) - 5)} & mine)]
    for name, pattern in (('about another episode', OTHERS), ('asks the viewer', ASKS), ('a phrase the owner found cringe', CRINGE)):
        bad += [f'{name}: «{m.group(0)}»' for m in re.finditer(pattern, text)]
    sentences = [s for s in re.split(r'(?<=[.!؟…])\s+', text) if s]
    if sentences[-1].rstrip('»"').endswith('؟'):
        bad.append(f'ends on a question: «{sentences[-1]}»')
    bad += [f'long sentence ({len(words(s))} words): «{s}»' for s in sentences if len(words(s)) > 16]
    for b in bad:
        print('✗', b)
    sec = len(text) / 12.1
    print(f'{"✓" if not bad else len(bad)} {"clean" if not bad else "to look at"} · {len(w)} words · {len(sentences)} sentences, {len(w) / len(sentences):.1f} words each · about {int(sec // 60)}:{int(sec % 60):02d}')
    return bool(bad)


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
