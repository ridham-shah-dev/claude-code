# UI click test

Base: http://127.0.0.1:5102 - 26 checks in 14s

| viewport | screen | element | expected | result | status | fixed? |
|---|---|---|---|---|---|---|
| desktop-1440 | / (and other pages) | button "Log out (alice)" | works | skipped by --skip (test by hand) | NOT VERIFIED | - |
| desktop-1440 | / | link "Get started" -> /login | opens a page | HTTP 200 | ok | - |
| desktop-1440 | / (and other pages) | link "Home" -> / | opens a page | HTTP 200 | ok | - |
| desktop-1440 | / (and other pages) | link "My notes" -> /notes | opens a page | HTTP 200 | ok | - |
| desktop-1440 | /login | login form | test user can log in | logged in | ok | - |
| desktop-1440 | /login | button "Log in" | submits the form (POST /login) | goes to /login; sends POST /login | ok | - |
| desktop-1440 | /notes | link "Alice shopping" -> /notes/1 | opens a page | HTTP 200 | ok | - |
| desktop-1440 | /notes (and other pages) | link "Export notes" -> /notes/export | gives a file | HTTP 200 (file download) | ok | - |
| desktop-1440 | /notes (and other pages) | button "Search" | submits the form (GET /notes) | goes to /notes?q=audit+test; sends GET /notes?q=audit+test | ok | - |
| desktop-1440 | /notes (and other pages) | button "Save note" | submits the form (POST /notes) | goes to /notes; sends GET /notes, POST /notes | ok | - |
| desktop-1440 | /notes/1 (and other pages) | link "Back" -> /notes | opens a page | HTTP 200 | ok | - |
| desktop-1440 | /notes?q=audit+test | link "audit test" -> /notes/3 | opens a page | HTTP 200 | ok | - |
| phone-390 | / (and other pages) | button "Log out (alice)" | works | skipped by --skip (test by hand) | NOT VERIFIED | - |
| phone-390 | / | link "Get started" -> /login | opens a page | HTTP 200 | ok | - |
| phone-390 | / (and other pages) | link "Home" -> / | opens a page | HTTP 200 | ok | - |
| phone-390 | / (and other pages) | link "My notes" -> /notes | opens a page | HTTP 200 | ok | - |
| phone-390 | /login | login form | test user can log in | logged in | ok | - |
| phone-390 | /login | button "Log in" | submits the form (POST /login) | goes to /login; sends POST /login | ok | - |
| phone-390 | /notes | link "Alice shopping" -> /notes/1 | opens a page | HTTP 200 | ok | - |
| phone-390 | /notes (and other pages) | link "audit test" -> /notes/3 | opens a page | HTTP 200 | ok | - |
| phone-390 | /notes (and other pages) | link "audit test" -> /notes/4 | opens a page | HTTP 200 | ok | - |
| phone-390 | /notes (and other pages) | link "Export notes" -> /notes/export | gives a file | HTTP 200 (file download) | ok | - |
| phone-390 | /notes (and other pages) | button "Search" | submits the form (GET /notes) | goes to /notes?q=audit+test; sends GET /notes?q=audit+test | ok | - |
| phone-390 | /notes (and other pages) | button "Save note" | submits the form (POST /notes) | goes to /notes; sends GET /notes, POST /notes | ok | - |
| phone-390 | /notes/1 (and other pages) | link "Back" -> /notes | opens a page | HTTP 200 | ok | - |
| phone-390 | /notes?q=audit+test | link "audit test" -> /notes/5 | opens a page | HTTP 200 | ok | - |

## Page speed (local numbers, only a rough guide)

| viewport + page | load ms | requests | KB |
|---|---|---|---|
| desktop-1440 / | 18 | 2 | 1 |
| desktop-1440 /notes | 18 | 2 | 2 |
| desktop-1440 /login | 15 | 2 | 2 |
| desktop-1440 /notes/1 | 18 | 2 | 1 |
| desktop-1440 /notes?q=audit+test | 22 | 2 | 2 |
| desktop-1440 /notes/3 | 20 | 2 | 1 |
| phone-390 / | 13 | 2 | 1 |
| phone-390 /notes | 17 | 2 | 2 |
| phone-390 /login | 22 | 2 | 2 |
| phone-390 /notes/1 | 23 | 2 | 1 |
| phone-390 /notes/3 | 21 | 2 | 1 |
| phone-390 /notes/4 | 15 | 2 | 1 |
| phone-390 /notes?q=audit+test | 21 | 2 | 2 |
| phone-390 /notes/5 | 16 | 2 | 1 |
