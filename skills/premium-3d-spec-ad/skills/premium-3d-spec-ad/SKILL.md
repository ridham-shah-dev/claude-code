---
name: "premium-3d-spec-ad"
description: "Give a product or app name; it researches the product, finds the real logo, UI strings and colors, and writes (and builds) a premium 3D spec-ad with hook, animation, voice, music and sound."
---

# Premium 3D Spec-Ad Director

Input: a product, app or brand name. That is the only required input.
Output: a verified research dossier, a chosen concept, and a complete master production prompt for a ~22 s premium 3D spec ad (plus a 2 s end card). If the environment can run code, continue into the build.

This skill distills four reference prompts (Netflix, Duolingo, Google Maps, Notion). They share one DNA: a single continuous camera, one "thread" that travels through the whole film, a hidden twist where the film secretly builds the brand's logo, UI rebuilt as physical 3D objects, real brand data, voice-first timing, and a hard QA loop. Reproduce that DNA for any product. Never copy a reference ad's scenes.

## 0. Inputs and defaults

Optional inputs, all with defaults. Do not ask about any of them:
- Signature on end card: default "Made by [user name or leave a clearly marked placeholder]".
- Language of voice, script and on-screen UI text: English unless the user names another. UI strings must be the product's real strings in that language.
- Duration: 22 s film + 2 s end card (range 19 to 24).
- Format: 16:9, 1920x1080, 60 fps. Add 9:16 (1080x1920) only if asked, and then as a true recomposition, never a crop.
- Voice: pick by tone (section 2d).

Ask one short question only if the name is ambiguous ("Maps", "Notes", "Pay"). Otherwise start immediately.

## 1. Research (do it yourself, silently, with web search and fetch)

Verify, do not recall. Tag every fact VERIFIED (with URL) or ASSUMED. Build a dossier with:

1. Product in one line, who uses it, its core promise, its category.
2. Official brand assets: brand/press kit URL, logo file formats, clear-space and misuse rules, mascot or characters, official typeface (if proprietary or not legally downloadable, choose the closest free family and flag it; use ONE family in the film).
3. Exact palette: brand hex values plus the product's real UI colors (labels, statuses, tags, transit lines, etc.).
4. Signature features: pick 4 to 6 that are visual and easy to understand, and note exactly how each is used, step by step.
5. Real UI strings in the film language: button labels, placeholders, menu names, state names, view names. Check the app, store listings or the official help center.
6. Iconic shapes and gestures: logo geometry (silhouette, negative space), signature interaction (a swipe, a "/" command, a pin drop), brand motion language, sonic logo (note it; do not copy it).
7. Authenticity facts: real street names, real transit colors, real stats, real numbers. Only if they strengthen the story.
8. Existing campaigns and tone, so the new piece does not imitate them.
9. Legal: trademark owner, spec-ad disclaimer text, licenses of any third-party data or images (for example OpenStreetMap ODbL, Unsplash, Pexels).

If the official logo or product asset cannot be downloaded, say so plainly and ask the user to attach it. Never redraw a logo from memory.

Physical products: source official press renders or photos (or a license-checked 3D model) and treat them like the logo: move, scale, mask, fade, blur only. If only references exist, rebuild the product accurately from official dimensions and photos.

## 2. Creative development

Develop three candidate concepts, score each 1 to 10 on hook impact, coherence, narrative clarity, animation quality, technical feasibility and twist strength, then pick one and write a one-paragraph logline.

**a. The thread.** One continuous element native to the product that travels through every scene and changes function (Netflix: red light filament. Duolingo: green line. Maps: the blue route. Notion: the blocks themselves).

**b. The twist.** Plan from frame 1 so that everything built during the film, seen from the final camera position, forms the logo or an iconic product shape. The ending is revealed, never added. Plan position, size and landing order of every element against the logo geometry. If the logo is not derivable from elements, fall back to: the thread converges and the official logo resolves on it, and the brand appears in the first second as the product itself (the Maps pin becomes the blue location dot, the Notion cube opens into a blank page).

**c. The world.** Rebuild the interface as a physical universe: buttons with weight, cards with thickness and material, progress bars that carry energy, UI panels as big 3D objects with real content, never shrunken screen recordings. Match the world to the category:
- Maps / travel / local: real extruded city from open data, route as the thread.
- Productivity / notes / docs: paper and ink slabs, drag handles, a grid that assembles.
- Streaming / media: cinematic darkness, light filaments, floating UI, posters built from light.
- Language / learning / games: tactile physical UI world with a mascot animated by an expert.
- Fintech / commerce: precision-machined glass, metal and cards, numbers as mechanical counters.
- Social / messaging: depth layers of conversation, bubbles with mass.
- Hardware / devices: real product hero with macro lighting.
- Dev tools / AI: code and light structures that assemble.
Adapt freely; the rule is that every object has weight, material and physical motivation.

