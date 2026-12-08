#!/usr/bin/env python3
"""Lint an episode.json against the Vote Loop rules and the locked winning formula. Exit 1 on any failure.
usage: lint_script.py episode.json [--voice voice.wav]

Winning formula checks (references/winning-formula.md; they win over the older rules):
- "end" outside 50-60 s
- the voice script has a blank line, or more than 12 full stops per 150 words
  (voice_script.txt next to episode.json, or "voice_script" in episode.json)
- a gap over 0.8 s in the voice track of the final mix (voice.wav next to episode.json, or --voice)
Older rules the formula overrides (hook of 7 words or fewer, lines of 12 words or fewer, about
4 words per sentence, 2.6 words/s per line) are reported as warnings only."""
import json, os, re, shutil, subprocess, sys

BANNED = ["comment 1 to unlock", "share or it dies", "pikachu", "pokemon", "pokémon",
          "mickey", "naruto", "goku", "spider-man", "spiderman", "mario", "zelda"]
PASSIVE = ["nothing", "wait", "stay", "do nothing", "ignore", "sit"]
SAFE_X = (120, 960)
STYLES = ("normal", "whisper")  # "deep" is the old name of "normal"
# keep in sync with make_bed.py
SFX_KINDS = ("alert_beeps", "whoosh", "heartbeat", "riser", "silence_hit", "lights_out",
             "car_alarm", "knock", "sting", "click", "clatter", "fridge")
HILITE = ("red", "yellow", "green")
fails, warns = [], []


def fail(m): fails.append(m)
def warn(m): warns.append(m)


