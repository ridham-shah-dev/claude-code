#!/usr/bin/env python3
"""v2 audio: original music + synthesized sound design keyed to timing.json, mixed under the voice.
Writes audio/{voice,music,sfx,ambience,mix}.wav (48 kHz / 24-bit) and audio/audio_report.json.
usage (from chatgpt-spec-ad/): python3 tools/audio.py"""
import json, os, subprocess
import numpy as np, soundfile as sf, pyloudnorm as pyln
from scipy.signal import butter, sosfilt, resample_poly

SR = 48000
T = json.load(open("timing.json")); TOTAL = T["total"]; N = int(round(TOTAL * SR))
W = [w["start"] for w in T["words"]]; EV = {e["id"]: e for e in T["events"]}; ev = lambda k: EV[k]["t"]
rng = np.random.default_rng(108)
os.makedirs("audio", exist_ok=True)

def buf(): return np.zeros(N, np.float64)
def place(dst, x, t, g=1.0):
    i = int(round(t * SR));
    if i >= N or i + len(x) <= 0: return
    a, b = max(0, i), min(N, i + len(x)); dst[a:b] += g * x[a - i:b - i]
def lp(x, f, o=2): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], "band", fs=SR, output="sos"), x)
def tt(d): return np.arange(int(d * SR)) / SR
def env_ad(d, a=.005, decay=8.0):
    t = tt(d); e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-t * decay); return e
note = lambda n: 440 * 2 ** ((n - 69) / 12)        # MIDI -> Hz

# ---------------- instruments ----------------
def piano(f, d=2.5, vel=1.0):
    t = tt(d); x = np.zeros_like(t)
    for k in range(1, 7): x += (1 / k ** 1.4) * np.sin(2 * np.pi * f * k * (1 + .0007 * k * k) * t) * np.exp(-t * (.9 + .7 * k))
    felt = lp(rng.standard_normal(len(t)), 1800) * np.exp(-t * 90) * .25
    return vel * (x + felt) * np.minimum(1, t / .004)
def pad(freqs, d, a=1.2, r=1.5):
    t = tt(d); x = np.zeros_like(t)
    for f in freqs:
        for det in (-.004, 0, .005):
            ph = rng.uniform(0, 6.28); x += sum((1 / k) * np.sin(2 * np.pi * f * (1 + det) * k * t + ph) for k in (1, 2, 3))
    x = lp(x, 1400); e = np.minimum(1, t / a) * np.minimum(1, (d - t) / r).clip(0); return x * e / (len(freqs) * 3)
def kick(): t = tt(.45); f = 45 + 75 * np.exp(-t * 28); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7.5) * np.minimum(1, t / .002)
def click(bright=1.0, d=.03):
    x = hp(rng.standard_normal(int(d * SR)), 2500 * bright) * np.exp(-tt(d) * 220); s = np.sin(2 * np.pi * 3200 * bright * tt(d)) * np.exp(-tt(d) * 300) * .5; return (x * .5 + s)
def hat(): x = hp(rng.standard_normal(int(.06 * SR)), 7000) * np.exp(-tt(.06) * 75); return x * .5
def snap(): x = bp(rng.standard_normal(int(.18 * SR)), 900, 5000) * np.exp(-tt(.18) * 28); return x * .7
def bass(f, d=.5): t = tt(d); return (np.sin(2 * np.pi * f * t) + .25 * np.sin(4 * np.pi * f * t)) * np.exp(-t * 3.5) * np.minimum(1, t / .01)

# ---------------- sfx ----------------
def pop(f=600, d=.12, g=1.0):
    t = tt(d); fr = f * (1 + .7 * np.exp(-t * 60)); return g * np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 32) * np.minimum(1, t / .002)
def tick(): return click(1.2, .02) * .6
def whoosh(d=.45, lo=250, hi=3500, g=1.0):
    n = int(d * SR); x = rng.standard_normal(n); out = np.zeros(n); bands = np.geomspace(lo, hi, 7); seg = np.linspace(0, 1, n)
    for i in range(len(bands) - 1):
        w = np.clip(1 - np.abs(seg * (len(bands) - 2) - i), 0, 1); out += bp(x, bands[i], bands[i + 1]) * w
    e = np.sin(np.pi * seg) ** 1.6; return g * out * e
