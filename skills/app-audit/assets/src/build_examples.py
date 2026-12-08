#!/usr/bin/env python3
"""Build example-*.html from the REAL reports in examples/ and screenshots in assets/examples/.

  python assets/src/capture.py         (real run: reports + screenshots)
  python assets/src/build_examples.py  (this file: turns them into designed pages)
  python assets/src/render.py          (pages -> PNG)

prove-before.txt is the saved output of `python tests/prove.py` (re-make it with
`python tests/prove.py > assets/src/prove-before.txt`; delete the "Raw output" line).
"""
import html
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
EX = os.path.join(ROOT, "examples")
SHOT = "../examples/"
e = html.escape


def table(path):
    rows = []
    for line in open(path, encoding="utf-8"):
        if line.startswith("|") and not line.startswith("|---"):
            cells = [c.strip().replace("\\|", "|").strip("`") for c in line.strip().strip("|").split(" | ")]
            rows.append(cells)
    return rows[1:]  # drop header


def ui_bugs(which):
    out = {}
    for r in table(os.path.join(EX, which, "UI_TABLE.md")):
        if len(r) >= 6 and r[5].startswith("BUG"):
            key = (r[2], r[5])
            out.setdefault(key, dict(screen=r[1].replace(" (and other pages)", ""), element=r[2], expected=r[3],
                                     result=r[4], status=r[5], sizes=set()))["sizes"].add(r[0].split("-")[1])
    return list(out.values())


HEAD = '<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="common.css"><style>{css}</style></head><body><div class="grain"></div>{body}</body></html>'
BASE_CSS = """
body { position:relative; overflow:hidden; }
.kicker { font-family:'IBM Plex Mono',monospace; font-size:16px; letter-spacing:.2em; color:var(--muted); }
h2 { font-size:52px; letter-spacing:-.035em; line-height:1.02; margin-top:12px; }
.note { font-size:15px; color:var(--muted); }
.card { background:#fff; border:2px solid var(--ink); border-radius:12px; box-shadow:6px 6px 0 var(--ink); overflow:hidden; }
.lab { font-family:'IBM Plex Mono',monospace; font-weight:600; font-size:13px; letter-spacing:.12em; padding:5px 10px;
  border-radius:6px; display:inline-block; }
.bad { background:var(--red); color:#fff; } .good { background:var(--green); color:#fff; }
"""


def ui_page():
    before = ui_bugs("before")
    after_left = len(ui_bugs("after"))
    boxes = json.load(open(os.path.join(HERE, "before-phone-boxes.json")))
    scale = 280 / 390  # phone screen is 280px wide in the image, the page was 390 CSS px

    def ov(b, label, color):
        return (f'<div class="ov" style="left:{b["x"]*scale-5:.0f}px;top:{b["y"]*scale-5:.0f}px;width:{b["width"]*scale+10:.0f}px;'
                f'height:{b["height"]*scale+10:.0f}px;border-color:{color}"><span style="background:{color}">{label}</span></div>')
    overlays = ov(boxes["export"][0], "DEAD BUTTON", "var(--red)")
    s1, s2 = boxes["save"][0], boxes["save"][1]
    overlays += ov(dict(x=s1["x"], y=s1["y"], width=s2["x"] + s2["width"] - s1["x"], height=s1["height"]), "DUPLICATE", "var(--orange)")
    rows = ""
    for b in before:
        rows += (f'<tr><td class="m">{e(b["screen"])}</td><td>{e(b["element"])}</td><td>{e(b["result"])}</td>'
                 f'<td class="m">{" + ".join(sorted(b["sizes"]))}</td><td class="fx">{"yes" if after_left == 0 else "?"}</td></tr>')
    css = BASE_CSS + """
body { width:1600px; height:900px; }
.l { position:absolute; left:70px; top:60px; width:800px; }
table { border-collapse:collapse; width:100%; margin-top:30px; background:#fff; border:2px solid var(--ink); border-radius:12px; overflow:hidden; box-shadow:6px 6px 0 var(--ink); }
th { text-align:left; font-family:'IBM Plex Mono',monospace; font-size:12px; letter-spacing:.1em; color:var(--muted); padding:12px 14px; border-bottom:2px solid var(--ink); background:var(--paper2); }
td { padding:12px 14px; border-bottom:1px solid #EEE9DD; font-size:15.5px; vertical-align:top; line-height:1.3; }
td.m { font-family:'IBM Plex Mono',monospace; font-size:13px; white-space:nowrap; }
td.fx { font-family:'IBM Plex Mono',monospace; font-weight:600; color:var(--green); }
.phones { position:absolute; left:926px; top:62px; display:flex; gap:30px; }
.phone { width:300px; }
.frame { width:300px; height:680px; border:10px solid var(--ink); border-radius:36px; overflow:hidden; position:relative; background:#fff; }
.inner { position:absolute; left:0; top:0; width:280px; }
.inner img { width:280px; display:block; }
.ov { position:absolute; border:3px solid; border-radius:8px; }
.ov span { position:absolute; left:calc(100% + 8px); top:50%; transform:translateY(-50%); color:#fff; font-family:'IBM Plex Mono',monospace; font-weight:600; font-size:13px; padding:3px 7px; border-radius:5px; white-space:nowrap; }
.cap { margin-top:16px; display:flex; justify-content:space-between; align-items:center; }
.cap b { font-size:18px; }
.foot { position:absolute; left:70px; bottom:40px; }
"""
    # phone screenshot is 2x (780px wide = 390 css px). show it 320 css px wide, then scale whole block to fit the frame
    body = f"""
<div class="l">
  <div class="kicker">STEP 2 · CLICK TEST · REAL OUTPUT</div>
  <h2>Every button clicked,<br>at 1440px and 390px.</h2>
  <table><tr><th>SCREEN</th><th>ELEMENT</th><th>RESULT</th><th>SIZE</th><th>FIXED?</th></tr>{rows}</table>
</div>
<div class="phones">
  <div class="phone"><div class="frame"><div class="inner"><img src="{SHOT}before-notes-phone.png">{overlays}</div></div>
    <div class="cap"><b>Before</b><span class="lab bad">{len(before)} UI BUGS</span></div></div>
  <div class="phone"><div class="frame"><div class="inner"><img src="{SHOT}after-notes-phone.png"></div></div>
    <div class="cap"><b>After</b><span class="lab good">{after_left} UI BUGS</span></div></div>
</div>
<div class="foot note mono">From examples/before/UI_TABLE.md and examples/after/UI_TABLE.md · NoteBox sample app · phone screenshots at 390px</div>
"""
    return HEAD.format(css=css, body=body)


