#!/usr/bin/env python3
"""Build the background sound bed with ffmpeg only (lavfi sources, no sample files), then mix
the narration on top with the bed ducked while someone speaks.
usage: make_bed.py episode.json        writes bed.wav, and mix.wav if voice.wav (or voice.mp3) exists

Always on: a low drone and an air/wind bed.
Per-line "sfx" (a string or a list), anchored at that line's t, or "kind@1.5" for 1.5 s later:
  alert_beeps  red-alert beeps for 3 s
  whoosh       air whoosh swelling through the cut
  heartbeat    starts here, runs to the end; speeds up as the episode's "ticks" value falls
  riser        rises from here and cuts off at the next lights_out or silence_hit
  silence_hit  1.5 s of near-silence ENDING at this line (on the spectacle line, or on the
               first line after it for "spectacle, then silence")
  lights_out   a deep boom and an electric clunk
  car_alarm    a distant car alarm for 3.3 s (or until the next drop)
  knock        three soft knocks through a door
  sting        one low hit
  click        a light switch, 0.9 s after the line starts
  clatter      a glass bottle hitting the street 0.5 s after the line starts, then rolling
  fridge       a fridge door unsealing, then its hum
The bed is cut, not faded, on the last frame.
Needs: ffmpeg."""
import json, os, subprocess, sys

SFX_KINDS = ("alert_beeps", "whoosh", "heartbeat", "riser", "silence_hit", "lights_out",
             "car_alarm", "knock", "sting", "click", "clatter", "fridge")
HIT = 1.5
SR = 44100


def sfx_list(l):
    """(time, kind) for a line's sfx; "kind@1.5" fires 1.5 s after the line starts."""
    s = l.get("sfx") or []
    out = []
    for k in ([s] if isinstance(s, str) else s):
        k, _, off = k.partition("@")
        out.append((round(l["t"] + float(off or 0), 3), k))
    return out


def lerp_ticks(ticks, t):
    if t <= ticks[0][0]:
        return ticks[0][1]
    for (t0, v0), (t1, v1) in zip(ticks, ticks[1:]):
        if t <= t1:
            return v0 + (v1 - v0) * (t - t0) / max(1e-6, t1 - t0)
    return ticks[-1][1]


def beat_times(start, end, ticks):
    """Heartbeat onsets: 62 bpm at the first tick value, 125 bpm at the last."""
    if ticks:
        hi, lo = ticks[0][1], ticks[-1][1]
        span = (hi - lo) or 1
        bpm = lambda t: 62 + 63 * (hi - lerp_ticks(ticks, t)) / span
    else:
        bpm = lambda t: 62 + 63 * (t - start) / max(1e-6, end - start)
    out, t = [], start
    while t < end - 0.1:
        out.append(t)
        t += 60.0 / bpm(t)
    return out


