#!/usr/bin/env python3
"""Render the staged covers of <folder>/episode3d.html (window.drawCover) at 1080x1920, no UI.
usage (project root): python3 scripts/render_covers.py series-3d/ep01 series-3d/ep01/covers/drafts/scary_raw A B C
Writes raw_<id>.png and positions.json (eye and counter pixel positions for the finish pass)."""
import base64, functools, http.server, json, os, socketserver, sys, threading
from playwright.sync_api import sync_playwright
folder, outdir, ids = os.path.abspath(sys.argv[1]), sys.argv[2], sys.argv[3:]
os.makedirs(outdir, exist_ok=True); root = os.getcwd()
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=root); H.log_message = lambda *a, **k: None
class Q(socketserver.TCPServer): allow_reuse_address = True
srv = Q(('127.0.0.1', 0), H); port = srv.server_address[1]; threading.Thread(target=srv.serve_forever, daemon=True).start()
rel = os.path.relpath(os.path.join(folder, 'episode3d.html'), root); pos = {}
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--enable-webgl'])
    pg = b.new_page(viewport={'width': 1080, 'height': 1920}); pg.on('pageerror', lambda e: print('PAGE ERROR', e))
    pg.goto(f'http://127.0.0.1:{port}/{rel}?w=1080&ui=0'); pg.wait_for_function('window.READY===true', timeout=180000)
    for i in ids:
        pos[i] = pg.evaluate(f"window.drawCover('{i}')")
        data = pg.evaluate("document.getElementById('c').toDataURL('image/png')")
        open(os.path.join(outdir, f'raw_{i}.png'), 'wb').write(base64.b64decode(data.split(',', 1)[1])); print(i, pos[i], flush=True)
    b.close()
srv.shutdown()
json.dump(pos, open(os.path.join(outdir, 'positions.json'), 'w'), indent=1)
