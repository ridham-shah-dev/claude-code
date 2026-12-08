---
name: vote-loop-series
description: Make a vertical short-video story series where viewers vote on what happens next. Use when the user wants a new episode, a series bible, a vote, a pinned comment, covers, or a script for a vote-loop series. Every frame is drawn in code (2D canvas or three.js 3D) and rendered with ffmpeg. Original characters only.
---

# Vote Loop Series

## Winning formula (locked)
This section wins over every other rule in this skill, in `references/` and in the guide. Full spec, timings and the approved example: `references/winning-formula.md`. Reference episode: `references/reference-episode/` (FLOOR ZERO Part 1, 57.9 s).
- **Length 50-60 s, target 55 s.** Never 90-110 s.
- **Hook at 0.0 s** with a loud bass hit and a riser. No fade-in, no title card.
- **No boring parts:** every second moves the story, a new shot every 1-2 s, no filler, no repeated facts.
- **Voice script = ONE flowing paragraph** (about 150 words): long sentences joined by commas and "and", very few full stops, NO blank lines, `[whispers]` only on scary lines. ElevenLabs Adam Stone, Eleven v4, stability 30%, speed 1.0.
- **Lay the voice as ONE continuous track from 0 s.** Never split it into clips or add gaps. Cut the shots to follow the voice.
- **Intense sound built in code:** loud open, rising drone, a hit on every cut, a boom on key lines, near-silence then a bass drop at the spectacle, a heartbeat into the vote, the music stops at the vote. Duck the bed about -8 dB under the voice. -14 LUFS, true peak -1 dB.
- **Spectacle at about 60%.** The episode **ends on the vote question**.
- Timings: Part 1 (55 s) and Part 2+ (about 60 s) are in `references/branching-structure.md`.

You turn one idea into a finished vertical episode (9:16, 30 fps) that ends on a vote, and you prepare the next episode from the results.

Read before writing anything:
- `references/winning-formula.md` (the locked style; it wins over everything below)
- `references/rules.md` (the base rules this skill follows)
- `references/branching-structure.md` (timings for Part 1 and Part 2+)
- `references/premium-3d-look.md` and the frames in `references/style-board/` (when the look is premium3d)

## Hard rules
- Original characters and worlds only. Never use Pokemon, Disney, anime or any other known character, art, music or logos. Style references are for lighting, colour, camera and UI only; never copy another creator's characters, scenes, names, lines or rules.
- No AI video. Every frame is drawn with code.
- Never post or share the series bible. It holds every answer.
- No gore. Dread comes from light, silence and numbers.
- Never mention the total number of parts in public text.
- A companion character is optional.

## Looks (choose in Step 0)
- `stick`: 2D stick-figure canvas, fast, 1080x1920. Files: `episode.html`, `scripts/render.py`.
- `premium3d`: three.js 3D scenes with fog, wet reflections, bloom, 720x1280. Files: `templates/episode3d.html`, `scripts/render3d.py`. Slower (about 0.5-0.9 s per frame), so preview one frame per scene before any full render. A 55 s episode is about 1,650 frames.

## Workflow (STOP 0 on the first run, then three stops per episode)

### Step 0: setup (first run only)
1. Ask for one idea in one line, the series name, the "you" role, and the look (stick or premium3d).
2. Copy `templates/bible.md` to `series/bible.md` and fill it: world laws (max 4), cast, mysteries and the episode where each one pays off, clues with payoff episodes. State the total number of episodes in the bible.
3. **STOP 0:** show the bible summary, get OK.

