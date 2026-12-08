#!/usr/bin/env python3
"""FLOOR ZERO Part 1 sound design (intense). Event times come from episode.json "audio" when present (short cut). Everything is synthesised here (seeded), no samples, no music.
usage: python3 scripts/make_bed_intense.py series-3d/ep01
Reads voice.wav (from process_voice.py) and episode.json. Writes bed.wav, mix.wav (-14 LUFS, true peak -1 dB)
and audio_preview.mp3.

Map:
  0.0       sub-bass hit + sharp riser on the first line
  all       dark pulsing drone, 40 -> 60 Hz, pulse and level rise toward the vote (stops at the vote)
  cuts      hard whoosh + impact; deep boom on "Zero.", "Floor zero.", "Minus one.", "You're not alone."
  elevator  metallic ding, door slam, cable creaks while going down
  rules     paper rustle; scratchy tear on "torn off"
  lights    near-silence before, then loud electric buzz, a crack per light row, 0.8 s of total silence, bass drop
  eyes      low breathing layer + distorted heartbeat that speeds up to the vote
  timer     sharp tick on every number, louder each time
  vote      music stops: only heartbeat and voice, one last hit right after "So, what would you do?"
  voice     bed ducked about -8 dB under it (sidechain)"""
import json, os, subprocess, sys
import numpy as np

SR = 44100
FF = os.path.expanduser('~/.local/bin/ffmpeg')
ep = os.path.abspath(sys.argv[1])
d = json.load(open(os.path.join(ep, 'episode.json')))
END = d['end']; N = int(END * SR)
rs = np.random.RandomState(7)
t = np.arange(N) / SR
bed = np.zeros(N)       # ducked under the voice
hits = np.zeros(N)      # ducked less (impacts must punch)


def chunk_t(word):
    for l in d['lines'] + [d['vote']]:
        for c in l['chunks']:
            if word in c['caption']: return c['t']
    raise KeyError(word)


def gate(a, b, fade=.05):
    return np.clip(np.minimum((t - a) / fade, (b - t) / fade), 0, 1)


def lowpass(x, k):
    y = np.empty_like(x); acc = 0.0
    for i in range(len(x)):
        acc += k * (x[i] - acc); y[i] = acc
    return y


def add(buf, sig, at, gain=1.0):
    i = int(round(at * SR))
    if i >= N or gain == 0: return
    if i < 0: sig = sig[-i:]; i = 0
    seg = sig[:N - i] * gain
    buf[i:i + len(seg)] += seg


def ts(dur): return np.arange(int(dur * SR)) / SR


def mixs(*sigs):                       # sum signals of different lengths
    out = np.zeros(max(len(x) for x in sigs))
    for x in sigs: out[:len(x)] += x
    return out


def sweep(f0, f1, dur, decay):        # pitch-dropping sine: booms, sub hits, bass drops
    x = ts(dur); f = f1 + (f0 - f1) * np.exp(-x / (dur * .25))
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x / decay) * np.clip(x / .003, 0, 1)


def nburst(dur, k, shape, seed):
    r = np.random.RandomState(seed); n = lowpass(r.randn(int(dur * SR)), k); n /= np.abs(n).max() + 1e-9
    return n * shape(np.linspace(0, 1, len(n)))


def click(dur=.03, seed=1):
    x = ts(dur); r = np.random.RandomState(seed)
    return r.randn(len(x)) * np.exp(-x / .004)


def boom(seed):                        # deep boom: sub sweep + body + noise crack
    return mixs(np.tanh(1.6 * mixs(sweep(90, 32, 2.4, .9), .5 * sweep(160, 60, .5, .12))), .35 * nburst(.25, .25, lambda x: (1 - x) ** 3, seed))


def impact(seed):                      # cut impact
    return mixs(np.tanh(2 * sweep(120, 45, .7, .18)) * .8, click(.03, seed) * .5)


def whoosh(seed, dur=.5):
    w = nburst(dur, .09, lambda x: x ** 2.2 * np.exp(-((x - .78) / .2) ** 2) * 3, seed)
    return w / (np.abs(w).max() + 1e-9)


