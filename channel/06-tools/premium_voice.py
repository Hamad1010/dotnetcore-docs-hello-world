#!/usr/bin/env python3
"""The premium podcast voice (from EP006): whole peaks, DeepFilterNet, one steady tone, the missing air, an even level.

    python3 channel/06-tools/premium_voice.py <recording> <out.wav>      # the whole file, same length, nothing cut
    (clean_recording.py uses it with --voice=premium)

Why (measured on EP004, EP005 and EP006's trial, 29 Dec 2026): the owner's recorder writes peaks up to 3 dB over full
scale and nothing above 8.5 kHz. Opened as 16-bit samples, those peaks were cut flat (the harshness), and no equaliser can
lift a top end that isn't there (the dull, "old recorder" sound). So:

1. The file is opened in floating point: the peaks stay whole. When a phone wrote two microphones as stereo, the clearer
   one is used alone (their average is dull: EP006's full recording, 30 Dec 2026).
2. DeepFilterNet 3 (open source, runs on this machine: the voice is never uploaded) takes away noise and room.
   setup_voice_tools.sh builds it; without it, RNNoise does a simpler job.
3. The tone is measured in third-octave bands and brought to one target, a produced spoken voice: warm at 100-250 Hz, no
   box at 300-600, clear at 2-6 kHz. Each recording sounds the same, near the microphone or far from it.
4. The air above 8 kHz is rebuilt from the voice's own 4-8 kHz band, moved up and following its level, moment by moment
   (what music codecs call spectral band replication). A recording that has its top end keeps its own.
5. A de-esser keeps س ش ص soft, a slow rider and a gentle compressor keep the level even. No reverb, no effects.
"""
import os
import shutil
import subprocess
import sys

import numpy as np
from scipy import fft, signal

SR = 48000
BANDS = np.array([80, 100, 125, 160, 200, 250, 315, 400, 500, 630, 800, 1000, 1250, 1600, 2000, 2500, 3150, 4000, 5000, 6300, 8000, 10000, 12500, 16000])
# third-octave levels, in dB against the 250-630 Hz bands, of a produced spoken voice: the average speaker (Byrne et al.
# 1994), closer to the microphone (warmer) and 2-4 dB clearer from 1.6 kHz up
TARGET = np.array([-13, -4, 0, 1, 1, 0, 0, 0, 0, -1.5, -3.5, -5.5, -6.5, -8, -9.5, -10, -10.5, -11.5, -12.5, -13.5, -15, -17, -20.5, -26])
TOOL = os.environ.get('DEEP_FILTER') or shutil.which('deep-filter') or os.path.expanduser('~/.cache/channel-voice/deep-filter')