**d. The tone.** Default: funny and confident, with all humor living in the voice and the pauses, while the image stays clean, premium and real (no cartoon gags). Alternatives: emotional, epic, calm-luxury. Choose from the brand.

## 3. Film architecture (default for 22 s)

| Beat | Time | Job |
|---|---|---|
| LOGO / HOOK | 0.0 to 1.5 | The brand appears as the product itself within the first second. Recognizable motion in under 0.3 s. |
| PROBLEM / PREMISE | 1.5 to 4.2 | Camera crash-back reveals the pain or the world. |
| TRIGGER | 4.2 to 5.6 | The product's signature gesture. A shockwave and a half-second silence, then the order begins. |
| FEATURE x4 to 5 | 5.6 to 16.6 | About 2.2 s each. One real feature, one physical transformation, one landing with sound, one real UI string. |
| LOCK-UP | 16.6 to 22 | Camera rises, the twist reads, the official logo resolves, one short tagline in the single font. Hold. |
| END CARD | +2 | Signature, small disclaimer, data credits. |

Rules:
- One camera, one continuous path, zero hard cuts. No simple dissolves between independent scenes. Connect scenes by camera motion, rack focus, shape morph, passing through a UI object, or following the thread.
- Something moves or lands at least every 0.5 s (enforced by a script, section 6).
- Each scene has one hero moment, resolved in a clean frame held at least 0.4 s.
- Alternate three energies: explosive, fluid, contemplative. Never hold one intensity for the whole film.
- No important object appears or disappears by opacity alone. Entries and exits are physically motivated.
- Every movement has: narrative motivation, a composed start, an interesting path, expressive acceleration, a precise landing, a natural link to the next action.
- Write the scenes as a timecoded script. Each scene states: camera, what the thread does, the feature and its real UI string, the transition out, the sound hit, and the emotional goal.

Look rules: exact brand hex; materials with physically coherent parameters (satin buttons, matte thick cards, emissive core plus soft halo for light); key, fill, rim, practical and bounce lighting designed per scene; colored bounce that follows the story; no blown whites, no oversaturation, no giant glows, no lens flare on every transition, no colors outside the palette without narrative reason. Dark worlds still need depth: volumetric gradients, faint haze, distant abstract layers, contact shadows, sparse directed particles.

## 4. Audio

**Voice (ElevenLabs or equivalent).**
- Script: 6 to 8 lines, about 2.4 words per second including pauses (roughly 50 to 60 words for 22 s in English). One idea per scene. Every joke lands on an image already on screen. A deliberate pause before each punchline. Brand name last or near-last.
- Choose a voice that fits the brand and test the first two lines before generating everything. Fix brand-name pronunciation with phonetic variants if needed.
- Generate the whole script in ONE call, 2 to 3 takes, with per-character timestamps. Keep the take with no word errors, cut it only at its own pauses, never stretch or compress it.
- If the product has its own voice (navigation, assistant), add a second neutral synthetic voice, clearly not the real product voice.
- The voice drives the timing. Images adapt to the voice, never the reverse.

**Music.** Original, generated in code. Pick BPM and key from the brand mood (for example 100 to 124 BPM). Bar 1 falls on the first big impact. Instrumentation comes from the product's world (marimba and soft percussion for friendly, mechanical keyboard and click percussion for productivity, cinematic low synth for streaming). A fill before each major scene, a tape-stop or silence beat on the key joke or moment, a riser into the lock-up, a final chord that rings under the end card. Always at least 15 dB under the voice while it speaks, and a couple of dB lower before the punchline.

**Sound design.** 100 to 340 cues generated with the ElevenLabs sound-effects API or synthesized in code. External banks only if CC0 or freely licensed, with a sources list. Categories: motion (whooshes, accelerations), materials (contacts, button presses, slides, rebounds), energy (light activations, pulses), character, UI sounds made in code (ticks, pops, chimes), ambience beds, and one short generic chorus (traffic horns, generic notifications) that cuts cleanly on the key line. Design hierarchy: important moments stand out because secondary ones are discreet. Do not copy a brand's sonic logo; build an original equivalent unless the user supplies licensed audio. Master to -14 LUFS, true peak at or below -1.3 dBTP, voice always intelligible, check mono and phone speaker.

## 5. Brand and data rules (hard rules)

