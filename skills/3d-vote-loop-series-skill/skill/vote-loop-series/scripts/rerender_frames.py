#!/usr/bin/env python3
"""Re-render only the listed frame indices of <folder>/episode3d.html into <folder>/frames/fNNNNN.png.
usage (project root): python3 scripts/rerender_frames.py series-3d/ep01 changed.txt [fps]"""
import base64, functools, http.server, os, socketserver, sys, threading, time
from playwright.sync_api import sync_playwright
folder = os.path.abspath(sys.argv[1]); idx = [int(x) for x in open(os.path.join(folder, sys.argv[2])).read().split()]
fps = int(sys.argv[3]) if len(sys.argv) > 3 else 30; root = os.getcwd(); frames = os.path.join(folder, 'frames')
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=root); H.log_message = lambda *a, **k: None
class Q(socketserver.TCPServer): allow_reuse_address = True
srv = Q(('127.0.0.1', 0), H); port = srv.server_address[1]; threading.Thread(target=srv.serve_forever, daemon=True).start()
rel = os.path.relpath(os.path.join(folder, 'episode3d.html'), root); t0 = time.time()
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--enable-webgl'])
    pg = b.new_page(viewport={'width': 720, 'height': 1280}); pg.on('pageerror', lambda e: print('PAGE ERROR', e))
    pg.goto(f'http://127.0.0.1:{port}/{rel}?w=720'); pg.wait_for_function('window.READY===true', timeout=180000)
    for k, i in enumerate(idx):
        pg.evaluate(f'window.drawFrame({i / fps})')
        data = pg.evaluate("document.getElementById('c').toDataURL('image/png')")
        open(os.path.join(frames, f'f{i:05d}.png'), 'wb').write(base64.b64decode(data.split(',', 1)[1]))
        if k % 100 == 0: print(f'{k}/{len(idx)}  {time.time() - t0:.0f}s', flush=True)
    b.close()
srv.shutdown()
print(f'{len(idx)} frames re-rendered in {time.time() - t0:.0f}s')
