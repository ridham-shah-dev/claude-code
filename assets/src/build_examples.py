#!/usr/bin/env python3
"""Build example-install.html and example-skills.html from real output.

  python assets/src/capture.py          (runs the installer and tests, saves their output)
  python assets/src/build_examples.py   (this file: lays that output out as pages)
  python assets/src/render.py           (pages -> PNG)
"""
import html
import os

HERE = os.path.dirname(os.path.abspath(__file__))
CAP = os.path.join(HERE, "captured")
e = html.escape


def cap(name):
    return open(os.path.join(CAP, name), encoding="utf-8").read().rstrip("\n")


def tidy_tests(text):
    """Show each test as Class.method ... ok and shorten the dashed line, so it fits the card."""
    out = []
    for line in text.split("\n"):
        if line.startswith("test_") and "(" in line:
            line = line[line.index("(") + 1:].replace(")", "", 1).replace("test_repo.", "").replace("SkillFiles.", "")
        if line and set(line) == {"-"}:
            line = "-" * 52
        out.append(line)
    return "\n".join(out)


def colour(text):
    out = []
    for line in e(text).split("\n"):
        if line.startswith("Installed") or line.endswith("... ok") or line == "OK":
            line = '<span class="ok">' + line + "</span>"
        elif line.startswith(("Skills in", "Install one", "Install all", "Restart")):
            line = '<span class="d">' + line + "</span>"
        out.append(line)
    return "\n".join(out)


INSTALL = """<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="brand.css"><style>
body {{ width:1600px; height:900px; }}
.kick {{ position:absolute; left:80px; top:60px; font-size:20px; letter-spacing:.2em; color:var(--muted); }}
h2 {{ position:absolute; left:80px; top:96px; font-size:60px; letter-spacing:-.035em; line-height:1.05; }}
.term {{ top:250px; height:600px; }}
.term pre {{ font-size:16px; line-height:1.55; padding:20px 26px; }}
.a {{ left:80px; width:830px; }} .b {{ left:940px; width:580px; }}
</style></head><body>
<div class="kick mono">REAL OUTPUT · INSTALLER AND TESTS</div>
<h2>List it. Install it.<br>The tests say it worked.</h2>
<div class="term a"><div class="bar"><i></i><i></i><i></i><span class="mono" style="margin-left:10px">sh install.sh</span></div>
<pre>{listing}

<span class="p">$</span> sh install.sh app-audit 3d-animator
{install}</pre></div>
<div class="term b"><div class="bar"><i></i><i></i><i></i><span class="mono" style="margin-left:10px">python -m unittest discover -s tests -v</span></div>
<pre>{tests}</pre></div>
</body></html>"""

CARDS = [
    ("app-audit", "Audits an app you own: maps it, click-tests desktop and phone, checks security, fixes and re-tests.", "MIT"),
    ("10k-websites", "Builds a scroll-driven site around one generated hero video, then deploys it.", "no license file"),
    ("premium-3d-spec-ad", "One product name in, a researched and voiced 3D spec ad out.", "MIT"),
    ("vote-loop-3d", "Vertical 3D story episodes that end on a viewer vote.", "MIT + CC BY-NC notice"),
    ("vote-loop-2d", "The same vote-loop episodes, drawn in 2D on a canvas.", "CC BY-NC 4.0"),
    ("3d-animator", "Code-only 3D films with camera moves, motion blur and timed sound.", "no license file"),
]

SKILLS = """<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="brand.css"><style>
body {{ width:1600px; height:900px; }}
.kick {{ position:absolute; left:80px; top:60px; font-size:20px; letter-spacing:.2em; color:var(--muted); }}
h2 {{ position:absolute; left:80px; top:96px; font-size:60px; letter-spacing:-.035em; line-height:1.05; }}
.grid {{ position:absolute; left:80px; right:80px; top:250px; display:grid; grid-template-columns:repeat(3,1fr); gap:26px; }}
.c {{ background:var(--panel); border:2px solid var(--ink); border-radius:16px; padding:26px 28px; height:280px; position:relative; box-shadow:6px 6px 0 var(--ink); }}
.c b {{ font-size:27px; }}
.c p {{ font-size:21px; line-height:1.4; color:var(--muted); margin-top:12px; }}
.c .lic {{ position:absolute; left:28px; bottom:22px; font-size:15px; color:var(--ink); }}
.c .cmd {{ position:absolute; left:28px; bottom:52px; font-size:15px; color:var(--accent); }}
</style></head><body>
<div class="kick mono">SIX SKILLS · ONE INSTALLER</div>
<h2>Pick one, or<br>install them all.</h2>
<div class="grid">{cards}</div>
</body></html>"""


def main():
    page = INSTALL.format(
        listing=colour(cap("list.txt")),
        install=colour(cap("install.txt")),
        tests=colour(tidy_tests(cap("tests.txt"))),
    )
    open(os.path.join(HERE, "example-install.html"), "w", encoding="utf-8").write(page)
    cards = "".join(
        f'<div class="c"><b class="mono">{e(n)}</b><p>{e(d)}</p><div class="cmd mono">sh install.sh {e(n)}</div>'
        f'<div class="lic mono">license: {e(lic)}</div></div>'
        for n, d, lic in CARDS
    )
    open(os.path.join(HERE, "example-skills.html"), "w", encoding="utf-8").write(SKILLS.format(cards=cards))
    print("wrote example-install.html, example-skills.html")


if __name__ == "__main__":
    main()