def sec_page():
    login_b = [r for r in table(os.path.join(EX, "before", "probe_POST_login.md")) if r[0] == "username"]
    login_a = [r for r in table(os.path.join(EX, "after", "probe_POST_login.md")) if r[0] == "username"]
    acc_b = table(os.path.join(EX, "before", "access_check.md"))[0]
    acc_a = table(os.path.join(EX, "after", "access_check.md"))[0]
    def verdicts(rows):
        return "".join(f'<div class="v"><span class="{"f" if r[2].startswith("FAIL") else "p"}">{e(r[2])}</span><br><small>{e(r[1])}</small></div>' for r in rows)
    css = BASE_CSS + """
body { width:1600px; height:860px; }
.hd { position:absolute; left:70px; top:56px; }
.cols { position:absolute; left:70px; top:220px; right:70px; display:grid; grid-template-columns:repeat(3,1fr); gap:34px; }
.col h3 { font-size:24px; letter-spacing:-.02em; margin-bottom:6px; }
.col p { font-size:15px; color:var(--muted); margin-bottom:16px; height:40px; }
.pair { display:grid; grid-template-rows:auto auto; gap:18px; }
.card { position:relative; height:232px; }
.card .lab { position:absolute; right:10px; top:10px; z-index:2; }
.shot { position:absolute; left:0; right:0; top:0; bottom:46px; background-repeat:no-repeat; background-size:contain; background-position:left top; }
.strip { position:absolute; left:0; right:0; bottom:0; height:46px; border-top:1px solid #EEE9DD; background:#fff;
  font-family:'IBM Plex Mono',monospace; font-size:13px; color:var(--muted); padding:14px 16px; white-space:nowrap; overflow:hidden; }
.v { font-family:'IBM Plex Mono',monospace; font-size:14px; padding:12px 16px; border-bottom:1px solid #EEE9DD; }
.v .f { color:var(--red); font-weight:600; } .v .p { color:var(--green); font-weight:600; }
.v small { color:var(--muted); font-size:12.5px; }
.term { padding:14px 16px 0; font-family:'IBM Plex Mono',monospace; font-size:13px; color:var(--muted); }
"""
    shot = lambda f: f'<div class="shot" style="background-image:url({SHOT}{f})"></div>'  # noqa: E731
    body = f"""
<div class="hd"><div class="kicker">STEP 3 · SECURITY · PROVEN LIVE, NOT GUESSED</div>
<h2>Each bug is shown happening. Then shown gone.</h2></div>
<div class="cols">
 <div class="col"><h3>SQL injection</h3><p>probe_inputs.py sends <span class="mono">' OR '1'='1' --</span> to the login form.</p>
  <div class="pair">
   <div class="card"><span class="lab bad">BEFORE</span><div class="term">POST /login · username</div>{verdicts(login_b)}</div>
   <div class="card"><span class="lab good">AFTER</span><div class="term">POST /login · username</div>{verdicts(login_a)}</div>
  </div></div>
 <div class="col"><h3>XSS</h3><p>A note with HTML in it. Before: the browser runs it. After: shown as text.</p>
  <div class="pair">
   <div class="card"><span class="lab bad">BEFORE</span>{shot("before-html-note-crop.png")}<div class="strip">probe_inputs.py: <b style="color:var(--red)">XSS CONFIRMED</b></div></div>
   <div class="card"><span class="lab good">AFTER</span>{shot("after-html-note-crop.png")}<div class="strip">probe_inputs.py: <b style="color:var(--green)">PASS</b> (shown as text)</div></div>
  </div></div>
 <div class="col"><h3>Broken access control</h3><p>Bob logs in and opens <span class="mono">/notes/1</span>, which is Alice's note.</p>
  <div class="pair">
   <div class="card"><span class="lab bad">BEFORE</span>{shot("before-bob-opens-note-1-crop.png")}
     <div class="strip">access_check.py: <b style="color:var(--red)">{e(acc_b[4].split(":")[0])}</b> bob sees Alice's data</div></div>
   <div class="card"><span class="lab good">AFTER</span>{shot("after-bob-opens-note-1-crop.png")}
     <div class="strip">access_check.py: <b style="color:var(--green)">{e(acc_a[4])}</b> (bob gets HTTP {e(acc_a[2])})</div></div>
  </div></div>
</div>
"""
    return HEAD.format(css=css, body=body)


