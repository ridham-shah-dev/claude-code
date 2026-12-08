#!/usr/bin/env python3
"""Sound design for THE LANTERN FLOOR Ep1, timed to episode.html. Writes sfx.wav (mono, 44.1 kHz).
usage: sfx.py [out.wav]"""
import sys, wave
import numpy as np

SR, END = 44100, 36.5
WALK = 0.55  # Lamplighter step period, same as episode.html
N = int(SR * END)
out = np.zeros(N)
rng = np.random.default_rng(47)
tt = np.arange(N) / SR


def add(t0, sig, gain=1.0):
    i = int(t0 * SR)
    if i >= N: return
    sig = sig[:N - i]
    out[i:i + len(sig)] += sig * gain


def env(n, attack, decay):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(attack, 1e-4)) * np.exp(-t / decay)


def tone(dur, freqs, attack, decay, wobble=0.0):
    n = int(dur * SR); t = np.arange(n) / SR
    s = sum(np.sin(2 * np.pi * f * t * (1 + wobble * np.sin(2 * np.pi * 7 * t))) for f in freqs) / len(freqs)
    return s * env(n, attack, decay)


def noise(dur, smooth=1):
    n = int(dur * SR); x = rng.standard_normal(n)
    if smooth > 1: x = np.convolve(x, np.ones(smooth) / smooth, mode="same") * np.sqrt(smooth)
    return x


# room drone, swells under the Voice (9.4-11.6)
drone = 0.5 * np.sin(2 * np.pi * 48 * tt) + 0.35 * np.sin(2 * np.pi * 72 * tt + 1) + 0.15 * np.sin(2 * np.pi * 96.5 * tt)
swell = np.interp(tt, [0, 9.2, 10.0, 11.4, 12.2, END], [1, 1, 2.6, 2.6, 1, 1])
out += drone * 0.05 * swell * (0.85 + 0.15 * np.sin(2 * np.pi * 0.3 * tt))
add(9.4, tone(2.4, [36, 54], 0.4, 1.4) * 0.5 + noise(2.4, 200) * env(int(2.4 * SR), 0.5, 1.0) * 0.08, 0.35)

# lantern creak at each swing apex, then the catch
for k in range(4):
    add((0.97 + k * np.pi) * 1.4 / (2 * np.pi), tone(0.22, [620, 930, 1410], 0.02, 0.07, wobble=0.01), 0.09)
add(2.55, tone(0.5, [2400, 3610], 0.002, 0.12), 0.1)

# crowd murmur in the hall
mur = noise(END, 60)
out += mur * np.interp(tt, [0, 4.2, 4.6, 21.8, 22.4, END], [0, 0, 1, 1, 0.3, 0.3]) * 0.03

# your footsteps while walking (15.2-22.0)
st = 15.2
while st < 22.0:
    add(st, tone(0.2, [85, 120], 0.003, 0.05) + noise(0.2, 6) * env(int(0.2 * SR), 0.001, 0.02) * 0.3, 0.12)
    st += np.pi / 5

# the flame gutters (22.45-23.3) and goes out
for c in np.sort(rng.uniform(22.45, 23.25, 26)):
    add(c, noise(0.03, 3) * env(int(0.03 * SR), 0.001, 0.006), 0.18)
add(23.3, noise(0.35, 4) * env(int(0.35 * SR), 0.01, 0.08), 0.22)

# every Lamplighter turns at once: cloth whoosh + low boom
add(23.95, noise(0.4, 30) * env(int(0.4 * SR), 0.12, 0.12), 0.5)
add(24.0, tone(1.4, [38, 57], 0.005, 0.38), 0.55)

# total silence 25.5-27.0
out[int(25.5 * SR):int(27.0 * SR)] = 0

# the Lamplighters' footsteps, five of them, getting closer; cut on the last frame
n = 0
while 27.0 + n * WALK < END:
    for i in range(5):
        t0 = 27.0 + n * WALK + i * 0.08 * WALK
        loud = 0.12 + 0.3 * (t0 - 27.0) / (END - 27.0)
        add(t0, tone(0.35, [58, 84], 0.002, 0.08) + noise(0.35, 8) * env(int(0.35 * SR), 0.001, 0.015) * 0.4, loud * 0.5)
    n += 1

out = np.clip(out, -0.98, 0.98)
path = sys.argv[1] if len(sys.argv) > 1 else "sfx.wav"
with wave.open(path, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((out * 32767).astype(np.int16).tobytes())
print("wrote", path, f"{END}s, peak {np.abs(out).max():.2f}")
