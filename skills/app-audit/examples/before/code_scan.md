# Code scan (leads to confirm)

| severity | id | file:line | what | code | fix |
|---|---|---|---|---|---|
| critical | SECRET | app.py:12 | Secret written in the code | `app.secret_key = "notebox-super-secret-key-2024"` | Move it to an environment variable, then ROTATE the secret (it is burned) |
| critical | SECRET | app.py:13 | Secret written in the code | `PAYMENT_API_KEY = "nbx_live_4f9a1c7e2b8d4a6f9c3e51d07b2a"` | Move it to an environment variable, then ROTATE the secret (it is burned) |
| critical | SQLI | app.py:61 | SQL built with an f-string | `query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"` | Use parameters: execute('... WHERE x = ?', (value,)) |
| high | DEBUG | app.py:109 | Debug mode switched on | `app.run(port=int(os.environ.get("PORT", "5000")), debug=True)` | Turn debug off outside your own machine; read it from an env variable |
| high | AUTH | app.py:61 | Password compared as plain text | `query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"` | Store only a password hash and verify with the hash library |
| high | XSS | templates/note.html:4 | Template output marked safe (no escaping) | `<div>{{ note.body\|safe }}</div>` | Remove it and let the template engine escape the value |
| high | XSS | templates/notes.html:9 | Template output marked safe (no escaping) | `{% if q %}<p>Results for: {{ q\|safe }}</p>{% endif %}` | Remove it and let the template engine escape the value |
| low | SECRET | tests/test_app.py:19 | Secret written in the code (test file: probably test data) | `r = self.client.post("/login", data={"username": "alice", "password": "alice-test-pw"})` | Move it to an environment variable, then ROTATE the secret (it is burned) |

Git history scan: NOT VERIFIED - git is not installed
