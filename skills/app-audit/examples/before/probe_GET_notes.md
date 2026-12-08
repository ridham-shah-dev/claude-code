# Input probe: GET /notes

| input | test | verdict | detail |
|---|---|---|---|
| q | SQL injection | PASS | quote, always-true and always-false inputs all behave like a normal word |
| q | XSS marker | FAIL: XSS CONFIRMED | tag came back unescaped in the answer page |
