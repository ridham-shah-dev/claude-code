#!/usr/bin/env python3
"""Render the HTML designs in assets/src/ to PNG files in assets/.

  python assets/src/render.py            (run capture.py first for the example images)
"""
import os
import pathlib
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.dirname(HERE)
JOBS = {  # source html: (output png, width, height)
    "banner.html": ("banner.png", 1600, 560),
    "social.html": ("social-preview.png", 1280, 640),
    "logo.html": ("logo.png", 512, 512),
    "example-ui.html": ("example-ui-test.png", 1600, 900),
    "example-security.html": ("example-security.png", 1600, 860),
    "example-report.html": ("example-report.png", 1600, 900),
}


def main():
    from playwright.sync_api import sync_playwright
    only = set(sys.argv[1:])
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for src, (png, w, h) in JOBS.items():
            if only and src not in only:
                continue
            if not os.path.exists(os.path.join(HERE, src)):
                print("skip (missing)", src)
                continue
            page = br.new_page(viewport={"width": w, "height": h}, device_scale_factor=1)
            page.goto(pathlib.Path(HERE, src).as_uri())
            page.wait_for_load_state("networkidle")
            page.evaluate("document.fonts.ready")
            page.screenshot(path=os.path.join(OUT, png), omit_background=src == "logo.html")
            page.close()
            print("wrote assets/" + png)
        br.close()


if __name__ == "__main__":
    main()
