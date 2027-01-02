"""Turn the owner's Recording Booth file into clean, studio-like scene audio, synced word by word.

    python3 channel/06-tools/clean_recording.py EP001 path/to/recording.m4a
    python3 channel/06-tools/clean_recording.py EP001 path/to/recording.m4a --isolate   (ElevenLabs Voice Isolator first)
    python3 channel/06-tools/clean_recording.py EP001 --marks     (only re-align the words, after a small text change)
    … --reuse-stt     a re-run after a change to the sound only: scenes of the same length keep their transcripts (no cost)
    … --same-edit     the same recording sent again after a reset: every pause as in the approved edit (sync/timings.json),
                      so the captions, chapters and visuals made for it still fit (EP005, 28 Dec 2026)
    … --voice=premium the clear podcast voice of premium_voice.py: the default from EP006 (29 Dec 2026)
    … --voice=podcast the audio-cleanup skill's podcast preset: EP004–EP005's voice, and their default
    … --voice=studio  the v5 studio sound (EP001–EP003) instead of the podcast voice
    … --voice=clear   the clearer voice (proposed for EP005, 10 Nov 2026): less boom, the missing top put back

1. Listens: transcribes the recording with word times (ElevenLabs speech-to-text. In a cloud session the key is
   the environment's network secret; on a computer, set ELEVENLABS_API_KEY).
2. Cuts it into the episode's scenes at the Booth's quiet countdowns (pauses of 2.5 s or more), or, when the owner
   reads straight through, where the script says each scene starts. Drops what the
   viewer shouldn't hear: a sentence said again after a "Mistake" pause, a word said twice by accident
   ("شغل، شغل"), a stutter ("كا-كانت"). Repetitions that are in the script ("ريال ريال") stay.
3. Tightens long pauses: up to 0.7 s after a question or a full stop, 0.45 s after a comma, 0.3 s mid-sentence.
   Breaths go too (EP003, the owner's request): between two words everything is made silent (inhalations, lip clicks,
   the room) except each word's own sound: its voice and what belongs to it (a final س ف ه going on, a stop's release,
   a س ش ص or ف ح خ ه leading into the next word); YAMNet listens to each stretch first, and one that sounds like
   speech stays and is reported. `--keep-breaths` turns this off.
   Words the speech-to-text misses (since Nov 2026 it writes nothing for Quran recitation: EP004's «وقفة» lost its verse
   and hadith in a re-clean on 18 Nov) are kept: when script words fall between two heard words, that whole stretch is
   speech, never tightened and never silenced ("kept: words the transcript missed" in the report).
4. Studio sound (framework v5 §3.17, tuned on EP001's recording): a steep high-pass at 90 Hz, RNNoise noise removal,
   EQ (the boom at 110 Hz and the boxiness at 450 Hz down, presence at 3.5 kHz and air up), de-esser, compressor, a
   gate that makes the pauses silent, then loudness -16 LUFS with true peak -1.5 dB (two-pass, so the voice keeps its
   dynamics). `--isolate` first sends the recording to ElevenLabs' Voice Isolator (about 1,000 credits a minute of
   audio) for a noisy or echoing room; RNNoise is then skipped.
   The podcast voice (the owner's request, Nov 2026; the default from EP004): what the viewer hears comes from the
   audio-cleanup skill (`.claude/skills/audio-cleanup`, preset podcast) run on the high-passed, RNNoise-cleaned voice:
   warmer (body at 200 Hz), presence at 3 kHz, the top above 14 kHz cut, a gentler 3:1 compressor; then the same gate.
   Every decision (cuts, pauses, breaths) is still taken on the studio chain and the raw voice, so a re-run changes the
   sound and nothing else; the skill's chain runs about 25 ms late, measured on each recording and taken back.
5. Writes audio/<sceneId>.mp3 and audio/timings.json for the studio, with `marks`: when each word of the
   narration starts, so captions, subtitles and on-screen cues land on the word.

Mistakes the rules can't see (a slip like "من نفس الشركة", a half sentence said again later) go in
audio/cuts.json after listening to the report: {"<scene id>": ["words to cut", {"find": "اشتغل في إحدى", "cut": "في"}]}.
A word said wrong is replaced by the same word said right elsewhere in the recording, crossfaded in:
{"find": "أكثر من مليون مليار", "replace": "مليون", "with": "ثلاثين", "from": "أكثر من ثلاثين مليون"}.
"with" can be several words: {"find": "وش قالت اللي", "replace": "وش", "with": "وش لو", "from": "وش لو سوى اللي"}.
A word cut off mid-way ("وقب-", "سو--") is dropped, unless it was a whole word said fast: {"keep": "بتحمي-"}.
A sound the speech-to-text didn't write down as a word (a half word inside the next word's time, "رج-- رجل" heard as
one «رجل»), cut by its time in the recording, in seconds: {"drop": [770.21, 770.98]}. Find the times on the
loudness of work/raw.wav (10 ms steps): cut in a quiet stretch, and leave a natural pause. A breath left beside a cut is
made silent the same way, its time kept as a pause: {"mute": [1137.28, 1137.70]}.

6. Checks: each finished scene is transcribed again; the report lists any script word that can't be heard any more
   (a clipped word, a cut too far) next to the words the owner said differently from the script.

Everything stays in the git-ignored audio/ folder: the owner's voice is never committed. Only the edit is: audio/timings.json
and audio/cuts.json are copied to <episode>/sync/ (no sound in them), so after a reset of the session's machine the
captions and chapters come back with `npm run render -- EP00N --captions`, and the owner's recording, sent again, gives
the same cut with the same cuts.json and `--same-edit` (the speech-to-text changes with time: its punctuation, which sets
how long a pause may be, and the way it spells names).
"""
import hashlib
import json
import os
import re
import subprocess
import sys
import time
import wave
from concurrent.futures import ThreadPoolExecutor
from difflib import SequenceMatcher

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from premium_voice import decode, premium, write  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 48000
PART_GAP = 2.5          # a pause this long is a Booth countdown (a new part) or a retake
PAUSE_CAP = {'end': 0.7, 'comma': 0.45, 'word': 0.3}
LEAD, TAIL = 0.12, 0.30  # room kept before the first and after the last word of a scene
# Breaths: the speech-to-text word edges are right to about ±30–60 ms (checked on spectrograms of EP003), so a guard of
# 60 ms before a word and 80 ms after it stays untouched; the rest of a pause goes down to -40 dB with 12 ms fades.
BREATH_PRE, BREATH_POST, BREATH_FLOOR, BREATH_FADE = 0.06, 0.08, 0.01, 0.012
# The speech-to-text often stretches a word's end over the pause after it, and a breath can hide there: when the voice
# stops early inside the word, 0.18 s after it is kept (a final consonant) and the silence starts there.
BREATH_KEEP = 0.18
# What belongs to a word around its voice (EP003, checked on spectrograms): after it, a last letter that carries on
# (ف ه ة ر…) while it does, a س ش ص hissing on, a stop's release after its closure (the owner's final ت hisses for up
# to 0.15 s); before it, its س ش ص, its ف ح خ ه, its voice starting early. A hiss has its energy above 4 kHz and little
# under 2.5 kHz; a breath is the other way round (and a lip click is short, so it is not let through by a letter).
CARRY_END = set('سشصفثحخهةزذظر') | set('sfhzx')
SIBILANT = set('سشصز') | set('szx')
STOP = set('تطدضكقبجءأ') | set('tdkgbp')
BREATHY_START = set('ثفحخه') | set('fh')
RNNOISE_URL = 'https://raw.githubusercontent.com/GregorR/rnnoise-models/master/somnolent-hogwash-2018-09-01/sh.rnnn'
RNNOISE = os.path.expanduser('~/.cache/channel-studio/rnnoise-sh.rnnn')
# v5 (24 Oct 2026): measured on EP001's recording the voice had ~5 dB too much at 80–150 Hz and ~5 dB too little at
# 2.5–5 kHz, and the room was audible in the pauses; this chain fixes both (EP001 used: high-pass 75 Hz, -3 dB at 220 Hz,
# +2.5 dB at 3.2 kHz, +2 dB above 9 kHz, gate range -18 dB).
GATE = 'agate=threshold=-42dB:ratio=4:range=-26dB:attack=4:release=180:knee=6'  # the gate makes the pauses silent
CHAIN = ('highpass=f=90:poles=2,highpass=f=90:poles=2,{denoise}'
         'equalizer=f=110:t=q:w=1.0:g=-5,equalizer=f=250:t=q:w=1.0:g=-1.5,equalizer=f=450:t=q:w=1.2:g=-2.5,'
         'equalizer=f=3500:t=q:w=1.0:g=4,highshelf=f=9500:g=2.5,deesser=i=0.45,'
         'acompressor=threshold=-24dB:ratio=3:attack=6:release=150:makeup=4dB:knee=4,' + GATE)
