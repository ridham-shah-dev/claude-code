# App map

## Stack (found in code)

| area | what | where |
|---|---|---|
| auth | Sessions | app.py:64 |
| database | SQLite | app.py:7 |
| framework | Flask | app.py:9 |
| language | Python | app.py |
| api | NOT FOUND in code | - |
| cache | NOT FOUND in code | - |
| jobs | NOT FOUND in code | - |
| logging | NOT FOUND in code | - |
| monitoring | NOT FOUND in code | - |
| security | NOT FOUND in code | - |

## Project hygiene

| item | where |
|---|---|
| Migrations | NOT FOUND |
| Tests | tests |
| CI (GitHub Actions / GitLab) | NOT FOUND |
| Dockerfile | NOT FOUND |
| Dependency lock file | NOT FOUND |
| .gitignore | NOT FOUND |
| .env file present | NOT FOUND |
| Backup script | NOT FOUND |
| Privacy / cookie page | NOT FOUND |
| README | NOT FOUND |

## Routes and API endpoints

| methods | path | file:line | login | owner check | lead |
|---|---|---|---|---|---|
| GET | `/` | app.py:50 | no login check seen | no |  |
| GET,POST | `/login` | app.py:55 | login check seen | no |  |
| GET | `/logout` | app.py:71 | no login check seen | no |  |
| GET,POST | `/notes` | app.py:77 | login check seen | yes |  |
| GET | `/notes/<int:note_id>` | app.py:96 | login check seen | no | ACCESS: takes an id but no owner/role check seen (can user A open user B's item?) |

## Pages: links, buttons, forms, fields

| file:line | kind | label | target |
|---|---|---|---|
| templates/note.html:5 | link | Back | `/notes` |
| templates/base.html:16 | link | Home | `/` |
| templates/base.html:17 | link | My notes | `/notes` |
| templates/base.html:18 | link | Pricing | `/pricing` |
| templates/base.html:19 | link | Log out ({{ session.username }}) | `/logout` |
| templates/base.html:19 | link | Log in | `/login` |
| templates/login.html:5 | form |  | `POST /login` |
| templates/login.html:6 | field | Username | `name=username type=input` |
| templates/login.html:7 | field | Password | `name=password type=password` |
| templates/login.html:8 | button | Log in | `type=submit` |
| templates/notes.html:5 | form |  | `GET /notes` |
| templates/notes.html:6 | field | {{ q }} | `name=q type=input` |
| templates/notes.html:7 | button | Search | `type=submit` |
| templates/notes.html:13 | link | {{ n.title }} | `/notes/{{ n.id }}` |
| templates/notes.html:17 | button | Export notes | `type=button id=export-btn` |
| templates/notes.html:20 | form |  | `POST /notes` |
| templates/notes.html:21 | field | Title | `name=title type=input` |
| templates/notes.html:22 | field | Write here | `name=body type=textarea` |
| templates/notes.html:23 | button | Save | `type=submit` |
| templates/notes.html:24 | button | Save note | `type=submit` |
| templates/home.html:5 | link | Get started | `/login` |

## Links with no matching route (possible dead links)

- templates/base.html:18 -> `/pricing` (Pricing)

## Access-control leads (confirm with access_check.py)

- app.py:96 `/notes/<int:note_id>` - ACCESS: takes an id but no owner/role check seen (can user A open user B's item?)
