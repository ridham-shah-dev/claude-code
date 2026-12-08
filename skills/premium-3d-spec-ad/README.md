<p align="center">
  <img src="assets/banner.png" alt="Spec Ad Director: one product name in, a researched, voiced, scored and QA-checked spec ad out" width="100%">
</p>

<p align="center">
  <b>A Claude Code skill that turns a product name into a premium 20–30 second spec ad.</b><br>
  It researches the brand, writes the full production brief, then builds the film: picture, voice, music, sound, and QA.
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#what-it-looks-like">Example</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#what-you-get">Deliverables</a> ·
  <a href="docs/how-it-works.md">Full docs</a>
</p>

---

## What it looks like

This is a real run. Prompt: **`/premium-3d-spec-ad make of chatgpt`**. The result is a 30-second spec ad called "One Circle": one blue circle morphs into everything the voice-over describes.

<table>
<tr>
<td width="33%"><img src="examples/chatgpt-one-circle/demo_hook.gif" alt="Hook: a giant 47 flip counter"></td>
<td width="33%"><img src="examples/chatgpt-one-circle/demo_features.gif" alt="Features: the circle becomes a send button, a globe, an image, a report"></td>
<td width="33%"><img src="examples/chatgpt-one-circle/demo_lockup.gif" alt="Lock-up: six rings resolve into the logo"></td>
</tr>
<tr>
<td align="center"><sub><b>Hook (0–4 s).</b> "Forty-seven tabs open" becomes a flip counter.</sub></td>
<td align="center"><sub><b>Features (9–17 s).</b> One circle: send button, globe, image, report, voice.</sub></td>
<td align="center"><sub><b>Payoff (24–30 s).</b> Six rings form the logo's construction grid, and the video loops.</sub></td>
</tr>
</table>

▶ **Watch the full 30 s preview with sound:** [`examples/chatgpt-one-circle/preview_720p.mp4`](examples/chatgpt-one-circle/preview_720p.mp4)

The same brief can also be built as a lit 3D film (three.js, real materials, bloom, depth of field):

<p align="center">
  <img src="examples/chatgpt-3d-lookdev/opening_final.jpg" width="49%" alt="3D look dev: glossy Ask anything composer bar with a mechanical tab counter">
  <img src="examples/chatgpt-3d-lookdev/lockup_final.jpg" width="49%" alt="3D look dev: lock-up tile with tagline and disclaimer">
</p>