# The clearer voice (--voice=clear): measured on EP004's phone recording (10 Nov 2026), the source has almost nothing
# above 11 kHz and 120–500 Hz sits ~15 dB over 1–2 kHz, which is what sounds like an old recorder; the podcast preset
# made the low end heavier still (+21 dB) and cut the top at 14 kHz. This chain takes the boom down (~9 dB at 120–500
# Hz), lifts presence a little, and puts air back above 8 kHz: an exciter makes harmonics of the 5–9 kHz band (it
# cannot recover what was never recorded: a lossless recording does that), a shelf lifts them, the de-esser keeps the
# س and ش soft.
CLEAR = ('lowshelf=f=200:g=-3,equalizer=f=150:t=q:w=1.0:g=-5,equalizer=f=320:t=q:w=1.0:g=-4,equalizer=f=650:t=q:w=1.2:g=-2.5,'
         'equalizer=f=2800:t=q:w=1.0:g=2,equalizer=f=4800:t=q:w=1.2:g=2.5,aexciter=amount=4.5:drive=8:blend=0:freq=5000:ceil=18000,'
         'highshelf=f=7000:g=6,deesser=i=0.55,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=120:makeup=3dB:knee=4,' + GATE)
PODCAST = os.path.join(os.path.dirname(ROOT), '.claude', 'skills', 'audio-cleanup', 'scripts', 'clean_audio.py')
MARK = re.compile(r'\{([^|{}]*)\|([^{}]*)\}')
AR = str.maketrans({'أ': 'ا', 'إ': 'ا', 'آ': 'ا', 'ى': 'ي', 'ة': 'ه', 'ؤ': 'و', 'ئ': 'ي'})


def norm(word):
    word = re.sub(r'[ً-ْـ]', '', word).translate(AR)
    return re.sub(r'[^\w]', '', word)


def spoken_words(narration):
    return re.sub(r'\s+', ' ', MARK.sub(r'\2', narration)).strip().split(' ')


def heard_forms(narration):
    """For each spoken word, the digits the speech-to-text may write instead: «ألفين» of {2009|ألفين وتسعة} → 2009."""
    forms = []
    for chunk in re.findall(r'(?:\{[^{}]*\}|[^\s{}])+', narration):
        n = len(MARK.sub(r'\2', chunk).split())
        forms += [MARK.sub(r'\1', chunk) if '{' in chunk else None] + [None] * (n - 1)
    return forms


def number_tails(narration):
    """For each spoken word: is it the second or a later word of a number said in words («وتسعة» in {2009|ألفين وتسعة})?
    The speech-to-text writes such a number as one group of digits, so those words have nothing to match."""
    out = []
    for chunk in re.findall(r'(?:\{[^{}]*\}|[^\s{}])+', narration):
        n = len(MARK.sub(r'\2', chunk).split())
        out += [False] + [('{' in chunk)] * (n - 1)
    return out


def ffmpeg(*args):
    subprocess.run(['ffmpeg', '-y', '-hide_banner', '-loglevel', 'error', *args], check=True)


def transcribe(path):
    """Word list [{text, start, end}] from ElevenLabs speech-to-text (Arabic, word timestamps)."""
    cmd = ['curl', '-sS', '--max-time', '900', '-X', 'POST', 'https://api.elevenlabs.io/v1/speech-to-text',
           '-F', 'model_id=scribe_v1', '-F', f'file=@{path}', '-F', 'language_code=ara',
           '-F', 'timestamps_granularity=word', '-F', 'tag_audio_events=false']
    if os.environ.get('ELEVENLABS_API_KEY'):
        cmd[1:1] = ['-H', f"xi-api-key: {os.environ['ELEVENLABS_API_KEY']}"]
    for wait in (10, 20, 40, 0):
        out = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
        data = json.loads(out)
        if 'words' in data or not re.search(r'too_many_concurrent_requests|system_busy', out):
            break
        time.sleep(wait)  # four scenes are sent at a time: more than some plans allow at once
    if 'words' not in data:
        sys.exit(f'speech-to-text failed: {out[:300]}')
    return [w for w in data['words'] if w.get('type') == 'word']


def isolate(path, out):
    """The voice alone, from ElevenLabs' Voice Isolator (noise and room echo removed); an mp3 aligned with the input."""
    cmd = ['curl', '-sS', '--max-time', '1800', '-X', 'POST', 'https://api.elevenlabs.io/v1/audio-isolation',
           '-F', f'audio=@{path}', '-o', out, '-w', '%{http_code}']
    if os.environ.get('ELEVENLABS_API_KEY'):
        cmd[1:1] = ['-H', f"xi-api-key: {os.environ['ELEVENLABS_API_KEY']}"]
    code = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout.strip()
    if code != '200':
        sys.exit(f'voice isolator failed ({code}): {open(out, errors="replace").read(300)}')


def read_wav(path):
    with wave.open(path) as w:
        return np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768


def write_wav(path, x):
    with wave.open(path, 'w') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def unstretch(words, x):
    """Where the speech-to-text joins two pieces of a long file, it can give the last word all the time until the next one
    (EP006: 13 s for «واسألهم», 6 s for «الطيارات»: the owner turning the Booth's page). A word much longer than its
    letters need ends where its voice first stops for a third of a second. Also drops the direction marks it writes there."""
    fixed = []
    for w in words:
        w = {**w, 'text': re.sub(r'[\u200e\u200f\u202a-\u202e\u2066-\u2069]', '', w['text'])}
        letters = len(norm(w['text'])) if not re.search(r'\d', w['text']) else 24
        if w['end'] - w['start'] > max(1.1, 0.16 * letters):
            hop = int(0.01 * SR)
            seg = x[int(w['start'] * SR):int(w['end'] * SR)]
            n = len(seg) // hop
            level = np.convolve(np.sqrt((seg[:n * hop].reshape(n, hop) ** 2).mean(1)), np.ones(3) / 3, 'same')
            loud = level > max(10 ** (-46 / 20), 0.06 * np.percentile(level[:80], 90))
            quiet = 0
            for k in range(15, n):
                quiet = 0 if loud[k] else quiet + 1
                if quiet >= 33:
                    end = round(w['start'] + (k - quiet + 1) * 0.01, 3)
                    print(f"  «{w['text']}» at {w['start']:.1f}s: {w['end'] - w['start']:.1f} s in the transcript, {end - w['start']:.2f} s of voice")
                    w['end'] = end
                    break
        fixed.append(w)
    return fixed


