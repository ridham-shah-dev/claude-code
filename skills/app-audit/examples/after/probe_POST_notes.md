# Input probe: POST /notes

| input | test | verdict | detail |
|---|---|---|---|
| title | SQL injection | PASS | quote, always-true and always-false inputs all behave like a normal word |
| title | XSS marker | PASS | marker was escaped or not shown (9 pages checked; give --view to check one exact page) |
| body | SQL injection | PASS | quote, always-true and always-false inputs all behave like a normal word |
| body | XSS marker | PASS | marker was escaped or not shown (9 pages checked; give --view to check one exact page) |
