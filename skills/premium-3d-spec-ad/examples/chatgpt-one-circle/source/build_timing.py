#!/usr/bin/env python3
"""Build timing.json, the single source of truth for picture, type, music and SFX.
Reads voice/words.json (faster-whisper) + the voice audio, snaps word edges to real silences,
then anchors every scene, counter drop, landing and camera key to a word.
usage (from chatgpt-spec-ad/): python3 tools/build_timing.py"""
import json, math, subprocess
import numpy as np

FPS, END_CARD = 60, 2.0
words = json.load(open("voice/words.json"))["words"]

# ---- audio envelope + silences (-35 dB under peak, >= 80 ms) ----
pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", "voice/voice.mp3", "-ac", "1", "-ar", "48000", "-f", "f32le", "-"],
                     capture_output=True, check=True).stdout
x = np.frombuffer(pcm, np.float32); SR, HOP = 48000, 480
rms = np.sqrt(np.convolve(x ** 2, np.ones(HOP) / HOP, "same"))[::HOP]
db = 20 * np.log10(rms + 1e-9); sil = db < db.max() - 35
silences, i = [], 0
while i < len(sil):
    if sil[i]:
        j = i
        while j < len(sil) and sil[j]: j += 1
        if (j - i) * HOP / SR >= 0.08: silences.append((i * HOP / SR, j * HOP / SR))
        i = j
    else: i += 1
dur = len(x) / SR
voice_end = next((s for s, e in silences if e >= dur - 0.02), dur)   # start of the trailing silence

def snap(t, edge):
    for s, e in silences:
        if s - 0.02 <= t <= e + 0.02:
            return e if edge == "start" else s
    return t
for w in words:
    w["start"] = round(snap(float(w["start"]), "start"), 3)
    w["end"] = round(max(w["start"] + 0.05, snap(float(w["end"]), "end")), 3)
W = lambda i: words[i]["start"]          # word onset by index
WE = lambda i: words[i]["end"]
FILM_END = round(voice_end + 1.09, 2)     # ~1 s after the last word
TOTAL = round(FILM_END + END_CARD, 2)

# ---- geometry: six loops on the logo's own circle grid (angles measured from the supplied logo) ----
R_LOOP = 6.0
LOBES = [102, 41, 341, 282, 221, 161]     # degrees, CCW from screen-right, clockwise landing order from the top
PX2M = R_LOOP / 242.5                      # logo px -> metres (seed-of-life: d = r = Rmax/2 = 242.5 px)
FEATURES = ["search", "image", "report", "voice", "study", "memory"]
def C(k, d=R_LOOP):
    a = math.radians(LOBES[k]); return [round(d * math.cos(a), 3), round(-d * math.sin(a), 3)]   # world x,z (screen-up = -z)

# ---- scenes, all edges on words ----
scenes = [
    ("hook",    0.0,   W(3),  "Forty-seven tabs open,", "first frame = 'Ask anything' bar + 47-tabs badge, moving by 0.3 s"),
    ("premise", W(3),  W(22), "and the last thing this box does is the reason you'll close every one, so stay to the end,", "crash-back into the tab canyon; six empty pads tease the ending"),
    ("trigger", W(22), W(28), "because first, you just ask anything,", "send press; shockwave; 0.3 s hush; RE-HOOK 1"),
    ("search",  W(28), W(33), "and it searches the web,", "Web search"),
    ("image",   W(33), W(38), "draws what you can't explain,", "Create image"),
    ("report",  W(38), W(46), "writes the whole report while you get coffee,", "Deep research"),
    ("voice",   W(46), W(51), "talks it through out loud,", "voice"),
    ("study",   W(51), W(57), "teaches it back until it sticks,", "Study mode"),
    ("memory",  W(57), W(71), "and finally, it remembers all of it, so tomorrow you don't start from zero,", "BIGGEST scene: Projects + memory; RE-HOOK 2; counter hits 0"),
    ("lockup",  W(71), FILM_END, "ChatGPT, ask anything.", "top-down: six loops = logo grid; official logo resolves; tagline"),
    ("endcard", FILM_END, TOTAL, "", "signature + disclaimer, then loop dive back into frame 0"),
]