def split_parts(words, scenes):
    """Groups of words, one per scene. A long pause followed by words already said is a retake, not a new part.
    When the owner reads straight through (no Booth pauses between parts), the script says where each part starts."""
    groups, cur = [], [words[0]]
    for prev, nxt_i in zip(words, range(1, len(words))):
        nxt = words[nxt_i]
        if nxt['start'] - prev['end'] < PART_GAP:
            cur.append(nxt)
            continue
        ahead = [norm(w['text']) for w in words[nxt_i:nxt_i + 3]]
        back = [norm(w['text']) for w in cur[-30:]]
        hit = next((j for j in range(len(back) - 2) if back[j:j + 3] == ahead), None)
        if hit is not None:  # the owner said it again after a "Mistake" pause: keep only the second take
            del cur[len(cur) - len(back) + hit:]
            cur.append(nxt)
        else:
            groups.append(cur)
            cur = [nxt]
    groups.append(cur)

    def starts_right(group, scene):  # the part opens with (most of) its scene's first three words
        said = [norm(w) for w in spoken_words(scene['narration'])[:3]]
        return sum(same(a, norm(w['text'])) >= 0.6 for a, w in zip(said, group[:3])) >= 2

    if len(groups) == len(scenes) and all(starts_right(g, sc) for g, sc in zip(groups, scenes)):
        return groups
    flat = [w for g in groups for w in g]
    script, forms, first = [], [], []
    for scene in scenes:
        first.append(len(script))
        script += spoken_words(scene['narration'])
        forms += heard_forms(scene['narration'])
    first.append(len(script))
    hit = align(script, flat, forms)
    cuts = []
    for k in range(1, len(scenes)):
        before = [j for j in hit[first[k - 1]:first[k]] if j is not None]
        after = [j for j in hit[first[k]:first[k + 1]] if j is not None]
        if not before or not after:
            sys.exit(f"couldn't find where «{scenes[k]['id']}» starts in the recording")
        lo, hi = max(before), min(after)
        # cut at the longest pause between this part's last word and the next part's first word
        cuts.append(max(range(lo + 1, hi + 1), key=lambda j: flat[j]['start'] - flat[j - 1]['end']) if hi > lo else hi)
    print(f'  {len(groups)} pause-separated part(s) for {len(scenes)} scenes: split where the script says each scene starts')
    bounds = [0, *cuts, len(flat)]
    return [flat[a:b] for a, b in zip(bounds, bounds[1:])]


def find_words(words, phrase):
    """Index of the first word of `phrase` in a list of heard words (spelling may differ a little), or None."""
    fw = [norm(t) for t in phrase.split()]
    return next((i for i in range(len(words) - len(fw) + 1)
                 if all(same(fw[k], norm(words[i + k]['text'])) >= 0.75 for k in range(len(fw)))), None)


def phrase_starts(items, hit, tails, kt, like):
    """--same-edit: when each phrase (the words after a pause) started in the approved edit's finished scene, by the number
    of its first kept word. The median over its first six words, so one word's wrong time doesn't move it."""
    script_word = {}
    for k, j in enumerate(hit):
        if j is not None and not tails[k]:
            script_word.setdefault(j, k)
    opens = [n for n in range(len(items)) if n == 0 or items[n]['cut'] or items[n]['start'] - items[n - 1]['end'] > PAUSE_CAP['word']]
    aim = {}
    for n, end in zip(opens, opens[1:] + [len(items)]):
        at = [like['marks'][script_word[w['j']]] - (kt(w['start']) - kt(items[n]['start'])) for w in items[n:min(end, n + 6)] if w['j'] in script_word]
        if at:
            aim[n] = float(np.median(at))
    return aim


def quietest(x, a, b, length, floor, breath=False):
    """Which `length` seconds to take out of the pause [a, b]: its quietest stretch, or a shorter one when that would take
    sound louder than `floor` with it (the speech-to-text can end a word early, while its last sound still goes on).
    `breath`: the loudest stretch under `floor` instead, so the breath in the middle of the pause goes with it.
    Returns (start, end), or None when less than 60 ms can go."""
    hop = int(0.005 * SR)
    seg = x[int(a * SR):int(b * SR)]
    n = len(seg) // hop
    if n < 12:
        return None
    level = np.convolve((seg[:n * hop].reshape(n, hop) ** 2).mean(1), np.ones(4) / 4, 'same')
    for size in range(min(n, int(length / 0.005)), 11, -1):
        windows = np.lib.stride_tricks.sliding_window_view(level, size)
        fits = np.flatnonzero(windows.max(1) <= floor)
        if len(fits):
            total = windows[fits].sum(1)
            i = fits[int(np.argmax(total) if breath else np.argmin(total))]
            return a + i * 0.005, a + (i + size) * 0.005
    return None


