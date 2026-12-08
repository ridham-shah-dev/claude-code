#!/usr/bin/env python3
"""Mix and master the four stems the skill produces: voice, music, sfx, ambience.

- voice is never stretched or cut (only resampled to 48 kHz and placed at --voice-offset)
- music sits --music-under LU under the voice (default 15), ducked a further 4 dB while the voice speaks
- sfx and ambience are set relative to the voice (defaults -9 and -30 LU)
- the mix is brought to -14 LUFS integrated with true peak <= -1.3 dBTP by one shared gain curve,
  so the exported stems still sum exactly to the mix
Writes OUT/{voice,music,sfx,ambience,mix}.wav (48 kHz / 24-bit) and OUT/audio_report.json.

usage: pip install numpy scipy soundfile pyloudnorm
       python3 master_audio.py --voice voice.mp3 --music music.wav --sfx sfx.wav [--ambience amb.wav] --duration 30 --out audio/
"""
import argparse, json, os, subprocess
import numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import resample_poly

ap = argparse.ArgumentParser()
for k in ("voice", "music", "sfx", "ambience"): ap.add_argument(f"--{k}")
ap.add_argument("--duration", type=float, required=True); ap.add_argument("--out", default="audio")
ap.add_argument("--voice-offset", type=float, default=0.0); ap.add_argument("--music-under", type=float, default=15.0)
ap.add_argument("--sfx-rel", type=float, default=-9.0); ap.add_argument("--amb-rel", type=float, default=-30.0)
ap.add_argument("--lufs", type=float, default=-14.0); ap.add_argument("--tp", type=float, default=-1.3)
a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
SR = 48000; N = int(round(a.duration * SR)); meter = pyln.Meter(SR)

def load(path, offset=0.0):
    x = np.zeros(N)
    if not path: return x
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f64le", "-"], capture_output=True, check=True).stdout
    v = np.frombuffer(raw, np.float64); i = int(round(offset * SR)); n = max(0, min(len(v), N - i)); x[i:i + n] = v[:n]; return x
voice, music, sfx, amb = load(a.voice, a.voice_offset), load(a.music), load(a.sfx), load(a.ambience)
L = lambda x: meter.integrated_loudness(x) if np.abs(x).max() > 0 else -99
Lv = L(voice)
rel = lambda x, r: x * 10 ** ((Lv + r - L(x)) / 20) if np.abs(x).max() > 0 else x
speak = (np.convolve(np.abs(voice), np.ones(2400) / 2400, "same") > .01).astype(float)
duck = np.convolve(speak, np.ones(12000) / 12000, "same").clip(0, 1)
stems = {"voice": voice, "music": rel(music, -a.music_under) * 10 ** (-4 * duck / 20), "sfx": rel(sfx, a.sfx_rel), "ambience": rel(amb, a.amb_rel)}

def tp_db(x): return 20 * np.log10(np.max(np.abs(resample_poly(x, 4, 1))) + 1e-12)
def limit(ceiling_db):
    ceil = 10 ** ((ceiling_db - .3) / 20)
    for _ in range(3):
        mix = sum(stems.values()); os4 = np.abs(resample_poly(mix, 4, 1)).reshape(-1, 4).max(1)[:N]
        need = np.minimum(1, ceil / np.maximum(os4, 1e-9)); la = int(.004 * SR)
        gmin = np.array([need[max(0, i - la):i + la].min() for i in range(0, N, 64)]).repeat(64)[:N]
        r = np.exp(-1 / (.08 * SR)); env = np.empty(N); cur = 1.0
        for i in range(N): cur = gmin[i] if gmin[i] < cur else gmin[i] + (cur - gmin[i]) * r; env[i] = cur
        for k in stems: stems[k] *= env
        if tp_db(sum(stems.values())) <= ceiling_db: break
for _ in range(5):
    g = 10 ** ((a.lufs - L(sum(stems.values()))) / 20)
    for k in stems: stems[k] *= g
    limit(a.tp)
    if abs(L(sum(stems.values())) - a.lufs) < .15: break
mix = sum(stems.values())
rep = {"integrated_LUFS": round(L(mix), 2), "true_peak_dBTP": round(tp_db(mix), 2), "voice_LUFS": round(L(stems["voice"]), 2),
       "music_LUFS": round(L(stems["music"]), 2), "music_under_voice_LU": round(L(stems["voice"]) - L(stems["music"]), 1),
       "pass": bool(abs(L(mix) - a.lufs) < .3 and tp_db(mix) <= a.tp)}
for k, x in {**stems, "mix": mix}.items(): sf.write(os.path.join(a.out, f"{k}.wav"), x.astype(np.float32), SR, subtype="PCM_24")
json.dump(rep, open(os.path.join(a.out, "audio_report.json"), "w"), indent=1); print(json.dumps(rep))