def build(d):
    end = float(d["end"])
    lines = sorted(d["lines"], key=lambda l: l["t"])
    events = sorted(e for l in lines for e in sfx_list(l))
    hits = [t for t, k in events if k == "silence_hit"]
    hit = (hits[0] - HIT, hits[0]) if hits else None

    def next_drop(t):
        ds = [x for x, k in events if k == "lights_out" and x > t]
        ds += [x - HIT for x, k in events if k == "silence_hit" and x - HIT > t]
        return min(ds) if ds else None
    ins, fl, labels = [], [], []

    ring = []

    def src(expr, dur):
        ins.extend(["-f", "lavfi", "-i", f"{expr}:d={dur:.3f}"])
        return len(ins) // 4 - 1

    def place(idx, chain, t0, name):
        ms = max(0, int(t0 * 1000))
        fl.append(f"[{idx}:a]{chain},adelay={ms}|{ms}[{name}]")
        labels.append(name)

    def aeval(expr, dur):
        return src(f"aevalsrc=exprs='{expr}':s={SR}", dur)

    # always-on beds
    i = aeval("0.5*sin(2*PI*41*t)+0.35*sin(2*PI*61.5*t+1)+0.2*sin(2*PI*82.3*t+2)", end)
    place(i, "lowpass=f=220,tremolo=f=0.23:d=0.35,volume=0.16", 0, "drone")
    i = src(f"anoisesrc=color=pink:amplitude=0.6:seed=7:r={SR}", end)
    place(i, "highpass=f=120,lowpass=f=900,"
             "volume='0.10+0.07*sin(2*PI*0.13*t)+0.04*sin(2*PI*0.31*t+1)':eval=frame", 0, "wind")

    n = 0
    for t, k in events:
        n += 1
        if k == "alert_beeps":
            i = aeval("0.32*(sin(2*PI*880*t)+sin(2*PI*1320*t)+0.4*sgn(sin(2*PI*660*t)))"
                      "*lt(mod(t\\,0.42)\\,0.25)", 3.0)
            place(i, "highpass=f=300,afade=t=out:st=2.6:d=0.4,volume=0.55", t, f"e{n}")
        elif k == "whoosh":
            i = src(f"anoisesrc=color=white:amplitude=0.8:seed={n}:r={SR}", 1.6)
            place(i, "bandpass=f=900:w=700,lowpass=f=2500,afade=t=in:d=0.7,afade=t=out:st=0.8:d=0.8,"
                     "volume=0.55", t - 0.6, f"e{n}")
        elif k == "heartbeat":
            beats = beat_times(t, end, d.get("ticks"))
            b = aeval("0.9*sin(2*PI*52*t)*exp(-t*22)+0.6*sin(2*PI*46*(t-0.2))*exp(-(t-0.2)*24)*gte(t\\,0.2)", 0.6)
            outs = "".join(f"[hb{j}]" for j in range(len(beats)))
            fl.append(f"[{b}:a]lowpass=f=160,asplit={len(beats)}{outs}")
            for j, bt in enumerate(beats):
                vol = 0.35 + 0.45 * (bt - t) / max(1e-6, end - t)
                ms = int(bt * 1000)
                fl.append(f"[hb{j}]volume={vol:.2f},adelay={ms}|{ms}[hb{j}o]")
                labels.append(f"hb{j}o")
        elif k == "riser":
            stop = next_drop(t) or t + 3.0
            D = stop - t
            i = aeval(f"0.5*sin(2*PI*(90*t+140*t*t/{D:.3f}))+0.3*sin(2*PI*(45*t+70*t*t/{D:.3f}))", D)
            place(i, f"volume='pow(t/{D:.3f}\\,2)':eval=frame,volume=0.6", t, f"e{n}")
            j = src(f"anoisesrc=color=white:amplitude=0.6:seed={n}:r={SR}", D)
            place(j, f"highpass=f=1500,volume='pow(t/{D:.3f}\\,3)':eval=frame,volume=0.35", t, f"e{n}n")
        elif k == "silence_hit":
            i = aeval("0.02*sin(2*PI*4200*t)", HIT)  # faint ear ring inside the silence
            place(i, "afade=t=in:d=0.4,afade=t=out:st=1.1:d=0.4", t - HIT, f"ring{n}")
            ring.append(labels.pop())
        elif k == "lights_out":
            i = aeval("sin(2*PI*(36+40*exp(-t*5))*t)*exp(-t*1.4)", 4.0)
            place(i, "lowpass=f=200,volume=1.1", t, f"e{n}")
            j = src(f"anoisesrc=color=brown:amplitude=0.9:seed={n}:r={SR}", 0.3)
            place(j, "highpass=f=200,afade=t=out:st=0.02:d=0.28,volume=0.8", t, f"e{n}c")
            m = aeval("0.3*sgn(sin(2*PI*100*t))*exp(-t*6)", 0.8)
            place(m, "lowpass=f=1800,volume=0.6", t, f"e{n}z")
        elif k == "car_alarm":
            stop = min(t + 3.3, next_drop(t) or 1e9)
            i = aeval("0.3*sin(2*PI*(720+320*gt(sin(2*PI*2.2*t)\\,0))*t)", stop - t)
            place(i, "lowpass=f=1400,aecho=0.8:0.6:120|260:0.35|0.2,volume=0.45", t, f"e{n}")
        elif k == "knock":
            expr = "+".join(f"sin(2*PI*105*(t-{o}))*exp(-(t-{o})*28)*gte(t\\,{o})" for o in (0, 0.42, 0.84))
            i = aeval(f"0.9*({expr})", 1.6)
            place(i, "lowpass=f=700,volume=0.9", t, f"e{n}")
        elif k == "sting":
            i = aeval("sin(2*PI*48*t)*exp(-t*2.2)+0.4*sin(2*PI*72*t)*exp(-t*3)", 2.5)
            place(i, "lowpass=f=300,volume=0.8", t, f"e{n}")
        elif k == "click":
            i = src(f"anoisesrc=color=white:amplitude=0.9:seed={n}:r={SR}", 0.06)
            place(i, "highpass=f=1800,afade=t=out:st=0.005:d=0.05,volume=0.9", t + 0.9, f"e{n}")
            j = aeval("sin(2*PI*180*t)*exp(-t*60)", 0.12)
            place(j, "volume=0.7", t + 0.9, f"e{n}b")
        elif k == "clatter":
            # a hit, two bounces, then a roll
            expr = "+".join(f"{a}*sin(2*PI*{f}*(t-{o}))*exp(-(t-{o})*{dk})*gte(t\\,{o})"
                            for o, f, a, dk in ((0, 2350, 0.5, 18), (0, 3710, 0.3, 22), (0.16, 2900, 0.3, 25),
                                                (0.27, 2400, 0.18, 30)))
            i = aeval(expr, 0.8)
            place(i, "volume=0.7", t + 0.5, f"e{n}")
            j = src(f"anoisesrc=color=pink:amplitude=0.5:seed={n}:r={SR}", 1.4)
            place(j, "bandpass=f=1800:w=900,volume='0.5*(0.5+0.5*sin(2*PI*9*t))':eval=frame,"
                     "afade=t=in:d=0.1,afade=t=out:st=0.6:d=0.8,volume=0.5", t + 0.85, f"e{n}r")
        elif k == "fridge":
            j = src(f"anoisesrc=color=brown:amplitude=0.8:seed={n}:r={SR}", 0.35)
            place(j, "lowpass=f=600,afade=t=in:d=0.05,afade=t=out:st=0.08:d=0.27,volume=0.9", t, f"e{n}")
            i = aeval("0.4*sin(2*PI*60*t)+0.25*sin(2*PI*120*t)+0.1*sin(2*PI*180*t)", 5.0)
            place(i, "afade=t=in:d=0.4,afade=t=out:st=4.0:d=1.0,volume=0.35", t + 0.1, f"e{n}h")
        else:
            sys.exit(f"unknown sfx '{k}' at {t}s (known: {', '.join(SFX_KINDS)})")

    duck = f"volume='if(between(t\\,{hit[0]:.3f}\\,{hit[1]:.3f})\\,0.04\\,1)':eval=frame," if hit else ""
    # the ear ring must survive the silence, so it joins after the duck
    fl.append("".join(f"[{x}]" for x in labels) + f"amix=inputs={len(labels)}:normalize=0,{duck}anull[pre]")
    if ring:
        fl.append("[pre]" + "".join(f"[{x}]" for x in ring) + f"amix=inputs={1 + len(ring)}:normalize=0[pre2]")
        last = "pre2"
    else:
        last = "pre"
    fl.append(f"[{last}]alimiter=limit=0.9:level=false,atrim=0:{end},apad=whole_dur={end}[bed]")
    return ins, fl