def report_page():
    audit = open(os.path.join(ROOT, "sample-app-fixed", "AUDIT.md"), encoding="utf-8").read()
    rows = []
    for line in audit.splitlines():
        if line.startswith("| F-"):
            c = [x.strip() for x in line.strip("|").split(" | ")]
            if c[1] in ("critical", "high"):
                rows.append(c)
    tr = "".join(f'<tr><td class="m">{e(c[0])}</td><td><span class="sev {c[1]}">{c[1].upper()}</span></td><td>{e(c[2])}</td>'
                 f'<td class="m">{e(c[3].split(",")[0])}</td><td class="fx">{e(c[6].split(" ")[0])}</td></tr>' for c in rows)
    proof = open(os.path.join(HERE, "prove-before.txt"), encoding="utf-8").read().strip()
    lines = ""
    for ln in proof.splitlines():
        cls = "ok" if "[OK ]" in ln else "res" if ln.startswith("RESULT") else ""
        lines += f'<div class="{cls}">{e(ln) or "&nbsp;"}</div>'
    css = BASE_CSS + """
body { width:1600px; height:900px; }
.hd { position:absolute; left:70px; top:56px; }
.doc { position:absolute; left:70px; top:230px; width:780px; }
.doc .bar { padding:14px 18px; border-bottom:2px solid var(--ink); display:flex; justify-content:space-between; font-family:'IBM Plex Mono',monospace; font-size:14px; background:var(--paper2); }
table { border-collapse:collapse; width:100%; }
td { padding:11px 14px; border-bottom:1px solid #EEE9DD; font-size:16px; vertical-align:middle; }
td.m { font-family:'IBM Plex Mono',monospace; font-size:13px; white-space:nowrap; color:#3A3731; }
td.fx { font-family:'IBM Plex Mono',monospace; font-weight:600; color:var(--green); }
.term { position:absolute; left:900px; top:230px; width:630px; background:var(--ink); color:#E9E5DA; border-radius:12px;
  box-shadow:6px 6px 0 #8C8676; font-family:'IBM Plex Mono',monospace; font-size:14.5px; line-height:1.55; padding:0 0 18px; overflow:hidden; }
.term .tb { display:flex; gap:7px; padding:12px 14px; background:#24221F; margin-bottom:14px; }
.term .tb i { width:11px; height:11px; border-radius:50%; background:#4A4640; display:block; }
.term .tb span { margin-left:10px; font-size:12.5px; color:#9A9488; }
.term div { padding:0 20px; white-space:pre-wrap; }
.term .ok { color:#E9E5DA; } .term .ok::first-letter { color:var(--lime); }
.term .res { color:var(--lime); font-weight:600; }
.term .cmd { color:var(--lime); }
"""
    body = f"""
<div class="hd"><div class="kicker">STEP 5-6 · REPORT + PROOF</div>
<h2>AUDIT.md says what, where and how to fix.<br>prove.py checks the skill did its job.</h2></div>
<div class="doc card"><div class="bar"><b>sample-app-fixed/AUDIT.md</b><span>critical + high only</span></div><table>{tr}</table></div>
<div class="term"><div class="tb"><i></i><i></i><i></i><span>python tests/prove.py</span></div><div class="cmd">$ python tests/prove.py</div>{lines}</div>
"""
    return HEAD.format(css=css, body=body)


if __name__ == "__main__":
    for name, fn in (("example-ui.html", ui_page), ("example-security.html", sec_page), ("example-report.html", report_page)):
        with open(os.path.join(HERE, name), "w", encoding="utf-8") as fh:
            fh.write(fn())
        print("built", name)
