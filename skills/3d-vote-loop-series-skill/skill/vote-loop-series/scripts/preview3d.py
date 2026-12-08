#!/usr/bin/env python3
"""Render single frames of <folder>/episode3d.html at chosen times.
usage (from the project root): python3 scripts/preview3d.py series-3d/ep01 out_dir 3.5 21.5 ..."""
import base64, functools, http.server, os, socketserver, sys, threading, time
from playwright.sync_api import sync_playwright

folder, outdir, times = os.path.abspath(sys.argv[1]), sys.argv[2], [float(x) for x in sys.argv[3:]]
os.makedirs(outdir, exist_ok=True); root = os.getcwd()
H = functools.partial(http.server.SimpleHTTPRequestHandler, directory=root); H.log_message = lambda *a, **k: None
class Q(socketserver.TCPServer): allow_reuse_address = True
srv = Q(('127.0.0.1', 0), H); port = srv.server_address[1]; threading.Thread(target=srv.serve_forever, daemon=True).start()
rel = os.path.relpath(os.path.join(folder, 'episode3d.html'), root)
args = ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--enable-webgl']
with sync_playwright() as p:
    b = p.chromium.launch(args=args); pg = b.new_page(viewport={'width': 720, 'height': 1280})
    pg.on('pageerror', lambda e: print('PAGE ERROR', e)); pg.on('console', lambda m: m.type in ('error', 'warning') and print('CONSOLE', m.text))
    pg.goto(f'http://127.0.0.1:{port}/{rel}?w=720' + os.environ.get('PREVIEW_QUERY', '')); pg.wait_for_function('window.READY===true', timeout=180000)   # PREVIEW_QUERY='&ui=0': no UI
    for t in times:
        t0 = time.time(); pg.evaluate(f'window.drawFrame({t})')
        data = pg.evaluate("document.getElementById('c').toDataURL('image/png')")
        fn = os.path.join(outdir, f'prev_{t:06.2f}.png'); open(fn, 'wb').write(base64.b64decode(data.split(',', 1)[1]))
        print(f'{fn}  {time.time() - t0:.1f}s', flush=True)
    b.close()
srv.shutdown()
