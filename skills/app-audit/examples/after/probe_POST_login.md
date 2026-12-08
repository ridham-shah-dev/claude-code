# Input probe: POST /login

| input | test | verdict | detail |
|---|---|---|---|
| username | SQL injection | PASS | quote, always-true and always-false inputs all behave like a normal word |
| username | XSS marker | PASS | marker was escaped or not shown (8 pages checked; give --view to check one exact page) |
| password | SQL injection | PASS | quote, always-true and always-false inputs all behave like a normal word |
| password | XSS marker | PASS | marker was escaped or not shown (8 pages checked; give --view to check one exact page) |