def plan_cuts(group, narration, x, cuts=(), heard=(), like=None):
    """Kept spans [(start, end[, crossfade])] in seconds for one scene, what was removed, the kept words, and the stretches
    to leave alone. `like`: this scene in the approved edit (sync/timings.json), whose pauses to follow (--same-edit)."""
    said = [norm(w) for w in spoken_words(narration)]

    def in_script(seq):  # the phrase is in the script (spelling may differ a little: وحدة / واحدة)
        return any(all(same(said[i + k], seq[k]) >= 0.75 for k in range(len(seq))) for i in range(len(said) - len(seq) + 1))

    keep, removed = list(group), []
    # A word cut off half-way ("وقب-", "سو--"): the owner stopped and said it again. Unless audio/cuts.json says
    # {"keep": "بتحمي-"}: a whole word said fast that the speech-to-text took for a cut-off one (EP004).
    held = {norm(c['keep']) for c in cuts if isinstance(c, dict) and 'keep' in c}
    drops = [c['drop'] for c in cuts if isinstance(c, dict) and 'drop' in c and group[0]['start'] <= c['drop'][0] <= group[-1]['end']]
    cuts = [c for c in cuts if not (isinstance(c, dict) and ('keep' in c or 'drop' in c or 'mute' in c))]
    for w in [w for w in keep if re.search(r'[-–—]+$', w['text'].rstrip('،,.؟?!:')) and norm(w['text']) not in held]:
        removed.append(('false start', w['start'], w['text']))
        keep.remove(w)
    # A word said wrong, replaced by the same word said right elsewhere (audio/cuts.json "replace"/"with"/"from").
    patches = {}
    for c in [c for c in cuts if isinstance(c, dict) and 'replace' in c]:
        at, src = find_words(keep, c['find']), find_words(heard, c['from'])
        if at is None or src is None:
            print(f"  ! patch not found: «{c['find'] if at is None else c['from']}»")
            continue
        t = keep[at + [norm(w) for w in c['find'].split()].index(norm(c['replace']))]
        said_right, right = [norm(w) for w in c['from'].split()], [norm(w) for w in c['with'].split()]
        s = src + next(o for o in range(len(said_right)) if said_right[o:o + len(right)] == right)
        e = s + len(right) - 1
        g = group.index(t)
        # cut both words at the middle of the short gaps around them, so the joins fall between words
        patches[id(t)] = {'src': (max((heard[s - 1]['end'] + heard[s]['start']) / 2, heard[s]['start'] - 0.12), min((heard[e]['end'] + heard[e + 1]['start']) / 2, heard[e]['end'] + 0.12)),
                          'cuts': ((group[g - 1]['end'] + t['start']) / 2, (t['end'] + group[g + 1]['start']) / 2)}
        removed.append(('patch', t['start'], f"{t['text']} → {c['with']} from {heard[s]['start']:.1f}s"))
    cuts = [c for c in cuts if not (isinstance(c, dict) and 'replace' in c)]
    # Cuts chosen after listening (audio/cuts.json): find the words in what was heard, drop the `cut` part.
    for c in cuts:
        find, cut = (c['find'], c['cut']) if isinstance(c, dict) else (c, c)
        fw, cw = [norm(t) for t in find.split()], [norm(t) for t in cut.split()]
        off = next((o for o in range(len(fw) - len(cw) + 1) if fw[o:o + len(cw)] == cw), 0)
        at = next((i for i in range(len(keep) - len(fw) + 1) if all(same(fw[k], norm(keep[i + k]['text'])) >= 0.75 for k in range(len(fw)))), None)
        if at is None:
            print(f'  ! cut not found: «{find}»')
            continue
        removed.append(('cut', keep[at + off]['start'], ' '.join(w['text'] for w in keep[at + off:at + off + len(cw)])))
        del keep[at + off:at + off + len(cw)]
    # A word (or 2-3 words) said twice by accident, not doubled in the script: drop the first one.
    for n in (3, 2, 1):
        i = 0
        while i + 2 * n <= len(keep):
            a = [norm(w['text']) for w in keep[i:i + n]]
            if a == [norm(w['text']) for w in keep[i + n:i + 2 * n]] and not in_script(a + a):
                removed.append(('repeat', keep[i]['start'], ' '.join(w['text'] for w in keep[i:i + n])))
                del keep[i:i + n]
            else:
                i += 1
    kept = {id(w) for w in keep}
    # Words the speech-to-text didn't write down at all (a verse recited, a hadith: since Nov 2026 it skips Quran
    # recitation): the script expects them between two heard words, so that stretch is speech, not a pause. It is kept
    # whole: never tightened, never silenced as a breath (EP004's «وقفة» lost its verse and hadith before this, 18 Nov).
    script, tails = spoken_words(narration), number_tails(narration)
    hit = hear(narration, group)
    protect = []
    for k, j in enumerate(hit):
        if j is not None or not norm(script[k]) or tails[k]:
            continue
        before = max((hit[q] for q in range(k) if hit[q] is not None), default=None)
        after = min((hit[q] for q in range(k + 1, len(hit)) if hit[q] is not None), default=None)
        a = group[before]['end'] if before is not None else group[0]['start']
        b = group[after]['start'] if after is not None else group[-1]['end']
        if b - a > PAUSE_CAP['end'] and (a, b) not in protect:
            protect.append((a, b))
            removed.append(('kept: words the transcript missed', a, f'{b - a:.2f}s'))
    # Each kept word, with the stretch of audio removed just before it (dropped words, or the first half of a stutter).
    items, pending = [], None
    for j, w in enumerate(group):
        if id(w) not in kept:
            pending = [w['start'], w['end']] if pending is None else [pending[0], w['end']]
            continue
        start, cut = w['start'], pending
        m = re.match(r'^([^-]+)-(.+)$', w['text'])
        by_ear = any(a < w['end'] and b > w['start'] for a, b in drops)  # cut by time in cuts.json already
        if m and not by_ear and norm(m.group(2)).startswith(norm(m.group(1))):  # a stutter: restart at the quietest point of its first half
            lo, hi, hop = int(w['start'] * SR), int((w['start'] + 0.6 * (w['end'] - w['start'])) * SR), int(0.01 * SR)
            rms = [np.sqrt(np.mean(x[i:i + hop] ** 2)) for i in range(lo, hi - hop, hop)]
            if rms:
                start = (lo + int(np.argmin(rms)) * hop) / SR
                cut = [w['start'] if cut is None else cut[0], start]
                removed.append(('stutter', w['start'], w['text']))
        items.append({'start': start, 'end': w['end'], 'text': w['text'], 'cut': cut, 'j': j, **patches.get(id(w), {})})
        pending = None

    def kt(t):  # a time in the recording, without the stretches cut by time before it
        return t - sum(min(max(t - a, 0.0), b - a) for a, b in drops)

    def away(t, h, way):  # the time h seconds of kept sound before (way -1) or after (+1) t
        r = t + way * h
        while h - abs(kt(t) - kt(r)) > 1e-6:
            r += way * (h - abs(kt(t) - kt(r)))
        return r

    aim = phrase_starts(items, hit, tails, kt, like) if like else {}
    power = [np.mean(x[int(w['start'] * SR):int(w['end'] * SR)] ** 2) for w in items if w['end'] - w['start'] > 0.05]
    floor = float(np.median(power)) / 100 if power else 0.0  # 20 dB under this scene's words
    first = items[0]
    spans = [[first['start'] if first['cut'] else first['start'] - LEAD, first['end']]]
    for n, (prev, cur) in enumerate(zip(items, items[1:]), 1):
        tail = prev['text'][-1:]
        cap = PAUSE_CAP['end'] if tail in '؟?.!' else PAUSE_CAP['comma'] if tail in '،,:؛' else PAUSE_CAP['word']
        if cur.get('src'):  # the replacement word, crossfaded in, then the line goes on after the wrong word
            spans[-1][1] = max(spans[-1][0], min(cur['cuts'][0], prev['end'] + cap / 2))
            spans += [[*cur['src'], True], [cur['cuts'][1], cur['cuts'][1], True]]
            continue
        if cur['cut']:
            r0, r1 = cur['cut']
            before, after = min(cap / 2, max(0.0, r0 - prev['end'])), min(cap / 2, max(0.0, cur['start'] - r1))
            spans[-1][1] = prev['end'] + before
            spans.append([cur['start'] - after, cur['end']])
            continue
        gap = cur['start'] - prev['end']
        if n in aim:  # the approved edit's pause here, whatever today's punctuation says
            pause, raw_pause = kt(cur['start']) - kt(prev['end']), cur['start'] - prev['end']
            cap = max(0.12, aim[n] - sum(kt(b) - kt(a) for a, b, *_ in spans[:-1]) - (kt(prev['end']) - kt(spans[-1][0])))
            out = None
            if pause < raw_pause - 1e-6 and pause > cap + 0.02:  # words cut by time in this pause: the same room on both sides
                out = away(prev['end'], cap / 2, 1), away(cur['start'], cap / 2, -1)
            elif abs(pause - raw_pause) <= 1e-6:
                out = quietest(x, prev['end'] + 0.02, cur['start'] - 0.05, pause - cap, floor)
                if pause - cap - (out[1] - out[0] if out else 0) > 0.1:  # a breath is in the way (12 dB louder allowed): take it out
                    out = quietest(x, prev['end'] + 0.14, cur['start'] - 0.07, pause - cap, floor * 16, True) or out
            if out:
                spans[-1][1] = out[0]
                spans.append([out[1], cur['end']])
                removed.append(('pause', prev['end'], round(out[1] - out[0], 2)))
            else:
                spans[-1][1] = cur['end']
            continue
        if gap > cap and not any(a - 0.05 <= prev['end'] and cur['start'] <= b + 0.05 for a, b in protect):
            spans[-1][1] = max(spans[-1][0], prev['end'] + cap / 2)
            spans.append([cur['start'] - cap / 2, cur['end']])
            removed.append(('pause', prev['end'], round(gap - cap, 2)))
        else:
            spans[-1][1] = cur['end']
    spans[-1][1] += TAIL
    if like:  # the scene as long as in the approved edit, to the MP3 frame (24 ms; the encoder adds one and rounds up)
        spans[-1][1] += max(0.1 - TAIL, like['duration'] - 0.036 - sum(kt(b) - kt(a) for a, b, *_ in spans))
    for a, b in drops:  # cut by time (audio/cuts.json "drop"): the spans lose [a, b], with the usual 8 ms fades
        spans = [p for s in spans for p in ([s] if s[1] <= a or s[0] >= b else
                                            ([[s[0], a, *s[2:]]] if s[0] < a else []) + ([[b, s[1]]] if s[1] > b else []))]
        removed.append(('drop', a, f'{b - a:.2f}s'))
    return spans, removed, items, protect


