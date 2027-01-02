"""Record an episode in the owner's cloned voice (ElevenLabs, model eleven_v4; the owner's choice from 31 Dec 2026).

    python3 06-tools/clone_voice.py EP001-short                 three takes; the one that says the script best is kept
    python3 06-tools/clone_voice.py EP001-short --takes=5       more takes (each costs the script's characters)
    python3 06-tools/clone_voice.py EP001-short --use=2         keep take 2 (after listening), nothing is made again

The whole script goes in one request, so the voice stays the same person from the first word to the last. A scene's
"delivery" in episode.json ("confident, fast-paced") is given to the model before its words. Every take is written down by
speech-to-text and compared with the script; the kept one goes through clean_recording.py (level, word timings).
The voice is found by its kind (the account's own clone), so no voice id is kept in this public repository. Takes stay in
the git-ignored audio/takes/. In a cloud session the key is the environment's network secret; elsewhere ELEVENLABS_API_KEY.
"""
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from difflib import SequenceMatcher

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, '..', '03-episodes')
API = 'https://api.elevenlabs.io/v1'
KEY = ['-H', f'xi-api-key: {os.environ["ELEVENLABS_API_KEY"]}'] if os.environ.get('ELEVENLABS_API_KEY') else []
# the script's word → how the speech-to-text spells the same sound
SAME = [('حمراء', 'حمرا'), ('مية', 'مئة'), ('معه', 'معاه'), ('وحدة', 'واحدة'), ('ضبطت', 'ظبطت'), ('هارفارد', 'هارفرد'), ('رسائل', 'رسايل'),
        ('تسعطعش', 'تسعتعش'), ('ما حد', 'محد'), ('أعطت', 'عطت'), ('هذه', 'هذي')]


def curl(*args):
    return subprocess.run(['curl', '-sS', '-m', '280', *KEY, *args], capture_output=True, check=True).stdout


def spoken(t):
    return re.sub(r'\s+', ' ', re.sub(r'\{[^|{}]*\|([^{}]*)\}', r'\1', t)).strip()


def letters(t):
    for a, b in SAME:
        t = t.replace(a, b)
    return re.findall(r'[\u0621-\u064A]+', re.sub('ة', 'ه', re.sub('[أإآ]', 'ا', re.sub('[\u064B-\u0652]', '', t))))


def voice_id():
    mine = [v for v in json.loads(curl(f'{API}/voices'))['voices'] if v['category'] == 'cloned']
    want = os.environ.get('ELEVENLABS_VOICE_NAME')
    mine = [v for v in mine if not want or v['name'] == want]
    if len(mine) != 1:
        sys.exit(f'{len(mine)} cloned voices: set ELEVENLABS_VOICE_NAME to one of {[v["name"] for v in mine]}')
    return mine[0]['voice_id']


def take(job):
    k, voice, text, script, folder = job
    path = os.path.join(folder, f'{k}.mp3')
    body = json.dumps(dict(text=text, model_id='eleven_v4', seed=55 + 11 * (k - 1), voice_settings=dict(stability=0.6, similarity_boost=0.85)))
    sound = curl('-X', 'POST', f'{API}/text-to-speech/{voice}?output_format=mp3_44100_192', '-H', 'content-type: application/json', '--data-binary', body)
    if sound[:1] == b'{':
        sys.exit(sound.decode()[:500])
    with open(path, 'wb') as f:
        f.write(sound)
    stt = json.loads(curl('-X', 'POST', f'{API}/speech-to-text', '-F', 'model_id=scribe_v2', '-F', 'language_code=ar', '-F', f'file=@{path}'))
    a, b = letters(script), letters(stt['text'])
    off = [(' '.join(a[i:j]), ' '.join(b[x:y])) for o, i, j, x, y in SequenceMatcher(None, a, b, False).get_opcodes() if o != 'equal']
    off = [d for d in off if d[1] or not re.search(r'[A-Za-z0-9]', stt['text'])]  # names and numbers it wrote in Latin letters
    return k, off, stt['words'][-1]['end']


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    opt = dict(a[2:].split('=') for a in sys.argv[1:] if a.startswith('--') and '=' in a)
    ep = args[0]
    with open(os.path.join(ROOT, ep, 'episode.json'), encoding='utf-8') as f:
        scenes = [s for s in json.load(f)['scenes'] if s.get('narration')]
    folder = os.path.join(ROOT, ep, 'audio', 'takes')
    os.makedirs(folder, exist_ok=True)
    best = opt.get('use')
    if not best:
        script = ' '.join(spoken(s['narration']) for s in scenes)
        text = '\n\n'.join((f'[{s["delivery"]}] ' if s.get('delivery') else '') + spoken(s['narration']) for s in scenes)
        voice = voice_id()
        with ThreadPoolExecutor(3) as pool:
            done = list(pool.map(take, [(k, voice, text, script, folder) for k in range(1, int(opt.get('takes', 3)) + 1)]))
        for k, off, end in done:
            print(f'take {k}: {end:.0f}s, {len(off)} places heard differently')
            for a, b in off:
                print(f'    «{a}» → «{b}»')
        best = min(done, key=lambda d: (len(d[1]), d[2]))[0]
    print(f'take {best} is kept')
    subprocess.run([sys.executable, os.path.join(HERE, 'clean_recording.py'), ep, os.path.join(folder, f'{best}.mp3')], check=True)


if __name__ == '__main__':
    main()
