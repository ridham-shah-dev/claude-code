# The method

The short version of everything the skill knows. The skill files are the source of truth: `skill/vote-loop-series/SKILL.md` and `references/winning-formula.md` (it wins over every other rule).

## 1. The vote loop

Hook, story, cliffhanger, vote. The next part opens by crediting the vote and must visibly change because of it.

- Part 1 ends on a vote with 2 (or 3) physical options. No do-nothing option, no bait wording.
- Part 2+ opens with the recap question and the stamp "MOST OF YOU SAID: X" by second 3, plays the **losing** option as a 10 s dead end ("This is the end." then "Let's rewind."), then the **winning** option as the main story, then a new vote.
- The part that continues is always the real winner. Write how the next part opens for every option before you post.

## 2. Timings

**Part 1 (55 s):** 0-2 hook · 2-10 setup · 10-17 trigger · 17-25 rules · 25-32 wrong place + 1 s clue · 32-36 spectacle · 36-46 threat + countdown · 46-55 vote.

**Part 2+ (about 60 s):** 0-3 recap + stamp · 3-13 loser dead end · 13-50 winner · 50-60 new vote.

## 3. Voice

- ONE flowing paragraph, about 150 words, second person, present tense. Long sentences joined by commas and "and", 12 full stops or fewer per 150 words, no blank lines, `[whispers]` only on scary lines.
- ElevenLabs: Adam Stone, Eleven v4, stability 30%, speed 1.0. One generation, one file.
- Lay it as one continuous track from 0 s (`process_voice.py --single`). Get word timings and put every cut and caption on a word. No gap in the voice over 0.8 s.

Example (FLOOR ZERO Part 1, 177 words):

```
The elevator in your building has a new button. And it's 2:47 in the morning, you're completely alone, your phone is dying, there's no signal, and the stairs are chained shut, so you step inside, and right below floor one there's a button that wasn't there yesterday, a glowing zero, and you press it. The doors close, the counter starts going down, and on the wall there's a note in handwriting, rule one, never press a floor twice, rule two, the doors stay open for ten seconds, rule three, if the counter goes below zero... and the rest is torn off. Ding. Floor zero, a school hallway you've never seen, the clock frozen at 2:47, and then the lights go out, one row at a time, and the counter now says minus one, [whispers] and at the end of the hallway, two pale eyes are watching you, getting closer every time the lights blink. Ten seconds. Five, the doors are closing, so do you stay in the elevator, or run for the exit? So, what would you do?
```

## 4. The premium 3D look (8 rules)

1. Real depth: every shot has a vanishing point.
2. One light motivates each shot; the rest falls into darkness.
3. Wet glossy floors (three.js `Reflector` + a dark overlay at 55-85%).
4. Fog (`FogExp2` 0.012-0.025) and bloom on every glowing thing.
5. Props with big readable text (signs, counters, notes, clocks). Keep them 1 cm off their wall: no z-fighting.
6. The colour grade follows the mood: neutral cool (setup), near-black blue (dread), orange-red (danger), desaturated green (wrong place), bright cool white (false relief).
7. The camera never stands still; a new shot every 1-2 s. A punch-in counts as a new shot.
8. Film finish: vignette, light grain, cool shadows.

Settings that work: exposure 0.85-0.9, bloom about 0.3, hero 6-9 m from the camera in big spaces and 1.5-2 m in small ones. Every frame is drawn only from `t` (seeded random only), so any frame can be re-rendered.

## 5. Sound (built in code, no music, no samples)

Loud open (sub hit + riser) · a pulsing 40-60 Hz drone that rises toward the vote · a hit and a whoosh on every cut · a boom on key lines · story sounds (ding, door slam, creaks, paper tear) · near-silence, then the spectacle, about 0.8 s of total silence and a bass drop · breathing and a distorted heartbeat that speeds up · countdown ticks louder each time · the music stops at the vote, one last hit after the question. Duck the bed about -8 dB under the voice. Final mix -14 LUFS, true peak -1 dB (`make_bed_intense.py`).

## 6. Screen UI

- HUD top-left: `DAY 1 · 2:47 AM · LOBBY`, updated with the story.
- Captions: bold white all-caps (Anton/Impact), black outline, 1-3 words, 0.5-1 s each, no coloured words.
- Red rule tags, numbered option pills pinned to objects with leader lines, an in-world vote panel with a countdown in Part 2+.
- Safe zones at 720x1280: 80 px from the sides, nothing in the top 180 px or the bottom 270 px (`check_safe_zones.py`).

## 7. Render and check

```bash
python3 ~/.claude/skills/vote-loop-series/scripts/render3d.py series-3d/ep01 --w 720 --fps 30
python3 ~/.claude/skills/vote-loop-series/scripts/check_frames.py series-3d/ep01/frames
python3 ~/.claude/skills/vote-loop-series/scripts/lint_script.py series-3d/ep01/episode.json
```

About 0.5-0.9 s per frame with software WebGL: a 55 s episode is about 1,650 frames, 15-25 minutes. Preview one frame per scene before any full render.

## 8. Posting

- Title: curiosity + choice, 3-6 words, under 40 characters, e.g. "Don't turn around in this elevator".
- Hook caption: one creepy line that asks a question. No part count, no vote number.
- Three pins: the vote (`1 = ... / 2 = ...`), one clue line, "New here? Start from the first video."
- Post the tie rule before counting ("Tie = the option that got its first vote earlier").
- Covers: 3 options, 9:16 + 4:5, 1-3 big words, one accent colour, inside the safe zones.
- Never say how many parts the series has. Never confirm a theory.

## 9. Troubleshooting

| Problem | Fix |
|---|---|
| Frame is black | lights too weak or exposure too low; check fog colour vs background |
| Frame is blown out | lower light intensities, exposure 0.85, bloom 0.3 |
| A sign or panel flickers | it sits exactly on its wall; move it 1 cm off |
| Page not ready | serve from the folder that holds `node_modules`; use the SwiftShader flags in `render3d.py` |
| Episode too long | tighten the paragraph (about 150 words for 55 s) |
| Linter: voice gap over 0.8 s | write that moment into the paragraph; keep silences in the bed, not the voice |
