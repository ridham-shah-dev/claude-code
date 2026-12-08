#!/usr/bin/env python3
"""Write voice_lines.txt: the narration as one file per line, for a voice generator (ElevenLabs)
or a human. No text-to-speech runs here.
usage: make_voice.py episode.json

Lists every line in order (the vote's spoken line last) with the file name to save it as
(voice/01.mp3, 02.mp3 ...), its target time, the most seconds it may last, and its style:
[NORMAL] or [WHISPER] (the whisper tag to paste into ElevenLabs is shown). A line with
"speaker" (e.g. "mia") needs a different voice. Then run process_voice.py.

Per-line fields: "style": "normal" (default; "deep" is the old name) or "whisper";
"speaker": optional, another character's voice. The vote's spoken line uses vote.style."""
import json, os, sys

WPS = 2.6  # comfortable narration speed, words per second


def items(d):
    """The lines in file order: (t, text, style). process_voice.py uses the same order."""
    out = [(l["t"], l["voice"], l.get("style", "normal"), l.get("speaker")) for l in d["lines"]]
    v = d.get("vote")
    if v and v.get("spoken"):
        out.append((v["t"], v["spoken"], v.get("style", "normal"), v.get("speaker")))
    out.sort(key=lambda x: x[0])
    return [(t, txt, "normal" if st == "deep" else st) for t, txt, st, _ in out]


def speakers(d):
    out = [(l["t"], l.get("speaker")) for l in d["lines"]]
    if d.get("vote"):
        out.append((d["vote"]["t"], d["vote"].get("speaker")))
    return [sp for _, sp in sorted(out, key=lambda x: x[0])]


def main(path):
    d = json.load(open(path, encoding="utf-8"))
    folder = os.path.dirname(os.path.abspath(path))
    its = items(d)
    sp = speakers(d)
    out = [
        f"{d.get('series', 'SERIES')} · Episode {d.get('episode', '?')} · voice lines",
        "",
        "One file per line, saved in the voice/ folder next to episode.json as 01.mp3, 02.mp3 ...",
        "The number is the order; process_voice.py puts each file at its time.",
        "- [NORMAL]: the narrator. Low, slow, close.",
        "- [WHISPER]: paste the [whispers] tag in front of the text in ElevenLabs.",
        "- 'max' is the room before the next line. Up to 10% over is sped up automatically.",
        "- Extra silence at the start or end of a file is cut, so don't worry about it.",
        "",
    ]
    for i, (t, txt, st) in enumerate(its):
        nxt = its[i + 1][0] if i + 1 < len(its) else d["end"]
        who = f"  voice: {sp[i].upper()}" if sp[i] else ""
        tag = "[whispers] " if st == "whisper" else ""
        out.append(f"{i + 1:02d}.mp3  {t:5.1f} s  [{st.upper()}]  max {nxt - t - 0.1:.1f} s{who}")
        out.append(f"    {tag}{txt}")
        out.append("")
    here = os.path.dirname(os.path.abspath(__file__))
    out.append(f"{len(its)} files. Then run:")
    out.append(f"  python3 {here}/process_voice.py {folder}")
    out.append(f"  python3 {here}/make_bed.py {os.path.join(folder, 'episode.json')}")
    out.append(f"  python3 {here}/render.py {folder} --audio-only")
    dst = os.path.join(folder, "voice_lines.txt")
    with open(dst, "w", encoding="utf-8") as fh:
        fh.write("\n".join(out) + "\n")
    print("wrote", dst, f"({len(its)} lines)")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("usage: make_voice.py episode.json")
    main(sys.argv[1])
