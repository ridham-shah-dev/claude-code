# Example: FLOOR ZERO, Part 1

The reference episode of the skill: 57.9 s, 720x1280, 30 fps, 45 shots, -14 LUFS. Video: [`floor_zero_part1_final.mp4`](../../skill/vote-loop-series/references/reference-episode/floor_zero_part1_final.mp4).

**Premise:** the elevator in your building has a new button, 0. **Vote:** 1 STAY IN (the elevator) / 2 RUN FOR EXIT.

## What STOP 1 looked like

The second-by-second table (shortened here to the 8 beats):

| Time | Beat | On screen | Voice |
|---|---|---|---|
| 0.0-3.0 s | Hook | lobby push-in on the elevator, then the panel | The elevator in your building has a new button. |
| 3.0-9.6 s | Setup | wide lobby, hero alone, phone 4%, NO SIGNAL, chained stair door | And it's 2:47 in the morning, you're completely alone ... chained shut, |
| 9.6-22.1 s | Trigger | doors open, the glowing 0, the finger presses it, doors close, counter 3-2-1 | so you step inside ... and you press it. The doors close, the counter starts going down, |
| 22.1-31.5 s | Rules | the note on the wall, red rule tags, the torn edge | rule one, never press a floor twice ... and the rest is torn off. Ding. |
| 31.5-36.9 s | Wrong place + clue | green school hallway, the backpack tag FLOOR -1 for 1 s, the stopped clock | Floor zero, a school hallway you've never seen, the clock frozen at 2:47, |
| 36.9-42.8 s | Spectacle | lights die row by row, total silence, bass drop, counter -1 | and then the lights go out, one row at a time ... minus one, |
| 42.8-52.7 s | Threat + countdown | eyes at the end of the hall, closer at every blink, door timer 10 to 5 | [whispers] and at the end of the hallway, two pale eyes ... the doors are closing, |
| 52.7-57.9 s | Vote | pill 1 STAY IN on the elevator, pill 2 RUN FOR EXIT on the EXIT sign, music stops | so do you stay in the elevator, or run for the exit? So, what would you do? |

And the voice script, one paragraph, ready to paste into ElevenLabs (Adam Stone, v4, stability 30%, speed 1.0):

```
The elevator in your building has a new button. And it's 2:47 in the morning, you're completely alone, your phone is dying, there's no signal, and the stairs are chained shut, so you step inside, and right below floor one there's a button that wasn't there yesterday, a glowing zero, and you press it. The doors close, the counter starts going down, and on the wall there's a note in handwriting, rule one, never press a floor twice, rule two, the doors stay open for ten seconds, rule three, if the counter goes below zero... and the rest is torn off. Ding. Floor zero, a school hallway you've never seen, the clock frozen at 2:47, and then the lights go out, one row at a time, and the counter now says minus one, [whispers] and at the end of the hallway, two pale eyes are watching you, getting closer every time the lights blink. Ten seconds. Five, the doors are closing, so do you stay in the elevator, or run for the exit? So, what would you do?
```

## Files

| File | What it is |
|---|---|
| `episode3d.html` | the three.js page: lobby, elevator and hallway scenes, the Tenant, shots, colour grades, captions, HUD, rule tags, vote pills, and a cover mode (`window.drawCover('A'|'B'|'C')`) |
| `episode.json` | the data the page and the sound script read: voice lines with caption chunks, the edit list (each shot = a camera move + a story moment), the countdown ticks, the HUD, the sound events (`audio`) and the vote |
| `build_episode_json.py` | builds `episode.json` from the word timings of the take (`voice/words_v3.txt`) |
| `voice_script.txt` | the voice script as one paragraph |
| `posting.md` | titles, hook captions, pins, covers, Story week |
| `covers/` | the final covers: A, B, C in 9:16 and 4:5, and a side-by-side sheet (pick: A) |
| `tools/finish_covers.py` | the finish pass of these covers (grade, grain, glitch text, PART tag, crops) |

The ElevenLabs takes are not included (they are the author's recordings), so the audio cannot be rebuilt from this folder, but every frame can.

## Render it yourself

From the repo root, after `npm install` and `bash get_fonts.sh`:

```bash
# one frame (clean, no captions) at 38.4 s, the lights going out
PREVIEW_QUERY='&ui=0' python3 skill/vote-loop-series/scripts/preview3d.py examples/floor-zero-part1 out 38.4
# every frame + a silent final.mp4 (about 15-25 minutes)
python3 skill/vote-loop-series/scripts/render3d.py examples/floor-zero-part1 --w 720 --fps 30
# the lint report against the winning formula
python3 skill/vote-loop-series/scripts/lint_script.py examples/floor-zero-part1/episode.json
```

The lint report shows two known failures for this episode: it has no coloured stake word (the series uses white captions only) and the linter's word list reads "STAY IN" as passive. Without the take it also warns that there is no `voice.wav` to check; with the original mix it reports a 1.3 s voice gap before "Five" (made before the one-track rule was locked, see `references/winning-formula.md`).
