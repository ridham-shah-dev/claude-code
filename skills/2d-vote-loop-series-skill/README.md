<p align="center">
  <img src="assets/banner.png" alt="2D Vote Loop Series Skill" width="100%">
</p>

<p align="center">
  <img src="assets/logo.png" alt="logo" width="96"><br>
  <b>2D Vote Loop Series Skill</b><br>
  A Claude Code skill that turns one idea into vertical story episodes (9:16) that end on a viewer vote.<br>
  Every frame is drawn in code and rendered with ffmpeg. No AI video, no stock footage.
</p>

<p align="center">
  <img alt="Claude Code skill" src="https://img.shields.io/badge/Claude%20Code-skill-d97757">
  <img alt="Look" src="https://img.shields.io/badge/look-2D%20canvas%20%7C%203D%20three.js-2e7dff">
  <img alt="Output" src="https://img.shields.io/badge/output-1080x1920%20mp4-f0a020">
  <img alt="License" src="https://img.shields.io/badge/license-CC%20BY--NC%204.0-e03030">
</p>

---

## What it makes

You give Claude one line of story. The skill writes a private series bible, a script that passes a linter, a vote with three physical options, the episode drawn on an HTML canvas, the sound, the final `mp4`, and a posting pack (title, caption, pinned comments, covers). When the votes come in, it writes the next episode from the winner.

```
Hook -> Story -> Cliffhanger -> Vote (2-3 options) -> "MOST OF YOU SAID ..." opens the next part
```

## Examples

Both 2D examples below are original series made with this skill. Their bibles and vote worksheets are left out on purpose: they hold the answers.

### THE LANTERN FLOOR · Part 1 (2D)
*You wake in a dark hall with 99 strangers. Reach the last door before your lantern burns out.*

<p align="center">
  <img src="assets/examples/the-lantern-floor.gif" alt="The Lantern Floor preview" width="240">
</p>

![The Lantern Floor frames](assets/examples/the-lantern-floor-frames.jpg)

Hook with the companion looking into the lens · wide shot of 100 doors · the hidden clue at 0:14 · the spectacle (a flame dies, every Lamplighter turns) · the vote.
Files: [`examples/the-lantern-floor/ep01`](examples/the-lantern-floor/ep01) · video: [`final.mp4`](examples/the-lantern-floor/ep01/final.mp4)

### SEALED · Part 1 (2D stick figure)
*At 3 AM your phone screams an EXTREME THREAT alert. Stay inside. Never answer the door.*

<p align="center">
  <img src="assets/examples/sealed.gif" alt="SEALED preview" width="240">
</p>

![SEALED frames](assets/examples/sealed-frames.jpg)

Files: [`examples/sealed/ep01`](examples/sealed/ep01) (with three covers) · video: [`final.mp4`](examples/sealed/ep01/final.mp4)

### Bonus: FLOOR ZERO · Part 1 (premium 3D look)
The same skill can draw with three.js instead of a 2D canvas: fog, wet floors, bloom. This is the approved reference episode the current rules are built on (57.9 s).

![FLOOR ZERO frames](assets/examples/floor-zero-3d-frames.jpg)

Video: [`skills/vote-loop-series/references/reference-episode/floor_zero_part1_final.mp4`](skills/vote-loop-series/references/reference-episode/floor_zero_part1_final.mp4)

> The two 2D examples were made with earlier versions of the rules (36.5 s and 68.9 s, voice in separate lines). The current skill aims for 50-60 s with one continuous voice take, like FLOOR ZERO.

## How it works

```mermaid
flowchart LR
  A[One-line idea] --> B[Series bible<br><i>private</i>]
  B --> C[Script + vote<br>lint_script.py]
  C --> D[Voice take<br>process_voice.py]
  D --> E[Draw the episode<br>episode.html]
  E --> F[Render<br>render.py + ffmpeg]
  F --> G[check_frames.py]
  G --> H[final.mp4 +<br>posting pack]
  H --> I[Viewers vote]
  I -->|MOST OF YOU SAID| C
```

