# App map

## Stack (found in code)

| area | what | where |
|---|---|---|
| auth | Password hashing | app.py:9 |
| auth | Sessions | app.py:68 |
| cache | Cache headers / cache lib | app.py:96 |
| database | SQLite | app.py:5 |
| framework | Flask | app.py:8 |
| language | Python | app.py |
| logging | Logging | app.py:21 |
| security | CSRF protection | app.py:65 |
| security | Security headers lib | app.py:87 |
| api | NOT FOUND in code | - |
| jobs | NOT FOUND in code | - |
| monitoring | NOT FOUND in code | - |

## Project hygiene

| item | where |
|---|---|
| Migrations | NOT FOUND |
| Tests | tests |
| CI (GitHub Actions / GitLab) | NOT FOUND |
| Dockerfile | NOT FOUND |
| Dependency lock file | NOT FOUND |
| .gitignore | .gitignore |
| .env file present | NOT FOUND |
| Backup script | NOT FOUND |
| Privacy / cookie page | NOT FOUND |
| README | NOT FOUND |

## Routes and API endpoints

| methods | path | file:line | login | owner check | lead |
|---|---|---|---|---|---|
| GET | `/` | app.py:104 | no login check seen | no |  |
| GET,POST | `/login` | app.py:109 | login check seen | no |  |
| POST | `/logout` | app.py:136 | no login check seen | no |  |
| GET,POST | `/notes` | app.py:142 | login check seen | yes |  |
| GET | `/notes/export` | app.py:161 | login check seen | yes |  |
| GET | `/notes/<int:note_id>` | app.py:171 | login check seen | yes |  |

## Pages: links, buttons, forms, fields

| file:line | kind | label | target |
|---|---|---|---|
| templates/note.html:5 | link | Back | `/notes` |
| templates/base.html:11 | link | Home | `/` |
| templates/base.html:12 | link | My notes | `/notes` |
| templates/base.html:14 | form |  | `POST /logout` |
| templates/base.html:15 | field | {{ csrf_token() }} | `name=csrf_token type=hidden` |
| templates/base.html:16 | button | Log out ({{ session.username }}) | `type=submit` |
| templates/base.html:18 | link | Log in | `/login` |
| templates/login.html:5 | form |  | `POST /login` |
| templates/login.html:6 | field | {{ csrf_token() }} | `name=csrf_token type=hidden` |
| templates/login.html:8 | field | username | `name=username type=input` |
| templates/login.html:10 | field | password | `name=password type=password` |
| templates/login.html:11 | button | Log in | `type=submit` |
| templates/notes.html:5 | form |  | `GET /notes` |
| templates/notes.html:7 | field | {{ q }} | `name=q type=input` |
| templates/notes.html:8 | button | Search | `type=submit` |
| templates/notes.html:14 | link | {{ n.title }} | `/notes/{{ n.id }}` |
| templates/notes.html:18 | link | Export notes | `/notes/export` |
| templates/notes.html:21 | form |  | `POST /notes` |
| templates/notes.html:22 | field | {{ csrf_token() }} | `name=csrf_token type=hidden` |
| templates/notes.html:24 | field | title | `name=title type=input` |
| templates/notes.html:26 | field | body | `name=body type=textarea` |
| templates/notes.html:27 | button | Save note | `type=submit` |
| templates/home.html:5 | link | Get started | `/login` |

## Links with no matching route (possible dead links)

- none found

## Access-control leads (confirm with access_check.py)

- none found
