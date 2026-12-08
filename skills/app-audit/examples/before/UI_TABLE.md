# UI click test

Base: http://127.0.0.1:5101 - 56 checks in 21s

| viewport | screen | element | expected | result | status | fixed? |
|---|---|---|---|---|---|---|
| desktop-1440 | / (and other pages) | link "Pricing" -> /pricing | opens a page | HTTP 404 | BUG (dead link) | no |
| desktop-1440 | /login | form POST /login | has a hidden CSRF token field | no CSRF token field seen | BUG | no |
| desktop-1440 | /notes (and other pages) | form POST /notes | has a hidden CSRF token field | no CSRF token field seen | BUG | no |
| desktop-1440 | /notes (and other pages) | button "Export notes" | does something when clicked | NOTHING happens: no navigation, no request, no page change | BUG (dead button) | no |
| desktop-1440 | /notes (and other pages) | buttons "Save" / "Save note" | each button does a different job | DUPLICATE: 2 buttons submit the same form with the same data | BUG (duplicate) | no |
| desktop-1440 | / (and other pages) | <html> | has a lang attribute | missing lang | a11y | - |
| desktop-1440 | / (and other pages) | link "Log out (alice)" -> /logout | works | skipped by --skip (test by hand) | NOT VERIFIED | - |
| desktop-1440 | /login | field username | has a label | no <label> / aria-label (placeholder is not a label) | a11y | - |
| desktop-1440 | /login | field password | has a label | no <label> / aria-label (placeholder is not a label) | a11y | - |
| desktop-1440 | /notes (and other pages) | field q | has a label | no <label> / aria-label (placeholder is not a label) | a11y | - |
| desktop-1440 | /notes (and other pages) | field title | has a label | no <label> / aria-label (placeholder is not a label) | a11y | - |
| desktop-1440 | /notes (and other pages) | field body | has a label | no <label> / aria-label (placeholder is not a label) | a11y | - |
| desktop-1440 | / | link "Get started" -> /login | opens a page | HTTP 200 | ok | - |
| desktop-1440 | / (and other pages) | link "Home" -> / | opens a page | HTTP 200 | ok | - |
| desktop-1440 | / (and other pages) | link "My notes" -> /notes | opens a page | HTTP 200 | ok | - |
| desktop-1440 | /login | login form | test user can log in | logged in | ok | - |
| desktop-1440 | /login | button "Log in" | submits the form (POST /login) | goes to /login; sends POST /login | ok | - |
| desktop-1440 | /notes | link "Alice shopping" -> /notes/1 | opens a page | HTTP 200 | ok | - |
| desktop-1440 | /notes (and other pages) | button "Search" | submits the form (GET /notes) | goes to /notes?q=audit+test; sends GET /notes?q=audit+test | ok | - |
| desktop-1440 | /notes (and other pages) | button "Save" | submits the form (POST /notes) | goes to /notes; sends GET /notes, POST /notes | ok | - |
| desktop-1440 | /notes (and other pages) | button "Save note" | submits the form (POST /notes) | goes to /notes; sends GET /notes, POST /notes | ok | - |
| desktop-1440 | /notes/1 (and other pages) | link "Back" -> /notes | opens a page | HTTP 200 | ok | - |
| desktop-1440 | /notes?q=audit+test | link "audit test" -> /notes/3 | opens a page | HTTP 200 | ok | - |
| desktop-1440 | /notes?q=audit+test | link "audit test" -> /notes/4 | opens a page | HTTP 200 | ok | - |
| phone-390 | / (and other pages) | link "Pricing" -> /pricing | opens a page | HTTP 404 | BUG (dead link) | no |
| phone-390 | /login | form POST /login | has a hidden CSRF token field | no CSRF token field seen | BUG | no |
| phone-390 | /notes (and other pages) | form POST /notes | has a hidden CSRF token field | no CSRF token field seen | BUG | no |
| phone-390 | /notes (and other pages) | button "Export notes" | does something when clicked | NOTHING happens: no navigation, no request, no page change | BUG (dead button) | no |
| phone-390 | /notes (and other pages) | buttons "Save" / "Save note" | each button does a different job | DUPLICATE: 2 buttons submit the same form with the same data | BUG (duplicate) | no |
| phone-390 | / (and other pages) | <html> | has a lang attribute | missing lang | a11y | - |
| phone-390 | / (and other pages) | tap target "Home" | at least 24px tall on phone (WCAG 2.5.8) | 17px tall | a11y | - |
| phone-390 | / (and other pages) | tap target "My notes" | at least 24px tall on phone (WCAG 2.5.8) | 17px tall | a11y | - |
| phone-390 | / (and other pages) | tap target "Pricing" | at least 24px tall on phone (WCAG 2.5.8) | 17px tall | a11y | - |
| phone-390 | / (and other pages) | tap target "Log out (alice)" | at least 24px tall on phone (WCAG 2.5.8) | 17px tall | a11y | - |
| phone-390 | / (and other pages) | link "Log out (alice)" -> /logout | works | skipped by --skip (test by hand) | NOT VERIFIED | - |
| phone-390 | /login | field username | has a label | no <label> / aria-label (placeholder is not a label) | a11y | - |
| phone-390 | /login | field password | has a label | no <label> / aria-label (placeholder is not a label) | a11y | - |
| phone-390 | /notes (and other pages) | field q | has a label | no <label> / aria-label (placeholder is not a label) | a11y | - |
| phone-390 | /notes (and other pages) | field title | has a label | no <label> / aria-label (placeholder is not a label) | a11y | - |
| phone-390 | /notes (and other pages) | field body | has a label | no <label> / aria-label (placeholder is not a label) | a11y | - |
| phone-390 | / | link "Get started" -> /login | opens a page | HTTP 200 | ok | - |
| phone-390 | / (and other pages) | link "Home" -> / | opens a page | HTTP 200 | ok | - |
| phone-390 | / (and other pages) | link "My notes" -> /notes | opens a page | HTTP 200 | ok | - |
| phone-390 | /login | login form | test user can log in | logged in | ok | - |
| phone-390 | /login | button "Log in" | submits the form (POST /login) | goes to /login; sends POST /login | ok | - |
| phone-390 | /notes | link "Alice shopping" -> /notes/1 | opens a page | HTTP 200 | ok | - |
| phone-390 | /notes (and other pages) | link "audit test" -> /notes/3 | opens a page | HTTP 200 | ok | - |
| phone-390 | /notes (and other pages) | link "audit test" -> /notes/4 | opens a page | HTTP 200 | ok | - |
| phone-390 | /notes (and other pages) | link "audit test" -> /notes/5 | opens a page | HTTP 200 | ok | - |
| phone-390 | /notes (and other pages) | link "audit test" -> /notes/6 | opens a page | HTTP 200 | ok | - |
| phone-390 | /notes (and other pages) | button "Search" | submits the form (GET /notes) | goes to /notes?q=audit+test; sends GET /notes?q=audit+test | ok | - |
| phone-390 | /notes (and other pages) | button "Save" | submits the form (POST /notes) | goes to /notes; sends GET /notes, POST /notes | ok | - |
| phone-390 | /notes (and other pages) | button "Save note" | submits the form (POST /notes) | goes to /notes; sends GET /notes, POST /notes | ok | - |
| phone-390 | /notes/1 (and other pages) | link "Back" -> /notes | opens a page | HTTP 200 | ok | - |
| phone-390 | /notes?q=audit+test | link "audit test" -> /notes/7 | opens a page | HTTP 200 | ok | - |
| phone-390 | /notes?q=audit+test | link "audit test" -> /notes/8 | opens a page | HTTP 200 | ok | - |

