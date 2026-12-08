# Input probe: POST /login

| input | test | verdict | detail |
|---|---|---|---|
| username | ' OR '1'='1' -- | FAIL: SQL injection CONFIRMED | always-true input got HTTP 302 /notes, always-false input got HTTP 200: the input changes the query |
| username | error page | FAIL: error page leaks details | a stack trace / debugger page is shown to the user |
| username | XSS marker | PASS | marker was escaped or not shown (8 pages checked; give --view to check one exact page) |
| password | ' OR '1'='1' -- | FAIL: SQL injection CONFIRMED | always-true input got HTTP 302 /notes, always-false input got HTTP 200: the input changes the query |
| password | error page | FAIL: error page leaks details | a stack trace / debugger page is shown to the user |
| password | XSS marker | PASS | marker was escaped or not shown (8 pages checked; give --view to check one exact page) |