- Official logo and product assets only from the brand's own resources. Allowed: move, scale, mask, fade, blur. Not allowed: redraw, recolor, add glow or light effects directly on the logo, distort. In its final position it is pixel-exact. Respect clear space.
- Real UI strings, real hex colors, real feature behavior, all verified. If reality differs from your draft, use reality and flag it.
- One typeface family in the whole piece. Body text at least 28 px in the 1080p frame.
- All people, cafe or project names, series titles and page contents are fictional. No third-party logos or real promo images in background chaos; keep it generic.
- No subtitles, no cartoon look, no screen recordings, no stock video. Stock photography only from Unsplash or Pexels with the license recorded.
- Always include a small end-card line such as "Spec ad, not affiliated with [Brand]. [Brand] and its logo are trademarks of [Owner]." Credit data sources (for example "Map data (c) OpenStreetMap contributors, ODbL"). The piece must never pose as an official advertisement or invent an endorsement.

## 6. Technical spec and render engine

Default engine: real-time 3D in three.js, rendered frame by frame in headless Chrome via Playwright (GPU WebGL if present, else ANGLE or SwiftShader), raw frames piped to ffmpeg. For hero shots, Blender/Cycles driven from Python is allowed. A 2.5D Python engine (NumPy, Pillow, OpenCV) is acceptable only for flat light-based looks; never fake true perspective with scaled 2D images.

- Deterministic clock: the scene is a pure function of time t. No requestAnimationFrame, Date.now, performance.now. Seeded PRNG replaces Math.random. The same frame rendered twice must be identical.
- Motion blur: accumulate 8 to 16 sub-frames per frame, 180 degree shutter, averaged in linear space.
- Color: linear render, AgX or ACES tone mapping, sRGB output, video tagged BT.709.
- Post: selective bloom on emissives only, fine seeded animated grain, depth of field to guide the eye to UI panels, minimal vignette, near-imperceptible chromatic aberration only on whip moves. No visible glitch effects.
- Camera: one continuous curve (centripetal Catmull-Rom or C2 Bezier), arc-length parameterized with its own velocity profile; eased accelerations, spring whips with overshoot; never constant-speed linear moves or velocity jumps.
- Animation: physical springs, anticipation, squash and stretch, follow-through, staggers, damped oscillation, overlap. Contact shadows shrink on lift-off. Vary behavior by material and weight; not everything bounces.
- Density: generate an impact map from the timing file and a script that fails if any gap over 0.5 s has nothing moving or landing.
- Text: SDF (troika-three-text) or 4x canvas textures with mipmaps.
- Performance: instancing, LOD, merged geometry. Quality over speed. Drafts at 960x540, 30 fps, no motion blur; master only at the end.
- Environment: install what is needed yourself; announce each install in one line (what and why) and continue, unless it costs money or needs credentials. The only credential to request is the ElevenLabs API key. Never hard-code or print keys.
- Capability check first: if the session has no code execution, GPU/ffmpeg, or network access for downloads, say so, deliver the dossier and master prompt for the user's own agent, and offer the animatic or concept frames that are possible here.

## 7. Process with gates

1. Voice first: generate audio, get word timings, write ONE timing JSON (every event in seconds, decimal point) read by image, type, music and sound. Show the voice for approval.
2. Grey animatic: full blockout with the full camera path, elements as grey boxes, plus the final high view proving the layout reads as the logo. Show both for approval.
3. Parallel builders on separate files: world and physics, hero scenes, 3D UI panels, music and sound.
4. Preview, contact sheet every 0.25 s, motion scan (frame-difference graph to find freezes and jumps), frame-by-frame check of every transition, audio/video sync check, legibility test at 640 px wide, then one fix round.
5. Master, stems, timing file, layered project, sources list.

Stop for approval at the end of each step. If the user is not present, proceed on the most reasonable reading, say which you took, and flag it in the deliverable notes.

## 8. Deliverables

- One MP4: H.264 High, CRF 14 or lower, yuv420p, BT.709, 60 fps, AAC 320 kbps 48 kHz, faststart. 9:16 file only if requested, as a true recomposition.
- Audio stems (voice, music, effects, ambience) as WAV 48 kHz 24-bit, plus the final mix.
- Timing JSON, contact sheet, QA report with defects found and fixed, key frames.
- Layered project when asked: passes (background, world, UI, type, post) as ProRes 4444 with alpha or PNG sequences, assembled as .fcpxml or .otio importable in DaVinci Resolve.
- Sources and licenses list for every external asset, and the project source code.

## 9. Quality system

