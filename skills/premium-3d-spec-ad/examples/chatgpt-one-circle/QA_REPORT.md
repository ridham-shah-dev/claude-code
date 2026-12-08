# QA report: ChatGPT spec ad v2 "One Circle"

**Master:** `chatgpt_spec_ad_v2_1080p60.mp4`

| Spec | Value |
|---|---|
| Video | 1920×1080, 60 fps, H.264 High, CRF 14 |
| Color | yuv420p, BT.709 tagged (primaries / transfer / matrix), TV range |
| Audio | AAC stereo (dual-mono) at 48 kHz, 320 kb/s target; the encoder reports 260 kb/s |
| Duration | 30.000 s (28.0 s film + 2.0 s end card) |
| Container | faststart |

## Measured results (from the delivered files)

| Check | Result | Pass |
|---|---|---|
| Integrated loudness (ffmpeg ebur128, on the MP4) | −14.0 LUFS | ✅ |
| True peak (`mix.wav`, ffmpeg) | −1.4 dBTP (target ≤ −1.3) | ✅ |
| Music under the voice while speaking | voice −14.3 LUFS, music −31.1 LUFS (16.8 LU under) | ✅ |
| Audio/video sync (voice cross-correlated against the MP4 audio) | 0.00 ms offset | ✅ |
| Voice untouched | the take is placed at 0.00 s and never stretched or cut; only resampled 44.1 → 48 kHz | ✅ |
| Movement every 0.5 s | longest stretch with no local motion anywhere in frame: 0.32 s | ✅ |
| Whole-frame freeze scan (60 fps, threshold 0.06) | no freeze longer than 0.5 s | ✅ |
| Loop seam (last frame vs frame 0) | 0.04 / 255 mean difference | ✅ |
| Brightness pops / flashes | none (after fix 1) | ✅ |
| Legibility at 640 px | headlines, chips, counter, tagline and signature readable (`qa/legibility640_sheet.png`); disclaimer at 28 px in 1080p is the smallest text and is soft at 640 px | ⚠️ minor |
| Logo | the user-supplied file is drawn with move, scale, radial mask and fade only; never recolored, distorted or glowed; static and pixel-exact from 27.9 s to 29.35 s | ✅ |
| Disclaimer present | "Spec ad, not affiliated with OpenAI. ChatGPT and the OpenAI logo are trademarks of OpenAI." | ✅ |

## Defects found in QA and fixed

1. **Flash at 24.22–24.30 s (5 frames).** The giant "0" kept drawing after it faded to zero alpha. At full 1080p scale with motion blur, this left a grey disc and a dark bar on screen. It was found by the brightness scan and a frame-by-frame look. Fix: the countdown and folder layers stop drawing once invisible. Re-rendered and verified frames 1448–1461.
2. **Stroboscopic ghosting on fast moves.** At a fixed 8 sub-samples, whips showed stepped copies (visible at 15.88 s). Fix: adaptive sampling, with enough sub-frames that each step moves at most about 6 output px, up to 64. 132 frames re-rendered.
3. **Color tags missing.** The first encode dropped the BT.709 primaries and transfer tags. Re-encoded with explicit tags.
4. **Audio mono at 218 kb/s.** Re-encoded as dual-mono stereo, 320 kb/s target.
5. **Loudness at −15.1 LUFS** after the first true-peak limiting pass. Gain and limiting now iterate, and stems share one gain curve so they still sum to the mix.
6. **From the preview round:** the empty beat at 2.4–2.6 s is filled; tab pills, milestone labels, chips and the counter are larger; the tab grid no longer touches the headline; there was an alpha-state leak in text drawing, and a color-parser bug that made the loop-back circle invisible.

## Honest scores (1–10)

| Scene | Composition | Motion | Clarity | Notes |
|---|---|---|---|---|
| Hook (47) | 9 | 8 | 9 | Strong first 0.3 s; the flip roll reads instantly |
| Premise (box / grid / milestones) | 7 | 8 | 7 | The tab grid is busy and small at phone size |
| Trigger (composer + send) | 9 | 9 | 9 | |
| Search / Image / Report | 8 | 8 | 9 | |
| Voice | 8 | 8 | 8 | Bars driven by the real voice |
| Study | 8 | 8 | 9 | |
| Memory + countdown | 9 | 9 | 9 | |
| Lock-up + loop | 9 | 8 | 9 | The six rings resolve into the logo; the loop is seamless |

Scenes under 9 have not had another revision pass; that would be the next round.

## Open items before public use

- **Replace the logo raster with the official OpenAI SVG**, and ideally the white version, from openai.com/brand. The supplied file is a 960 px raster.
- **Confirm the memory/Projects wording** ("Projects", "Reference saved memories", "Reference chat history") in a signed-in English app.
- **Replace the signature placeholder** "Made by [YOUR NAME]".
- **Not delivered:** layered ProRes 4444 passes and an `.otio` timeline (not requested), and a 9:16 version (not requested).
- **Not checked:** listening on real speakers or a phone. Loudness and peak were checked numerically only.