def metal(f, dur, decay, partials):    # inharmonic metallic ring
    x = ts(dur)
    return sum(a * np.sin(2 * np.pi * f * m * x) * np.exp(-x / (decay / (1 + .4 * k))) for k, (m, a) in enumerate(partials)) * np.clip(x / .002, 0, 1)


# event times (seconds) come from episode.json "audio"; see examples/floor-zero-part1/episode.json
A = d.get('audio')
if not A:
    sys.exit('episode.json needs an "audio" block: cuts, booms, ding, door_open, door_shut, door_grind, descent, '
             'counter_blips, rustle, tear, near_silence, lights_on, silence, drop, eyes, blinks, vote, final_hit '
             '(use [] or a time outside the episode for events your story does not have)')
VOTE, FINAL, EYES = A['vote'], A['final_hit'], A['eyes']
LIGHTS_ON, (SIL_A, SIL_B), DROP = A['lights_on'], A['silence'], A['drop']

# ---------- 2. drone: 40 -> 60 Hz, pulsing, rising ----------
prog = np.clip(t / VOTE, 0, 1)
f = 40 + 20 * prog ** 1.3
ph = 2 * np.pi * np.cumsum(f) / SR
saw = lambda p: 2 * ((p / (2 * np.pi)) % 1) - 1
raw = np.sin(ph) * .8 + .35 * saw(ph * 1.003) + .25 * saw(ph * .997 + 1) + .2 * np.sin(ph * 2)
dr = lowpass(raw, .012)
pulse_rate = 1.0 + 1.3 * prog
pulse = .55 + .45 * (.5 + .5 * np.sin(2 * np.pi * np.cumsum(pulse_rate) / SR)) ** 2
level = .22 + .5 * prog ** 1.5
drone = dr / np.abs(dr).max() * pulse * level
drone *= 1 - gate(*A['near_silence'], .12) * .97      # near-silence before the lights-out hit
drone *= 1 - gate(SIL_A, SIL_B, .02)                 # total silence
drone *= 1 - gate(VOTE, END + 1, .15)                # music stops for the vote
bed += drone

# ---------- 1. frame one: sub hit + sharp riser ----------
add(hits, np.tanh(2.2 * sweep(70, 28, 2.6, 1.0)), 0.0, 1.0)
add(hits, click(.04, 3), 0.0, .8)
rz = ts(1.7); riser = nburst(1.7, .35, lambda x: x ** 2.5, 4) * .6 + np.sin(2 * np.pi * np.cumsum(300 + 2600 * (rz / 1.7) ** 2) / SR) * (rz / 1.7) ** 3 * .35
add(bed, riser, 0.0, .9)

# ---------- 3. cuts + key-line booms ----------
NS = A['near_silence']
for k, c in enumerate([c for c in A['cuts'] if not NS[0] - .05 <= c < NS[1]]):   # no hit inside the near-silence
    if c >= VOTE: g = .0
    else: g = .35 + .25 * (c / VOTE)
    add(bed, whoosh(10 + k), c - .42, g * .9)
    add(hits, impact(100 + k), c, g)
for k, at in enumerate(A['booms']):
    add(hits, boom(200 + k), at, 1.0)

# ---------- 4. elevator ----------
ding = mixs(metal(1318.5, 2.2, .9, [(1, 1), (2.76, .45), (5.4, .2), (8.9, .08)]), np.pad(metal(1046.5, 1.9, .8, [(1, 1), (2.76, .4), (5.4, .15)]), (int(.3 * SR), 0)))
add(hits, ding, A['ding'], .5)
for a in A['door_open']:                                                    # doors slide open
    add(bed, nburst(1.2, .03, lambda x: np.sin(np.pi * x) ** .7, 21), a, .35)