# ---- tabs counter: 47 -> 38 -> 29 -> 19 -> 9 -> 0 ----
counter = [
    {"t": 0.0,  "land": 0.25, "from": None, "to": 47, "word": "(frame 0)"},
    {"t": W(33), "land": W(33) + 0.22, "from": 47, "to": 38, "word": "draws"},
    {"t": W(38), "land": W(38) + 0.22, "from": 38, "to": 29, "word": "writes"},
    {"t": W(46), "land": W(46) + 0.22, "from": 29, "to": 19, "word": "talks"},
    {"t": W(51), "land": W(51) + 0.22, "from": 19, "to": 9,  "word": "teaches"},
    {"t": W(59), "land": W(63), "from": 9, "to": 0, "word": "it remembers all of it (rolls one digit per tick, lands 0 on the final 'it')"},
]
tab_groups = {"image": 9, "report": 9, "voice": 10, "study": 10, "memory": 9}   # 47 - 9 = 38, -9 = 29, -10 = 19, -10 = 9, -9 = 0

# ---- ribbon loop draw windows (one loop per feature, each closes before the next starts) ----
loops = []
for k, f in enumerate(FEATURES):
    s = dict(scenes=[x for x in scenes if x[0] == f][0])
    st, en = s["scenes"][1], s["scenes"][2]
    if f == "memory": st = W(59)          # loop starts on "it remembers", closes on "zero"
    loops.append({"feature": f, "k": k, "lobe_deg": LOBES[k], "center_xz": C(k), "radius": R_LOOP,
                  "draw_start": round(st, 3), "draw_end": round(W(70) if f == "memory" else en - 0.07, 3)})

# ---- events (every landing / hit; music and SFX read these) ----
E = []
def ev(t, id, kind, desc, dur=0.0): E.append({"t": round(t, 3), "id": id, "kind": kind, "dur": dur, "desc": desc})
ev(0.00, "frame0", "frame", "macro: composer 'Ask anything' + cursor; matches last frame for the loop")
ev(0.12, "cursor_blink_1", "ui", "cursor blink on")
ev(0.25, "badge_land", "land", "'47 tabs' badge springs in")
for n, t in enumerate(np.arange(0.45, 2.05, 0.32)): ev(t, f"tab_rain_{n}", "land", "tab slab drops in behind composer")
ev(W(1), "push_start", "camera", "slow push-in starts on 'tabs'")
ev(W(3), "crash_back", "camera", "crash-back reveals the tab canyon", 0.9)
ev(W(8), "box_glint", "hit", "rim-light sweep across the composer on 'box'")
ev(W(10), "towers_wobble", "move", "tab towers wobble")
ev(W(14), "tab_lean_close", "move", "nearest tabs lean in on 'close'")
ev(W(15), "domino_row", "move", "one row of tabs dominoes (no tab removed)", 0.6)
for n, i in enumerate([17, 18, 19, 20, 21]): ev(W(i), f"pad_light_{n}", "land", "station pad lights in floor")
ev(WE(21), "pad_light_5_memory", "land", "6th pad (memory) pulses: 'the end'")
ev(W(22), "swoop_to_send", "camera", "swoop down to send button", 1.0)
ev(W(23), "pad0_pulse", "hit", "search pad pulses on 'first'")
ev(W(24), "send_anticipate", "move", "send puck lifts 2 mm (anticipation)")
ev(W(26), "send_press", "hit", "send puck presses 6 mm on 'ask'")
ev(W(27), "ribbon_emerges", "move", "ribbon tip leaves the puck")
ev(WE(27), "SHOCKWAVE", "hit", "air shockwave; all tabs blow back on springs; music hard stop")
ev(WE(27), "HUSH", "silence", "music silence until 'and'", round(W(28) - WE(27), 3))
ev(WE(27) + 0.05, "REHOOK_1", "camera", "RE-HOOK 1: spring whip up and around after the ribbon", round(W(28) + 0.35 - WE(27), 3))
# search
ev(W(30), "card_1", "land", "result card flips upright"); ev(W(31) + 0.1, "card_2", "land", "card 2"); ev(W(32), "card_3", "land", "card 3")
ev(W(32) + 0.18, "pill_1", "land", "citation pill pops"); ev(W(32) + 0.36, "pill_2", "land", "citation pill pops")
# image
ev(W(34), "canvas_land", "land", "canvas slab lands"); ev(W(35), "develop_start", "move", "image develops center-out", round(W(37) - W(35), 3))
ev(W(37), "develop_done", "land", "image resolves")
# report
for n, i in enumerate([39, 40, 41, 42]): ev(W(i), f"page_{n}", "land", "report page lands on stack")
ev(W(43), "binder_clunk", "land", "spine binds the report"); ev(W(45), "cup_land", "land", "coffee cup slides in on 'coffee'")
ev(W(45) + 0.3, "steam", "move", "steam rises", 0.5)
# voice
ev(W(46), "wave_lift", "move", "ribbon lifts into waveform; blue bounce", round(W(51) - W(46), 3))
for n, i in enumerate([47, 48, 49, 50]): ev(W(i), f"wave_peak_{n}", "hit", "waveform peak on word")
# study
ev(W(52), "quiz_land", "land", "quiz card lands"); ev(W(53), "opt_a", "land", "option A"); ev(W(54), "opt_b", "land", "option B")
ev(W(55), "opt_c", "land", "option C"); ev(W(56), "opt_press", "hit", "option B pressed on 'sticks'"); ev(W(56) + 0.3, "check_land", "land", "white check lands")
# memory (biggest)
ev(W(57), "REHOOK_2", "camera", "RE-HOOK 2: rocket crane up and 180 deg over to the memory pad", round(W(59) - W(57), 3))
ev(W(59), "PROJECTS_SLAM", "hit", "giant Projects slab slams up out of the floor (surprise landing)")
for n in range(9):
    ev(W(59) + 0.1 + n * (W(63) - W(59) - 0.1) / 9, f"tab_to_project_{n}", "land", "last tabs flip and file into the project (counter tick)")
