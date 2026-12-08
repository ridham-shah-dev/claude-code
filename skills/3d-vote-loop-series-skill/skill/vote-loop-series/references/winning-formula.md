# The Winning Formula (locked)

Approved reference: **FLOOR ZERO Part 1**, 57.9 s (`reference-episode/floor_zero_part1_final.mp4` and four frames). This file wins over every other rule in the skill, in `rules.md`, in `branching-structure.md` and in the guide (`docs/GUIDE.md` in the repo). When an older rule disagrees (90-110 s, about 4 words per sentence, one file per line, a hook of 7 words or fewer), this file is right.

## The rules
1. **Length 50-60 s, target 55 s.** Never 90-110 s. Part 2+ about 60 s.
2. **Hook at 0.0 s:** a loud sub-bass hit plus a sharp riser on the first line. No fade-in (the picture starts at full brightness), no title card.
3. **No boring parts.** Every second moves the story. A new shot every 1-2 s (the spectacle may hold 3-4 s). No filler, no repeated facts.
4. **Voice script = ONE flowing paragraph**, about 150 words (150-180 for 55-60 s): long sentences joined by commas and "and", very few full stops (12 or fewer per 150 words), **no blank lines**, `[whispers]` only on the scary lines. Second person, present tense.
5. **ElevenLabs:** Adam Stone, Eleven v4, stability 30%, speed 1.0. One generation, one file.
6. **Lay the voice as ONE continuous track from 0 s.** Never split it into clips, never add gaps (no gap in the voice over 0.8 s). The picture follows the voice: every cut and every caption chunk sits on a word of the take (get word timings, for example with faster-whisper).
7. **Intense sound, built in code** (no music, no samples): loud open; a dark pulsing drone (40-60 Hz) that rises in pitch and level toward the vote; a hit/whoosh on every cut; a deep boom on the key lines; near-silence, then the spectacle, then about 0.8 s of total silence and a heavy bass drop; a distorted heartbeat that speeds up into the vote; the music stops at the vote (heartbeat + voice only) and one last hit after the question. Duck the bed about -8 dB under the voice (sidechain). Final mix -14 LUFS, true peak -1 dB.
8. **Spectacle at about 60%** of the runtime.
9. **End on the vote question.**

## Timings
Part 1 (55 s): 0-2 hook · 2-10 setup · 10-17 trigger · 17-25 rules · 25-32 wrong place + 1 s clue · 32-36 spectacle · 36-46 threat + countdown · 46-55 vote.
Part 2+ (about 60 s): 0-3 recap + "MOST OF YOU SAID" · 3-13 loser dead end + "Let's rewind." · 13-50 winner · 50-60 new vote.
Details for each beat: `branching-structure.md`.

## STOP 1 deliverable
At STOP 1 always give the user the voice script as **one flowing paragraph in a single code block, ready to paste into ElevenLabs**, next to the second-by-second table.

## Linter
`scripts/lint_script.py` fails when: `end` is outside 50-60 s; the voice script (`voice_script.txt` or `"voice_script"` in episode.json) has a blank line; it has more than 12 full stops per 150 words; or `voice.wav` (the voice track of the final mix) has a gap over 0.8 s between the first and the last word.

## Example: the approved FLOOR ZERO Part 1 voice script
Transcribed from the approved take (177 words, 7 full stops, no blank lines). The `[whispers]` tag marks where the formula puts it.

```
The elevator in your building has a new button. And it's 2:47 in the morning, you're completely alone, your phone is dying, there's no signal, and the stairs are chained shut, so you step inside, and right below floor one there's a button that wasn't there yesterday, a glowing zero, and you press it. The doors close, the counter starts going down, and on the wall there's a note in handwriting, rule one, never press a floor twice, rule two, the doors stay open for ten seconds, rule three, if the counter goes below zero... and the rest is torn off. Ding. Floor zero, a school hallway you've never seen, the clock frozen at 2:47, and then the lights go out, one row at a time, and the counter now says minus one, [whispers] and at the end of the hallway, two pale eyes are watching you, getting closer every time the lights blink. Ten seconds. Five, the doors are closing, so do you stay in the elevator, or run for the exit? So, what would you do?
```

## How the reference was actually built (know its exceptions)
The reference picture, sound and length are the target. Its voice was laid before this formula was locked, so it breaks rule 6 in three places; new episodes must not copy that:
- The take was cut at its pauses into 34 clips with 0.13 s breaths (rule 6 now says one continuous track).
- It has a 2 s gap between "Ten seconds." and "Five," for the timer ticks (1.3 s of silence in the voice), so the linter's 0.8 s gap check fails on it. Its 0.6 s total silence before the bass drop stays under 0.8 s. In a new episode, write the countdown into the paragraph ("ten, nine, eight...") and let the spectacle silence live in the bed, not in the voice.
- Its last line ("So, what would you do?") was spliced from an earlier take. In a new episode, the vote question is the last sentence of the one paragraph.

## Reference frames
- `01_hook_0.5s.jpg`: the hook, lobby push-in on the elevator.
- `02_trigger_press_16.8s.jpg`: the trigger, the finger on the glowing 0.
- `03_spectacle_lights_out_38.4s.jpg`: the spectacle, the hallway lights dying row by row.
- `04_vote_pills_54.6s.jpg`: the vote, pill 2 RUN FOR EXIT pinned to the EXIT sign, pill 1 parked at the top.
