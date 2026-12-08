# Example output

Real output of the skill's scripts on the NoteBox sample app. Nothing here was
written by hand. Make it again with `python assets/src/capture.py`.

| file | what it is | before (`sample-app`) | after (`sample-app-fixed`) |
|---|---|---|---|
| `MAP.md` | stack, routes, forms, buttons, links, access leads | [before](before/MAP.md) | [after](after/MAP.md) |
| `UI_TABLE.md` | click test at 1440px and 390px | [before](before/UI_TABLE.md) | [after](after/UI_TABLE.md) |
| `code_scan.md` | risky code + secrets | [before](before/code_scan.md) | [after](after/code_scan.md) |
| `access_check.md` | can bob open alice's note? | [before](before/access_check.md) | [after](after/access_check.md) |
| `probe_POST_login.md` | SQL injection test on login | [before](before/probe_POST_login.md) | [after](after/probe_POST_login.md) |
| `probe_GET_notes.md` | reflected XSS test on search | [before](before/probe_GET_notes.md) | [after](after/probe_GET_notes.md) |
| `probe_POST_notes.md` | stored XSS test on new note | [before](before/probe_POST_notes.md) | [after](after/probe_POST_notes.md) |
| `http_checks.md` | headers, cookies, CORS, error leaks, lockout | [before](before/http_checks.md) | [after](after/http_checks.md) |

The finished report that Claude writes from these files:
[sample-app-fixed/AUDIT.md](../sample-app-fixed/AUDIT.md).

The local port (`127.0.0.1:5101` / `5102`) in some files is just where the sample app ran.
