# ChatGPT: "Ask Anything", Premium 3D Spec Ad (v2, retention cut)

Master production prompt for a **28.0 s film + 2.0 s end card = 30.0 s** spec ad. It loops seamlessly. Paste everything from **DIRECTIVE** onward into a code agent.

Version 2 changes:
- the voice is now the supplied 27.17 s ElevenLabs take
- every scene is retimed to its real word timings
- adds the tabs counter, two re-hooks and a memory/Projects finale
- adds a seamless loop
- colors are now read from the live app

`timing.json` is the source of truth for every time below.

---

## Part A: Research dossier

Labels: **VERIFIED-LIVE** means read from chatgpt.com on 2026-11-07, logged out, Catalan UI. **VERIFIED** means confirmed by a cited source. **UNCONFIRMED** means it must be checked in a signed-in English app before the master render.

### 1. Product
ChatGPT is OpenAI's AI assistant: chat, web search, image creation, deep research, voice, study mode, Projects and memory. The ~900 M weekly users figure is secondary and **not used in the film**.

### 2. Brand assets
- **Logo:** supplied by the user as a 960×960 raster: black ink on a transparent background, saved as `assets/chatgpt-logo_user-supplied.png`. The webp was converted to PNG losslessly, with no pixel changes.
  - It is **not an SVG**. The path `assets/chatgpt-logo.svg` named in the brief did not exist.
  - Its six lobes peak at 41°, 102°, 161°, 221°, 282° and 341°. Rmax is 485 px; the center hex hole has a radius of 104–120 px. Measured.
  - **Open issue:** the logo is black, and recoloring is forbidden. A white logo on a dark world therefore needs the **official white file**. Without one, the lock-up must sit on a light ground. See LOOK.
