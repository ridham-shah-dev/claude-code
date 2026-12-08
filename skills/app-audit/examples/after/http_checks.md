# HTTP checks

Base: http://127.0.0.1:5102

| area | check | result | verdict | severity |
|---|---|---|---|---|
| headers | / Content-Security-Policy | default-src 'self'; frame-ancestors 'none'; form-action 'self'; base-uri 'self'; | PASS | - |
| headers | / X-Content-Type-Options | nosniff | PASS | - |
| headers | / clickjacking (X-Frame-Options or CSP frame-ancestors) | DENY | PASS | - |
| headers | / Referrer-Policy | same-origin | PASS | - |
| headers | / Permissions-Policy | camera=(), microphone=(), geolocation=() | PASS | - |
| headers | / HSTS + HTTPS | site tested over plain http (local) | NOT VERIFIED | - |
| leak | / server header shows a version | Werkzeug/3.1.9 Python/3.10.12 | FAIL | low |
| cache | / Cache-Control | missing (browser decides) | INFO | - |
| headers | /login Content-Security-Policy | default-src 'self'; frame-ancestors 'none'; form-action 'self'; base-uri 'self'; | PASS | - |
| headers | /login X-Content-Type-Options | nosniff | PASS | - |
| headers | /login clickjacking (X-Frame-Options or CSP frame-ancestors) | DENY | PASS | - |
| headers | /login Referrer-Policy | same-origin | PASS | - |
| headers | /login Permissions-Policy | camera=(), microphone=(), geolocation=() | PASS | - |
| headers | /login HSTS + HTTPS | site tested over plain http (local) | NOT VERIFIED | - |
| leak | /login server header shows a version | Werkzeug/3.1.9 Python/3.10.12 | FAIL | low |
| cache | /login Cache-Control | missing (browser decides) | INFO | - |
| errors | unknown page | HTTP 404 | PASS | - |
| errors | error page leaks details (unknown page) | HTTP 404, clean | PASS | - |
| errors | error page leaks details (quote in URL) | HTTP 404, clean | PASS | - |
| cors | does not trust unknown origins | no CORS headers | PASS | - |
| methods | TRACE method switched off | HTTP 405 | PASS | - |
| cookies | session: HttpOnly | set | PASS | - |
| cookies | session: SameSite | lax | PASS | - |
| cookies | session: Secure | missing (tested on local http) | NOT VERIFIED | - |
| login | password field has autocomplete=current-password | yes | PASS | - |
| auth | login rate limit / lockout (12 wrong passwords) | blocked after 6 tries | PASS | - |
| auth | NOTE | user 'alice' may now be locked for some minutes: restart the app or wait | INFO | - |
