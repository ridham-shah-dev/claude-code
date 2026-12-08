# HTTP checks

Base: http://127.0.0.1:5101

| area | check | result | verdict | severity |
|---|---|---|---|---|
| headers | / Content-Security-Policy | missing | FAIL | medium |
| headers | / X-Content-Type-Options | missing | FAIL | low |
| headers | / clickjacking (X-Frame-Options or CSP frame-ancestors) | missing | FAIL | medium |
| headers | / Referrer-Policy | missing | FAIL | low |
| headers | / Permissions-Policy | missing | FAIL | low |
| headers | / HSTS + HTTPS | site tested over plain http (local) | NOT VERIFIED | - |
| leak | / server header shows a version | Werkzeug/3.1.9 Python/3.10.12 | FAIL | low |
| cache | / Cache-Control | missing (browser decides) | INFO | - |
| headers | /login Content-Security-Policy | missing | FAIL | medium |
| headers | /login X-Content-Type-Options | missing | FAIL | low |
| headers | /login clickjacking (X-Frame-Options or CSP frame-ancestors) | missing | FAIL | medium |
| headers | /login Referrer-Policy | missing | FAIL | low |
| headers | /login Permissions-Policy | missing | FAIL | low |
| headers | /login HSTS + HTTPS | site tested over plain http (local) | NOT VERIFIED | - |
| leak | /login server header shows a version | Werkzeug/3.1.9 Python/3.10.12 | FAIL | low |
| cache | /login Cache-Control | missing (browser decides) | INFO | - |
| errors | unknown page | HTTP 404 | PASS | - |
| errors | error page leaks details (unknown page) | HTTP 404, clean | PASS | - |
| errors | error page leaks details (quote in URL) | HTTP 404, clean | PASS | - |
| cors | does not trust unknown origins | no CORS headers | PASS | - |
| methods | TRACE method switched off | HTTP 405 | PASS | - |
| cookies | session: HttpOnly | set | PASS | - |
| cookies | session: SameSite | missing | FAIL | medium |
| cookies | session: Secure | missing (tested on local http) | NOT VERIFIED | - |
| login | password field has autocomplete=current-password | no | INFO | - |
| auth | login rate limit / lockout (12 wrong passwords) | never blocked (codes: [200]) | FAIL | high |