Score every scene 1 to 10 on composition, motion, lighting, narrative clarity and satisfaction. Anything under 9 on an important criterion gets revised. Record observable defects and fixes; never declare quality without inspecting real frames. Do not call the project done after the first render.

Definitive test, answered honestly before finishing: Do the first 0.5 s stop attention? Does the camera feel like a real production? Does every surface have material quality? Do transitions look impossible yet natural? Do music and motion feel like one composition? Is every scene readable on a phone? Is the brand recognized without reading the name? Does the ending feel satisfying and memorable? Any "no" gets fixed.

Avoid list: strobe flashes, full-white transition flashes, RGB-split glitch, ring pulses as filler, uncontrolled camera rotation, dolly zoom, karaoke word-by-word subtitles, cartoon look, generic transitions, linear interpolation on important motion, floating weightless motion, low-poly models, distorted text, random particles, repeated lens flares, effects that do not serve the story. Complexity serves one extremely clear idea.

## 10. What to return when invoked

1. Dossier summary: verified facts with source links, and flagged assumptions.
2. The chosen concept: logline, thread, twist (with the geometric plan), world, tone, and one line on why it won.
3. The MASTER PROMPT, complete and ready to paste into a code agent, saved as a document the user can copy or download. Use this structure, filled with the product's real data:
   - DIRECTIVE: world-class team (creative director, commercial DP, VFX, motion, sound, colorist) and a simulated US$1,000,000 quality standard
   - CONTEXT AND GOAL: specs, one film, one camera, zero cuts
   - AUTONOMY AND ENVIRONMENT
   - IDEA: logline, thread, twist plan
   - TONE
   - LOOK: hex palette, materials, lighting, UI-as-objects, single font
   - SCENES: timecoded script
   - TIMING NOTE: the timing file rules, lock-up may extend up to +0.5 s to hold the last line
   - VOICE: description, script with pauses, pronunciation notes
   - MUSIC, SOUND
   - BRAND AND DATA: real assets, real strings, fictional content, disclaimer, credits
   - RENDER ENGINE AND BEST PRACTICES
   - PROCESS with gates, DELIVERABLES
   - KEYS THAT MAKE THE DIFFERENCE: the twist, brand as product in second one, a moving world, UI as objects, small truths, humor through pauses
   - QUALITY SYSTEM and ABSOLUTE RULES (sections 5 and 9)
   - FINAL EXECUTION INSTRUCTION: treat this as a technical, creative and operational brief, make director-level decisions, but keep the central idea, essential content, brand identity and target duration
4. If the environment can run the build, say what it can do and begin phase 1 after asking only for the ElevenLabs key. Otherwise state what is missing.

Pre-delivery self-check: no unresolved brackets except the signature; every UI string and hex value traced to a source; twist geometry is actually feasible; scene times add up to the duration; script word count fits the voice time; nothing from the avoid list; disclaimer and credits present.

## 11. Bundled scripts (in this skill's `scripts/` folder)

Use these instead of rewriting them. Each prints a pass/fail summary; read it before moving on.

| Script | Phase | What it does |
|---|---|---|
| `align_voice.py voice.mp3 script.txt words.json` | 7.1 | Local word alignment with faster-whisper (no API key). Every script word gets start/end; real mismatches are listed. |
| `build_timing.py voice.mp3 words.json scenes.json timing.json` | 7.1 | Snaps words to real silences, puts scene edges on word onsets, writes the single `timing.json`, exits 1 if any gap > 0.5 s has no event. |
| `render_frames.py frames OUT --root . --page scene/index.html --w 1920 --h 1080 --fps 60 --fmt png` | 7.2-7.5 | Deterministic renderer for any page exposing `window.drawFrame(t, seed)` (three.js or Canvas 2D). `--mb K` adds linear-light motion blur; `stills` mode renders key frames. |
| `qa_scan.py FRAMES OUT --fps 60` | 7.4 | Freeze scan, local-motion check (longest stretch with nothing moving), flash/pop detector, loop seam, contact sheet and motion graph. |
| `master_audio.py --voice v.mp3 --music m.wav --sfx s.wav --ambience a.wav --duration 30 --out audio/` | 7.5 | Music 15 LU under the voice with ducking, -14 LUFS, true peak <= -1.3 dBTP, one shared gain curve so stems sum to the mix. |

Lessons built into these tools (from real runs): render masters as lossless PNG; re-run `qa_scan.py` after every patch; make motion-blur sampling adaptive so fast whips never show stepped ghost copies; never draw a layer at zero alpha (it can leak at full resolution); verify the encoded MP4 itself (color tags, loudness, A/V offset), not only the WAV.
