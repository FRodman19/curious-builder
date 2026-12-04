# Tandem public API v1: decisions

Page: `index.html` in this folder (42 states, 7 groups). Ground: `../ground/`. Map: `../map/`.

## Given by the person, 2 Dec 2026 (grilling done)

- Public REST API so other developers can **read** and **add** items to a Tandem shared list from their own apps.
- No screen of ours is involved in the API itself.
- **API keys per user.**
- **JSON** in and out.
- **Rate limit: 60 requests a minute.**
- Items have **name, quantity, added_by, done**.
- "Go with your picks and draw it."

## My picks, open as questions on the page (yes = accept)

| Q | Pick | States it affects |
|---|---|---|
| 1 | Ground: console look; snake_case fields, prefixed ids (itm_, usr_, lst_, req_), UTC times, one error shape `{error:{code,message,field?,request_id}}` | all |
| 2 | Key lives in Tandem → Settings → Developer key (shown once, copy, replace); needs one small Tandem page | 15, 17, 38, 42 |
| 3 | One live key per person; making a new one stops the old one | 17 |
| 4 | added_by always the key's owner; refused if sent | 3, 28 |
| 5 | quantity: whole number 1–99, default 1, units in the name | 5, 27 |
| 6 | Read and add only in v1; done readable, changed only in Tandem (DELETE/PATCH → 405) | 9, 22 |
| 7 | Same name twice = two lines | 8 |
| 8 | Idempotency-Key optional on POST, kept 24 h; every docs snippet sends one | 3, 13, 14 |
| 9 | 304 "nothing new" answers do not count towards the 60 | 12 |
| 10 | No calls from web pages (no CORS) in v1 | 39 |
| 11 | Add GET /v1/me | 2, 41 |
| 12 | Old version kept ≥ 12 months after a new one, users emailed twice | 11 |
| 13 | Limits: name ≤ 80 chars, body ≤ 2 KB, ≤ 500 items per list | 26, 31, 32 |

## Also chosen on the page (rules, not questions)

- The key decides whose list; no list id in any address. Other lists' items answer 404, never 403.
- Rate limit is per person, across all their apps; fixed one-minute window from the first ask; headers on every answer; 429 with Retry-After.
- Unauthenticated asks are limited per internet address, 60 a minute.
- One problem per error answer, in order name → quantity → other fields; unknown and read-only fields refused, not ignored.
- Every ask finishes completely or changes nothing; 10-second server limit (503 `timeout`).
- https only; http answered with 400 `https_required`, never redirected.
- Versions in the path (/v1).
- List order: oldest first. Only filter: `done=true|false`.

## Assumed, to check

- A person can leave a shared list in Tandem (state 18). If not, that state goes.
- Base address `https://api.tandem.app` and `status.tandem.app` are placeholders.

## Log

- 2 Dec 2026: page drawn with all picks open. Waiting on answers by number.
