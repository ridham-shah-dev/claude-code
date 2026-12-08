#!/usr/bin/env python3
"""Make the example outputs and screenshots in examples/ and assets/.

Runs the real skill scripts on sample-app (before) and sample-app-fixed (after).
Nothing here is mocked: every file comes from a real run.

  pip install flask playwright && python -m playwright install chromium
  python assets/src/capture.py
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SK = os.path.join(ROOT, ".claude", "skills", "app-audit", "scripts")
SHOTS = os.path.join(ROOT, "assets", "examples")
PY = sys.executable
APPS = {"before": ("sample-app", 5101), "after": ("sample-app-fixed", 5102)}
ENV = dict(os.environ, AUDIT_PASSWORD="alice-test-pw", AUDIT_PASSWORD_A="alice-test-pw",
           AUDIT_PASSWORD_B="bob-test-pw", NOTEBOX_SECRET_KEY="example-run-only")


def start(folder, port, db):
    env = dict(ENV, PORT=str(port), NOTEBOX_DB=db)
    p = subprocess.Popen([PY, "app.py"], cwd=os.path.join(ROOT, folder), env=env,
                         stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
    for _ in range(50):
        try:
            urllib.request.urlopen(f"http://127.0.0.1:{port}/", timeout=1)
            return p
        except Exception:  # noqa: BLE001
            time.sleep(0.2)
    raise SystemExit(f"{folder} did not start")


def stop(p):
    try:
        os.killpg(p.pid, 15)
    except Exception:  # noqa: BLE001
        p.terminate()


def run(script, *args):
    r = subprocess.run([PY, os.path.join(SK, script), *args], capture_output=True, text=True, env=ENV, cwd=ROOT)
    if r.returncode:
        raise SystemExit(f"{script} failed:\n{r.stderr[-1500:]}")


def audit(name, folder, port):
    out = os.path.join(ROOT, "examples", name)
    shutil.rmtree(out, ignore_errors=True)
    b = f"http://127.0.0.1:{port}"
    rel_app = folder
    run("map_app.py", rel_app, "--out", out)
    run("scan_code.py", rel_app, "--out", out)
    run("click_audit.py", "--base", b, "--login-url", "/login", "--username", "alice", "--out", out)
    run("access_check.py", "--base", b, "--login", "/login", "--user-a", "alice", "--user-b", "bob",
        "--paths", "/notes/1", "--out", out)
    run("probe_inputs.py", "--base", b, "--path", "/login", "--method", "POST", "--params", "username", "password", "--out", out)
    run("probe_inputs.py", "--base", b, "--path", "/notes", "--params", "q", "--login", "/login", "--user", "alice", "--out", out)
    run("probe_inputs.py", "--base", b, "--path", "/notes", "--method", "POST", "--params", "title", "body",
        "--login", "/login", "--user", "alice", "--out", out)
    run("check_http.py", "--base", b, "--paths", "/", "/login", "--login", "/login", "--user", "alice",
        "--lockout-test", "12", "--out", out)
    for f in os.listdir(out):  # keep the readable reports, drop the raw JSON
        if f.endswith(".json"):
            os.remove(os.path.join(out, f))


def login(page, base, user, pw):
    page.goto(base + "/login")
    page.fill("input[name=username]", user)
    page.fill("input[name=password]", pw)
    page.press("input[name=password]", "Enter")
    page.wait_for_load_state("load")


def screenshots(name, port):
    from playwright.sync_api import sync_playwright
    base = f"http://127.0.0.1:{port}"
    os.makedirs(SHOTS, exist_ok=True)
    with sync_playwright() as pw:
        br = pw.chromium.launch()
        for vp, size in (("desktop", (1440, 900)), ("phone", (390, 844))):
            ctx = br.new_context(viewport={"width": size[0], "height": size[1]}, device_scale_factor=2 if vp == "phone" else 1)
            page = ctx.new_page()
            login(page, base, "alice", "alice-test-pw")
            page.goto(base + "/notes")
            if vp == "desktop":  # a note whose body is HTML: shows whether the app escapes it
                page.fill("input[name=title]", "Harmless HTML test")
                page.fill("textarea[name=body]", '<b style="color:#d6336c;font-size:28px">I am HTML from a user</b>')
                page.locator("form[action='/notes'][method=post] button[type=submit]").last.click()
                page.wait_for_load_state("load")
            else:  # where the buttons are, so the README image can point at them
                boxes = {}
                for key, sel in (("export", "text=Export notes"), ("save", "form[method=post] button[type=submit]")):
                    boxes[key] = [page.locator(sel).nth(i).bounding_box() for i in range(page.locator(sel).count())]
                with open(os.path.join(ROOT, "assets", "src", f"{name}-phone-boxes.json"), "w") as fh:
                    json.dump(boxes, fh, indent=1)
            page.screenshot(path=os.path.join(SHOTS, f"{name}-notes-{vp}.png"))
            last = page.locator("ul a").last
            last.click()
            page.wait_for_load_state("load")
            page.screenshot(path=os.path.join(SHOTS, f"{name}-html-note-{vp}.png"))
            if vp == "desktop":  # tight crop around the note, for the README image
                top = page.locator("h1").bounding_box()
                end = page.locator("text=Back").bounding_box()
                page.screenshot(path=os.path.join(SHOTS, f"{name}-html-note-crop.png"),
                                clip=dict(x=top["x"] - 24, y=top["y"] - 20, width=700, height=end["y"] + end["height"] + 24 - (top["y"] - 20)))
            ctx.close()
        # bob opens alice's note
        ctx = br.new_context(viewport={"width": 900, "height": 420})
        page = ctx.new_page()
        login(page, base, "bob", "bob-test-pw")
        page.goto(base + "/notes/1")
        page.screenshot(path=os.path.join(SHOTS, f"{name}-bob-opens-note-1.png"))
        top = page.locator("h1").bounding_box()
        page.screenshot(path=os.path.join(SHOTS, f"{name}-bob-opens-note-1-crop.png"),
                        clip=dict(x=max(top["x"] - 24, 0), y=max(top["y"] - 20, 0), width=700, height=150))
        ctx.close()
        br.close()


def main():
    tmp = tempfile.mkdtemp(prefix="app-audit-capture-")
    for name, (folder, port) in APPS.items():
        p = start(folder, port, os.path.join(tmp, name + ".db"))
        try:
            audit(name, folder, port)
        finally:
            stop(p)
        p = start(folder, port, os.path.join(tmp, name + "-shots.db"))  # fresh data for clean screenshots
        try:
            screenshots(name, port)
        finally:
            stop(p)
    print("done: examples/before, examples/after, assets/examples/*.png")


if __name__ == "__main__":
    main()