add(bed, nburst(1.1, .03, lambda x: np.sin(np.pi * x) ** .7, 22), A['door_shut'][0], .45)  # doors slide shut ...
add(hits, mixs(np.tanh(3 * sweep(110, 40, .9, .2)), metal(220, .6, .25, [(1, .6), (2.4, .4), (4.1, .2)])), A['door_shut'][1], 1.0)  # ... and slam
add(bed, nburst(2.8, .02, lambda x: np.sin(np.pi * x), 23), A['door_grind'], .5)  # the last doors start to grind
cr = np.random.RandomState(31); at = A['descent'][0] + .2                    # cable creaks going down
while at < A['descent'][1] - .2:
    dur = .35 + cr.rand() * .5; f0 = 300 + cr.rand() * 500; x = ts(dur)
    sq = np.sin(2 * np.pi * np.cumsum(f0 * (1 + .25 * np.sin(2 * np.pi * 7 * x)) + 60 * x) / SR) * np.sin(np.pi * x / dur) ** 2
    sq = np.tanh(3 * sq) * (.6 + .4 * np.sin(2 * np.pi * 31 * x))
    add(bed, sq, at, .12 + cr.rand() * .1); at += .9 + cr.rand() * 1.6
rum = lowpass(np.random.RandomState(32).randn(N), .003); rum /= np.abs(rum).max()
bed += rum * .5 * gate(*A['descent'], .5) * (1 + .4 * np.sin(t * 11))       # descent rumble
for at in A['counter_blips']:                                               # counter blips
    add(hits, metal(880, .3, .08, [(1, 1), (3, .2)]), at, .25)

# ---------- 5. rules paper ----------
def rustle(dur, seed):
    r = np.random.RandomState(seed); n = r.randn(int(dur * SR)) * (r.rand(int(dur * SR)) < .08)
    n = n - lowpass(n, .2); env_ = np.abs(np.sin(np.linspace(0, np.pi * 3, len(n)))) * np.sin(np.linspace(0, np.pi, len(n)))
    return n * env_
add(bed, rustle(.9, 41), A['rustle'], .9)
tear_at = A['tear'] + .1
x = ts(.9); r = np.random.RandomState(42)
tear = r.randn(len(x)) * (r.rand(len(x)) < .25) * (.5 + .5 * np.sin(2 * np.pi * 38 * x * (1 + x))) * np.sin(np.pi * x / .9) ** .5
add(hits, tear - lowpass(tear, .15), tear_at - .1, 1.0)

# ---------- 6. lights out ----------
x = ts(SIL_A - LIGHTS_ON)
buzz = np.tanh(4 * (np.sign(np.sin(2 * np.pi * 120 * x)) * .6 + np.sin(2 * np.pi * 360 * x) * .3 + np.random.RandomState(51).randn(len(x)) * .15))
buzz *= np.clip(x / .02, 0, 1) * (1 - .5 * (x / x[-1]))
add(hits, buzz, LIGHTS_ON, .22)
for i in range(13):                                                          # a crack per light row
    at = LIGHTS_ON + (12 - i) * .2
    cr_ = np.tanh(3 * mixs(click(.06, 60 + i), .6 * sweep(180, 70, .25, .05)))
    add(hits, cr_, at, .6 + .03 * (12 - i))
hits *= 1 - gate(NS[0], NS[1], .08) * .97                                  # near-silence before the hit
hits *= 1 - gate(SIL_A, SIL_B, .01)                                          # 0.8 s of total silence
bed *= 1 - gate(SIL_A, SIL_B, .01)
add(hits, np.tanh(1.8 * mixs(sweep(65, 24, 4.0, 1.6), .3 * sweep(130, 48, 1.2, .3))), DROP, 1.0)   # bass drop

# ---------- 7. the eyes: breathing + distorted heartbeat ----------
x = t - EYES
br = lowpass(np.random.RandomState(71).randn(N), .02); br /= np.abs(br).max()
cyc = (np.sin(2 * np.pi * x / 3.4) * .5 + .5) ** 3
bed += br * cyc * .45 * gate(EYES, VOTE, .8)
bt = EYES
beat = np.tanh(3.5 * mixs(sweep(70, 40, .32, .08), .5 * sweep(95, 50, .2, .04)))
while bt < FINAL - .05:
    bpm = 62 + 58 * min(1, (bt - EYES) / (VOTE - EYES)) if bt < VOTE else 120
    g = .45 + .35 * min(1, (bt - EYES) / (VOTE - EYES))
    add(hits, beat, bt, g); add(hits, beat, bt + .2, g * .6)
    bt += 60 / bpm

