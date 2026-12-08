#!/usr/bin/env python3
"""Run the real installer and tests and save their output for the example images.

  python assets/src/capture.py
"""
import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "captured")


def run(cmd, home):
    env = dict(os.environ, HOME=home, USERPROFILE=home)
    r = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True)
    text = (r.stdout + r.stderr).replace("\r\n", "\n")
    for variant in {home, home.replace("\\", "/")}:
        text = text.replace(variant, "~")
    text = re.sub(r"/tmp/tmp\w+", "~", text)
    text = text.replace(ROOT, ".").replace(ROOT.replace("\\", "/"), ".")
    return text.replace("\\", "/")


def main():
    os.makedirs(OUT, exist_ok=True)
    with tempfile.TemporaryDirectory() as home:
        home = os.path.realpath(home)
        files = {
            "list.txt": run(["sh", "install.sh"], home),
            "install.txt": run(["sh", "install.sh", "app-audit", "3d-animator"], home),
            "tests.txt": run([sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"], home),
        }
    for name, text in files.items():
        with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        print("wrote captured/" + name)


if __name__ == "__main__":
    main()