def lag_behind(ref, y, hop=SR // 1000):
    """How many samples y runs behind ref, from their loudness envelopes in 1 ms steps (an EQ turns the phase, so the
    waveforms themselves don't line up, but the envelopes do), measured at five places and taken as the median."""
    n = min(len(ref), len(y)) // hop
    env = lambda v: np.log(np.sqrt((v[:n * hop].reshape(n, hop) ** 2).mean(1)) + 1e-5)
    ea, eb = env(ref), env(y)
    lags = []
    for start in np.linspace(0.1, 0.8, 5) * n:
        s, length = int(start), min(6000, n // 8)
        u = ea[s:s + length] - ea[s:s + length].mean()
        scores = []
        for lag in range(-60, 61):
            v = eb[max(0, s + lag):max(0, s + lag) + length]
            if len(v) < length:
                continue
            v = v - v.mean()
            scores.append((np.dot(u, v) / (np.sqrt(np.dot(u, u) * np.dot(v, v)) + 1e-9), lag))
        if scores:
            lags.append(max(scores)[1])
    return int(np.median(lags)) * hop if lags else 0


def clear_voice(source, denoise, work, studio_x):
    """The clearer voice (--voice=clear): the high-passed, RNNoise-cleaned voice through CLEAR, lined up with the studio
    chain the same way as the podcast voice."""
    voice = os.path.join(work, 'clear.wav')
    ffmpeg('-i', source, '-af', f'highpass=f=80:poles=2,highpass=f=80:poles=2,{denoise}{CLEAR}', '-ac', '1', '-ar', str(SR),
           '-c:a', 'pcm_s16le', voice)
    y = read_wav(voice)
    lag = lag_behind(studio_x, y)
    y = np.concatenate([y[lag:], np.zeros(lag, np.float32)]) if lag > 0 else np.concatenate([np.zeros(-lag, np.float32), y[:len(y) + lag]])
    return np.pad(y, (0, max(0, len(studio_x) - len(y))))[:len(studio_x)]


def premium_voice(recording, work, studio_x):
    """The clear podcast voice (premium_voice.py), lined up with the studio chain like the others. Two minutes for a whole
    episode, so it is made again only for another recording or after a change to premium_voice.py."""
    out, note = os.path.join(work, 'premium.wav'), os.path.join(work, 'premium.json')
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'premium_voice.py'), 'rb') as f:
        made = {'source': os.path.abspath(recording), 'chain': hashlib.sha256(f.read()).hexdigest()}
    if os.path.exists(out) and os.path.exists(note) and json.load(open(note)) == made:
        y = decode(out)
    else:
        y = premium(recording, work, out)
        json.dump(made, open(note, 'w'))
    lag = lag_behind(studio_x, y)
    y = np.concatenate([y[lag:], np.zeros(lag, np.float32)]) if lag > 0 else np.concatenate([np.zeros(-lag, np.float32), y[:len(y) + lag]])
    return np.pad(y, (0, max(0, len(studio_x) - len(y))))[:len(studio_x)].astype(np.float32)


def podcast_voice(source, denoise, work, studio_x):
    """The podcast voice: the high-passed, RNNoise-cleaned voice through the audio-cleanup skill's podcast preset, then
    the gate; shifted back by the skill chain's delay so it lines up with the studio chain sample for sample."""
    pre = os.path.join(work, 'denoised.wav')
    ffmpeg('-i', source, '-af', f'highpass=f=90:poles=2,highpass=f=90:poles=2,{denoise}anull', '-ac', '1', '-ar', str(SR),
           '-c:a', 'pcm_s16le', pre)
    shaped = os.path.join(work, 'podcast.wav')
    subprocess.run([sys.executable, PODCAST, pre, '--preset', 'podcast', '--output', shaped, '-q'], check=True,
                   stdout=subprocess.DEVNULL)
    voice = os.path.join(work, 'voice.wav')
    ffmpeg('-i', shaped, '-af', GATE, '-ac', '1', '-ar', str(SR), '-c:a', 'pcm_s16le', voice)
    y = read_wav(voice)
    lag = lag_behind(studio_x, y)
    y = np.concatenate([y[lag:], np.zeros(lag, np.float32)]) if lag > 0 else np.concatenate([np.zeros(-lag, np.float32), y[:len(y) + lag]])
    print(f'podcast voice: the skill chain ran {lag / SR * 1000:.0f} ms late, taken back')
    return np.pad(y, (0, max(0, len(studio_x) - len(y))))[:len(studio_x)]


def assemble(x, spans, quiet=()):
    """The kept spans one after another. A cut sits in a pause: 8 ms fades. A span marked True joins mid-line (a
    replacement word): a 10 ms equal-power crossfade with the piece before it. `quiet`: this scene's breaths, silenced
    (only in this scene's audio: its tail may run into the next scene's first word, which must stay whole there)."""
    fade, h = int(0.008 * SR), int(0.005 * SR)
    ramp = np.linspace(0, 1, fade, dtype=np.float32)
    rise = np.sin(np.linspace(0, np.pi / 2, 2 * h, dtype=np.float32))
    y = np.zeros(0, dtype=np.float32)
    for k, (a, b, *flag) in enumerate(spans):
        join_in = bool(flag and flag[0]) and len(y) >= 2 * h
        join_out = k + 1 < len(spans) and len(spans[k + 1]) > 2 and spans[k + 1][2]
        i = max(0, int(a * SR) - (h if join_in else 0))
        seg = x[i:min(len(x), int(b * SR) + (h if join_out else 0))].copy()
        g = np.ones(len(seg), dtype=np.float32)
        for qa, qb in quiet:
            duck(g, qa, qb, i)
        seg *= g
        if len(seg) > 2 * fade and not join_in:
            seg[:fade] *= ramp
        if len(seg) > 2 * fade and not join_out:
            seg[-fade:] *= ramp[::-1]
        if join_in and len(seg) >= 2 * h:
            y[-2 * h:] = y[-2 * h:] * rise[::-1] + seg[:2 * h] * rise
            seg = seg[2 * h:]
        y = np.concatenate([y, seg])
    return y


def voicing(x, times):
    """For each time t, is the voice vibrating in the 30 ms from t (a vowel, م ن ل و ي…, not a breath or س ش ف)?
    The autocorrelation peak at a pitch of 70–400 Hz, corrected for the window, above 0.45 on a frame loud enough."""
    n, lo, hi = int(0.03 * SR), int(SR / 400), int(SR / 70)
    w = np.hanning(n).astype(np.float32)
    idx = np.clip((np.asarray(times) * SR).astype(int), 0, len(x) - n)
    frames = x[idx[:, None] + np.arange(n)] * w
    r = np.fft.irfft(np.abs(np.fft.rfft(frames, 2 * n, axis=1)) ** 2, axis=1)[:, :hi + 1]
    rw = np.fft.irfft(np.abs(np.fft.rfft(w, 2 * n)) ** 2)[:hi + 1]
    peak = ((r[:, lo:] / (r[:, :1] + 1e-12)) / (rw[lo:] / rw[0])).max(1)
    return (peak > 0.45) & (np.sqrt((frames ** 2).mean(1)) > 10 ** (-50 / 20))


def sounds(x, times):
    """For each time, in the 30 ms from it: voiced (as voicing()), loud enough to hear (-50 dB), a hiss (above)."""
    n, lo, hi = int(0.03 * SR), int(SR / 400), int(SR / 70)
    w = np.hanning(n).astype(np.float32)
    idx = np.clip((np.asarray(times) * SR).astype(int), 0, len(x) - n)
    frames = x[idx[:, None] + np.arange(n)] * w
    spec = np.abs(np.fft.rfft(frames, 2 * n, axis=1)) ** 2
    r = np.fft.irfft(spec, axis=1)[:, :hi + 1]
    rw = np.fft.irfft(np.abs(np.fft.rfft(w, 2 * n)) ** 2)[:hi + 1]
    peak = ((r[:, lo:] / (r[:, :1] + 1e-12)) / (rw[lo:] / rw[0])).max(1)
    sound = np.sqrt((frames ** 2).mean(1)) > 10 ** (-50 / 20)
    f = np.fft.rfftfreq(2 * n, 1 / SR)
    total = spec[:, (f >= 300) & (f < 12000)].sum(1) + 1e-12
    hiss = (spec[:, f >= 4000].sum(1) / total >= 0.3) & (spec[:, (f >= 300) & (f < 2500)].sum(1) / total <= 0.2)
    return (peak > 0.45) & sound, sound, hiss & sound


