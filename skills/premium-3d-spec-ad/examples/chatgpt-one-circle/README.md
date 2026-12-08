# Example: ChatGPT, "One Circle" (flat motion design)

> Spec ad: unofficial concept work, not affiliated with or endorsed by OpenAI. ChatGPT and its logo are trademarks of OpenAI. The logo file is **not** included in this repo.

**Prompt:** `/premium-3d-spec-ad make of chatgpt`
**Final:** 28 s film + 2 s end card, 1080p60, −14 LUFS, seamless loop. Preview: [`preview_720p.mp4`](preview_720p.mp4)

<p align="center"><img src="demo_features.gif" width="70%" alt="One blue circle morphs into a send button, a globe, an image frame and a document"></p>

## The idea

One `#3566F0` circle is the thread. It morphs, with elastic overshoot and squash and stretch, into whatever the voice says:

1. a 47 flip counter
2. the "Ask anything" composer
3. the send button
4. a globe of lines
5. an image frame
6. a document
7. a voice waveform
8. a quiz card
9. a folder
10. a giant 0

At the end it splits into **six circles**, which is the grid the ChatGPT logo is drawn on. The official logo then resolves on top of it. A "47 tabs" counter drops with each feature and lands on **0** on the words "it remembers all of it". The last frame collapses back into the first, so the video loops.

## What the skill produced, step by step

| Step | Output in this run |
|---|---|
| Research | Dossier with live-verified UI colors (`#212121`, `#303030`, `#3566F0`…), real UI strings ("Ask anything", "Web search", "Deep research"…) and logo geometry (six lobes at 41°, 102°, 161°…). Unverifiable strings were flagged, not invented. See [`MASTER_PROMPT.md`](MASTER_PROMPT.md). |
| Voice + timing | The user's ElevenLabs voice (74 words, 27.17 s), aligned 74/74 locally → [`timing.json`](timing.json) with 110 events and no gap > 0.5 s |
| Animatic | Grey blockout plus a proof that the six rings register on the real logo |
| Look dev | A 3D version, kept as v1 (see [`../chatgpt-3d-lookdev`](../chatgpt-3d-lookdev)), then this flat 2D v2, which was chosen |
| Build | 1800 frames, adaptive motion blur, original 108 BPM music, 194 synthesized sound cues |
| QA | Caught and fixed: a 5-frame flash at 24.2 s, ghosting on fast whips, and missing BT.709 tags. See [`QA_REPORT.md`](QA_REPORT.md). |

## Frames

| | | |
|---|---|---|
| ![](frames/01_hook_47.jpg) | ![](frames/03_just_ask.jpg) | ![](frames/04_web_search.jpg) |
| ![](frames/05_draws_the_idea.jpg) | ![](frames/06_writes_the_report.jpg) | ![](frames/08_until_it_sticks.jpg) |
| ![](frames/09_remembers.jpg) | ![](frames/10_six_rings.jpg) | ![](frames/11_lockup_endcard.jpg) |

Full contact sheet, one frame every 0.25 s: [`contact_sheet.jpg`](contact_sheet.jpg)

## Source

The [`source/`](source/) folder holds the scene and audio code used for this film. It's included for reference:

- `v2.html`: the Canvas 2D scene. One function of time, with a 1920×1080 design space.
- `audio.py`: the music and sound design, keyed to `timing.json`.
- `build_timing.py`: this film's word-anchored events.

To re-render it you need the original project layout (`timing.json` one level up, plus `assets/chatgpt-logo_user-supplied.png` and `assets/fonts/`), and you must supply the official logo yourself. For new projects, use the generic tools in [`skills/premium-3d-spec-ad/scripts/`](../../skills/premium-3d-spec-ad/scripts/).