# ---------- 8. door timer ticks, louder each time ----------
for k, (at, _) in enumerate(d['ticks']):
    tick = np.tanh(3 * mixs(click(.02, 80 + k), metal(2400, .12, .03, [(1, 1), (2.3, .5)])))
    add(hits, tick, at, .35 + .09 * k)

# blink zaps
for a, b in A['blinks']:
    xz = ts(b - a); z = np.tanh(5 * np.sign(np.sin(2 * np.pi * 120 * xz)) * np.random.RandomState(int(a)).rand(len(xz)))
    add(hits, z, a, .18)

# ---------- 9. vote: music stopped; the last hit after the question ----------
add(hits, np.tanh(2 * mixs(sweep(80, 26, 1.9, .9), .4 * sweep(200, 70, .3, .06))), FINAL, 1.1)
add(hits, click(.05, 99), FINAL, .9)

# ---------- 10. voice, ducking, loudness ----------
rawv = subprocess.run([FF, '-loglevel', 'error', '-i', os.path.join(ep, 'voice.wav'), '-f', 'f64le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True, check=True).stdout
voice = np.frombuffer(rawv, dtype=np.float64)[:N]; voice = np.pad(voice, (0, N - len(voice)))
voice = voice / (np.abs(voice).max() + 1e-9)
e = np.convolve(np.abs(voice), np.ones(int(.03 * SR)) / int(.03 * SR), mode='same')
on = (e > .02).astype(float)
g = np.empty(N); acc = 0.0
for i in range(0, N, 64):
    v = on[i:i + 64].max(); k = .35 if v > acc else .006                # ~20 ms attack, ~250 ms release
    acc += k * (v - acc); g[i:i + 64] = acc
DUCK = 10 ** (-8 / 20)
bed_d = bed * (1 - (1 - DUCK) * g)
hits_d = hits * (1 - (1 - 10 ** (-4 / 20)) * g)
music = bed_d / (np.abs(bed_d).max() + 1e-9) * .6 + hits_d / (np.abs(hits_d).max() + 1e-9) * .9
mix = voice * .85 + music * .62
mix[int((END - .01) * SR):] = 0                                             # cut on the last frame


def write(name, x, extra=()):
    subprocess.run([FF, '-loglevel', 'error', '-y', '-f', 'f64le', '-ar', str(SR), '-ac', '1', '-i', '-', *extra, os.path.join(ep, name)], input=np.asarray(x, dtype=np.float64).tobytes(), check=True)


write('bed.wav', music / (np.abs(music).max() + 1e-9) * .9)
write('mix_raw.wav', mix / (np.abs(mix).max() + 1e-9) * .95)
# loudness: limiter, then two-pass loudnorm (linear) to -14 LUFS / -1 dBTP
src = os.path.join(ep, 'mix_raw.wav'); lim = os.path.join(ep, 'mix_lim.wav')
subprocess.run([FF, '-loglevel', 'error', '-y', '-i', src, '-af', 'volume=6dB,alimiter=limit=0.7:attack=3:release=60:level=disabled', lim], check=True)
m = subprocess.run([FF, '-hide_banner', '-i', lim, '-af', 'loudnorm=I=-14:TP=-1:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
js = json.loads(m[m.rindex('{'):m.rindex('}') + 1])
af = (f"loudnorm=I=-14:TP=-1:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}"
      f":measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true")
subprocess.run([FF, '-loglevel', 'error', '-y', '-i', lim, '-af', af + ',alimiter=limit=0.84:attack=1:release=40:level=disabled', '-ar', str(SR), os.path.join(ep, 'mix.wav')], check=True)   # final ceiling for true peak -1 dB
subprocess.run([FF, '-loglevel', 'error', '-y', '-i', os.path.join(ep, 'mix.wav'), '-c:a', 'libmp3lame', '-b:a', '192k', os.path.join(ep, 'audio_preview.mp3')], check=True)
os.remove(src); os.remove(lim)
print('wrote bed.wav, mix.wav, audio_preview.mp3', END, 's; final hit at', round(FINAL, 2))
