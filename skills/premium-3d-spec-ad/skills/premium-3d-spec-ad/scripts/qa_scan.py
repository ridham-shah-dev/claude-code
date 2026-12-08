#!/usr/bin/env python3
"""Picture QA for a rendered frame folder (f00000.png|jpg ...).

Checks
  1. whole-frame freeze scan  : fails if any window > 0.5 s has mean frame difference under --thr
  2. local motion             : longest stretch where NO 16x16 block anywhere moves (catches small-object beats)
  3. flash / pop detector     : frames whose brightness jumps > 1.8x the median (e.g. a stray layer for 2-5 frames)
  4. loop seam                : last frame vs frame 0
  5. contact sheet every 0.25 s + motion graph
Thresholds: --thr 0.12 at 30 fps, about 0.06 at 60 fps (per-frame differences halve).

usage: python3 qa_scan.py FRAMES_DIR OUT_DIR --fps 60 [--thr 0.06]
exit code 1 if any check fails."""
import argparse, glob, json, os, sys
import numpy as np
from PIL import Image, ImageDraw

ap = argparse.ArgumentParser(); ap.add_argument("frames"); ap.add_argument("out"); ap.add_argument("--fps", type=int, default=30)
ap.add_argument("--thr", type=float, default=None); a = ap.parse_args(); os.makedirs(a.out, exist_ok=True)
thr = a.thr if a.thr is not None else (0.12 if a.fps <= 30 else 0.06)
fs = sorted(glob.glob(os.path.join(a.frames, "f*.png")) + glob.glob(os.path.join(a.frames, "f*.jpg")))
if not fs: sys.exit("no frames found")
small = lambda f: np.asarray(Image.open(f).convert("L").resize((480, 270), Image.BILINEAR), np.float32)
prev = small(fs[0]); d, loc, bright = [0.0], [99.0], [prev.mean()]
for f in fs[1:]:
    cur = small(f); diff = np.abs(cur - prev); d.append(float(diff.mean()))
    loc.append(float(diff[:264].reshape(33, 8, 60, 8).mean(axis=(1, 3)).max())); bright.append(float(cur.mean())); prev = cur
d, loc, bright = map(np.array, (d, loc, bright))

def runs(mask, min_s):
    out, i = [], 0
    while i < len(mask):
        if mask[i]:
            j = i
            while j < len(mask) and mask[j]: j += 1
            if (j - i) / a.fps > min_s: out.append((round(i / a.fps, 2), round(j / a.fps, 2)))
            i = j
        else: i += 1
    return out
frozen = runs(d < thr, .5)
still = loc < 2.0; longest, r = 0, 0
for s in still[1:]: r = r + 1 if s else 0; longest = max(longest, r)
med = np.median(bright); flashes = [round(i / a.fps, 3) for i, v in enumerate(bright) if v > 1.8 * med and v - med > 12]
seam = float(np.abs(small(fs[-1]) - small(fs[0])).mean())

Wg, Hg = 1800, 260; g = Image.new("RGB", (Wg, Hg), "white"); dr = ImageDraw.Draw(g); top = max(1.0, np.percentile(d, 99))
dr.line([(i / len(d) * Wg, Hg - 20 - min(1, v / top) * (Hg - 40)) for i, v in enumerate(d)], fill="#3566F0", width=2)
ty = Hg - 20 - thr / top * (Hg - 40); dr.line([(0, ty), (Wg, ty)], fill="red"); g.save(os.path.join(a.out, "motion_graph.png"))
step = max(1, round(a.fps * .25)); picks = fs[::step]; cols, tw, th = 12, 192, 108; rows = (len(picks) + cols - 1) // cols
sheet = Image.new("RGB", (cols * tw, rows * th), "white")
for k, f in enumerate(picks):
    im = Image.open(f).convert("RGB").resize((tw, th)); ImageDraw.Draw(im).text((3, 2), f"{k * step / a.fps:.2f}", fill="red"); sheet.paste(im, ((k % cols) * tw, (k // cols) * th))
sheet.save(os.path.join(a.out, "contact_sheet.jpg"), quality=90)

rep = {"frames": len(fs), "fps": a.fps, "freeze_threshold": thr, "frozen_over_0_5s": frozen,
       "longest_no_local_motion_s": round(longest / a.fps, 2), "flash_frames_s": flashes, "loop_seam_diff": round(seam, 2),
       "top_jumps": sorted(((round(i / a.fps, 2), round(v, 1)) for i, v in enumerate(d)), key=lambda x: -x[1])[:8]}
rep["pass"] = bool(not frozen and rep["longest_no_local_motion_s"] <= .5 and not flashes)
json.dump(rep, open(os.path.join(a.out, "qa_scan.json"), "w"), indent=1); print(json.dumps(rep, indent=1))
sys.exit(0 if rep["pass"] else 1)