def steady(v, n=3):
    """Only the voiced frames in runs of n or more: a breath can have a frame or two that look voiced."""
    edges = np.diff(np.concatenate([[0], v.astype(int), [0]]))
    out = np.zeros(len(v), bool)
    for s, e in zip(np.nonzero(edges == 1)[0], np.nonzero(edges == -1)[0]):
        if e - s >= n:
            out[s:e] = True
    return out


def letter(text, last):
    t = [c for c in text if c.isalnum()]
    return t[-1 if last else 0].lower() if t else ''


def word_end(x, w):
    """(where the word's voice stops, where its own sound after it stops, whether the voice runs past the transcript's
    end), or None when it has no steady voice to go by."""
    ts = np.arange(w['start'], w['end'] + 0.25, 0.01)
    v = steady(sounds(x, ts)[0])
    k = min(len(ts) - 1, int(round((w['end'] - w['start']) / 0.01)))
    past = bool(v[k])
    if past:
        k += int(np.argmin(v[k:])) if not v[k:].all() else len(v) - k
    elif v[:k].any():
        k = int(np.nonzero(v[:k])[0][-1]) + 1
    else:
        return None
    t0 = ts[k - 1] + 0.03
    tt = t0 + np.arange(0, 0.35, 0.01)
    _, sound, hiss = sounds(x, tt)
    ch = letter(w['text'], True)
    carry, sib, stop = ch in CARRY_END, ch in SIBILANT, ch in STOP
    end, released = t0, False
    for i, t in enumerate(tt):
        if hiss[i] and (sib or stop) and t < end + 0.02:      # a final س ش ص hissing on, a stop's hissed release
            end = t + 0.03
        elif hiss[i] and stop and not released and t < t0 + 0.15:  # that release, after the stop's closure
            end, released = t + 0.03, True
        elif carry and sound[i] and t < end + 0.02:            # a last letter that carries on, while it does
            end = t + 0.03
        elif t >= end + 0.15:
            break
    return t0, end, past


def word_start(x, w, limit):
    """Where the silence before a word must end: a guard before the transcript's start or the voice just before it,
    and earlier while the word's own voice, its س ش ص or its ف ث ح خ ه lead into it unbroken (not before `limit`)."""
    v = voicing(x, w['start'] - 0.03 - np.arange(25) * 0.01)
    b = min(w['start'] - BREATH_PRE, w['start'] - 0.01 * int(np.argmin(v) if not v.all() else 25) - 0.05)
    ts = np.arange(max(limit, w['start'] - 0.45), w['end'], 0.01)
    if len(ts) < 4:
        return b
    v, sound, hiss = sounds(x, ts)
    v = steady(v)
    first = np.nonzero(v & (ts >= w['start'] - 0.1))[0]
    if not len(first):
        return b
    first = int(first[0])
    start = ts[first]
    ch = letter(w['text'], False)
    sib, breathy = ch in SIBILANT, ch in SIBILANT or ch in BREATHY_START
    for j in range(first - 1, -1, -1):
        if ts[j] + 0.03 < start - 0.02:                          # a gap: what is before it is not this word's
            break
        if sib and hiss[j] and ts[j] >= ts[first] - 0.35:
            start = ts[j]
        elif (v[j] or (breathy and sound[j])) and ts[j] >= ts[first] - 0.15:
            start = ts[j]
    return min(b, start - 0.03)


def breath_gaps(x, items, lo, hi):
    """The stretches of one scene to make silent: from where each word's own sound ends to where the next one's starts
    (and before the first word, after the last). Around a word: its voice (steady: a breath can have a voiced frame),
    then what belongs to it (word_end, word_start), and at least a guard after the transcript's end or after the voice
    when that stopped early inside the word (a breath can hide in a stretched word end)."""
    out = []
    for prev, cur in [(None, items[0]), *zip(items, items[1:]), (items[-1], None)]:
        if (prev and prev.get('src')) or (cur and cur.get('src')):
            continue  # around a replacement word the joins are crossfades: leave them alone
        a = lo if prev is None else prev['end'] + BREATH_POST
        b = hi if cur is None else word_start(x, cur, prev['end'] if prev else lo)
        if prev is not None:
            end = word_end(x, prev)
            if end is not None:
                t0, own, past = end
                if past:   # the voice goes on past the transcript's end: keep it, and what follows it
                    a = max(a, own, t0 + 0.01)
                else:      # the voice stopped inside the word: a final consonant's worth after it, or its own sound
                    a = max(min(a, max(t0 + BREATH_KEEP, prev['start'] + 0.1)), own)
        if b - a >= 0.05:
            out.append((a, b))
    return out


