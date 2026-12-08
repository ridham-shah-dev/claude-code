# Copy-paste prompts

Run Claude Code in your project folder (the one with `node_modules`, after `npm install three@0.160.0`).

## New series (first run)

```
Use the vote-loop-series skill. Follow the LOCKED winning formula (references/winning-formula.md).
Look: premium3d. Propose 3 original series ideas (name, premise, hero, threat, max 4 world laws,
4 environments each) and let me pick one. Then STOP 0 with the private bible summary.
```

## Part 1

```
Use the vote-loop-series skill with the LOCKED winning formula. Look: premium3d.
Series: [NAME]. Idea: [ONE LINE].
Write Part 1 on the 55 s timings (hook 0-2, setup 2-10, trigger 10-17, rules 17-25,
wrong place + 1 s clue 25-32, spectacle 32-36, threat + countdown 36-46, vote 46-55,
ending on "So, what would you do?"). Run lint_script.py.
STOP 1: the second-by-second table and the voice script as ONE flowing paragraph in a code block,
ready to paste into ElevenLabs (Adam Stone, v4, stability 30%, speed 1.0). Wait for my mp3.
Then lay it as one continuous track, cut the shots on the voice, STOP 2 with one preview frame
per scene. After my OK: full render 720x1280, intense sound, check_frames, lint, STOP 3 with
final.mp4 (50-60 s) and posting.md.
```

## Part 2 and later

```
Make Part [N] of [NAME] with the LOCKED winning formula. Vote results: option 1 "[A]" = [x],
option 2 "[B]" = [y]. Winner: [..]. Record them in results.md.
About 60 s: 0-3 recap question + "MOST OF YOU SAID: [WINNER]", 3-13 the LOSING option as a
dead end with its pill, "This is the end." "Let's rewind.", 13-50 the WINNING option with a new
place and colour grade, 50-60 a new vote on an in-world panel with a countdown.
Keep every clue consistent with bible.md. STOP 1 table + one-paragraph voice script,
STOP 2 previews, STOP 3 final.mp4 + posting.md.
```

## Counting votes

```
Here are the comments: [paste]. Count one vote per person (their last clear vote). Ignore replies
that do not name an option. Report counts per option, the winner, and any tie. Use the tie rule
we posted before counting.
```

## Covers

```
Make 3 covers for Part [N]: 1080x1920 plus 1080x1350 crops, staged in the episode's 3D scenes
(add a cover mode with window.drawCover), near-black, one light, the threat close to the camera,
1-3 cracked glitch words, a PART [N] tag, everything inside the safe zones. Show them side by
side and mark your pick.
```

## Titles and captions

```
For Part [N]: 5 titles (3-6 words, under 40 characters, creepy and curious, no vote number),
3 hook captions (one creepy line each) and 5-8 hashtags. Mark your best pick. Update posting.md.
```
