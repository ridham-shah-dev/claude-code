<p align="center">
  <img src="assets/banner.png" alt="app-audit. Find the bug. Prove the fix." width="100%">
</p>

<p align="center">
  <b>Find the bugs in your own app, fix them, and re-test every fix.</b>
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#use">Use</a> ·
  <a href="#what-it-looks-like">Examples</a> ·
  <a href="#proof">Proof</a> ·
  <a href="#limits">Limits</a>
</p>

---

`app-audit` is a skill for Claude Code. Type `/app-audit` in your project. It maps
your app, clicks every button on desktop and phone size, checks the backend and
security against an OWASP-based list, writes `AUDIT.md`, fixes the critical and high
problems, and tests each fix again.

Anything it could not test goes in a **NOT VERIFIED** list.

**Defensive use only.** Run it on code you own. The scripts that send requests refuse
any host that is not on your machine unless you add `--i-own-this`.

## What it does

| step | what happens | tool |
|---|---|---|
| 1. Map | every page, route, API endpoint, button, form and link | `map_app.py` |
| 2. Click | real browser at **1440px** and **390px**: dead buttons, duplicate buttons, dead links, broken forms, console errors, sideways scroll | `click_audit.py` |
| 3. Check | backend and security checklist (OWASP Top 10:2025, ASVS 5.0, cheat sheets) | `scan_code.py`, `check_http.py`, `access_check.py`, `probe_inputs.py` |
| 4. Learn | notes what the checklist missed for *your* app and adds it for next time | `checklist.md`, section Z |
| 5. Report | `AUDIT.md`: severity, file and line, fix, fixed yes or no | `report-template.md` |
| 6. Fix and prove | fixes critical and high, runs your tests, runs the check that found each bug again | |

<details>
<summary><b>Everything on the checklist</b> (44 checks, plus the ones your audits add)</summary>

**Backend:** language and framework · API layer (REST/GraphQL) · database · indexes ·
migrations · authentication · authorization · encryption in transit · encryption at rest ·
SQL injection · XSS · CSRF · caching · CDN · background jobs · logging and monitoring ·
backups and recovery