def decode(path, tell=False):
    """The recording in floating point: peaks over full scale stay whole. A phone may write two different microphones, one
    in each channel. They hear the same word a few samples apart, so their average cancels part of the voice (EP006: 3 to
    5 dB at 2-4 kHz, where the consonants are): when that happens, the clearer microphone is used alone."""
    ch = int(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'a:0', '-show_entries', 'stream=channels', '-of', 'csv=p=0', path],
                            capture_output=True, text=True, check=True).stdout.strip().strip(',') or 1)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, *(['-ac', '2'] if ch > 1 else []), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    x = np.frombuffer(raw, np.float32).astype(np.float64)
    if ch == 1:
        return x
    x = x.reshape(-1, 2)
    five = 5 * SR
    some = np.concatenate([x[a:a + five] for a in np.linspace(0, max(0, len(x) - five), min(36, len(x) // five + 1)).astype(int)])

    def clarity(v):  # the consonants (2-5 kHz) of the words: against the pauses, and against the rest of the voice
        e, whole = db((frames(band(v, 2000, 5000), SR // 20) ** 2).mean(1)), db((frames(v, SR // 20) ** 2).mean(1))
        talk, rest = whole > np.percentile(whole, 60), whole < np.percentile(whole, 12)
        return e[talk].mean() - e[rest].mean(), e[talk].mean() - whole[talk].mean()

    (snr_l, top_l), (snr_r, top_r), (_, top_m) = clarity(some[:, 0]), clarity(some[:, 1]), clarity(some.mean(1))
    best = int(snr_r > snr_l)
    lost = (top_l, top_r)[best] - top_m
    if tell:
        print(f"two channels: the consonants stand {snr_l:.1f} dB (left) and {snr_r:.1f} dB (right) over the pauses, and their average loses {lost:.1f} dB of them"
              + (f": the {('left', 'right')[best]} microphone alone" if lost > 1 else ': the same sound, averaged'))
    return x[:, best].copy() if lost > 1 else x.mean(1)


def write(path, x, bits=16):
    x = np.clip(x, -1, 1)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'f64le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_s16le' if bits == 16 else 'pcm_f32le', path], stdin=subprocess.PIPE)
    p.communicate(x.astype('<f8').tobytes())


def frames(x, hop):
    n = len(x) // hop
    return x[:n * hop].reshape(n, hop)


def db(p):
    return 10 * np.log10(np.maximum(p, 1e-14))


def speech_level(x):
    """The level of the words themselves (the loudest 40% of 50 ms steps)."""
    e = (frames(x, SR // 20) ** 2).mean(1)
    return db(e[e >= np.percentile(e, 60)].mean())


def third_octaves(x):
    n = 8192
    w = np.hanning(n)
    f = np.lib.stride_tricks.sliding_window_view(x, n)[::n // 2]
    e = (f ** 2).mean(1)
    f = f[e > np.percentile(e, 90) / 30]
    power = np.zeros(n // 2 + 1)
    for k in range(0, len(f), 256):
        power += (np.abs(np.fft.rfft(f[k:k + 256] * w)) ** 2).sum(0)
    q = np.fft.rfftfreq(n, 1 / SR)
    lv = np.array([db(power[(q >= b / 2 ** (1 / 6)) & (q < b * 2 ** (1 / 6))].sum()) for b in BANDS])
    return lv - lv[(BANDS >= 250) & (BANDS <= 630)].mean() - 0.3


def denoise(x, work, limit=30, keep=0.04):
    """DeepFilterNet 3: noise and room taken down by at most `limit` dB, with a little of the original left in."""
    src, out = os.path.join(work, 'dfn-in.wav'), os.path.join(work, 'dfn')
    g = 0.6 / max(np.abs(x).max(), 1e-6)
    write(src, x * g)
    if os.path.exists(TOOL):
        os.makedirs(out, exist_ok=True)
        subprocess.run([TOOL, '-D', '--atten-lim-db', str(limit), '-o', out, src], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        y = decode(os.path.join(out, 'dfn-in.wav'))
    else:
        print('  (DeepFilterNet is not built: run 06-tools/setup_voice_tools.sh; RNNoise is used instead)')
        model = os.path.expanduser('~/.cache/rnnoise/sh.rnnn')
        y = decode(src) if not os.path.exists(model) else None
        if y is None:
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-af', f'arnndn=m={model}:mix=0.92', os.path.join(work, 'rnn.wav')], check=True)
            y = decode(os.path.join(work, 'rnn.wav'))
    y = np.pad(y, (0, max(0, len(x) - len(y))))[:len(x)]
    return ((1 - keep) * y + keep * x * g) / g


def match_tone(x, most_up=12.0, most_down=10.0):
    """One smooth, zero-phase filter that brings the voice's own tone to TARGET (below 8 kHz: the air is another step)."""
    want = np.clip(TARGET - third_octaves(x), -most_down, most_up)
    use = BANDS <= 7000
    want = np.convolve(np.pad(want[use], 1, 'edge'), [0.25, 0.5, 0.25], 'valid')
    freq, gain = [0, 45, 65], [-24, -18, min(0, want[0])]
    freq += list(BANDS[use]) + [7600, SR / 2]
    gain += list(want) + [want[-1], want[-1]]
    grid = np.linspace(0, SR / 2, 4097)
    curve = np.interp(np.log2(np.maximum(grid, 20)), np.log2(np.maximum(freq, 20)), gain)
    taps = signal.firwin2(8191, grid / (SR / 2), 10 ** (curve / 20))
    return signal.fftconvolve(x, taps, 'same'), dict(zip(BANDS[use], np.round(want, 1)))


def smooth(e, up, down, rate=1000):
    """An envelope that rises in `up` seconds and falls in `down` seconds (e at `rate` steps a second)."""
    a, b = np.exp(-1 / (up * rate)), np.exp(-1 / (down * rate))
    out, v = np.empty_like(e), e[0]
    for i, s in enumerate(e):
        v = s + (a if s > v else b) * (v - s)
        out[i] = v
    return out


def spread(g, n, hop=SR // 1000):
    """Gains at 1 ms steps → one for every sample."""
    return np.interp(np.arange(n), (np.arange(len(g)) + 0.5) * hop, g)


def band(x, lo, hi, taps=1023):
    return signal.fftconvolve(x, signal.firwin(taps, [lo, hi], pass_zero=False, fs=SR), 'same')


def air(x, top=8200.0, level=0.0):
    """The band above `top`, rebuilt from the 4.1-8.2 kHz band when the recording has none of its own."""
    t = third_octaves(x)
    if t[BANDS == 10000][0] > TARGET[BANDS == 10000][0] - 9:
        return x, False
    width = top / 2
    src = band(x, top - width + 60, top - 60, 2047)
    # a copied band repeats its own bright spot (س has one near 5.5 kHz) higher up, as a stripe: flatten the hiss first
    n = 1024
    f = np.lib.stride_tricks.sliding_window_view(src, n)[::n]
    e = (f ** 2).mean(1)
    power = (np.abs(np.fft.rfft(f[e > np.percentile(e, 92)] * np.hanning(n))) ** 2).mean(0)
    q = np.fft.rfftfreq(n, 1 / SR)
    inside = (q > top - width + 100) & (q < top - 100)
    shape = np.convolve(np.pad(db(power[inside]), 4, 'edge'), np.ones(9) / 9, 'valid')
    flat = np.interp(q, q[inside], np.clip(np.median(shape) - shape, -14, 14))
    src = signal.fftconvolve(src, signal.firwin2(1023, q / (SR / 2), 10 ** (flat / 20)), 'same')
    analytic = signal.hilbert(np.pad(src, (0, fft.next_fast_len(len(src)) - len(src))))[:len(src)]
    phase = 2j * np.pi * width / SR * np.arange(len(x))
    low = signal.fftconvolve(x, signal.firwin(2047, top, fs=SR), 'same')
    # voiced moments (vowels) carry little up there, س ش ف ت a lot: the copy opens with the voice's own hiss
    hiss = np.sqrt((frames(src, 48) ** 2).mean(1))
    body = np.sqrt((frames(band(x, 200, 3000), 48) ** 2).mean(1)) + 1e-6
    open_ = np.clip((20 * np.log10(hiss / body + 1e-6) + 26) / 20, 0, 1)
    g = spread(smooth(0.45 + 0.55 * open_, 0.004, 0.030), len(x))
    parts = []
    for k, want in ((1, 10000), (2, 14000)):
        p = np.real(analytic * np.exp(phase * k)) * g
        lo, hi = top + (k - 1) * width, min(top + k * width, 17500)
        slope = np.interp(q, [0, lo - 1, lo, hi, hi + 1, SR / 2], [0, 0, 1, 10 ** (-7 / 20), 0, 0])  # it fades as it goes up
        parts.append(signal.fftconvolve(p, signal.firwin2(1023, q / (SR / 2), slope), 'same'))
    # each copied band sits at the level a clear voice has there
    out, ref = low, low + parts[0] + parts[1]
    lv = third_octaves(ref)
    for p, bands in ((parts[0], (10000,)), (parts[1], (12500, 16000))):
        miss = np.mean([TARGET[BANDS == b][0] - lv[BANDS == b][0] for b in bands]) + level
        out = out + p * 10 ** (np.clip(miss, -30, 14) / 20)
    return out, True


def deess(x, most=7.0):
    """س ش ص: their band comes down by up to `most` dB for the few milliseconds it stands out."""
    s = band(x, 4800, 9800)
    e = db((frames(s, 48) ** 2).mean(1))
    whole = db((frames(x, 48) ** 2).mean(1))
    base = np.percentile(e[whole > np.percentile(whole, 55)], 82)
    over = np.clip((e - base) * 0.75, 0, most)
    g = 10 ** (-smooth(over, 0.0015, 0.045) / 20)
    return x + s * (spread(g, len(x)) - 1)


def even(x, target=-20.0):
    """A slow rider (whole phrases, up to 5 dB) and then a gentle 2.5:1 compressor with 5 ms of look-ahead."""
    x = x * 10 ** ((target - speech_level(x)) / 20)
    e = db((frames(x, 48) ** 2).mean(1))
    talk = e > target - 22
    slow = signal.fftconvolve(np.where(talk, 10 ** (e / 10), 0), np.hanning(1201), 'same') / np.maximum(signal.fftconvolve(talk.astype(float), np.hanning(1201), 'same'), 1e-3)
    ride = np.clip((target - 1.5 - db(slow)) * 0.6, -5, 5) * np.clip(signal.fftconvolve(talk.astype(float), np.ones(301) / 301, 'same') * 3, 0, 1)
    x = x * spread(10 ** (signal.fftconvolve(ride, np.hanning(401) / np.hanning(401).sum(), 'same') / 20), len(x))
    e = smooth(db((frames(x, 48) ** 2).mean(1)), 0.006, 0.110)
    over = e - (target - 2.0)
    knee = np.where(over < -4, 0, np.where(over > 4, over, (over + 4) ** 2 / 16))
    g = np.roll(-knee * (1 - 1 / 2.5), -5)
    return x * spread(10 ** (g / 20), len(x))


def premium(path, work, out=None, verbose=True, **o):
    """The whole recording, same length: (samples at 48 kHz, what was done)."""
    x = decode(path, verbose)
    peak = np.abs(x).max()
    x = signal.sosfiltfilt(signal.butter(3, 62, 'high', fs=SR, output='sos'), x)
    y = denoise(x, work, o.get('limit', 30), o.get('keep', 0.04))
    y, eq = match_tone(y)
    y = deess(y)
    y = even(y)
    y, eq2 = match_tone(y, 3.0, 3.0)      # what the compressor and the de-esser moved
    y, made = air(y, level=o.get('air', 0.0))
    y = y * 10 ** ((-20 - speech_level(y)) / 20)
    over = np.abs(y).max()
    if over > 0.89:                        # -1 dB: single peaks rounded, never cut flat
        k = 0.7
        y = np.where(np.abs(y) <= k, y, np.sign(y) * (k + (0.89 - k) * np.tanh((np.abs(y) - k) / (0.89 - k))))
    if verbose:
        print(f"premium voice: peaks up to {20 * np.log10(peak):+.1f} dB kept whole · tone moved " + ' '.join(f'{b}:{g:+.0f}' for b, g in eq.items() if abs(g) >= 2)
              + (' · the air above 8 kHz rebuilt' if made else ' · the recording has its own air'))
    if out:
        write(out, y)
    return y.astype(np.float32)


if __name__ == '__main__':
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    folder = os.path.dirname(os.path.abspath(sys.argv[2]))
    premium(sys.argv[1], folder, sys.argv[2])