def main(path):
    d = json.load(open(path, encoding="utf-8"))
    folder = os.path.dirname(os.path.abspath(path))
    end = float(d["end"])
    ins, fl = build(d)
    bed = os.path.join(folder, "bed.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(fl),
                    "-map", "[bed]", "-ac", "2", "-ar", str(SR), "-t", str(end), bed], check=True)
    print("wrote", bed)
    voice = next((v for v in (os.path.join(folder, "voice.wav"), os.path.join(folder, "voice.mp3"))
                  if os.path.exists(v)), None)
    if not voice:
        print("no voice yet (put the clips in voice/ and run process_voice.py); render.py will use bed.wav alone")
        return
    # voice on top; the bed ducks under it, recovers in the gaps
    mix = os.path.join(folder, "mix.wav")
    # voice.wav from process_voice.py is already loudness-normalised; the old edge-tts mp3 was quiet
    gain = 1.7 if voice.endswith(".wav") else 2.2
    f = (f"[1:a]aresample=44100,aformat=channel_layouts=stereo,volume={gain},asplit=2[v][sc];"
         "[0:a]volume=0.85[b];[b][sc]sidechaincompress=threshold=0.015:ratio=9:attack=15:release=350[ducked];"
         "[ducked][v]amix=inputs=2:normalize=0,alimiter=limit=0.89:level=false[out]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", bed, "-i", voice, "-filter_complex", f,
                    "-map", "[out]", "-ar", str(SR), "-t", str(end), mix], check=True)
    print("wrote", mix)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: make_bed.py episode.json")
    main(sys.argv[1])
