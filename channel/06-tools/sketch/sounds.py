#!/usr/bin/env python3
"""The sounds of the «sketchbook» look, made here from noise (nothing recorded, nothing to licence): a pencil on paper,
lettering, a brush, the sheet sliding under a hand, steps, a wooden door. Soft and without melody, like the «foley» set,
whose files are copied beside them so every sound name exists in this set too.

    python3 channel/06-tools/sketch/sounds.py        → 03-episodes/_assets/sfx-sketch/*.mp3
"""
import os
import shutil
import subprocess

import numpy as np
from scipy import signal

SR = 48000
HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, '..', '..', '03-episodes', '_assets')
OUT = os.path.join(ASSETS, 'sfx-sketch')
R = np.random.default_rng(12)


def band(n, lo, hi):
    return signal.sosfilt(signal.butter(3, [lo, hi], 'band', fs=SR, output='sos'), R.standard_normal(n + 4800))[4800:]


def shape(n, a, r):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.clip((n / SR - t) / r, 0, 1) ** 1.3


def tooth(n, density):
    """The paper's bumps under the lead: many tiny knocks, smoothed."""
    x = (R.random(n) < density / SR) * R.uniform(0.3, 1.0, n)
    y = signal.lfilter([1], [1, -np.exp(-1 / (0.0016 * SR))], x)
    return y / (y.max() + 1e-9)


def slow(n, hz, depth):
    k = int(SR / hz)
    y = np.interp(np.arange(n), np.arange(0, n + k, k), R.uniform(1 - depth, 1, len(np.arange(0, n + k, k))))
    return y


def touch(n):
    y = np.zeros(n)
    m = int(0.004 * SR)
    y[:m] = band(m, 1500, 3800) * np.hanning(m) * 1.6
    return y


def pencil(sec, lo=700, hi=4200):
    n = int(sec * SR)
    return band(n, lo, hi) * (0.35 + 0.65 * tooth(n, 420)) * slow(n, 7, 0.45) * shape(n, 0.012, 0.09) + touch(n) * 0.5


def write(sec):
    n = int(sec * SR)
    y, at = np.zeros(n), 0
    while at < n - 3000:
        m = min(int(R.uniform(0.07, 0.15) * SR), n - at)
        y[at:at + m] += band(m, 1100, 5000) * (0.35 + 0.65 * tooth(m, 520)) * shape(m, 0.006, 0.035) * R.uniform(0.6, 1)
        at += m + int(R.uniform(0.012, 0.045) * SR)
    return y


def brush(sec):
    n = int(sec * SR)
    t = np.arange(n) / SR
    return (band(n, 280, 2100) + 0.35 * band(n, 2000, 5200)) * np.sin(np.pi * np.clip(t / sec, 0, 1)) ** 0.8 * (0.84 + 0.16 * np.sin(2 * np.pi * 9.5 * t)) * slow(n, 5, 0.3)


def slide(sec=0.62):
    n = int(sec * SR)
    t = np.arange(n) / SR / sec
    return (band(n, 350, 2600) * t ** 0.7 + 0.5 * band(n, 1800, 5600) * t ** 1.6) * np.clip(1 - t, 0, 1) ** 1.6 * 4


def under_voice(y, db=-11, at=2300, q=0.62):
    """Noise lives where consonants do (1-4 kHz): take it out of there, so a stroke never blurs a word."""
    a, w = 10 ** (db / 40), 2 * np.pi * at / SR
    k = np.sin(w) / (2 * q)
    b = np.array([1 + k * a, -2 * np.cos(w), 1 - k * a])
    c = np.array([1 + k / a, -2 * np.cos(w), 1 - k / a])
    return signal.lfilter(b / c[0], c / c[0], y)


def knock(n, freqs, decays, amps):
    t = np.arange(n) / SR
    return sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / d) for f, d, a in zip(freqs, decays, amps))


def steps():
    y = np.zeros(int(0.86 * SR))
    for i in range(4):
        at, m = int((0.01 + 0.2 * i) * SR), int(0.12 * SR)
        y[at:at + m] += knock(m, [96, 148], [0.022, 0.014], [0.9, 0.4]) * (0.85 if i % 2 else 1) + band(m, 500, 2400) * np.exp(-np.arange(m) / SR / 0.012) * 0.35
    return y


def door():
    n = int(0.62 * SR)
    m = int(0.07 * SR)
    y = np.zeros(n)
    y[:m] += knock(m, [520, 860, 1330], [0.010, 0.007, 0.005], [0.7, 0.5, 0.3])
    air = brush(0.55) * 0.55
    y[int(0.05 * SR):int(0.05 * SR) + len(air)] += air
    return y


def shut():
    n = int(0.42 * SR)
    return knock(n, [92, 171, 318, 640], [0.075, 0.05, 0.028, 0.012], [1, 0.6, 0.35, 0.2]) + band(n, 700, 3200) * np.exp(-np.arange(n) / SR / 0.014) * 0.5


SET = {'pencil1': pencil(0.26), 'pencil2': pencil(0.62), 'pencil3': pencil(1.35), 'write1': write(0.5), 'write2': write(1.0),
       'brush1': brush(0.5), 'brush2': brush(1.0), 'slide': slide(), 'step': steps(), 'door': door(), 'shut': shut()}

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for f in os.listdir(os.path.join(ASSETS, 'sfx-foley')):
        if f.endswith(('.mp3', '.txt')):
            shutil.copy(os.path.join(ASSETS, 'sfx-foley', f), OUT)
    for name, y in SET.items():
        loud = np.sqrt(np.sort(signal.convolve(y ** 2, np.ones(2400) / 2400, 'same'))[-2400:].mean())
        y = y / loud * 10 ** (-20 / 20)
        if name not in ('step', 'shut'):
            y = under_voice(y)
        y = np.clip(y, -0.89, 0.89)
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'libmp3lame', '-b:a', '160k', os.path.join(OUT, f'{name}.mp3')], stdin=subprocess.PIPE)
        p.communicate(y.astype('<f4').tobytes())
        print(f'{name}: {len(y) / SR:.2f} s')
