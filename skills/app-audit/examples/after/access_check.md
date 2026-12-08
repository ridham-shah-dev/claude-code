# Access control test

Owner = alice, other user = bob

| path | owner A | user B | not logged in | verdict |
|---|---|---|---|---|
| `/notes/1` | 200 | 404 | 302 | PASS |

Only the paths you listed were tested. Write/delete actions were not tested by this script.
