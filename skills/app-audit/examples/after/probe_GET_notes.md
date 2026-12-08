# Input probe: GET /notes

| input | test | verdict | detail |
|---|---|---|---|
| q | SQL injection | PASS | quote, always-true and always-false inputs all behave like a normal word |
| q | XSS marker | PASS | marker was escaped or not shown (1 pages checked) |