**Security:** input validation · rate limiting and login lockout · security headers (CSP, HSTS) ·
session and cookie safety · broken access control (can user A read user B's data?) · CORS ·
file uploads · secrets in code and git history · vulnerable dependencies · error messages that
leak details · admin audit log · open redirect and SSRF · command injection and path traversal ·
misconfiguration · data exposure in API answers · business logic abuse

**Privacy (GDPR basics):** privacy policy · cookie consent · data minimisation · user rights · personal data in logs

**Quality:** accessibility (WCAG 2.2) · page speed · test coverage · CI on every push · UI at both sizes · project hygiene

How to test each one: [checklist.md](.claude/skills/app-audit/checklist.md)
</details>

## Install

You need [Claude Code](https://claude.com/claude-code) and Python 3.

**Windows (PowerShell)**

```powershell
git clone https://github.com/ridham-shah-dev/claude-code.git
cd claude-code\skills\app-audit
powershell -ExecutionPolicy Bypass -File .\install.ps1
```

**macOS / Linux**

```bash
git clone https://github.com/ridham-shah-dev/claude-code.git
cd claude-code/skills/app-audit
sh install.sh
```

This copies the skill to `~/.claude/skills/app-audit`, so it works in every project.

To install it for one project only, run the script from that project's folder and add
`-Project` (Windows) or `--project` (macOS/Linux).

**No git?** Download the ZIP from the green **Code** button, unzip it, and copy
`app-audit/.claude/skills/app-audit` into `~/.claude/skills/`
(on Windows: `C:\Users\<you>\.claude\skills\`). The `.claude` folder is hidden, so turn
on "Hidden items" in File Explorer.

**For the click test** (step 2), also install a browser for Python once:

```bash
pip install playwright
python -m playwright install chromium
```

Without it the rest of the audit still runs. Step 2 is then done by hand and listed as NOT VERIFIED.

## Use

1. Open **your** project in Claude Code.
2. Use a development database with test users. The click test really clicks and submits forms.
3. Type:

```
/app-audit
```

Or just say "audit my app". It asks for anything it cannot find on its own, such as
test users, how backups work and where the app is hosted.

You get `AUDIT.md` in your project and the raw script output in `audit-out/`.

## What it looks like

These images are made from real output of the sample app in this repo. The reports are
in [examples/](examples/) and the image sources in [assets/src/](assets/src/).

### Click test, desktop and phone

![Click test table with phone screenshots before and after the fix](assets/example-ui-test.png)

### Security bugs, before and after

![SQL injection, XSS and access control bugs before and after the fix](assets/example-security.png)

### Report and proof

![AUDIT.md findings table and the output of prove.py](assets/example-report.png)

Full report: [sample-app-fixed/AUDIT.md](sample-app-fixed/AUDIT.md) · All raw output: [examples/](examples/)

## Proof

`sample-app/` is a small Flask notes app with **six planted bugs**. `tests/prove.py`
starts it, runs the scripts and checks that each bug is found. Then it does the same
on the fixed copy and checks that each bug is gone.

| planted bug | where | found by |
|---|---|---|
| dead button ("Export notes") | `templates/notes.html:17` | click test, both screen sizes |
| duplicate button ("Save" and "Save note") | `templates/notes.html:23-24` | click test, both screen sizes |
| SQL injection (login) | `app.py:61` | code scan, then confirmed live |
| XSS (search and note body) | `templates/notes.html:9`, `note.html:4` | code scan, then confirmed live |
| missing access check (bob reads alice's note) | `app.py:100` | map lead, then confirmed live |
| secrets in code | `app.py:12-13` | code scan |

Run it yourself from the `app-audit` folder:

```bash
pip install -r sample-app-fixed/requirements.txt playwright
python -m playwright install chromium
python tests/prove.py
python tests/prove.py sample-app-fixed --expect fixed
```

Both runs should end with `RESULT: PASS`.

The full audit of the sample app listed **18 findings**, 12 more than were planted:
no CSRF protection, plain text passwords, debug mode on, no login lockout, missing
headers, a dead link and others. 15 were fixed and 3 are still open. The fixed app
has 12 unit tests.

<details>
<summary>What testing it changed in the skill</summary>

- The SQL scan missed f-strings with quotes inside. Fixed the pattern.
- The secret scan flagged `password = '{password}'` as a secret. Fixed.
- The stored XSS probe only looked at the answer page. Now it opens the new item too.
- The XSS probe called a plain text download XSS. Now only HTML pages count.
- The click test called a file download a broken page. Now it says the link gives a file.
</details>

## What is inside

```
.claude/skills/app-audit/      the skill (this is what gets installed)
  SKILL.md                       the steps it follows
  checklist.md                   every check, how to test it, OWASP source
  report-template.md             shape of AUDIT.md
  scripts/
    map_app.py                   routes, forms, buttons and links from the code
    click_audit.py               real browser click test, desktop and phone
    scan_code.py                 risky code patterns, secrets in code and git history
    check_http.py                headers, cookies, CORS, error leaks, login lockout
    access_check.py              can user B open user A's data?
    probe_inputs.py              confirms SQL injection and XSS on one form
sample-app/                    Flask app with planted bugs (never deploy it)
sample-app-fixed/              the same app after the audit, with AUDIT.md and tests
examples/                      real script output, before and after
assets/                        banner, logo, social preview, example images, sources
tests/prove.py                 proof that every planted bug is found
install.sh, install.ps1        one step install
```

Every script also works alone. Run any of them with `--help`.

## Limits

- The scripts give **leads and proof**. The code still has to be read. A clean scan does not mean a safe app.
- Route detection knows Flask, FastAPI, Express, Django, Laravel, Next.js and plain PHP or HTML.
  It is only **proven** on the Flask sample app in this repo.
- The automatic "can user B read user A's data" test uses GET. Edit and delete are checked by hand.
- HTTPS, HSTS, backups, hosting and monitoring cannot be tested on localhost.
  They stay in NOT VERIFIED until you check the real server.
- This is not a penetration test, and not legal advice for GDPR.

## Contributing

Found a check the list is missing? Add a line to section Z of
[checklist.md](.claude/skills/app-audit/checklist.md) with the source, and open a pull request.
If you change a script, run `python tests/prove.py` first. It must still say `RESULT: PASS`.

To rebuild the logo, banner and social preview:

```bash
python assets/src/render.py banner.html social.html logo.html
```

## Sources

[OWASP Top 10:2025](https://owasp.org/Top10/2025/) ·
[OWASP ASVS 5.0](https://github.com/OWASP/ASVS) ·
[OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) ·
[WCAG 2.2](https://www.w3.org/TR/WCAG22/)

Fonts in the images: Archivo Black, Space Grotesk and IBM Plex Mono, all under the
SIL Open Font License.

## License

[MIT](LICENSE) © 2026 Ridham Shah