def main(path):
    d = json.load(open(path, encoding="utf-8"))
    lines = sorted(d.get("lines", []), key=lambda l: l["t"])
    if not lines:
        fail("no lines"); return
    first = lines[0]
    if first["t"] != 0.0:
        fail("first line must start at t=0.0 (frame one is mid-action)")
    if len(first["voice"].split()) > 7:   # the formula wants one flowing paragraph: warn only
        warn(f"first line is {len(first['voice'].split())} words (old rule: 7 or fewer; the winning formula overrides it)")
    if not any(first.get(k) for k in HILITE) and not any(c.get(k) for c in first.get("chunks", [])[:1] for k in HILITE):
        fail("first line needs one coloured stake word ('red', 'yellow' or 'green')")
    low = first["voice"].lower()
    if not re.search(r"\byou(r|'re|'ll)?\b", low):
        fail("first line must be second person ('you')")

    # stamp credit by second 4 (not on episode 1)
    if d.get("previous_vote_winner"):
        st = d.get("stamp")
        if not st or st["t"] > 4.0:
            fail("last vote must be credited by second 4 with a stamp")
    # wide shot by 6 s
    if d.get("wide_shot_t") is None or d["wide_shot_t"] > 6.0:
        fail("one wide shot by second 6 (set wide_shot_t <= 6.0)")

    # pacing: something happens ~every 3 s
    gaps = [b["t"] - a["t"] for a, b in zip(lines, lines[1:])]
    if gaps and max(gaps) > 6.0:
        fail(f"gap of {max(gaps):.1f}s between lines; something must happen about every 3 s")
    if gaps and sum(gaps) / len(gaps) > 4.5:
        warn(f"average gap {sum(gaps)/len(gaps):.1f}s, target about 3 s")
    for l in lines:
        if not l.get("event") and not l.get("shot"):
            warn(f"line at {l['t']}s has no shot/event")

    # words per sentence
    sents = []
    for l in lines:
        sents += [s for s in re.split(r"[.!?]+", l["voice"]) if s.strip()]
    avg = sum(len(s.split()) for s in sents) / max(1, len(sents))
    if avg > 5.5:   # long sentences joined by commas are the formula: warn only
        warn(f"average {avg:.1f} words per sentence (old rule: about 4; the winning formula overrides it)")
    explain = [l for l in lines if len(l["voice"].split()) > 12]
    if explain:
        warn("lines over 12 words (old rule; the winning formula overrides it): " + "; ".join(l["voice"][:30] for l in explain))

    # speaking speed 2.6 words/s
    for a, b in zip(lines, lines[1:]):
        need = len(a["voice"].split()) / 2.6
        if need > (b["t"] - a["t"]) + 0.4:   # the take is one continuous track; timings come from it
            warn(f"line at {a['t']}s: {need:.1f}s at 2.6 words/s but only {b['t']-a['t']:.1f}s until the next line")

    # captions
    # a line may split its caption into timed "chunks" [{t, caption, yellow|green|red}]
    caps = []
    for l in lines:
        ch = l.get("chunks")
        if ch:
            if l.get("caption"):
                fail(f"line at {l['t']}s has both 'caption' and 'chunks'; use one")
            if ch[0]["t"] != l["t"]:
                fail(f"line at {l['t']}s: first chunk must start with the line")
            caps += ch
        else:
            caps.append(l)
    for l in caps:
        cap = l.get("caption", "")
        if cap and len(cap.split()) > 4:
            fail(f"caption '{cap}' has more than 4 words")
        hl = [l[k] for k in HILITE if l.get(k)]
        if len(hl) > 1:
            fail(f"caption '{cap}' colours {len(hl)} words, colour one")
        if cap and hl and hl[0] not in cap:
            fail(f"caption '{cap}' doesn't contain its coloured word '{hl[0]}'")

    # rules shown on screen (optional): RULE #1.. in order, 4 at most, short
    rules = [l["rule"] for l in lines if l.get("rule")]
    if len(rules) > 4:
        fail(f"{len(rules)} rules on screen, max 4")
    for i, r in enumerate(rules, 1):
        if r.get("n") != i:
            fail(f"rule '{r.get('text')}' is #{r.get('n')}, expected #{i} (number them in order)")
        if len(r.get("text", "").split()) > 5:
            fail(f"rule '{r.get('text')}' is over 5 words")

    # audio fields: style + sfx
    styled = lines + ([d["vote"]] if d.get("vote") else [])
    for l in styled:
        st = l.get("style", "normal")
        st = "normal" if st == "deep" else st
        if st not in STYLES:
            fail(f"line at {l['t']}s: style '{st}' must be one of {', '.join(STYLES)}")
        if st == "whisper":
            txt = l.get("voice") or l.get("spoken", "")
            if len(txt.split()) > 8:
                fail(f"whisper at {l['t']}s is {len(txt.split())} words, keep whispers to 8 or fewer")
    if lines[0].get("style") == "whisper":
        warn("first line is a whisper; the hook should hit at full voice")
    sfx_at = []
    for l in lines:
        s = l.get("sfx", [])
        if isinstance(s, str):
            s = [s]
        if not isinstance(s, list):
            fail(f"line at {l['t']}s: sfx must be a string or a list")
            continue
        for k in s:
            # "kind@1.5" fires 1.5 s after the line starts
            k, _, off = k.partition("@")
            try:
                off = float(off or 0)
            except ValueError:
                fail(f"line at {l['t']}s: bad sfx offset in '{k}@{off}'"); continue
            if k not in SFX_KINDS:
                fail(f"line at {l['t']}s: unknown sfx '{k}' (known: {', '.join(SFX_KINDS)})")
            sfx_at.append((round(l["t"] + off, 3), k))
    kinds = [k for _, k in sfx_at]
    for k in ("heartbeat", "riser", "silence_hit"):
        if kinds.count(k) > 1:
            fail(f"sfx '{k}' used {kinds.count(k)} times, use it once")
    hit = next((t for t, k in sfx_at if k == "silence_hit"), None)
    if hit is not None:
        if any(hit - 1.5 < l["t"] < hit for l in lines):
            fail("a voice line falls inside the 1.5 s silence_hit; move it out")
        sp_ = d.get("spectacle")
        if sp_:
            on = abs(hit - sp_["t"]) <= 0.3                      # silence, then the spectacle
            after = sp_["t"] + 3.0 <= hit - 1.5 <= sp_["t"] + sp_.get("duration", 3.5) + 2.0  # spectacle, then silence
            if not (on or after):
                warn("silence_hit should end on the spectacle line, or start right after the spectacle")
    riser = next((t for t, k in sfx_at if k == "riser"), None)
    if riser is not None:
        # the drop the riser builds to: the first lights_out or silence_hit after it
        drops = [t for t, k in sfx_at if k == "lights_out" and t > riser]
        drops += [t - 1.5 for t, k in sfx_at if k == "silence_hit" and t - 1.5 > riser]
        target = min(drops) if drops else (d.get("spectacle") or {}).get("t")
        if target is not None and not 1.0 <= target - riser <= 6.0:
            warn(f"riser starts {target - riser:.1f}s before the drop, aim for 2-5 s")
    if "heartbeat" in kinds and not d.get("ticks"):
        warn("heartbeat has no 'ticks' to follow; it will just speed up over time")
    if sfx_at and min(t for t, _ in sfx_at) > 0.0:
        warn("no sfx on frame one; the rules want sound from the very first frame")

    # spectacle at 60-65 %
    end = d.get("end")
    sp = d.get("spectacle")
    if not end:
        fail("missing 'end'")
    elif not sp:
        fail("missing spectacle")
    else:
        r = sp["t"] / end
        if not 0.55 <= r <= 0.70:
            fail(f"spectacle at {r*100:.0f}% of runtime, target 60-65%")
        if not 3.0 <= sp.get("duration", 0) <= 4.5:
            warn("spectacle should be 3-4 s")
    if not d.get("ticking_number"):
        fail("needs a ticking number")
    if not d.get("clue"):
        fail("needs one hidden clue")

    # vote
    v = d.get("vote")
    if not v:
        fail("missing vote"); return
    opts = v.get("options", [])
    if not 2 <= len(opts) <= 3:
        fail(f"{len(opts)} vote options, must be 2 or 3")
    for o in opts:
        if any(p in o["verb"].lower() for p in PASSIVE):
            fail(f"option '{o['verb']}' looks passive; nobody votes to do nothing")
        if not o.get("next_opens") or o["next_opens"].strip() in ("", "..."):
            fail(f"option {o['n']} has no 'next_opens'; the vote isn't real yet")
        if o.get("pulls_on") not in ("curiosity", "protection", "escape", "revenge"):
            fail(f"option {o['n']} pulls_on must be curiosity/protection/escape/revenge")
    pulls = [o.get("pulls_on") for o in opts]
    if len(set(pulls)) < len(pulls):
        warn("two options pull on the same instinct")
    if end and v["t"] and end - v["t"] > 7.0:
        fail(f"vote + end card is {end - v['t']:.1f}s, must be under 7 s")
    if not v.get("spoken") or not v.get("caption"):
        fail("say the vote three ways: spoken, caption, pills")
    if end and lines[-1]["t"] > v["t"]:
        warn("narration line after vote start")

    # banned / bait
    blob = json.dumps(d, ensure_ascii=False).lower()
    for b in BANNED:
        if b in blob:
            fail(f"banned or bait wording: '{b}'")
    if re.search(r"\b1\s*=|comment\s+\d", d.get("caption_text", "").lower()):
        fail("vote number in the caption")


