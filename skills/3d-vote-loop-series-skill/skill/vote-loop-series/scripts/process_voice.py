#!/usr/bin/env python3
"""Turn the voice into voice.wav.
usage: process_voice.py series/ep01 --single voice/take.mp3   (winning formula: ONE continuous take from 0 s)
       process_voice.py series/ep01                            (old: one file per line, each at its time)

1. Reads voice/NN.(mp3|wav|m4a) for every line, in the order make_voice.py lists them (lines by
   time, the vote's spoken line last). File 01 is line 1, and so on. A missing file stops it.
2. Cuts the silence the voice generator leaves at both ends, so every line starts on its cue.
3. A clip longer than its slot (until the next line) is sped up, by 10% at most. It never
   slows anything down. Anything still too long is reported.
4. Voice chain, no pitch shift: high-pass 60 Hz, low shelf +3 dB at 120 Hz, gentle compressor,
   a tiny room reverb. Each clip is levelled first, and whispers get +3 dB so music can't bury them.
5. Places every clip at its line's t and writes voice.wav, plus each processed clip to
   voice/out/NN.wav so you can listen to them one by one.
Then run make_bed.py (mixes voice over the bed, ducked) and render.py --audio-only.
Needs: ffmpeg."""
import json, os, re, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_voice import items

SR = 44100
MAX_SPEEDUP = 1.10
AIR = 0.1                       # seconds kept free before the next line starts
EXTS = (".mp3", ".wav", ".m4a")
TRIM = ("silenceremove=start_periods=1:start_threshold=-45dB,areverse,"
        "silenceremove=start_periods=1:start_threshold=-45dB,areverse")
LEVEL = {"normal": -18, "whisper": -21}   # LUFS per clip before the chain
LIFT = {"normal": 1.0, "whisper": 1.4}     # whispers sit under music; lift them after the chain
CHAIN = ("highpass=f=60,"
         "bass=g=3:f=120:width_type=q:width=0.7,"
         "acompressor=threshold=0.125:ratio=2.5:attack=12:release=220:makeup=1.4,"
         "aecho=0.9:0.8:19|31|47:0.10|0.07|0.045")   # tiny room: three early reflections


def length(f, af=None):
    cmd = ["ffmpeg", "-i", f] + (["-af", af] if af else []) + ["-f", "null", "-"]
    r = subprocess.run(cmd, capture_output=True, text=True)
    hits = re.findall(r"time=(\d+):(\d+):([\d.]+)", r.stderr)
    return int(hits[-1][0]) * 3600 + int(hits[-1][1]) * 60 + float(hits[-1][2]) if hits else 0.0


def clip(vdir, n):
    for e in EXTS:
        f = os.path.join(vdir, f"{n:02d}{e}")
        if os.path.exists(f):
            return f
    return None


def main(folder):
    folder = os.path.abspath(folder)
    d = json.load(open(os.path.join(folder, "episode.json"), encoding="utf-8"))
    its = items(d)
    vdir = os.path.join(folder, "voice")
    missing = [f"{i + 1:02d}" for i in range(len(its)) if not clip(vdir, i + 1)]
    if missing:
        sys.exit(f"missing in {vdir}: {', '.join(missing)} (need {len(its)} files, 01..{len(its):02d})")
    extra = sorted(f for f in os.listdir(vdir) if re.fullmatch(r"\d+\.(mp3|wav|m4a)", f) and int(f.split(".")[0]) > len(its))
    if extra:
        print(f"ignoring extra files: {', '.join(extra)} (the episode has {len(its)} lines)")
    odir = os.path.join(vdir, "out")
    os.makedirs(odir, exist_ok=True)
    ins, fl, late = [], [], 0
    for i, (t, txt, style) in enumerate(its):
        src = clip(vdir, i + 1)
        dur = length(src, TRIM)
        nxt = its[i + 1][0] if i + 1 < len(its) else float(d["end"])
        slot = nxt - t - AIR
        tempo = 1.0 if dur <= slot else min(dur / slot, MAX_SPEEDUP)
        fit = dur / tempo
        out = os.path.join(odir, f"{i + 1:02d}.wav")
        af = (f"{TRIM},aresample={SR},loudnorm=I={LEVEL[style]}:TP=-2:LRA=7,aresample={SR},"
              + (f"atempo={tempo:.4f}," if tempo > 1 else "") + CHAIN + f",volume={LIFT[style]}")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-af", af, "-ac", "1", "-ar", str(SR), out],
                       check=True)
        flag = ""
        if fit > slot + 0.05:
            flag = f"  <-- {fit - slot:.1f} s too long even at +10%"
            late += 1
        sped = f"+{(tempo - 1) * 100:.0f}%" if tempo > 1 else "  - "
        print(f"{i + 1:02d} {t:5.1f}s [{style.upper():7s}] {dur:4.1f}s of {slot:4.1f}s {sped:>4}  {txt}{flag}")
        ms = int(t * 1000)
        ins += ["-i", out]
        fl.append(f"[{i}:a]adelay={ms}|{ms}[a{i}]")
    fl.append("".join(f"[a{i}]" for i in range(len(its))) +
              f"amix=inputs={len(its)}:normalize=0,apad,atrim=0:{d['end']},alimiter=limit=0.9[out]")
    dst = os.path.join(folder, "voice.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(fl),
                    "-map", "[out]", "-t", str(d["end"]), "-ar", str(SR), dst], check=True)
    print("wrote", dst)
    if late:
        print(f"{late} line(s) run into the next one: regenerate them a little faster, or move the next line later")
    print("next: make_bed.py episode.json, then render.py --audio-only")


def single(folder, take):
    """Winning formula: the whole take as ONE continuous track from 0 s. No clips, no gaps added.
    Only the leading silence is cut, so the first word lands on frame one."""
    folder = os.path.abspath(folder)
    d = json.load(open(os.path.join(folder, "episode.json"), encoding="utf-8"))
    src = take if os.path.isabs(take) else os.path.join(folder, take)
    lead = "silenceremove=start_periods=1:start_threshold=-45dB"
    af = f"{lead},aresample={SR},loudnorm=I={LEVEL['normal']}:TP=-2:LRA=7,aresample={SR},{CHAIN},apad,atrim=0:{d['end']},alimiter=limit=0.9"
    dst = os.path.join(folder, "voice.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-af", af, "-ac", "1", "-ar", str(SR), "-t", str(d["end"]), dst], check=True)
    dur = length(src, lead)
    print(f"wrote {dst}: the take runs {dur:.1f} s of the {float(d['end']):.1f} s episode"
          + ("  <-- longer than the episode: tighten the script or move 'end'" if dur > float(d["end"]) else ""))
    print("next: get word timings from the take for captions and cuts, then the sound bed, then lint_script.py (it checks voice gaps)")


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) == 3 and args[1] == "--single":
        single(args[0], args[2])
    elif len(args) == 1:
        main(args[0])
    else:
        sys.exit("usage: process_voice.py series/ep01 [--single voice/take.mp3]")
