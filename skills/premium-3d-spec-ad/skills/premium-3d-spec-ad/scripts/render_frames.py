#!/usr/bin/env python3
"""Deterministic frame renderer for any page exposing  window.READY  and  window.drawFrame(t, seed).

The page must draw the whole frame as a pure function of t (no requestAnimationFrame, Date.now,
performance.now; seeded PRNG only) into a <canvas id="c">, and expose window.T.total (seconds).
Works with three.js (WebGL via SwiftShader if there is no GPU) and Canvas 2D.

usage:
  pip install playwright numpy pillow && python3 -m playwright install chromium
  # full sequence (JPEG drafts or lossless PNG masters)
  python3 render_frames.py frames OUT_DIR --root PROJECT_DIR --page scene/index.html --w 960 --h 540 --fps 30
  python3 render_frames.py frames OUT_DIR --root . --page scene/index.html --w 1920 --h 1080 --fps 60 --fmt png --query "&mb=8&fps=60"
  # single stills (key frames, look-dev, proofs)
  python3 render_frames.py stills OUT_DIR --root . --page scene/index.html 0 1.2 28.6 [--mb 12 --fps 60]
--mb K   renders K sub-frames across a 180-degree shutter and averages them in linear light (outside the page).
--query  extra URL query string passed to the page (e.g. page-side motion blur "&mb=8&fps=60").
Then: ffmpeg -framerate 60 -i OUT_DIR/f%05d.png -i mix.wav ... (see SKILL.md, deliverables)."""
import argparse, base64, functools, http.server, io, os, socketserver, threading, time
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser(); ap.add_argument("mode", choices=["frames", "stills"]); ap.add_argument("out"); ap.add_argument("times", nargs="*", type=float)
ap.add_argument("--root", default="."); ap.add_argument("--page", required=True)
ap.add_argument("--w", type=int, default=960); ap.add_argument("--h", type=int, default=540); ap.add_argument("--fps", type=int, default=30)
ap.add_argument("--mb", type=int, default=1); ap.add_argument("--fmt", default="jpeg", choices=["jpeg", "png"]); ap.add_argument("--query", default="")
ap.add_argument("--start", type=int, default=0, help="first frame index (resume a sequence)")
a = ap.parse_intermixed_args(); os.makedirs(a.out, exist_ok=True)

root = os.path.abspath(a.root)
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=root); H.log_message = lambda *x, **k: None
class Q(socketserver.ThreadingTCPServer): allow_reuse_address = True; daemon_threads = True
srv = Q(("127.0.0.1", 0), H); port = srv.server_address[1]; threading.Thread(target=srv.serve_forever, daemon=True).start()
url = f"http://127.0.0.1:{port}/{a.page}?w={a.w}&h={a.h}{a.query}"
args = ["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--ignore-gpu-blocklist", "--enable-webgl"]
to_lin = lambda x: np.where(x <= .04045, x / 12.92, ((x + .055) / 1.055) ** 2.4)
to_srgb = lambda x: np.where(x <= .0031308, x * 12.92, 1.055 * np.power(np.clip(x, 0, None), 1 / 2.4) - .055)

with sync_playwright() as p:
    b = p.chromium.launch(args=args); pg = b.new_page(viewport={"width": a.w, "height": a.h})
    errs = []; pg.on("pageerror", lambda e: errs.append(str(e)) or print("PAGE ERROR", e))
    pg.on("console", lambda m: m.type in ("error", "warning") and print("CONSOLE", m.text))
    pg.goto(url); pg.wait_for_function("window.READY===true", timeout=300000)
    def grab(t, seed):
        pg.evaluate(f"window.drawFrame({t},{seed})")
        d = pg.evaluate("document.getElementById('c').toDataURL('image/png')"); return Image.open(io.BytesIO(base64.b64decode(d.split(",", 1)[1])))
    def frame(t, seed):
        if a.mb <= 1: return grab(t, seed).convert("RGB")
        sh = .5 / a.fps; acc = None
        for s in range(a.mb):
            x = to_lin(np.asarray(grab(t + (s + .5) / a.mb * sh - sh / 2, seed).convert("RGB"), np.float32) / 255); acc = x if acc is None else acc + x
        return Image.fromarray((np.clip(to_srgb(acc / a.mb), 0, 1) * 255 + .5).astype(np.uint8))
    save = lambda im, fn: im.save(fn + ".png", compress_level=1) if a.fmt == "png" else im.save(fn + ".jpg", quality=94)
    if a.mode == "stills":
        for t in a.times:
            t0 = time.time(); save(frame(t, round(t * a.fps)), os.path.join(a.out, f"still_{t:07.3f}")); print(f"{t:.3f}s  {time.time() - t0:.1f}s", flush=True)
    else:
        n = round(pg.evaluate("window.T.total") * a.fps); t0 = time.time()
        for i in range(a.start, n):
            save(frame(i / a.fps, i), os.path.join(a.out, f"f{i:05d}"))
            if i % 60 == 0: print(f"frame {i}/{n}  {time.time() - t0:.0f}s", flush=True)
        print("done", n - a.start, "frames", f"{time.time() - t0:.0f}s")
    b.close()
srv.shutdown()
if errs: raise SystemExit("page errors: " + "; ".join(errs))
