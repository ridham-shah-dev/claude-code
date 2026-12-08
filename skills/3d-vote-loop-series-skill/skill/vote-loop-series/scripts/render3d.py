#!/usr/bin/env python3
"""Render a three.js episode (<folder>/episode3d.html) to frames, then to final.mp4.
usage (run from the PROJECT ROOT, where node_modules/three lives):
    python3 scripts/render3d.py series-zombie/ep01 [--w 720] [--fps 30] [--max-frames N] [--audio-only]
The page must expose window.READY=true, window.EP_DURATION (seconds) and window.drawFrame(t).
Needs: npm install three@0.160.0 (in the project root), pip install playwright, ffmpeg.
Tip: 720x1280 is enough for phones and about 2.3x faster than 1080x1920. Use --max-frames 30 for a quick test."""
import argparse, base64, functools, http.server, os, socketserver, subprocess, threading, time
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser()
ap.add_argument('folder'); ap.add_argument('--w', type=int, default=720); ap.add_argument('--fps', type=int, default=30)
ap.add_argument('--max-frames', type=int, default=0); ap.add_argument('--audio-only', action='store_true')
a = ap.parse_args()
root = os.getcwd(); folder = os.path.abspath(a.folder)
frames = os.path.join(folder, 'frames'); voice = os.path.join(folder, 'voice.mp3'); out = os.path.join(folder, 'final.mp4')

def encode():
    cmd = ['ffmpeg', '-y', '-framerate', str(a.fps), '-i', os.path.join(frames, 'f%05d.png')]
    if os.path.exists(voice): cmd += ['-i', voice, '-c:a', 'aac', '-shortest']
    cmd += ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', out]
    subprocess.run(cmd, check=True); print('wrote', out)

if a.audio_only:
    encode(); raise SystemExit

os.makedirs(frames, exist_ok=True)
for f in os.listdir(frames): os.remove(os.path.join(frames, f))
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=root)
H.log_message = lambda *args, **kw: None
class Q(socketserver.TCPServer): allow_reuse_address = True
srv = Q(('127.0.0.1', 0), H); port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
rel = os.path.relpath(os.path.join(folder, 'episode3d.html'), root).replace(os.sep, '/')
args = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--enable-webgl']
t0 = time.time()
with sync_playwright() as p:
    b = p.chromium.launch(args=args)
    pg = b.new_page(viewport={'width': a.w, 'height': round(a.w * 16 / 9)})
    pg.on('pageerror', lambda e: print('PAGE ERROR', e))
    pg.goto(f'http://127.0.0.1:{port}/{rel}?w={a.w}')
    pg.wait_for_function('window.READY===true', timeout=120000)
    dur = pg.evaluate('window.EP_DURATION'); n = int(dur * a.fps)
    if a.max_frames: n = min(n, a.max_frames)
    for i in range(n):
        pg.evaluate(f'window.drawFrame({i / a.fps})')
        data = pg.evaluate("document.getElementById('c').toDataURL('image/png')")
        open(os.path.join(frames, f'f{i:05d}.png'), 'wb').write(base64.b64decode(data.split(',', 1)[1]))
        if i % 60 == 0: print(f'frame {i}/{n}  {time.time() - t0:.0f}s elapsed', flush=True)
    b.close()
srv.shutdown()
print(f'{n} frames in {time.time() - t0:.0f}s')
encode()
