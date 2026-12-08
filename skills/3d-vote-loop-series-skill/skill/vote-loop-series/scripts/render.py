#!/usr/bin/env python3
"""Render series/epNN/episode.html to frames, then to final.mp4 with mix.wav (voice over the
sound bed, from make_bed.py), else voice.wav / voice.mp3, else bed.wav alone.
usage: render.py series/ep01 [fps=30]
       render.py series/ep01 --audio-only   keep the picture, swap in the current audio (fast)
The page must define window.EP_DURATION (seconds) and window.drawFrame(t) that draws
deterministically on <canvas id="c"> (1080x1920).
Needs: pip install playwright && playwright install chromium ; ffmpeg."""
import base64, json, os, subprocess, sys

from playwright.sync_api import sync_playwright


AUDIO = ("mix.wav", "voice.wav", "voice.mp3", "bed.wav")


def pick_audio(folder):
    return next((os.path.join(folder, a) for a in AUDIO if os.path.exists(os.path.join(folder, a))), None)


def audio_only(folder):
    folder = os.path.abspath(folder)
    src, audio = os.path.join(folder, "final.mp4"), pick_audio(folder)
    if not os.path.exists(src) or not audio:
        sys.exit("needs final.mp4 and an audio file; run a full render first")
    tmp = os.path.join(folder, "final.tmp.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-i", audio, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", tmp], check=True)
    os.replace(tmp, src)
    print("wrote", src, "with", os.path.basename(audio))


def main(folder, fps=30):
    folder = os.path.abspath(folder)
    html = os.path.join(folder, "episode.html")
    frames = os.path.join(folder, "frames")
    os.makedirs(frames, exist_ok=True)
    for f in os.listdir(frames):
        os.remove(os.path.join(frames, f))
    with sync_playwright() as p:
        b = p.chromium.launch()
        page = b.new_page(viewport={"width": 1080, "height": 1920})
        page.goto("file://" + html)
        page.wait_for_function("window.drawFrame && window.EP_DURATION")
        dur = page.evaluate("window.EP_DURATION")
        n = int(dur * fps)
        for i in range(n):
            page.evaluate(f"window.drawFrame({i / fps})")
            data = page.evaluate("document.getElementById('c').toDataURL('image/png')")
            with open(os.path.join(frames, f"f{i:05d}.png"), "wb") as fh:
                fh.write(base64.b64decode(data.split(",", 1)[1]))
        b.close()
    print(f"{n} frames")
    audio = pick_audio(folder)
    cmd = ["ffmpeg", "-y", "-framerate", str(fps), "-i", os.path.join(frames, "f%05d.png")]
    if audio:
        cmd += ["-i", audio, "-c:a", "aac", "-b:a", "192k", "-shortest"]
    cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
            os.path.join(folder, "final.mp4")]
    subprocess.run(cmd, check=True)
    print("wrote", os.path.join(folder, "final.mp4"))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("usage: render.py series/ep01 [fps | --audio-only]")
    if "--audio-only" in sys.argv:
        audio_only(sys.argv[1])
    else:
        main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 30)