MIN_LEN, MAX_LEN = 50.0, 60.0
MAX_STOPS_PER_150 = 12
MAX_VOICE_GAP = 0.8


def voice_script(path, d):
    f = os.path.join(os.path.dirname(os.path.abspath(path)), "voice_script.txt")
    if os.path.exists(f):
        return open(f, encoding="utf-8").read(), "voice_script.txt"
    return d.get("voice_script"), '"voice_script" in episode.json'


def voice_gaps(wav, thresh_db=-40.0, win=0.03):
    """Silent stretches (seconds) between the first and the last word of a voice track."""
    import numpy as np
    ff = shutil.which("ffmpeg") or os.path.expanduser("~/.local/bin/ffmpeg")
    raw = subprocess.run([ff, "-loglevel", "error", "-i", wav, "-f", "f32le", "-ac", "1", "-ar", "8000", "-"],
                         capture_output=True, check=True).stdout
    x = np.frombuffer(raw, dtype=np.float32)
    n = int(win * 8000)
    rms = np.sqrt(np.convolve(x * x, np.ones(n) / n, mode="same"))
    on = 20 * np.log10(rms / (rms.max() + 1e-12) + 1e-12) > thresh_db
    idx = np.flatnonzero(on)
    if not len(idx):
        return []
    gaps, start = [], None
    for i in range(idx[0], idx[-1] + 1):
        if not on[i] and start is None: start = i
        if on[i] and start is not None:
            gaps.append((start / 8000, (i - start) / 8000)); start = None
    return gaps


def formula(path, wav):
    d = json.load(open(path, encoding="utf-8"))
    end = d.get("end")
    if end is not None and not MIN_LEN <= end <= MAX_LEN:
        fail(f"length {end:.1f}s is outside {MIN_LEN:.0f}-{MAX_LEN:.0f} s (winning formula: target 55 s)")
    text, where = voice_script(path, d)
    if not text:
        fail("no voice script: write it as one paragraph in voice_script.txt (or \"voice_script\" in episode.json)")
    else:
        body = text.strip()
        if re.search(r"\n\s*\n", body):
            fail(f"voice script ({where}) has blank lines; write ONE flowing paragraph")
        words = len(re.sub(r"\[[^\]]*\]", " ", body).split())
        stops = len(re.findall(r"(?<!\d)\.+(?!\d)", body))   # "..." counts once, 2.47 does not count
        per150 = stops / max(1, words) * 150
        if per150 > MAX_STOPS_PER_150:
            fail(f"voice script has {stops} full stops in {words} words ({per150:.1f} per 150 words, max {MAX_STOPS_PER_150}); join sentences with commas and 'and'")
        if not 120 <= words <= 190:
            warn(f"voice script is {words} words; about 150 fits 50-60 s")
    wav = wav or os.path.join(os.path.dirname(os.path.abspath(path)), "voice.wav")
    if not os.path.exists(wav):
        warn(f"no voice track to check for gaps ({wav}); run the linter again after the mix")
        return
    try:
        long_gaps = [(round(a, 2), round(g, 2)) for a, g in voice_gaps(wav) if g > MAX_VOICE_GAP]
    except Exception as e:   # no numpy/ffmpeg: report, do not pass silently
        fail(f"could not check voice gaps in {wav}: {e}")
        return
    for a, g in long_gaps:
        fail(f"voice gap of {g:.2f}s at {a:.2f}s in {os.path.basename(wav)} (max {MAX_VOICE_GAP} s; lay the voice as one continuous track)")


if __name__ == "__main__":
    args = sys.argv[1:]
    wav = None
    if "--voice" in args:
        i = args.index("--voice"); wav = args[i + 1]; del args[i:i + 2]
    if len(args) != 1:
        sys.exit("usage: lint_script.py episode.json [--voice voice.wav]")
    main(args[0])
    formula(args[0], wav)
    for w in warns: print("WARN:", w)
    for f in fails: print("FAIL:", f)
    print("OK" if not fails else f"{len(fails)} failure(s)")
    sys.exit(1 if fails else 0)
