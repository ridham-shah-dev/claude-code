#!/usr/bin/env python3
"""List the frames whose 2D UI (captions, rule tags, pills, HUD) differs between two episode JSONs.
usage (project root): python3 scripts/ui_diff.py series-3d/ep01 episode_v1.json episode.json [fps] > changed.txt"""
import functools, http.server, json, os, socketserver, sys, threading
from playwright.sync_api import sync_playwright
folder = os.path.abspath(sys.argv[1]); A, B = sys.argv[2], sys.argv[3]; fps = int(sys.argv[4]) if len(sys.argv) > 4 else 30; root = os.getcwd()
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=root); H.log_message = lambda *a, **k: None
class Q(socketserver.TCPServer): allow_reuse_address = True
srv = Q(('127.0.0.1', 0), H); port = srv.server_address[1]; threading.Thread(target=srv.serve_forever, daemon=True).start()
rel = os.path.relpath(os.path.join(folder, 'episode3d.html'), root)

def sigs(ep):
    with sync_playwright() as p:
        b = p.chromium.launch(args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--enable-webgl'])
        pg = b.new_page(viewport={'width': 720, 'height': 1280}); pg.goto(f'http://127.0.0.1:{port}/{rel}?w=720&uionly=1&ep={ep}')
        pg.wait_for_function('window.READY===true', timeout=180000); n = int(pg.evaluate('window.EP_DURATION') * fps)
        out = [json.dumps(pg.evaluate(f'(window.drawFrame({i / fps}), window.UIBOX)')) for i in range(n)]
        b.close(); return out

a, b = sigs(A), sigs(B)
srv.shutdown()
ch = [i for i in range(min(len(a), len(b))) if a[i] != b[i]]
print(' '.join(map(str, ch)))
print(f'{len(ch)} of {len(b)} frames changed', file=sys.stderr)