> The examples are **spec ads**: unofficial, unpaid concept work. They are not affiliated with or endorsed by OpenAI. ChatGPT and its logo are trademarks of OpenAI. This repo does not ship the logo file. See [Trademarks](#trademarks-and-licensing).

---

## Install

### Option A: plugin marketplace (recommended)

In Claude Code:

```text
/plugin marketplace add YOUR_GITHUB_USERNAME/premium-3d-spec-ad
/plugin install premium-3d-spec-ad@spec-ad-director
```

### Option B: copy the skill folder

```bash
git clone https://github.com/YOUR_GITHUB_USERNAME/premium-3d-spec-ad.git
```

```bash
mkdir -p ~/.claude/skills && cp -r premium-3d-spec-ad/skills/premium-3d-spec-ad ~/.claude/skills/
```

Restart Claude Code, then run:

```text
/premium-3d-spec-ad Notion
```

The product name is the only input. Optional extras, written in plain words: the language, a signature for the end card, 9:16, the tone, or a voice file you already have.

### Requirements for the build phase

The research, concept and master prompt need nothing extra. To **build** the film, the agent needs a machine with:

| Tool | Why | Install |
|---|---|---|
| Python 3.10+ | scripts | — |
| ffmpeg | audio decode, encode | `sudo apt install ffmpeg` / `brew install ffmpeg` |
| Playwright + Chromium | deterministic frame rendering (a GPU is optional; it falls back to SwiftShader) | `pip install playwright && python3 -m playwright install chromium` |
| numpy, scipy, pillow, soundfile, pyloudnorm | QA, audio mastering | `pip install numpy scipy pillow soundfile pyloudnorm` |
| faster-whisper | local word alignment of the voice (no API key) | `pip install faster-whisper` |
| three.js | 3D engine (Canvas 2D needs nothing) | `npm i three@0.160.0` |
| ElevenLabs API key (optional) | generating the voice and SFX | export `ELEVENLABS_API_KEY`, or bring your own voice file |

The skill installs what it needs itself and announces each install in one line. The only thing it ever asks for is the ElevenLabs key, and it skips that if you supply a voice file.

---

## How it works

<p align="center"><img src="docs/pipeline.png" alt="Pipeline: research, concept, master prompt, voice and timing, animatic, look dev, build, QA and deliver" width="100%"></p>

1. **Research.** The skill finds the official logo and brand rules, exact hex colors, real UI strings in the film's language, and 4–6 visual features. Every fact is tagged **VERIFIED** (with a link) or **ASSUMED**. It never redraws a logo from memory; if the logo can't be downloaded, it asks you for it.
2. **Concept.** Three ideas are scored on hook, coherence, clarity, animation, feasibility and twist strength. Each one needs:
   - **a thread:** one element that travels through every scene;
   - **a twist:** everything built during the film turns out to form the logo.
3. **Master prompt.** A full production brief you can paste into any code agent: timecoded scenes, look, voice script, music, sound, brand rules and the QA system.
4. **Voice + timing.** The voice drives everything. Words are aligned locally, and one `timing.json` feeds picture, type, music and sound. Image follows voice, never the other way round.
5. **Animatic.** A grey blockout with the full camera path, plus a proof frame showing the final layout registers on the real logo.
6. **Look dev.** One final-quality frame of the opening and one of the lock-up, plus a lit preview and a contact sheet.
7. **Build.** Every frame is a pure function of time, rendered in headless Chromium, with motion blur and adaptive sampling. Music and sound are made in code, and the mix is mastered to −14 LUFS with true peak ≤ −1.3 dBTP.
8. **QA + deliver.** Freeze scan, local-motion check, flash/pop detector, loop seam, A/V sync, loudness and 640 px legibility. Defects get fixed and re-checked before anything is called done.

Gates 4–6 pause for your approval. Tell the skill you're away and it runs end to end, logging each decision it made.

More detail: [docs/how-it-works.md](docs/how-it-works.md).

---

## What you get

```text
deliver/
├── <product>_spec_ad_1080p60.mp4   H.264 High, CRF 14, BT.709, 60 fps, AAC 48 kHz, faststart
├── audio/                          voice · music · sfx · ambience · mix  (WAV 48 kHz / 24-bit)
├── timing.json                     every event in seconds, the single source of truth
├── keyframes/                      PNG stills
├── qa/                             contact sheet, motion graph, legibility sheet, scan results
├── QA_REPORT.md                    measured results, defects found and fixed, open items
├── MASTER_PROMPT.md                dossier + concept + full production brief
└── SOURCES.md                      every asset and its license
```

See the real ones from the example: [QA report](examples/chatgpt-one-circle/QA_REPORT.md) · [master prompt](examples/chatgpt-one-circle/MASTER_PROMPT.md) · [sources](examples/chatgpt-one-circle/SOURCES.md) · [contact sheet](examples/chatgpt-one-circle/contact_sheet.jpg).

---

## Bundled scripts

They live in [`skills/premium-3d-spec-ad/scripts/`](skills/premium-3d-spec-ad/scripts/). The skill uses them, and so can you:

| Script | Does |
|---|---|
| `align_voice.py` | Aligns a voice-over to its script word by word, locally (faster-whisper) |
| `build_timing.py` | Snaps words to silences, sets scene edges on words, writes `timing.json`, fails on gaps > 0.5 s |
| `render_frames.py` | Deterministic frame renderer for any page with `window.drawFrame(t, seed)` (three.js or Canvas 2D), with optional linear-light motion blur |
| `qa_scan.py` | Freeze, local-motion, flash and loop-seam checks, plus contact sheet and motion graph |
| `master_audio.py` | Ducks music 15 LU under the voice, masters to −14 LUFS and ≤ −1.3 dBTP, stems sum to the mix |

---

## Rules the skill never breaks

- It uses the **official logo only**, and only moves, scales, masks, fades or blurs it. It never redraws, recolors, glows or distorts it.
- UI strings and hex values are the **real ones**, each traced to a source. Anything it can't verify is flagged, never invented.
- People, projects, documents and domains on screen are **fictional**.
- Every film ends with a **disclaimer**: "Spec ad, not affiliated with [Brand]. [Brand] and its logo are trademarks of [Owner]."
- There are **no screen recordings, stock video or subtitles**, and no copied sonic logos. Music and sound are original.

---

## Trademarks and licensing

- **Code and skill:** [MIT](LICENSE).
- **Example media** (`examples/`): included only to show what the skill produces.
  - They contain a third party's trademarks as part of a clearly labelled spec ad.
  - The MIT license does **not** grant any right to those trademarks.
  - Don't reuse the example media commercially. If you are the trademark owner and want them removed, open an issue.
- **Fonts:** Inter (SIL Open Font License) in `assets/fonts/`.
- **Spec ads in general:** they are portfolio pieces. Check the brand's guidelines and your local laws before publishing one, and never present it as an official ad.

## Contributing

Issues and PRs are welcome, especially new example runs, better QA checks, and engine recipes (Blender/Cycles, 9:16 recomposition). See [CONTRIBUTING.md](CONTRIBUTING.md).