- **Brand rules** (openai.com/brand snippets; the page itself is behind a Cloudflare human check): clear space; no added colors; no distortion; the Blossom is never paired with the OpenAI wordmark. VERIFIED.
- **Blossom geometry:** drawn on six interlocking circles ("seed of life"). VERIFIED in press: [Creative Bloq](https://www.creativebloq.com/design/openais-bold-new-rebrand-is-surprisingly-human), [Maginative](https://www.maginative.com/article/openai-unveils-new-visual-identity/).
- **Typeface:** OpenAI Sans is proprietary. The film uses **Inter** (OFL) as its single family; this substitution is flagged. The live app's UI font stack is the system font (`ui-sans-serif, -apple-system…`). VERIFIED-LIVE.

### 3. Palette (VERIFIED-LIVE, computed styles)
| Role | Hex |
|---|---|
| Page background (dark) | #000000 |
| Surface / secondary button | #212121 |
| Raised pill (search box in sidebar) | #303030 |
| Hover / tertiary (at 50%) | #414141 |
| Primary text | #FFFFFF |
| Secondary text | #AFAFAF |
| Primary button | #FFFFFF with #0D0D0D text |
| Accent blue (active "web search" tool) | **#3566F0** (replaces the v1 guess #0285FF) |

### 4. Real UI strings
- VERIFIED (third-party teardowns; English): "Ask anything" (signed-in placeholder), "Web search", "Create image", "Explore ideas", "Deep research", "Get a detailed report", "Start talking", "Study mode", "Projects".
- VERIFIED-LIVE, logged-out Catalan UI: the placeholder there is "Pregunta-ho al ChatGPT" ("Ask ChatGPT"). The film shows the **signed-in** state, which uses "Ask anything". Tools seen live: "Cerca web" (Web search), "Crea una imatge" (Create image), "Recerca profunda" (Deep research). These match the English labels above.
- **Memory:**
  - "Reference saved memories" and "Reference chat history" under Settings → Personalization. VERIFIED by press, April 2025 ([Neowin](https://www.neowin.net/news/chatgpt-gets-big-memory-upgrade-it-can-now-reference-all-of-your-past-chats/), [BGR](https://bgr.com/tech/chatgpt-can-now-remember-all-of-your-old-conversations)). Current wording is **UNCONFIRMED** live.
  - The "Updated saved memory" / "Memory updated" toast is **UNCONFIRMED**, so it is not used.
  - The "New project" button is **UNCONFIRMED**, so it is not used. The film uses only "Projects".
- The help center (help.openai.com) returned 403 to fetches, and the live Projects/memory UI requires sign-in. **Action:** before the master, a signed-in English check of: "Projects", the two memory toggles, and the "Ask anything" placeholder.

### 5. Legal
- Disclaimer: "Spec ad, not affiliated with OpenAI. ChatGPT and the OpenAI logo are trademarks of OpenAI."
- Everything shown is fictional: tab titles, answers, the image, the report, the quiz, the project name, and `*.example` domains.
- Avoid OpenAI's 2025 Super Bowl dot/pointillism look.

---

## DIRECTIVE

You are a world-class commercial team in one agent: creative director, commercial DP, VFX supervisor, senior motion designer, sound designer and colorist. Work to a USD 1,000,000 broadcast standard. Every frame is a deliberate composition.

## CONTEXT AND GOAL

- Spec ad for **ChatGPT** (OpenAI). **28.0 s film + 2.0 s end card = 30.0 s**. 16:9, 1920×1080, 60 fps.
- One continuous camera. **Zero cuts.** The last frame flows into the first, so the video loops.
- English. Signature: "Made by [YOUR NAME]".

## AUTONOMY AND ENVIRONMENT

- Install what is needed: Node or Python Playwright with Chromium, three.js r160, troika-three-text, ffmpeg, numpy, soundfile, pyloudnorm. Announce each install in one line.
- The only credential is `ELEVENLABS_API_KEY` (for SFX), read from the environment and never printed.
- There is no GPU here: use ANGLE/SwiftShader. Drafts at 960×540, 30 fps, no motion blur. Master last.

## RETENTION DESIGN (v2)

1. **Frame 0:** a macro of the "Ask anything" composer bar. The cursor blinks at 0.12 s and the physical **"47 tabs" badge** springs in at 0.25 s. Tab slabs start raining in behind it from 0.45 s. Moving within 0.3 s.
2. **Tabs counter** (a physical flip-digit badge riding in the camera's frame, top-right, lit by the scene): **47 → 38 → 29 → 19 → 9 → 0**.
   - Each drop is triggered on the **onset** of the feature's verb and lands 0.22 s later:
     - "draws" 11.67 → 38
     - "writes" 13.55 → 29
     - "talks" 16.05 → 19
     - "teaches" 17.58 → 9
   - It rolls 9 → 0, one digit per tick, from "it remembers" (20.65) and **lands on 0 on the final "it" at 21.84**.
   - Every drop is physical: that many tab slabs topple flat and sink through floor slots. The last nine aren't destroyed; they flip and file themselves into the Project. Memory keeps them.
3. **Re-hooks:**
   - **~10 s (9.92):** the send shockwave and a 0.4 s hush, then a spring whip up and around after the launching ribbon.
   - **~20 s (19.75, "and finally"):** a rocket crane up and 180° over to the sixth pad. On "it remembers" (20.65), a giant Projects slab slams up out of the floor. This is the surprise landing and the biggest object in the film.
4. **Feature order:** search → image → deep research (coffee) → voice → study mode → **memory/Projects**, which is the biggest scene at 5.05 s.
5. **Loop:** after the end card the camera dives from top-down to the frame-0 position (29.35–30.0). The composer rises through the logo's empty center hexagon as logo and text fade, and settles exactly into frame 0 without the badge. On loop, the badge springs back in ("the tabs are back").
6. Unconfirmed memory/Projects strings are flagged in the dossier. Only "Projects" and the two toggle names are used.

## IDEA

- **Thread:** the *answer ribbon*, a thin flat ribbon of streaming answer text with an emissive core. It leaves the send button and draws **one full loop per feature**. Every loop starts and ends at the composer (O), because each circle of the seed-of-life grid passes through the center.
- **Twist, the six loops are the logo's construction grid:**
  - Loop radius r = 6 m, centers C_k at distance r from O, at the measured lobe angles:
    - 102° search
    - 41° image
    - 341° deep research
    - 282° voice
    - 221° study
    - 161° memory
  - Angles run CCW from screen-right; screen-up is −Z.
  - Logo scale is 6 m / 242.5 px, so the logo is 23.75 m wide and centered on O.
  - Top-down at 24.80 ("ChatGPT"): the six rings read, and the logo is masked in from the center over 0.85 s. Then the rings fade, leaving the logo unaltered.
- **Brand in second one:** the composer bar itself.

## LOOK-DEV DECISIONS (v3, implemented in `look/look.html`; references in `refs/`)

- **Lock-up ground:** option (b) is built. A glossy white app-icon tile rises under the rings at 24.95 and carries the user-supplied black logo, which is unmodified and drawn in a sharp, non-tone-mapped overlay pass. If the official white file arrives, the tile can be dropped.
- **Tone mapping:** ACES Filmic, because AgX capped whites at about 212/255 and lifted the floor. Background and floor are calibrated so delivered frames read #1F–#21.
- **Stations:** shot from the hub looking out, so the tab walls form the background. Each station stands on a raised glossy hex platform (0.42 m). The seed-of-life geometry puts every station center on its two neighbors' loops, so those threads run under the platforms.
- **Thread:** a thin 0.085 m glowing tube at the stations, swapped to a thick 0.26 m tube for the top-down lock-up so the rings read clearly. Bloom applies only to blue.
- **Premise:** 390 instanced papers and 47 tab cards swirl in a wind vortex. On the shockwave (9.92) they snap into order: papers tile the floor, then sink; tabs form upright walls. Air pushes sheets away from the lens.
- **Counter:** a mechanical two-drum odometer with a windowed faceplate, rendered sharp in the overlay pass, top-right.
- **Type:** Inter (OFL, `assets/fonts/`) everywhere, auto-fit to its card. Keycap word tiles for the feature chips, quiz answers and the "Ask anything" tagline.
- **Post:** selective bloom, DOF focused on each hero (off top-down), seeded grain, 6% vignette, and 12-sub-frame motion blur (180° shutter, linear average) for masters.

## VERSIONS

- **v1 (3D)**: `look/look.html`, `look/preview_look_v1.mp4`, `look/final/`. Kept as is.
- **v2 "One Circle" (flat 2D)**: `v2/v2.html`, `v2/preview_v2.mp4`, `v2/qa/`. Canvas 2D in a 1920×1080 design space, a pure function of t. One #3566F0 blob morphs with elastic overshoot and velocity squash/stretch. In order it becomes: the flip card 47, the corner counter, the composer box, a dot over the tab grid, the playhead over six milestones, the composer bar, the send button, a line globe, the image frame, the document, the centre voice bar, the quiz card, the folder, the giant 0, six rings, a white disc, and finally the frame-0 circle again (the loop).
  - The scenes sit on a world loop through search, image, report, voice and study, with whips at 9.92 and 19.75.
  - Parallax: a dot grid at 0.5× and faint rings at 0.25×.
  - Sub-frame motion blur on fast camera moves only.
  - Grain, a 28% vignette, and a glow on blue only.
  - The logo is the supplied file, masked radially onto a white disc; nothing else is done to it.

## TONE

A deep, relaxed, approachable narrator (the supplied "Jon" take): continuous, confident, a little conspiratorial ("stay to the end"). The picture is clean, premium and physical. No cartoon gags.

## LOOK

- **Dark world** (#000000 → #121212 haze) with surfaces #212121 / #303030 / #414141, text #FFFFFF / #AFAFAF, and **#3566F0** as the one accent (citation pills, the voice scene's bounce, the active tool chip).
- **Lock-up ground: decision required.**
  - **(a)** Supply the official **white** Blossom file and keep the lock-up dark.
  - **(b)** Keep the supplied black logo. At 24.3 s the floor under the flower becomes a light #FFFFFF "page" (ChatGPT light mode), motivated by a light sweep, so the black logo sits on white.
  - Never invert or recolor the supplied file.
  - The grey animatic uses a light clay floor, which is valid for (b).
- **Materials:**
  - satin graphite slabs, 40 mm thick, with a 1 mm bevel
  - satin white send puck with 6 mm press travel
  - frosted-glass citation pills
  - heavy matte paper (#F4F4F2) for the report
  - ribbon: emissive core and soft halo; it is the only bloomed element
- **Lighting:** soft key top-left, cool rim, low fill, card practicals, 2% volumetric haze, contact shadows. Bounce follows the story: neutral → blue (voice) → neutral.
- **Font:** Inter only, weights 400/500/600, at least 28 px at 1080p.

## SCENES (retimed to the real words; times in s)

| Time | Beat | VO | Camera | Thread / action | Real string | Sound |
|---|---|---|---|---|---|---|
| 0.00–2.11 | HOOK | "Forty-seven tabs open," | Macro on composer; slow push from "tabs" (0.82) | Cursor blink 0.12; badge 47 lands 0.25; tab slabs rain in behind (0.45–1.73) | "Ask anything" | key tick, soft slab thuds |
| 2.11–7.71 | PREMISE | "and the last thing this box does is the reason you'll close every one, so stay to the end," | Crash-back 2.11 (0.9 s) into the tab canyon. Drift past the composer 3.12–4.76. Low orbit 5.54–7.71 | Rim glint on "box" 3.12; towers wobble 3.70 and settle 3.80; tabs lean on "close" 4.76; domino row on "every" 5.04 (no tab removed). Six floor pads light one by one on "so stay to the end", the 6th (memory) on "end" | fictional tab titles | notification chorus building |
| 7.71–10.32 | TRIGGER | "because first, you just ask anything," | Swoop to the send puck 7.71 (1.0 s). **RE-HOOK 1** whip at 9.92 | Search pad pulses on "first". Puck anticipation on "you" 8.74, press on "ask" 9.02, ribbon emerges on "anything" 9.36, bottoms out 9.62. **Shockwave 9.92**, then a hush until 10.32 | send ↑ | deep thump; chorus cut dead; 0.4 s silence |
| 10.32–11.67 | SEARCH (k0, 102°) | "and it searches the web," | Tracking beside the ribbon | 3 result cards flip upright 10.54 / 10.94 / 11.10; pills `fieldnotes.example`, `atlas.example` pop 11.28 / 11.46; loop closes 11.60 | "Web search" | clacks, glass pops, ring chime |
| 11.67–13.55 | IMAGE (k1, 41°) | "draws what you can't explain," | Orbit 40° with rack focus | **47→38**: 9 tabs topple. Canvas lands 11.94, develops center-out 12.18–12.62, presents 13.02; loop closes 13.48 | "Create image", "Explore ideas" | liquid swell, shutter |
| 13.55–16.05 | DEEP RESEARCH (k2, 341°) | "writes the whole report while you get coffee," | Slow crane down | **38→29**. Pages land on each word 13.74–14.64; spine clunk 14.86; cup slides in on "coffee" 15.18; steam; loop closes 15.98 | "Deep research", "Get a detailed report" | flutter, clunk, ceramic |
| 16.05–17.58 | VOICE (k3, 282°) | "talks it through out loud," | Push in, hold | **29→19**. The ribbon lifts into a waveform driven by the real voice RMS, with #3566F0 bounce; peaks on each word; loop closes 17.51 | "Start talking" | swell following the amplitude |
| 17.58–19.75 | STUDY (k4, 221°) | "teaches it back until it sticks," | Over-the-shoulder | **19→9**. Quiz card lands, options land on "back / until / it"; option "15" pressed on "sticks" 18.80; white check 19.10; settle 19.40; loop closes 19.68 | "Study mode"; "Quick check: what's 3/4 of 20?" (12 / 15 / 16) | press, chime |
| 19.75–24.80 | MEMORY / PROJECTS (k5, 161°) | "and finally, it remembers all of it, so tomorrow you don't start from zero," | **RE-HOOK 2:** rocket crane up and 180° over (19.75–20.65). Wide on the slab, pull back 22.3, crane to top-down 23.93–24.80 | **Projects slab slams up 20.65.** The last 9 tabs file into it, one per counter tick, **landing 0 at 21.84**. Toggles "Reference saved memories" on "all" 21.24 and "Reference chat history" on "of" 21.70 flip on. Lid settles 22.14. The five feature hero objects fly home into the project on "tomorrow / you / don't / from / zero". **The 6th loop closes on "zero" 23.78.** Stations sink 24.03 | "Projects", project name "Exam week" (fictional) | slam, ticks, toggle clicks, recall whooshes |
| 24.80–28.00 | LOCK-UP | "ChatGPT, ask anything." | Top-down, h ≈ 62 m, FOV 35°, slow push | Six rings read; logo masked in 24.85–25.70; rings fade 25.45–26.15; tagline **"Ask anything"** lands 26.02 ("ask"); hold breathes | logo + "Ask anything" | riser lands on chord at 24.80 |
| 28.00–30.00 | END CARD → LOOP | none | Hold, then **dive to frame 0** 29.35–30.0 | Signature 28.00, disclaimer 28.35. Composer rises through the logo's center hole; logo and text fade; lands = frame 0 | "Made by [YOUR NAME]" + disclaimer | chord rings; ends on a key tick that matches frame 0 |

## TIMING NOTE

- **`timing.json`** (built by `tools/build_timing.py` from `voice/words.json`) holds every scene edge, counter drop, loop window, camera move and landing, in seconds with a decimal point. It is read by the picture, type, music and SFX.
- Word edges are snapped to real silences (-35 dB, ≥ 80 ms).
- Density: **no gap over 0.5 s** in the event list (checked by the build). It is also checked on rendered frames by `tools/motion_scan.py`.
- The voice is never stretched or cut. The image follows the voice. The lock-up may extend up to +0.5 s.

## VOICE

- File: `voice/voice.mp3`, 27.17 s, 44.1 kHz mono. ElevenLabs "Jon – Relaxed, Deep and Approachable". It starts at 0.00 and the last word ends at 26.91.
- Script (74 words, one continuous read), aligned 74/74 with faster-whisper small.en and no word errors:
  > "Forty-seven tabs open, and the last thing this box does is the reason you'll close every one, so stay to the end, because first, you just ask anything, and it searches the web, draws what you can't explain, writes the whole report while you get coffee, talks it through out loud, teaches it back until it sticks, and finally, it remembers all of it, so tomorrow you don't start from zero, ChatGPT, ask anything."
- The final mix is resampled to 48 kHz. That is not a stretch.

## MUSIC

- An original piece generated in code: 108 BPM, D major / B minor, felt piano, key-click percussion, sub pulse, airy pad.
- Bar 1 lands on the shockwave at 9.92. Before it, a ticking pulse builds under the premise.
- Hard stop and silence 9.92–10.32. One fill before each feature. A rising build through memory, a riser landing at 24.80, and a final chord ringing under the end card.
- The tail resolves into the frame-0 key tick so the loop is seamless.
- At least 15 dB under the voice, a further 2 dB before "Go…" moments.

## SOUND

- 150–250 cues, keyed to `timing.json` events:
  - every `land` gets a material contact
  - every `hit` gets an accent
  - every `camera` gets an air move
  - `loop_close_*` gets a ring chime
  - counter ticks are mechanical flips
- Notification chorus in the premise, cut dead at the shockwave.
- Nothing is copied from OpenAI.
- Master at −14 LUFS, true peak ≤ −1.3 dBTP. Check mono and phone playback.

## BRAND AND DATA

- **Logo:** the user-supplied official file, unmodified. Move, scale, mask, fade and blur only. Pixel-exact in its final position, with clear space, never next to the wordmark. Request the SVG, and the white version if option (a) is chosen.
- **Strings:** "Ask anything", "Web search", "Create image", "Explore ideas", "Deep research", "Get a detailed report", "Start talking", "Study mode", "Projects", "Reference saved memories", "Reference chat history". The last three must be confirmed in a signed-in English app.
- All content is fictional.
- End card (Inter 400, at least 28 px): "Made by [YOUR NAME]" and "Spec ad, not affiliated with OpenAI. ChatGPT and the OpenAI logo are trademarks of OpenAI."

## RENDER ENGINE AND BEST PRACTICES

- three.js r160 in headless Chromium via Playwright. `window.drawFrame(t)` is a **pure function of t**. No requestAnimationFrame, Date.now or performance.now. A seeded PRNG.
- Master: 12-sample motion blur in linear light; AgX; sRGB / BT.709.
- Selective bloom (ribbon only); seeded grain; DOF on the hero object; CA only on the two whips.
- **Camera:** time-keyed Hermite spline with Catmull-Rom tangents (C1 continuous; no velocity jumps), springs on the whips. The up vector blends to −Z for top-down. The first and last keys are identical, so the loop is seamless.
- **Animation:** springs with anticipation and overshoot by material (paper flutters, slabs thud, glass pops); contact shadows; staggered landings.
- **Text:** troika SDF or 4× canvas textures with mipmaps.
- **QA scripts:**
  - `tools/build_timing.py`: density check on events
  - `tools/motion_scan.py`: frame-difference graph; fails on any > 0.5 s freeze
  - contact sheet every 0.25 s

## PROCESS (gates)

1. ✅ Voice supplied → word alignment → `timing.json`.
2. ✅ Grey animatic with the real timing and the top-down logo-registration proof frame → **user approval**.
3. Builders: world/physics, stations, 3D UI, music/SFX.
4. Preview → contact sheet, motion scan, transition frames, AV sync, legibility at 640 px → one fix round.
5. Master, stems, timing, sources.

## DELIVERABLES

- `chatgpt_spec_ad.mp4` (H.264 High, CRF 14, yuv420p, BT.709, 60 fps, AAC 320 kbps / 48 kHz, faststart, loop-clean)
- stems (WAV 48 kHz / 24-bit)
- `timing.json`, contact sheet, QA report, key frames, `SOURCES.md`, source code

## KEYS THAT MAKE THE DIFFERENCE

- Six loops = the logo's own grid.
- The brand appears as the product in frame 0.
- The counter as a retention clock that hits 0 on "remembers all of it".
- Two re-hooks.
- The memory finale where tabs are kept, not killed.
- A seamless loop.
- UI as heavy objects.

## QUALITY SYSTEM AND ABSOLUTE RULES

- Score every scene 1–10 on composition, motion, lighting, clarity and satisfaction. Revise anything under 9. Inspect real frames.
- Final honesty test:
  - Do the first 0.5 s stop attention?
  - Real camera?
  - Material on every surface?
  - Transitions that look impossible yet natural?
  - Music and motion as one composition?
  - Readable on a phone?
  - Brand recognized without the name?
  - A satisfying ending?
  - Does the loop seam disappear?
- Avoid:
  - strobe or white flashes
  - RGB glitch
  - filler ring pulses
  - uncontrolled rotation
  - dolly zoom
  - karaoke subtitles
  - cartoon looks
  - linear easing on hero moves
  - weightless float
  - low-poly models
  - distorted text
  - random particles
  - repeated flares
  - pointillism
- Brand rules are absolute. Never pose as an official OpenAI ad.

## FINAL EXECUTION INSTRUCTION

Treat this as a technical, creative and operational brief. Make director-level decisions on everything unspecified. Keep the central idea (six loops → the logo's construction), the voice untouched, the 47→0 counter, the re-hooks, the loop, the brand identity and the 30.0 s duration.