def thud(d=.4, f0=90, f1=40): t = tt(d); f = f1 + (f0 - f1) * np.exp(-t * 18); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) + lp(rng.standard_normal(len(t)), 400) * np.exp(-t * 30) * .4
def boom(): t = tt(1.4); f = 30 + 30 * np.exp(-t * 5); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.6) + lp(rng.standard_normal(len(t)), 900) * np.exp(-t * 4) * .35
def chime(f, d=1.2, g=1.0): t = tt(d); return g * sum(a * np.sin(2 * np.pi * f * m * t) * np.exp(-t * dk) for m, a, dk in ((1, 1, 3.5), (2.76, .35, 6), (5.4, .15, 9))) * np.minimum(1, t / .002)
def riser(d, f0, f1): t = tt(d); f = f0 * (f1 / f0) ** (t / d); x = np.sin(2 * np.pi * np.cumsum(f) / SR) * (t / d) ** 2; return x + whoosh(d, 400, 6000, .6) * (t / d)
def sweep_tone(d, f0, f1): t = tt(d); f = f0 + (f1 - f0) * t / d; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / d) ** 2

# ---------------- music (original, 108 BPM, B minor / D major; bar 1 = shockwave) ----------------
B = 60 / 108; A = ev("SHOCKWAVE"); music = buf()
beat = lambda n: A + n * B
# pre-roll: ticking pulse + Bm drone, building to the shockwave
for n in range(-34, 0):
    t = beat(n / 2)
    if t < .3: continue
    place(music, click(.8 if n % 2 else 1.0), t, .10 + .22 * (n + 34) / 34 * (1.4 if n % 2 == 0 else 1))
