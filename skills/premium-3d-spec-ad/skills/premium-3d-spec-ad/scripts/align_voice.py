#!/usr/bin/env python3
"""Word-align a finished voice-over to its approved script (local, no API key).

Uses faster-whisper word timestamps, then maps the recognised words onto the script
so every script word gets a start/end time, even where ASR splits or merges words.

usage:
  pip install faster-whisper
  python3 align_voice.py voice.mp3 script.txt words.json [--model small.en]
"""
import argparse, difflib, json, re

ap = argparse.ArgumentParser()
ap.add_argument("audio"); ap.add_argument("script"); ap.add_argument("out")
ap.add_argument("--model", default="small.en", help="faster-whisper model (tiny.en/base.en/small.en/medium.en)")
a = ap.parse_args()

from faster_whisper import WhisperModel

script = open(a.script, encoding="utf-8").read().strip()
norm = lambda w: re.sub(r"[^a-z0-9']", "", w.lower().replace("’", "'"))
script_words = script.split()
model = WhisperModel(a.model, device="cpu", compute_type="int8")
segs, _ = model.transcribe(a.audio, word_timestamps=True, beam_size=5, initial_prompt=script, vad_filter=False)
rec = [w for s in segs for w in s.words]
asr, ref = [norm(w.word) for w in rec], [norm(w) for w in script_words]

out = [None] * len(ref); diffs = []
for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(a=asr, b=ref, autojunk=False).get_opcodes():
    if tag == "equal":
        for k in range(i2 - i1): out[j1 + k] = (rec[i1 + k].start, rec[i1 + k].end, rec[i1 + k].probability)
        continue
    diffs.append({"type": tag, "asr": asr[i1:i2], "script": ref[j1:j2]})
    if i2 > i1 and j2 > j1:                       # spread the ASR span evenly over the script words
        t0, t1, n = rec[i1].start, rec[i2 - 1].end, j2 - j1
        for k in range(n): out[j1 + k] = (t0 + (t1 - t0) * k / n, t0 + (t1 - t0) * (k + 1) / n, 0.0)

missing = [script_words[i] for i, o in enumerate(out) if o is None]
words = [{"i": i, "w": w, "start": round(float(o[0]), 3), "end": round(float(o[1]), 3), "p": round(float(o[2]), 3)}
         for i, (w, o) in enumerate(zip(script_words, out)) if o is not None]
json.dump({"source": a.audio, "aligner": f"faster-whisper {a.model}", "words": words, "diffs": diffs, "missing": missing},
          open(a.out, "w"), indent=1)
real = [d for d in diffs if "".join(d["asr"]) != "".join(d["script"])]   # "forty seven" vs "forty-seven" is not an error
print(f"{len(words)}/{len(script_words)} words aligned; {len(real)} real mismatches; missing: {missing or 'none'}")
for d in real: print("  ", d)