1. **Bible** (once per series): world laws, cast, mysteries and the episode where each pays off, clues. Never posted.
2. **Script**: beats on fixed timings, a ticking number, one spectacle at about 60%, one hidden clue, a vote with 2-3 physical options. `lint_script.py` checks the rules.
3. **Vote worksheet**: how the next episode opens for *every* option. If one can't be written, the vote isn't real.
4. **Voice**: one ElevenLabs take, laid as one continuous track; captions and cuts sit on its words.
5. **Draw and render**: `episode.html` draws each frame from `t` only, `render.py` grabs the frames with headless Chromium and encodes with ffmpeg. `check_frames.py` finds black, frozen or glitched frames.
6. **Posting pack**: title, caption with the question in words, the vote pin, the clue pin, a newcomer pin, three covers, a Story week plan.

## Install

### Option 1: as a Claude Code plugin
```bash
/plugin marketplace add YOUR-GITHUB-USERNAME/2d-vote-loop-series-skill
/plugin install vote-loop-series@2d-vote-loop-series-skill
```

### Option 2: copy the skill
```bash
git clone https://github.com/YOUR-GITHUB-USERNAME/2d-vote-loop-series-skill.git
cd 2d-vote-loop-series-skill
./install.sh --deps
```
`install.sh` copies `skills/vote-loop-series` to `~/.claude/skills/` (it backs up any older copy first). `--deps` also installs the Python tools. Restart Claude Code afterwards.

### Requirements
| Need | For |
|---|---|
| Python 3.10+ | all scripts |
| `ffmpeg` | rendering and audio |
| `pip install playwright numpy pillow` and `python3 -m playwright install chromium` | drawing frames, sound bed, frame check |
| An ElevenLabs voice take | narration (the skill tells you exactly what to paste) |
| `faster-whisper` (optional) | word timings for captions and cuts |
| `npm install three@0.160.0` (3D look only) | the premium 3D look |

## Use it

Open Claude Code in an empty folder and say:

```
Use the vote-loop-series skill. Make Episode 1 of THE LANTERN FLOOR.
I wake in a dark hall with 99 strangers. A lantern hangs over each door.
Look: stick (2D).
```

Then, after posting and collecting votes:

```
Votes are in for Part 1: 1 = 412, 2 = 388, 3 = 251. Make Part 2.
```

The skill stops for your OK at the bible, the script, the preview frames (3D look) and the final video. If you want it to run straight through, just tell it.

## The rules, short

- **Hook at 0.0 s.** No title card, no fade-in. The first line is mid-action.
- **Something happens every 1-2 s.** The camera never stands still.
- **One spectacle at about 60%**, then silence.
- **A ticking number** all the way (a lantern %, a clock, steps left).
- **One hidden clue**, about 1 second, never mentioned in the voice.
- **The vote:** 2-3 physical verbs about what's in the last frame, each pulling a different instinct (protection, escape, curiosity). Never a do-nothing option.
- **Original characters only.** No known characters, art, music or logos. No gore.
- **Never** bait wording ("Comment 1 to unlock"), never confirm a theory, never post the bible.

Full rules: [`skills/vote-loop-series/references/`](skills/vote-loop-series/references).

## Repo layout

```
.claude-plugin/              plugin + marketplace manifests
skills/vote-loop-series/
  SKILL.md                   the skill Claude reads
  references/                rules, winning formula, timings, 3D look, reference episode
  templates/                 bible, episode.json, episode.html (2D), episode3d.html (3D), posting pack
  scripts/                   lint, voice, sound bed, render (2D/3D), frame check
  scenes/                    3D scene library
examples/
  the-lantern-floor/ep01/    2D episode: script, drawing, sound, posting pack, final.mp4
  sealed/ep01/               2D stick episode: script, drawing, voice lines, covers, final.mp4
assets/                      banner, logo, example previews (assets/src rebuilds the banner and logo)
install.sh                   copies the skill to ~/.claude/skills
```

## Credits and licence

- The story rules are condensed from **The Vote Loop Playbook** by Arc Lab ([arclabstudios.com](https://arclabstudios.com)), CC BY-NC 4.0.
- Caption font: **Anton**, SIL Open Font License 1.1.
- This repository: **CC BY-NC 4.0**. Free to use and adapt for non-commercial work with credit. See [`LICENSE`](LICENSE).
