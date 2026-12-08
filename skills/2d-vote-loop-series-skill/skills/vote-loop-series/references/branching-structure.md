# Branching structure (how every part is built)

The timings below follow the **winning formula** (`winning-formula.md`), which wins over everything else. Reference: FLOOR ZERO Part 1 (`reference-episode/`). The structure was first learned from three episodes of a competing vote-loop series (a train-station horror story); use the STRUCTURE only, never its characters, scenes, names, lines or rules.

Every part: 50-60 s, one continuous voice track from 0 s, a new shot every 1-2 s, a loud hook at 0.0 s, a spectacle at about 60%, and it ends on the vote question.

## Part 1: a normal episode that ends on a vote (target 55 s)

| Time | What happens |
|---|---|
| 0-2 s | **Hook.** Loud bass hit + riser at 0.0 s, second person, the strange thing: "The elevator in your building has a new button." No title card, no fade-in. |
| 2-10 s | **Setup.** One fact per shot, each shown on screen (the time, alone, phone dying, no signal, the way out is locked). |
| 10-17 s | **Trigger.** The hero does the thing (steps in, sees the new button, presses it, the counter starts moving). |
| 17-25 s | **Rules.** A found object gives the rules (note, sign) with red rule tags; the torn part is the mystery. |
| 25-32 s | **Wrong place + clue.** The new place in a new grade, one detail that is wrong (a stopped clock), and the hidden clue for about 1 s (never in the voice). |
| 32-36 s | **Spectacle** (about 60%). Near-silence, then the big moment (every light dies row by row), then a bass drop and the ticking number jumps (counter -1). |
| 36-46 s | **Threat + countdown.** The threat closes in (eyes closer at every blink), a countdown ticks on screen and in the sound (10 ... 5). |
| 46-55 s | **Vote.** The music stops (heartbeat + voice only). Numbered pills (1 and 2) pinned to the objects in the scene with leader lines. The last line is the vote question ("So, what would you do?"), then one last hit. |

## Part 2 and later: play BOTH branches of the last vote (about 60 s)

| Time | What happens |
|---|---|
| 0-3 s | **Recap.** The recap question, spoken and captioned, on the loud hook ("So, did you stay in, or run for the exit?"). Stamp "MOST OF YOU SAID: [WINNER]" on screen by second 3. |
| 3-13 s | **Loser dead end.** The OTHER option as a 10 s dead end, with its pill at the top (for example a white pill "2 RUN FOR EXIT"). It ends "This is the end." then "Let's rewind." with a quick reverse/glitch and a sound drop. |
| 13-50 s | **Winner.** The WINNING option as the main story, with its own pill (for example a blue pill "1 STAY IN"). New place, new colour grade, new twist, spectacle at about 60%. |
| 50-60 s | **New vote.** Shown inside the world: a panel with two round glowing buttons and labels, a countdown (01:00 to 00:05), the music stops, and the closing question ("So, get in the car, or follow the lines?"). |

Notes:
- **The branch that continues must be the real winner.** The losing branch is a short consequence, never a free replay. Show the loser before the winner, so the viewer sees what they missed and trusts that the vote was real.
- With 3 options, each losing branch gets about 5 s inside the 3-13 s slot.
- The voice runs as one take across both branches; "Let's rewind." is part of the paragraph, not a gap.

## Screen UI to build (all drawn in code)
- **Branch pill:** top centre, small rounded pill with a numbered badge (blue 1, red 1, white 2). It stays on screen for the whole branch.
- **Option pills pinned in the scene:** at the end of Part 1, a small pill with a thin leader line anchored to the object it describes (the elevator, the EXIT sign). When the object is off screen, the pill parks at the top.
- **Vote panel:** a dark rectangle in the scene showing the countdown, with two round glowing buttons and small labels under them.
- **Rewind marker:** the caption "LET'S REWIND." with a quick reverse or glitch transition and a sound drop.

## Captions
- Bold all-caps sans (Impact or Anton), white, soft black outline, 1-3 words per chunk, about 0.5-1 s each, timed to the words of the take.
- About 69% down the frame; when pills or tags are on screen, lower, but never into the bottom 270 px (720 wide).
- No coloured words. The pills and the UI carry the colour.

## Length
- **50-60 s, target 55 s (Part 1) and about 60 s (Part 2+).** Never 90-110 s.
- The linter fails an episode outside 50-60 s (`scripts/lint_script.py`).
