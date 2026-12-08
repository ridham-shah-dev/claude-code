#!/usr/bin/env python3
"""Build the single timing.json that picture, type, music and sound all read.

Inputs
  words.json   from align_voice.py
  scenes.json  {"film_tail": 1.0, "end_card": 2.0,
                "scenes": [{"id": "hook", "first_word": 0}, {"id": "premise", "first_word": 3}, ...],
                "events": [{"id": "send_press", "word": 26, "offset": 0.0, "kind": "hit", "dur": 0}, ...]}
Output
  timing.json  words snapped to real silences, scene edges on word onsets, events, silences,
               film_end = last word + film_tail, total = film_end + end_card, plus a density check
               (fails loudly if any gap > 0.5 s has no event).

usage: python3 build_timing.py voice.mp3 words.json scenes.json timing.json
"""
import json, subprocess, sys
import numpy as np

audio, words_f, scenes_f, out_f = sys.argv[1:5]
words = json.load(open(words_f))["words"]; S = json.load(open(scenes_f))

pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", audio, "-ac", "1", "-ar", "48000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
x = np.frombuffer(pcm, np.float32); SR, HOP = 48000, 480
rms = np.sqrt(np.convolve(x ** 2, np.ones(HOP) / HOP, "same"))[::HOP]; db = 20 * np.log10(rms + 1e-9); sil = db < db.max() - 35
silences, i = [], 0
while i < len(sil):
    if sil[i]:
        j = i
        while j < len(sil) and sil[j]: j += 1
        if (j - i) * HOP / SR >= .08: silences.append((i * HOP / SR, j * HOP / SR))
        i = j
    else: i += 1
dur = len(x) / SR; voice_end = next((s for s, e in silences if e >= dur - .02), dur)

def snap(t, edge):
    for s, e in silences:
        if s - .02 <= t <= e + .02: return e if edge == "start" else s
    return t
for w in words:
    w["start"] = round(snap(w["start"], "start"), 3); w["end"] = round(max(w["start"] + .05, snap(w["end"], "end")), 3)

film_end = round(voice_end + S.get("film_tail", 1.0), 2); total = round(film_end + S.get("end_card", 2.0), 2)
W = lambda i: words[i]["start"]
sc = S["scenes"]; scenes = []
for k, s in enumerate(sc):
    start = 0.0 if k == 0 else W(s["first_word"]); end = W(sc[k + 1]["first_word"]) if k + 1 < len(sc) else film_end
    scenes.append({"id": s["id"], "start": round(start, 3), "end": round(end, 3),
                   "vo": " ".join(w["w"] for w in words if start <= w["start"] < end)})
scenes.append({"id": "endcard", "start": film_end, "end": total, "vo": ""})
events = sorted([{"id": e["id"], "t": round((W(e["word"]) if "word" in e else e["t"]) + e.get("offset", 0), 3),
                  "kind": e.get("kind", "land"), "dur": e.get("dur", 0), "desc": e.get("desc", "")} for e in S.get("events", [])], key=lambda e: e["t"])

ts = [0.0] + [e["t"] for e in events] + [total]; spans = [(e["t"], e["t"] + e["dur"]) for e in events if e["dur"] > 0]
gaps = [(round(a, 2), round(b, 2)) for a, b in zip(ts, ts[1:]) if b - a > .5 and not any(s <= a + .01 and e >= b - .5 for s, e in spans)]
json.dump({"version": 1, "units": "seconds", "film_end": film_end, "end_card": [film_end, total], "total": total,
           "voice": {"file": audio, "offset": 0.0, "end": round(voice_end, 3), "rule": "never stretched, never cut; image follows voice"},
           "scenes": scenes, "events": events, "silences": [[round(s, 3), round(e, 3)] for s, e in silences], "words": words,
           "density_gaps_over_0_5s": gaps}, open(out_f, "w"), indent=1)
print(f"voice_end {voice_end:.2f}  film_end {film_end}  total {total}  events {len(events)}")
for s in scenes: print(f"  {s['id']:10s} {s['start']:6.2f}-{s['end']:6.2f}  {s['vo']}")
if gaps: print("DENSITY GAPS (add a motivated landing in each):", gaps); sys.exit(1)