ev(W(61), "toggle_1", "land", "toggle 'Reference saved memories' flips on")
ev(W(62), "toggle_2", "land", "toggle 'Reference chat history' flips on")
ev(W(63), "COUNTER_ZERO", "hit", "counter lands on 0")
for n, (i, f) in enumerate(zip([65, 66, 67, 69, 70], FEATURES[:5])):
    ev(W(i), f"recall_{f}", "land", f"{f} hero object flies home into the project")
ev(W(70), "loop_6_closes", "hit", "sixth loop closes on 'zero'")
ev(W(70) + 0.15, "crane_up", "camera", "crane to top-down", round(W(71) - W(70) - 0.15, 3))
ev(W(70) + 0.25, "stations_sink", "move", "stations sink into floor", 0.45)
# lockup
ev(W(71), "rings_read", "hit", "top-down: six glowing loops read as the logo's construction grid")
ev(W(71), "rings_settle", "move", "rings tighten onto the logo grid with a damped settle", 0.9)
ev(W(71) + 0.15, "tile_rise", "land", "white app-icon tile rises under the rings (black logo needs a light ground)", 0.45)
ev(W(71) + 0.5, "logo_wipe", "move", "official logo masked in from centre", 0.8)
ev(W(71) + 1.1, "rings_fade", "move", "rings fade out, logo stays unaltered", 0.7)
ev(W(72), "tagline_land", "land", "keycap 'Ask' lands under the tile")
ev(W(73), "tagline_land_2", "land", "keycap 'anything' lands")
for n, t in enumerate(np.arange(W(73) + 0.45, 27.9, 0.45)): ev(t, f"hold_push_{n}", "move", "slow push + roll easing out")
ev(27.9, "camera_settle", "land", "camera settles; logo pixel-exact from here")
ev(FILM_END, "signature_land", "land", "'Made by [YOUR NAME]'")
ev(FILM_END + 0.35, "disclaimer_land", "land", "disclaimer line")
ev(FILM_END + 0.4, "sheen_sweep", "move", "soft light sweep across the tile", 0.9)
ev(FILM_END + 0.85, "end_hold", "move", "hold")
ev(TOTAL - 0.65, "LOOP_DIVE", "camera", "dive to frame-0 position; composer rises through logo's centre hole; texts fade", 0.65)
ev(TOTAL - 0.12, "composer_land", "land", "composer settles = frame 0")
# fills found by the density check: each is a motivated action, not filler
ev(W(8), "drift_to_box", "camera", "slow lateral drift past the composer", round(W(14) - W(8), 3))
ev(W(11) + 0.1, "tower_settle_1", "land", "wobbling tower settles")
ev(W(16), "orbit_low", "camera", "low orbit reveals the six floor pads", round(W(22) - W(16), 3))
ev(W(27) + 0.26, "send_bottom", "land", "puck bottoms out, ribbon tip stretches")
for lp in loops:
    ev(lp["draw_end"], f"loop_close_{lp['feature']}", "hit", f"ribbon closes the {lp['feature']} loop (ring chime)")