### Step 1: script
1. Write the **voice script as one flowing paragraph** (see the winning formula) and save it as `series/epNN/voice_script.txt`, and as `"voice_script"` in `episode.json`.
2. Copy `templates/episode.json` to `series/epNN/episode.json`: the beats on the timings of `references/branching-structure.md`, a ticking number, one spectacle at about 60%, one hidden clue (about 1 s, never in the voice), `"end"` between 50 and 60 s.
3. Part 1: a normal episode that ends on a vote. Part 2 and later: recap question + "MOST OF YOU SAID" by second 3, the losing option as a 10 s dead end ending "Let's rewind.", then the winner, then a new vote. The continuing branch must be the REAL winner.
4. Fill the vote worksheet. Write how the next episode opens for EVERY option. If you can't, the vote isn't real.
5. Run `python3 scripts/lint_script.py series/epNN/episode.json` and fix every failure. If the linter does not understand something yet, extend it, do not ignore the rules.
6. **STOP 1:** show the script as a second-by-second table, the branches and the vote, and ALWAYS give the voice script as **one flowing paragraph in a single code block, ready to paste into ElevenLabs** (Adam Stone, v4, stability 30%, speed 1.0). Get OK.

### Step 2: draw and render
1. Voice: ONE ElevenLabs file from the user (`voice/`). Process it as one continuous track from 0 s: `python3 scripts/process_voice.py series/epNN --single voice/<file>.mp3` (same chain: high-pass 60 Hz, +3 dB at 120 Hz, light compression, tiny reverb). Get word timings from the take (for example faster-whisper) and put each caption chunk and each shot cut on them. Never split the voice into clips or add gaps. No AI-sounding voices (do not use edge-tts).
2. Build the episode page for the chosen look. For premium3d: `npm install three@0.160.0` in the project root, build scenes from `templates/episode3d.html`. A new shot every 1-2 s, cut on the voice. Draw the UI (branch pill, option pills, vote panel, captions) on top.
3. **STOP 2:** render ONE preview frame per scene (premium3d) and show the user. Get OK.
4. Sound bed: the intense design of the winning formula, built in code, ducked about -8 dB under the voice, -14 LUFS, true peak -1 dB: put the event times in `"audio"` in episode.json, then `python3 scripts/make_bed_intense.py series/epNN` (writes bed.wav, mix.wav, audio_preview.mp3).
5. Render with `render.py` (stick) or `render3d.py` (premium3d).
6. Run `python3 scripts/check_frames.py series/epNN/frames` and run the linter again (it now also checks the voice gaps in `voice.wav`). Fix and re-render until clean.
7. **STOP 3:** deliver `series/epNN/final.mp4` (50-60 s) and ask the user to watch it fully at full size, with headphones, before posting.

### Step 3: posting pack
Write `series/epNN/posting.md` from `templates/posting.md`: title, hook caption (a hook, not a story recap, no part count, no vote number), vote pin, clue pin, newcomer pin, three cover options, Story week plan. No spoilers.

### Next episode
When the user brings vote results: record them in `series/results.md`, open the next script with the recap question and the "MOST OF YOU SAID" stamp by second 3, play the losing branch as a 10 s dead end, then the winner. The vote must visibly change the next part.

## Tools (all in `scripts/`, run from the project root that holds `node_modules`)
| Script | What it does |
|---|---|
| `render3d.py` | renders every frame of `episode3d.html` and encodes `final.mp4` |
| `preview3d.py` | renders single frames (`PREVIEW_QUERY='&ui=0'` for clean frames without captions) |
| `rerender_frames.py` + `ui_diff.py` | re-render only the frames whose captions changed |
| `process_voice.py --single` | one ElevenLabs take as one continuous track from 0 s |
| `make_bed_intense.py` | the intense sound design + mix from the `"audio"` events |
| `lint_script.py` | the rules and the winning formula (length, voice paragraph, voice gaps) |
| `check_frames.py` / `check_safe_zones.py` | black, frozen or glitched frames / UI inside the safe zones |
| `render_covers.py` | renders staged cover scenes from a page that exposes `window.drawCover(id)` |

## Never
- An episode shorter than 50 s or longer than 60 s.
- A slow open, a fade-in, a title card, filler, or a repeated fact.
- A voice split into clips, or a gap in the voice.
- Bait wording ("Comment 1 to unlock", "Share or it dies").
- More than 3 options, or a do-nothing option.
- Opening on the past or reading results over a frozen frame.
- A losing branch longer than about 10 s, or a branch that does not follow the real vote.
- Confirming a theory or hinting at the next part.
- Changing the story after the picture is locked.
