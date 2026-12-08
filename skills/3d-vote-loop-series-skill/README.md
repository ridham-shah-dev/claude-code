<p align="center"><img src="assets/banner.png" alt="3D Vote Loop Series Skill" width="100%"></p>

<p align="center">
  <img src="assets/logo.png" width="72" alt="logo"><br>
  <b>A Claude Code skill for vertical 3D story shorts that your audience votes on.</b><br>
  Every frame is drawn in code with three.js, rendered headless, mixed with sound built in code. No AI video, no stock footage.
</p>

---

## What it makes

You give Claude one idea. The skill writes the series bible, the script and the voice script, builds the 3D scenes, renders a 9:16 episode of 50-60 seconds, mixes an intense sound bed under your voice-over, checks every frame, and writes the posting pack. Each part ends on a vote; the next part opens with "MOST OF YOU SAID: ..." and plays the losing choice as a short dead end before the real winner.

<p align="center"><img src="assets/demo.gif" width="270" alt="demo: FLOOR ZERO Part 1"></p>

<p align="center"><i>FLOOR ZERO Part 1, the reference episode made with this skill (57.9 s). Full video: <a href="skill/vote-loop-series/references/reference-episode/floor_zero_part1_final.mp4">floor_zero_part1_final.mp4</a></i></p>

## How an episode looks, beat by beat

![how it looks](assets/how-it-looks.jpg)

| Time | Beat | What the skill builds |
|---|---|---|
| 0-2 s | Hook | loud bass hit + riser on the first line, no fade-in, no title card |
| 2-10 s | Setup | one fact per shot: the time, alone, phone dying, no way out |
| 10-17 s | Trigger | the hero does the thing that starts the story |
| 17-25 s | Rules | a found note with red rule tags; the torn part is the mystery |
| 25-32 s | Wrong place + clue | a new colour grade and a hidden clue on screen for 1 second |
| 32-36 s | Spectacle | near-silence, every light dies row by row, bass drop |
| 36-46 s | Threat + countdown | the eyes get closer at every blink, the door timer ticks |
| 46-55 s | Vote | music stops, numbered pills pinned to objects, ends on the question |

## Covers it makes

![covers](examples/floor-zero-part1/covers/covers_side_by_side.jpg)

1080x1920 plus 1080x1350 crops, staged in the same 3D scenes, text inside the safe zones.

## Install

Requirements: [Claude Code](https://claude.com/claude-code), Node.js, Python 3, ffmpeg, Playwright Chromium.

```bash
git clone https://github.com/<you>/3d-vote-loop-series-skill.git
cd 3d-vote-loop-series-skill
bash install.sh
```

`install.sh` copies `skill/vote-loop-series` to `~/.claude/skills/vote-loop-series`, runs `npm install` (three.js 0.160.0), installs Playwright's Chromium and fetches the Anton caption font. Do it by hand if you prefer:

```bash
mkdir -p ~/.claude/skills && cp -r skill/vote-loop-series ~/.claude/skills/
npm install
pip install playwright && python3 -m playwright install chromium
bash get_fonts.sh
```

## Use it

Open Claude Code in an empty project folder (the one with `node_modules`) and paste:

```
Use the vote-loop-series skill. Follow the LOCKED winning formula. Look: premium3d.
Series: [NAME]. Idea: [ONE LINE]. Start at Step 0 and make the bible.
Then write Part 1 on the 55 s timings and STOP 1: show me the second-by-second table
and the voice script as ONE flowing paragraph ready to paste into ElevenLabs.
```

The skill works in stops so you stay in control:

| Stop | You get | You do |
|---|---|---|
| STOP 0 | the series bible (private) | approve it |
| STOP 1 | second-by-second table + the voice script as one paragraph | record it in ElevenLabs (Adam Stone, v4, stability 30%, speed 1.0) and send the mp3 |
| STOP 2 | one preview frame per 3D scene | approve the look |
| STOP 3 | `final.mp4` (50-60 s, -14 LUFS) + `posting.md` + covers | watch it with headphones, then post |

More copy-paste prompts (Part 2+, counting votes, covers): [docs/PROMPTS.md](docs/PROMPTS.md). The whole method: [docs/GUIDE.md](docs/GUIDE.md).

## What is inside

```
3d-vote-loop-series-skill/
  skill/vote-loop-series/          the skill (copy to ~/.claude/skills/)
    SKILL.md                       workflow, stops, the locked winning formula, tools
    references/                    winning-formula.md, branching-structure.md, premium-3d-look.md, rules.md
      reference-episode/           the approved example video + 4 frames
      style-board/                 lighting, grade, camera and UI reference frames (all rendered with this skill)
    scenes/scenes.html             3D scene library: street, room, lobby, roof
    templates/                     episode3d.html (3D), episode.html (2D stick look), bible, posting, worksheet
    scripts/                       render3d, preview3d, rerender_frames, ui_diff, process_voice,
                                   make_bed_intense, lint_script, check_frames, check_safe_zones, render_covers
  examples/floor-zero-part1/       a complete episode: page, data, builder, voice script, posting pack, covers
  docs/GUIDE.md, docs/PROMPTS.md   the method and the prompts
  assets/                          logo, banner (source in assets/src), demo gif, beat strip
```

## The winning formula (locked)

- 50-60 s, target 55 s. Hook at 0.0 s with a bass hit and a riser.
- No boring parts: a new shot every 1-2 s, every second moves the story.
- The voice script is ONE flowing paragraph (about 150 words), laid as ONE continuous track from 0 s. The shots follow the voice.
- Intense sound built in code: rising drone, a hit on every cut, booms on key lines, near-silence then a bass drop at the spectacle, a heartbeat into the vote, the music stops at the vote. Bed ducked about -8 dB. -14 LUFS, true peak -1 dB.
- Spectacle at about 60%. The episode ends on the vote question.

`scripts/lint_script.py` fails an episode outside 50-60 s, a voice script with blank lines or too many full stops, and any voice gap over 0.8 s.

## Rules the skill keeps

Original characters and worlds only. No gore: fear comes from darkness, eyes, silence and wrongness. Never say how many parts a series has. The bible is private. The part that continues is always the real winner of the vote.

## Credits and licences

- Code and docs: MIT, see [LICENSE](LICENSE).
- `skill/vote-loop-series/references/rules.md` is condensed from *The Vote Loop Playbook* by Arc Lab, CC BY-NC 4.0. See [NOTICE.md](NOTICE.md).
- three.js (MIT) is installed from npm. The Anton font (SIL OFL 1.1) is downloaded by `get_fonts.sh`; it is not stored in this repo.
- The example voice-over was generated with ElevenLabs (voice: Adam). Check ElevenLabs' terms for your own plan before monetising.
