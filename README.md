<p align="center">
  <img src="assets/banner.png" alt="Install a skill. Ship the work." width="100%">
</p>

<p align="center">
  <b>Six ready-made skills for Claude Code, with one installer for PowerShell and sh.</b>
</p>

<p align="center">
  <a href="#what-is-in-the-pack">The skills</a> ·
  <a href="#install">Install</a> ·
  <a href="#use">Use</a> ·
  <a href="#what-it-looks-like">Examples</a> ·
  <a href="#proof">Proof</a> ·
  <a href="#limits">Limits</a> ·
  <a href="#licenses-and-credit">Licenses</a>
</p>

---

Each skill is a folder with a `SKILL.md` that Claude Code reads when you ask for that kind
of work. `install.ps1` and `install.sh` copy the ones you pick into `~/.claude/skills`.
Every skill keeps its own README, license and examples inside `skills/`.

## What is in the pack

| skill | what it does | needs |
|---|---|---|
| [`app-audit`](skills/app-audit/) | Audits an app you own. Maps it, clicks every button on desktop and phone size, checks security, fixes the worst problems and re-tests each fix. | Python 3, optional Playwright |
| [`10k-websites`](skills/10k-websites/) | Builds a scroll-driven website around one generated hero video, then deploys it. | ffmpeg, Node.js, a Higgsfield account, hosting |
| [`premium-3d-spec-ad`](skills/premium-3d-spec-ad/) | Takes a product name and builds a researched, voiced 3D spec ad. | ffmpeg, Playwright, Python libraries, optional ElevenLabs key |
| [`vote-loop-3d`](skills/3d-vote-loop-series-skill/) | Vertical 3D story episodes (9:16, about a minute) that end on a viewer vote. | Node.js, ffmpeg, Python, Playwright |
| [`vote-loop-2d`](skills/2d-vote-loop-series-skill/) | The same vote-loop episodes, drawn in 2D on a canvas. | Python, ffmpeg, Playwright |
| [`3d-animator`](skills/3d-animator/) | Code-only 3D films with camera moves, motion blur and timed sound. | Node.js 20+, ffmpeg |

`vote-loop-3d` and `vote-loop-2d` both install as `vote-loop-series`, so install one at a time.

## Install

You need [Claude Code](https://claude.com/claude-code) and Git.

**Windows (PowerShell)**

```powershell
git clone https://github.com/ridham-shah-dev/claude-code.git
cd claude-code
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

That lists the skills. Then install one, or all:

```powershell
powershell -ExecutionPolicy Bypass -File .\install.ps1 app-audit
powershell -ExecutionPolicy Bypass -File .\install.ps1 all
```

**macOS / Linux**

```bash
git clone https://github.com/ridham-shah-dev/claude-code.git
cd claude-code
sh install.sh
sh install.sh app-audit
sh install.sh all
```

`all` installs every skill except `vote-loop-2d`. To put a skill in one project only, add
`-Project` (Windows) or `--project` (macOS/Linux) before the name.

Restart Claude Code after installing so it picks up the new skills.

**No git?** Download the ZIP from the green **Code** button, unzip it, and run the same
commands inside the unzipped folder.

## Use

Open your project in Claude Code and ask for the work:

```
/app-audit
/premium-3d-spec-ad make of <product name>
Use the 3d-animator skill. Make me a 20 second film of <your idea>.
Use the vote-loop-series skill. Make Episode 1 of <your idea>.
Build me a cinematic one-page site for <your business>.
```

Read the README inside each skill folder first. The video and website skills use outside
tools, accounts and credits, and each README says which.

## What it looks like

These images come from real runs of the installer and the tests in this repo.
They are built by [assets/src/](assets/src/).

### List, install, test

![Installer output and test results](assets/example-install.png)

### The six skills

![The six skills with their licenses](assets/example-skills.png)

## Proof

`tests/test_repo.py` checks that:

- all six skills in [`skills.txt`](skills.txt) exist and have a `SKILL.md` with a name and a description,
- each skill's name matches the folder it installs to,
- every image and link in this README points to a file that exists,
- `install.sh all` and `install.ps1 all` put every skill in a clean home folder,
- an unknown skill name makes the installer fail.

```bash
python -m unittest discover -s tests -v
```

It uses only the Python standard library. The tests that need `sh` or PowerShell skip
themselves when that shell is missing. `app-audit` also has its own proof in
[its README](skills/app-audit/README.md#proof).

## What is inside

```
install.ps1, install.sh   install one skill, several, or all
skills.txt                the list both installers read: name, folder, install name
skills/
  app-audit/                     MIT
  10k-websites/                  no license file
  premium-3d-spec-ad/            MIT
  3d-vote-loop-series-skill/     MIT, with a third-party notice
  2d-vote-loop-series-skill/     CC BY-NC 4.0
  3d-animator/                   no license file
tests/test_repo.py        checks the pack and both installers
assets/                   logo, banner, social preview, example images (+ src/ to rebuild them)
```

## Limits

- The tests prove that every skill is complete and installs. They do **not** run the video
  and website skills end to end. Those need outside tools, accounts and often credits.
- The installers were run on Windows (PowerShell 5.1 and `sh` from Git for Windows).
  macOS and Linux were not tried.
- `10k-websites` and `3d-animator` come with no license file. See below.
- This repo is about 66 MB because the skills ship their example videos.

## Contributing

To add a skill, put its folder under `skills/`, add one line to `skills.txt`, and mention it
in this README. Run `python -m unittest discover -s tests` before you open a pull request.

To rebuild the images:

```bash
python assets/src/capture.py
python assets/src/build_examples.py
python assets/src/render.py
```

This needs `pip install playwright` and `python -m playwright install chromium`.

## Licenses and credit

The files outside `skills/` (installers, tests, README, images and their sources) are
[MIT](LICENSE) © 2026 Ridham Shah. Each skill keeps the terms it came with:

| skill | terms |
|---|---|
| `app-audit` | MIT, © 2026 Ridham Shah |
| `premium-3d-spec-ad` | MIT. The license file still has the placeholder name `YOUR_NAME` |
| `vote-loop-3d` | MIT, with [NOTICE.md](skills/3d-vote-loop-series-skill/NOTICE.md): its `rules.md` is condensed from *The Vote Loop Playbook* by Arc Lab (CC BY-NC 4.0, non-commercial only) |
| `vote-loop-2d` | [CC BY-NC 4.0](skills/2d-vote-loop-series-skill/LICENSE), non-commercial only |
| `10k-websites` | No license file. Its text links to partner pages on `meticsmedia.com`. Check with the original author before you reuse it |
| `3d-animator` | No license file and no author named in its files |

Fonts in the images: Space Grotesk and IBM Plex Mono, both under the SIL Open Font License.