## Page speed (local numbers, only a rough guide)

| viewport + page | load ms | requests | KB |
|---|---|---|---|
| desktop-1440 / | 9 | 1 | 1 |
| desktop-1440 /notes | 14 | 1 | 1 |
| desktop-1440 /login | 16 | 1 | 1 |
| desktop-1440 /notes/1 | 16 | 1 | 1 |
| desktop-1440 /notes?q=audit+test | 11 | 1 | 1 |
| desktop-1440 /notes/3 | 11 | 1 | 1 |
| desktop-1440 /notes/4 | 11 | 1 | 1 |
| phone-390 / | 8 | 1 | 1 |
| phone-390 /notes | 16 | 1 | 1 |
| phone-390 /login | 10 | 1 | 1 |
| phone-390 /notes/1 | 13 | 1 | 1 |
| phone-390 /notes/3 | 11 | 1 | 1 |
| phone-390 /notes/4 | 16 | 1 | 1 |
| phone-390 /notes/5 | 11 | 1 | 1 |
| phone-390 /notes/6 | 18 | 1 | 1 |
| phone-390 /notes?q=audit+test | 11 | 1 | 1 |
| phone-390 /notes/7 | 16 | 1 | 1 |
| phone-390 /notes/8 | 16 | 1 | 1 |