for c in counter[1:5]:
    ev(c["t"], f"tabs_topple_{c['to']}", "move", f"{c['from'] - c['to']} tabs topple flat and sink through floor slots", 0.65)
ev(W(37) + 0.4, "image_present", "land", "canvas tilts 8 deg toward camera and settles")
ev(W(56) + 0.6, "quiz_settle", "land", "quiz card settles, option springs back")
ev(W(63) + 0.3, "project_lid", "land", "project slab lid settles after the zero hit")
E.sort(key=lambda e: e["t"])

# ---- density check (events only; the motion scan on rendered frames is the real gate) ----
ts = [0.0] + [e["t"] for e in E] + [TOTAL]
spans = [(e["t"], e["t"] + e["dur"]) for e in E if e["dur"] > 0]
gaps = []
for a, b in zip(ts, ts[1:]):
    if b - a > 0.5 and not any(s <= a + 0.01 and e >= b - 0.5 for s, e in spans):
        gaps.append((round(a, 2), round(b, 2)))

out = {
    "version": 1, "units": "seconds", "fps_master": FPS, "fps_draft": 30,
    "film_end": FILM_END, "end_card": [FILM_END, TOTAL], "total": TOTAL,
    "voice": {"file": "voice/voice.mp3", "offset": 0.0, "end": round(voice_end, 3),
              "rule": "never stretched, never cut; image follows voice"},
    "rehooks": [{"id": "REHOOK_1", "t": round(WE(27), 3)}, {"id": "REHOOK_2", "t": round(W(57), 3)}],
    "loop": "last frame (composer, no badge) == frame 0 minus the badge; badge springs in by 0.25 s",
    "geometry": {"loop_radius_m": R_LOOP, "logo_px_to_m": round(PX2M, 6), "logo_world_size_m": round(960 * PX2M, 3),
                 "logo_center_xz": [0, 0], "screen_up": "-z", "lobes_deg": LOBES},
    "scenes": [{"id": a, "start": round(b, 3), "end": round(c, 3), "vo": d, "note": e} for a, b, c, d, e in scenes],
    "counter": [{**c, "t": round(c["t"], 3), "land": round(c["land"], 3)} for c in counter],
    "tab_groups": tab_groups,
    "loops": loops,
    "events": E,
    "silences": [[round(s, 3), round(e, 3)] for s, e in silences],
    "words": words,
    "density_gaps_over_0_5s": gaps,
}
json.dump(out, open("timing.json", "w"), indent=1)
print(f"voice_end {voice_end:.2f}  film_end {FILM_END}  total {TOTAL}  events {len(E)}  gaps {gaps}")
for s in out["scenes"]: print(f"  {s['id']:8s} {s['start']:6.2f}-{s['end']:6.2f}  {s['vo']}")
print("  counter:", [(c['to'], c['t'], c['land']) for c in out["counter"]])
print("  rehooks:", out["rehooks"])
