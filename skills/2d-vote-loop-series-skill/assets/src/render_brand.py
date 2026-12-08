#!/usr/bin/env python3
"""Render assets/logo.png and assets/banner.png from brand.html. usage: python3 assets/src/render_brand.py
Needs: pip install playwright && playwright install chromium"""
import base64, os
from playwright.sync_api import sync_playwright

here = os.path.dirname(os.path.abspath(__file__))
out = os.path.dirname(here)
jobs = [("logo.png", "drawLogo(512)", 512, 512), ("banner.png", "drawBanner(1280, 640)", 1280, 640)]
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 1280, "height": 640})
    pg.goto("file://" + os.path.join(here, "brand.html"))
    pg.wait_for_function("window.READY")
    for name, call, w, h in jobs:
        pg.evaluate(call)
        data = pg.evaluate("document.getElementById('c').toDataURL('image/png')")
        with open(os.path.join(out, name), "wb") as f:
            f.write(base64.b64decode(data.split(",", 1)[1]))
        print("wrote", name, w, h)
    b.close()
