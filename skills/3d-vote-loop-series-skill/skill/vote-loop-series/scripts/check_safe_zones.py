#!/usr/bin/env python3
"""Check every frame's UI text boxes against the safe zones (720x1280):
>= 80 px from the sides, nothing in the top 180 px or the bottom 270 px.
usage (project root): python3 scripts/check_safe_zones.py series-3d/ep01 [fps]"""
import functools, http.server, json, os, socketserver, sys, threading
from playwright.sync_api import sync_playwright
folder = os.path.abspath(sys.argv[1]); fps = int(sys.argv[2]) if len(sys.argv) > 2 else 30; root = os.getcwd()
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=root); H.log_message = lambda *a, **k: None
class Q(socketserver.TCPServer): allow_reuse_address = True
srv = Q(('127.0.0.1', 0), H); port = srv.server_address[1]; threading.Thread(target=srv.serve_forever, daemon=True).start()
rel = os.path.relpath(os.path.join(folder, 'episode3d.html'), root)
bad, seen = [], set()
with sync_playwright() as p:
    b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--enable-webgl'])
    pg = b.new_page(viewport={'width': 720, 'height': 1280}); pg.goto(f'http://127.0.0.1:{port}/{rel}?w=720&uionly=1')
    pg.wait_for_function('window.READY===true', timeout=180000); n = int(pg.evaluate('window.EP_DURATION') * fps)
    for i in range(n):
        boxes = pg.evaluate(f'(window.drawFrame({i / fps}), window.UIBOX)')
        for kind, txt, x0, y0, x1, y1, *_ in boxes:
            if x0 < 80 or x1 > 640 or y0 < 180 or y1 > 1010:
                key = (kind, txt)
                if key not in seen: seen.add(key); bad.append((i / fps, kind, txt, round(x0), round(y0), round(x1), round(y1)))
    b.close()
srv.shutdown()
for x in bad: print('OUTSIDE', x)
print(f'{n} frames checked, {len(bad)} UI items outside the safe zones')
sys.exit(1 if bad else 0)