class SpeechCheck:
    """YAMNet (06-tools/listen_check.py): how much a stretch of the recording sounds like speech (0–1)."""

    def __init__(self, x):
        try:
            import listen_check
            self.it, labels = listen_check.model()
        except Exception as e:  # noqa: BLE001 (the check is optional: without it every pause is silenced)
            print(f'  (no speech check: {e})')
            self.it = None
            return
        self.speech = labels.index('Speech')
        self.inp, self.out = self.it.get_input_details()[0]['index'], self.it.get_output_details()[0]['index']
        self.x16 = x[::3].astype(np.float32)  # 48 → 16 kHz: enough to tell speech from breath

    def __call__(self, a, b):
        if self.it is None:
            return 0.0
        seg = self.x16[int(a * 16000):int(b * 16000)][:15600]
        pad = np.zeros(15600, dtype=np.float32)
        pad[(15600 - len(seg)) // 2:(15600 - len(seg)) // 2 + len(seg)] = seg
        self.it.set_tensor(self.inp, pad)
        self.it.invoke()
        return float(self.it.get_tensor(self.out)[0][self.speech])


def duck(g, a, b, start=0):
    """Gain down to BREATH_FLOOR between a and b seconds, with cosine fades inside the stretch; g[0] is sample `start`."""
    i, j, f = int(a * SR), int(b * SR), int(BREATH_FADE * SR)
    if j - i < 2 * f or j <= start or i >= start + len(g):
        return
    t = np.arange(max(i, start), min(j, start + len(g)))
    ramp = np.minimum(np.minimum(t - i, j - t) / f, 1.0)  # 0 at the edges of the stretch, 1 inside it
    g[t - start] = np.minimum(g[t - start], 1 - (1 - BREATH_FLOOR) * (1 - np.cos(np.pi * ramp)) / 2)


def loudnorm(src, dst):
    probe = subprocess.run(['ffmpeg', '-hide_banner', '-i', src, '-af', 'loudnorm=I=-16:TP=-1.5:LRA=7:print_format=json',
                            '-f', 'null', '-'], capture_output=True, text=True).stderr
    m = json.loads(probe[probe.rindex('{'):probe.rindex('}') + 1])
    with wave.open(src) as w:
        short = w.getnframes() / w.getframerate() < 8
    if short:  # a line of a few seconds: loudnorm can't settle (EP003's 2.4 s walk2 stayed 3.5 dB quiet), so a gain + limiter
        af = f"volume={-16 - float(m['input_i']):.2f}dB,alimiter=limit={10 ** (-2 / 20):.4f}:attack=5:release=50:level=false:latency=true"
    else:
        af = (f"loudnorm=I=-16:TP=-1.5:LRA=7:linear=true:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
              f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}")
    ffmpeg('-i', src, '-af', af, '-ar', str(SR), '-c:a', 'libmp3lame', '-b:a', '192k', dst)


# Names the speech-to-text may write in Latin letters, so they still match the Arabic script.
LATIN = {'whatsapp': 'واتساب', 'facebook': 'فيسبوك', 'instagram': 'انستغرام', 'yahoo': 'ياهو', 'google': 'قوقل',
         'microsoft': 'مايكروسوفت', 'windows': 'ويندوز', 'uber': 'اوبر', 'twitter': 'تويتر', 'linkedin': 'لينكدان',
         'brian': 'براين', 'jan': 'يان', 'koum': 'كوم', 'forbes': 'فوربس', 'menu': 'منيو', 'kodak': 'كوداك',
         'cash': 'كاش', 'volvo': 'فولفو', 'ipad': 'ايباد', 'foodics': 'فودكس', 'plus': 'بلس', 'volkswagen': 'فولكس',
         'careem': 'كريم', 'captain': 'كابتن', 'cashier': 'كاشير', 'cafe': 'كافيه', 'café': 'كافيه', '100': 'ميه'}


def same(a, b):
    """How alike two normalised words are (0-1): spelling differences such as تسعطعش / تسعطعشر still match."""
    a, b = LATIN.get(a.lower(), a), LATIN.get(b.lower(), b)
    return 1.0 if a == b else SequenceMatcher(None, a, b).ratio()


def align(script, words, forms=None):
    """For each script word, the index of the heard word it matches (fuzzy Needleman-Wunsch, in order), or None.
    `forms` are other ways a word may be heard (digits for a number)."""
    a, b = [norm(w) for w in script], [norm(w['text']) for w in words]
    alt = [norm(f) if f else None for f in (forms or [None] * len(a))]
    n, m = len(a), len(b)
    # a similar word pair scores up to +2, a skipped word -0.6
    score = [[0.0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        score[i][0] = -0.6 * i
    for j in range(1, m + 1):
        score[0][j] = -0.6 * j
    sims = [[max(same(a[i], b[j]), same(alt[i], b[j]) if alt[i] else 0.0) for j in range(m)] for i in range(n)]
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            sim = sims[i - 1][j - 1]
            score[i][j] = max(score[i - 1][j - 1] + (2 * sim if sim >= 0.6 else -1), score[i - 1][j] - 0.6, score[i][j - 1] - 0.6)
    hit, i, j = [None] * n, n, m
    while i > 0 and j > 0:
        sim = sims[i - 1][j - 1]
        if sim >= 0.6 and abs(score[i][j] - (score[i - 1][j - 1] + 2 * sim)) < 1e-9:
            hit[i - 1] = j - 1
            i, j = i - 1, j - 1
        elif abs(score[i][j] - (score[i - 1][j] - 0.6)) < 1e-9:
            i -= 1
        else:
            j -= 1
    return hit


def hear(narration, words):
    """align() for a scene's narration, foreign names included. Since Dec 2026 the speech-to-text writes them in Latin
    letters ("Toyota", "MIT", "Harvey Mackay") and small numbers in digits ("10", "بـ 70"), which no spelling can match to
    «تويوتا» or «عشر»: script words left without a match are paired, in order, with the Latin or digit words heard in the
    same place."""
    hit, tails = align(spoken_words(narration), words, heard_forms(narration)), number_tails(narration)
    k = 0
    while k < len(hit):
        if hit[k] is not None:
            k += 1
            continue
        e = k
        while e < len(hit) and hit[e] is None:
            e += 1
        lo, hi = hit[k - 1] + 1 if k else 0, hit[e] if e < len(hit) else len(words)
        free = [j for j in range(lo, hi) if re.search(r'[A-Za-z0-9]', words[j]['text'])]
        gap = [q for q in range(k, e) if not tails[q]]  # «وخمسين» of {1955|…} has nothing to match
        for n, q in enumerate(gap if free else []):
            hit[q] = free[n * len(free) // len(gap)]
        k = e
    return hit


def marks_for(narration, words, duration):
    """Seconds at which each spoken word of the narration starts, aligned to what was heard."""
    hit = hear(narration, words)
    n = len(hit)
    times = [None if j is None else words[j]['start'] for j in hit]
    known = [k for k, t in enumerate(times) if t is not None]
    if not known:
        return [round(duration * k / n, 3) for k in range(n)]
    for k in range(n):
        if times[k] is None:
            lo = max((q for q in known if q < k), default=None)
            hi = min((q for q in known if q > k), default=None)
            if lo is None:
                times[k] = max(0.0, times[hi] - 0.35 * (hi - k))
            elif hi is None:
                times[k] = min(duration, times[lo] + 0.35 * (k - lo))
            else:
                times[k] = times[lo] + (times[hi] - times[lo]) * (k - lo) / (hi - lo)
    return [round(t, 3) for t in times]


def keep_edit(ep_dir):
    """Copy the edit (timings and cuts, no sound) to the committed sync/ folder."""
    sync = os.path.join(ep_dir, 'sync')
    os.makedirs(sync, exist_ok=True)
    for name in ('timings.json', 'cuts.json'):
        src = os.path.join(ep_dir, 'audio', name)
        if os.path.exists(src):
            with open(src, encoding='utf-8') as f, open(os.path.join(sync, name), 'w', encoding='utf-8') as g:
                g.write(f.read())


def remark(episode_id):
    """Recompute only the word marks from the saved transcripts (after a small change to a scene's narration)."""
    ep_dir = os.path.join(ROOT, '03-episodes', episode_id)
    audio = os.path.join(ep_dir, 'audio')
    timings = json.load(open(os.path.join(audio, 'timings.json')))
    for scene in json.load(open(os.path.join(ep_dir, 'episode.json'), encoding='utf-8'))['scenes']:
        stt = os.path.join(audio, 'work', f"{scene['id']}.stt.json")
        if scene['id'] in timings and os.path.exists(stt):
            t = timings[scene['id']]
            t['marks'] = marks_for(scene['narration'], json.load(open(stt)), t['duration'])
    json.dump(timings, open(os.path.join(audio, 'timings.json'), 'w'), indent=2)
    keep_edit(ep_dir)
    print('marks updated')


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if len(args) == 1 and '--marks' in sys.argv:
        return remark(args[0])
    if len(args) < 2:
        sys.exit(__doc__)
    episode_id, recording = args[0], args[1]
    use_isolator = '--isolate' in sys.argv
    ep_dir = os.path.join(ROOT, '03-episodes', episode_id)
    audio = os.path.join(ep_dir, 'audio')
    work = os.path.join(audio, 'work')
    os.makedirs(work, exist_ok=True)
    scenes = json.load(open(os.path.join(ep_dir, 'episode.json'), encoding='utf-8'))['scenes']
    scenes = [s for s in scenes if s.get('narration')]

    raw = os.path.join(work, 'raw.wav')
    # a phone's mp3 holds peaks up to 3 dB over full scale: opened as 16-bit samples they are cut flat, and the voice turns
    # harsh (EP004-EP005 lost them this way), so the level comes down first when it has to
    # (decode() also picks the clearer microphone when a stereo file holds two)
    sound = decode(recording)
    write(raw, sound * min(1.0, 0.97 / float(np.abs(sound).max())))
    del sound
    stt_cache = os.path.join(work, 'stt.json')
    if os.path.exists(stt_cache) and json.load(open(stt_cache)).get('source') == os.path.abspath(recording):
        words = json.load(open(stt_cache))['words']
    else:
        print('listening (speech-to-text)…')
        words = transcribe(recording)
        json.dump({'source': os.path.abspath(recording), 'words': words}, open(stt_cache, 'w'), ensure_ascii=False)

    if not os.path.exists(RNNOISE):
        os.makedirs(os.path.dirname(RNNOISE), exist_ok=True)
        subprocess.run(['curl', '-sSfL', '--max-time', '120', RNNOISE_URL, '-o', RNNOISE], check=False)
    denoise = f'arnndn=m={RNNOISE}:mix=0.92,' if os.path.exists(RNNOISE) else 'afftdn=nr=12:nf=-44:tn=1,'
    source = raw
    if use_isolator:
        source = os.path.join(work, 'isolated.mp3')
        if not os.path.exists(source):
            print('isolating the voice (ElevenLabs Voice Isolator)…')
            isolate(raw, source)
        denoise = ''
    studio = os.path.join(work, 'studio.wav')
    ffmpeg('-i', source, '-af', CHAIN.format(denoise=denoise), '-ac', '1', '-ar', str(SR), '-c:a', 'pcm_s16le', studio)
    x = read_wav(studio)
    words = unstretch(words, x)
    x0 = read_wav(raw)  # the unprocessed voice: what the voicing and the speech check listen to
    # what the viewer hears: the podcast voice (default), the clearer voice (--voice=clear) or the studio chain itself
    # (--voice=studio, EP001–EP003)
    number = int((re.findall(r'\d+', episode_id) or ['0'])[0])
    voice = next((a.split('=')[1] for a in sys.argv if a.startswith('--voice=')), 'premium' if number >= 6 else 'podcast')
    heard_voice = (premium_voice(recording, work, x) if voice == 'premium' else x if voice == 'studio' else clear_voice(source, denoise, work, x) if voice == 'clear'
                   else podcast_voice(source, denoise, work, x))

    timings, report = {}, []
    old_file = os.path.join(audio, 'timings.json')
    old = json.load(open(old_file)) if os.path.exists(old_file) else {}
    cuts_file = os.path.join(audio, 'cuts.json')
    kept_cuts = os.path.join(ep_dir, 'sync', 'cuts.json')
    if not os.path.exists(cuts_file) and os.path.exists(kept_cuts):  # after a reset: the cuts chosen last time
        with open(kept_cuts, encoding='utf-8') as f, open(cuts_file, 'w', encoding='utf-8') as g:
            g.write(f.read())
        print('cuts from sync/cuts.json')
    cuts = json.load(open(cuts_file, encoding='utf-8')) if os.path.exists(cuts_file) else {}
    check = SpeechCheck(x0) if '--keep-breaths' not in sys.argv else None
    like = json.load(open(os.path.join(ep_dir, 'sync', 'timings.json'))) if '--same-edit' in sys.argv else {}
    breaths, parts = {}, []

    def finish(scene_id):
        """One scene's loudness, length and transcript (the slow part: four scenes at a time)."""
        final = os.path.join(audio, f'{scene_id}.mp3')
        loudnorm(os.path.join(work, f'{scene_id}.wav'), final)
        dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', final],
                                   capture_output=True, text=True).stdout)
        stt = os.path.join(work, f'{scene_id}.stt.json')
        if '--reuse-stt' in sys.argv and os.path.exists(stt) and abs(old.get(scene_id, {}).get('duration', -1) - dur) < 0.02:
            return dur, json.load(open(stt))  # same cuts, same length (only the sound changed): the words haven't moved
        heard = transcribe(final)
        json.dump(heard, open(stt, 'w'), ensure_ascii=False)
        return dur, heard

    for scene, group in zip(scenes, split_parts(words, scenes)):
        spans, removed, items, protect = plan_cuts(group, scene['narration'], x, cuts.get(scene['id'], []), words, like.get(scene['id']))
        quiet = []
        for a, b in breath_gaps(x0, items, spans[0][0], spans[-1][1]) if check else []:
            if any(a < pb and b > pa for pa, pb in protect):
                continue  # words the transcript missed are in there: never silenced
            seg = x[int(a * SR):int(b * SR)]
            if len(seg) and np.sqrt(np.mean(seg ** 2)) > 10 ** (-55 / 20) and (sp := check(a, b)) >= 0.5:
                removed.append(('kept: sounds like speech', a, f'{b - a:.2f}s, speech {sp:.2f}'))
                continue
            quiet.append((a, b))
        quiet += [tuple(c['mute']) for c in cuts.get(scene['id'], []) if isinstance(c, dict) and 'mute' in c]
        last = items[-1]['end']  # the words after it: the next scene's, or this scene's own when its last ones were cut
        after = min((w['start'] for w in words if w['start'] >= last - 0.01), default=None)
        if after is not None and after - 0.07 < spans[-1][1]:  # the room after the last word reaches the next scene's first
            quiet.append((max(last, after - 0.07), spans[-1][1] + 0.05))
        breaths[scene['id']] = sum(1 for a, b in quiet if np.max(np.abs(x[int(a * SR):int(b * SR)]), initial=0) > 0.01)
        write_wav(os.path.join(work, f"{scene['id']}.wav"), assemble(heard_voice, spans, quiet))
        parts.append((scene, group, removed))
    with ThreadPoolExecutor(4) as pool:
        finished = list(pool.map(finish, [scene['id'] for scene, _, _ in parts]))
    for (scene, group, removed), (dur, heard) in zip(parts, finished):
        marks = marks_for(scene['narration'], heard, dur)
        ok = like.get(scene['id'])
        if ok:  # the approved edit's own marks, when its words are where they were
            off = sorted(abs(a - b) for a, b in zip(marks, ok['marks']))
            same_place = len(marks) == len(ok['marks']) and abs(dur - ok['duration']) < 0.1 and off[len(off) // 2] < 0.05 and off[int(len(off) * 0.9)] < 0.2
            removed.append(('kept: the approved edit' if same_place else 'kept: today\'s marks, the words moved', 0.0,
                            f"{dur - ok['duration']:+.3f}s, words off by {off[len(off) // 2]:.2f} (median) and {off[int(len(off) * 0.9)]:.2f}s (9 in 10)"))
            marks = ok['marks'] if same_place else marks
        timings[scene['id']] = {'duration': round(dur, 3), 'file': f"{scene['id']}.mp3", 'marks': marks}
        raw_span = group[-1]['end'] - group[0]['start']
        pauses = [r for r in removed if r[0] == 'pause']
        report.append(f"{scene['id']}: {raw_span:.1f}s spoken → {dur:.1f}s · {len(pauses)} long pauses tightened "
                      f"(-{sum(r[2] for r in pauses):.1f}s) · {breaths.get(scene['id'], 0)} breaths/clicks silenced"
                      + ''.join(f" · {'removed ' if not r[0].startswith(('kept', 'patch')) else ''}{r[0]} «{r[2]}» at {r[1]:.1f}s"
                                for r in removed if r[0] != 'pause'))
        # The check: script words the finished scene no longer lets you hear (a clipped word, a cut too far)
        said, tails = spoken_words(scene['narration']), number_tails(scene['narration'])
        hit = hear(scene['narration'], heard)
        lost = [said[k] for k, j in enumerate(hit) if j is None and norm(said[k]) and not tails[k]]
        if lost:
            report.append(f"  check {scene['id']}: not heard in the finished audio: " + ' · '.join(f'«{w}»' for w in lost))
    json.dump(timings, open(os.path.join(audio, 'timings.json'), 'w'), indent=2)
    keep_edit(ep_dir)
    print('\n'.join(report))
    total = sum(t['duration'] for t in timings.values())
    chars = sum(len(' '.join(spoken_words(s['narration']))) for s in scenes)
    print(f'total {total:.1f}s of voice · pace {chars / total:.1f} spoken characters per second')


if __name__ == '__main__':
    main()