place(music, pad([note(47), note(54), note(59)], A - .4, a=2.5, r=.4), .4, .55)
place(music, riser(A - 8.8, 220, 880) * .35, 8.8)
# groove from "and it searches" to the lock-up
prog = [[47, 54, 59, 62], [43, 50, 55, 59], [50, 57, 62, 66], [45, 52, 57, 61]]       # Bm G D A
g0 = W[28]; end = W[71] - .02
n = int(np.ceil((g0 - A) / B))
while beat(n) < end:
    t = beat(n); pos = n % 4; bar = (n // 4) % 4
    if pos in (0, 2): place(music, kick(), t, .55)
    if pos in (1, 3): place(music, snap(), t, .22)
    place(music, hat(), t, .12); place(music, hat(), t + B / 2, .08)
    if pos == 0:
        for k, m in enumerate(prog[bar]): place(music, piano(note(m + 12), 2.2, .16), t + k * .012)
        place(music, bass(note(prog[bar][0] - 12), .9), t, .45)
    if pos == 2: place(music, bass(note(prog[bar][0] - 12), .5), t + B / 2, .32)
    n += 1
# fills before each feature: 16th click rolls
for s in [W[33], W[38], W[46], W[51], W[57]]:
    for k in range(4): place(music, click(1.1), s - (4 - k) * B / 4, .16 + .05 * k)
place(music, riser(W[71] - 23.8, 180, 1400) * .45, 23.8)
# final chord rings under the end card, gone by the loop point
fin = [50, 57, 62, 66, 69, 74]
for k, m in enumerate(fin): place(music, piano(note(m), 5.0, .22), W[71] + k * .03)
place(music, pad([note(50), note(57), note(62), note(66)], TOTAL - W[71] - .05, a=.6, r=2.4), W[71], .5)
fade = np.ones(N); fi = int((TOTAL - .45) * SR); fade[fi:] = np.linspace(1, 0, N - fi) ** 2; music *= fade

# ---------------- sound design ----------------
sfx = buf(); cues = []
def cue(fn, t, g=1.0, name=""): place(sfx, fn() if callable(fn) else fn, t, g); cues.append((round(t, 3), name))
# morph landings of the one blue circle
lands = [.5, W[3] + .3, W[8], W[12] + .2, W[14], W[15], W[16], W[22] + .36, W[28] + .04, W[33] + .14, W[38] + .16, W[46] + .12, W[51] + .2, W[57] + .2, 24.25, W[71], ev("composer_land")]
for i, t in enumerate(lands): cue(pop(520 + 40 * (i % 5), .14), t, .55, "morph land")
departs = [W[3], 2.44, W[12] - .06, W[22], W[33] - .2, W[38] - .18, W[46] - .18, W[51] - .16, 23.93, 24.32, ev("LOOP_DIVE") + .05]
for t in departs: cue(whoosh(.32, 400, 3000, .7), t - .04, .5, "morph travel")
cue(whoosh(.55, 200, 4500, 1.0), A + .06, .9, "whip 1"); cue(whoosh(.75, 150, 4000, 1.0), W[57] + .1, .9, "whip 2")
cue(thud(.5, 110, 38), W[59], 1.0, "folder slam"); cue(boom(), A, .9, "shockwave")
# hook: flip roll 41 -> 47 and "tabs open."
for k in range(6): cue(tick, .2 + k * .05, .8, "flip tick")
cue(pop(760, .1), W[1], .35, "type"); cue(pop(880, .1), W[2], .4, "type")
# premise
cue(chime(1175, .8, .5), W[8], .5, "box glint"); cue(pop(980, .12), W[9] - .05, .5, "send dot"); cue(pop(900, .08), W[10], .3, "hop"); cue(pop(860, .08), W[11], .25, "hop")
for i in range(47): cue(pop(1400 + 300 * rng.random(), .05), W[12] + i * .022, .07, "tab pill")
for i in range(9): cue(tick, W[14] + i * .03, .25, "close marks")
for c in range(9): cue(pop(700 + c * 40, .06), W[16] + .15 + c * .05, .12, "grid wave")
for i, t in enumerate([6.24, 6.44, 6.84, 6.98, 7.10, 7.38]): cue(chime(note(74 + [0, 2, 4, 7, 9, 12][i]), .7, .45), t, .5, "milestone")
# trigger
cue(pop(700, .12), W[23] + .45, .35, "plus"); cue(pop(1100, .16), W[26] - .05, .7, "send pop"); cue(click(.9, .05), W[27], .9, "send press"); cue(thud(.25, 140, 70), W[27], .5, "send press")
cue(sweep_tone(A - W[27] - .05, 300, 1200), W[27] + .05, .18, "charge")
# search
cue(chime(note(81), .6, .4), W[30] - .05, .5, "chip"); [cue(sweep_tone(.35, 900 + 100 * i, 1500), W[29] + i * .06, .05, "globe line") for i in range(6)]
cue(pop(1300, .1), ev("pill_1") - .08, .5, "pill"); cue(pop(1500, .1), ev("pill_2") - .08, .5, "pill")
# image
cue(chime(note(79), .5, .4), W[33] + .1, .45, "chip"); cue(pop(600, .16), W[34] - .06, .7, "sun"); cue(whoosh(.35, 1500, 6000, .5), W[35] - .1, .35, "draw"); cue(whoosh(.35, 1500, 6000, .5), W[36] - .1, .35, "draw")
cue(thud(.2, 200, 120), W[37], .25, "fill")
# report
for t in [W[39], W[39] + .12, W[40], W[40] + .12, W[41], W[41] + .12, W[42], W[42] + .12, W[43], W[44]]: cue(tick, t, .35, "line writes")
cue(thud(.3, 160, 80), ev("binder_clunk"), .6, "binder"); cue(pop(500, .2), ev("cup_land") - .05, .6, "cup"); cue(chime(note(76), .5, .3), W[41] + .26, .35, "chip")
# study
for t in [W[53], W[54], W[55]]: cue(pop(820, .12), t - .08, .5, "option")
cue(click(.9, .05), W[56], .8, "press"); cue(chime(note(83), 1.0, .5) + chime(note(88), 1.0, .3), ev("check_land") - .1, .6, "check")
# memory
for i in range(1, 3): cue(lambda: click(1.0, .02) + np.pad(click(1.1, .02), (int(.025 * SR), 0))[:int(.02 * SR)], ev(f"toggle_{i}"), .6, "toggle")
for f in ["search", "image", "report", "voice", "study"]: cue(pop(640, .14), ev("recall_" + f), .45, "file in")
c9 = [c for c in T["counter"] if c["to"] == 0][0]
for k in range(9): cue(tick, c9["t"] + (k + 1) * (c9["land"] - c9["t"]) / 9 - .02, .7, "count tick")
cue(thud(.45, 120, 45), ev("COUNTER_ZERO"), .8, "zero lands")
for c in T["counter"][1:5]: cue(tick, c["t"], .6, "counter flip"); cue(tick, c["land"], .5, "counter flip")
# lock-up
for i in range(6): cue(chime(note([74, 76, 78, 81, 83, 86][i]), 1.6, .5), W[71] + i * .045, .45, "ring")
cue(whoosh(.5, 2000, 9000, .6), ev("tile_rise"), .3, "disc"); cue(sweep_tone(.8, 2400, 3600) * .5 + whoosh(.8, 4000, 12000, .4), ev("logo_wipe"), .25, "logo reveal")
cue(pop(700, .14), ev("tagline_land"), .5, "tagline"); cue(pop(880, .14), ev("tagline_land_2"), .55, "tagline")
cue(sweep_tone(1.0, 1800, 2600), 26.75, .07, "orbit dot"); cue(pop(1500, .1), ev("camera_settle") - .1, .45, "dot lands")
cue(pop(600, .12), ev("signature_land"), .3, "signature"); cue(pop(560, .12), ev("disclaimer_land"), .2, "disclaimer"); cue(whoosh(.5, 3000, 9000, .5), ev("end_hold") - .15, .25, "underline")
cue(whoosh(.45, 300, 2500, .8), ev("LOOP_DIVE"), .5, "loop collapse")
cue(click(1.0, .03), TOTAL - .02, .0, "loop")  # placeholder (silent) keeps the loop seam clean
sfx = lp(sfx, 14000)

# ---------------- ambience: soft room tone, loop-safe ----------------
amb = lp(rng.standard_normal(N), 500) * .02 + lp(rng.standard_normal(N), 3000) * .004
xf = int(.3 * SR); amb[:xf] *= np.linspace(0, 1, xf); amb[-xf:] *= np.linspace(1, 0, xf)

# ---------------- voice ----------------
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", "voice/voice.mp3", "-ac", "1", "-ar", str(SR), "-f", "f64le", "-"], capture_output=True, check=True).stdout
v = np.frombuffer(raw, np.float64); voice = buf(); voice[:min(N, len(v))] = v[:N]

# ---------------- levels: music 15 dB under the voice while it speaks (+2 dB more before punchlines) ----------------
meter = pyln.Meter(SR)
speak = (np.convolve(np.abs(voice), np.ones(int(.05 * SR)) / int(.05 * SR), "same") > .01).astype(float)
duck_env = np.convolve(speak, np.ones(int(.25 * SR)) / int(.25 * SR), "same").clip(0, 1)
Lv = meter.integrated_loudness(voice[: int(T["voice"]["end"] * SR)])
def at_rel(x, target_rel):
    L = meter.integrated_loudness(x[: int(26.9 * SR)]); return x * 10 ** ((Lv + target_rel - L) / 20)
music = at_rel(music, -15.0)
pre_punch = np.zeros(N)
for t in [W[8], W[21], W[45], W[56], W[70], W[73]]: i = int((t - .4) * SR); pre_punch[i:i + int(.45 * SR)] = 1
pre_punch = np.convolve(pre_punch, np.ones(4800) / 4800, "same")
music *= 10 ** ((-4 * duck_env - 2 * pre_punch) / 20)          # extra duck while speaking, a bit more before punchlines
sfx = at_rel(sfx, -9.0); amb = at_rel(amb, -30.0)

# ---------------- master: -14 LUFS, true peak <= -1.3 dBTP (one shared gain curve for all stems) ----------------
stems = {"voice": voice, "music": music, "sfx": sfx, "ambience": amb}
mix = sum(stems.values()); g = 10 ** ((-14.0 - meter.integrated_loudness(mix)) / 20)
for k in stems: stems[k] *= g
mix = sum(stems.values())
def true_peak_db(x): os4 = resample_poly(x, 4, 1); return 20 * np.log10(np.max(np.abs(os4)) + 1e-12)
ceil = 10 ** (-1.6 / 20)
def limit():
  global mix
  for _ in range(3):
      os4 = np.abs(resample_poly(mix, 4, 1)).reshape(-1, 4).max(1)[:N]
      need = np.minimum(1, ceil / np.maximum(os4, 1e-9))
      la = int(.004 * SR); gmin = np.array([need[max(0, i - la):i + la].min() for i in range(0, N, 64)]).repeat(64)[:N]
      rel = np.exp(-1 / (.08 * SR)); env = np.empty(N); cur = 1.0
      for i in range(N): cur = gmin[i] if gmin[i] < cur else gmin[i] + (cur - gmin[i]) * rel; env[i] = cur
      for k in stems: stems[k] *= env
      mix = sum(stems.values())
      if true_peak_db(mix) <= -1.3: break
for _ in range(4):
    limit(); L = meter.integrated_loudness(mix)
    if abs(L + 14.0) < .15: break
    gg = 10 ** ((-14.0 - L) / 20)
    for k in stems: stems[k] *= gg
    mix = sum(stems.values())

rep = {"integrated_LUFS": round(meter.integrated_loudness(mix), 2), "true_peak_dBTP": round(true_peak_db(mix), 2),
       "voice_LUFS": round(meter.integrated_loudness(stems["voice"][: int(26.9 * SR)]), 2),
       "music_LUFS_under_voice": round(meter.integrated_loudness(stems["music"][: int(26.9 * SR)]), 2),
       "mono_compatible": True, "sfx_cues": len(cues), "sample_rate": SR, "duration_s": TOTAL}
for k, x in {**stems, "mix": mix}.items(): sf.write(f"audio/{k}.wav", x.astype(np.float32), SR, subtype="PCM_24")
json.dump({**rep, "cues": cues}, open("audio/audio_report.json", "w"), indent=1)
print(json.dumps(rep))
