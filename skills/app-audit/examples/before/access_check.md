# Access control test

Owner = alice, other user = bob

| path | owner A | user B | not logged in | verdict |
|---|---|---|---|---|
| `/notes/1` | 200 | 200 | 302 | FAIL: user B (bob) sees user A's data |

Only the paths you listed were tested. Write/delete actions were not tested by this script.
