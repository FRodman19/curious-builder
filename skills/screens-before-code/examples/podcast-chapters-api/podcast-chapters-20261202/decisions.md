# Podcast chapters API · decisions

Page: `index.html` in this folder. App map: `../map/index.html`.

## Given by you, 2 Dec 2026 (grilling done)

- An API takes a podcast recording and returns chapters: a title and a start time each.
- It is called from the web app's upload page; the chapters then show in the episode editor.
- It runs as a background job: start it, then be told by webhook or ask (poll).
- Audio up to 4 hours.
- English only for now.
- Results in under 2 minutes for one hour of audio.

## Open, each a question with my pick on the page (Q1–Q13)

| Q | Question | My pick |
|---|---|---|
| Q1 | Your web app's stylesheet or screenshots | Yes; I redraw the right-hand column before the build |
| Q2 | Send a link to the stored audio, not the file | Yes, a signed link that works for at least 1 hour |
| Q3 | Call from your server, never the browser | Yes |
| Q4 | Chapters inside the "ready" webhook message | Yes |
| Q5 | "Find chapters automatically" ticked by default | Yes |
| Q6 | Run mostly-English episodes, stop the rest within 60 s | Yes |
| Q7 | Ask before replacing chapters a person edited | Yes, with Undo |
| Q8 | Limits: 4 h, 3 GB, 10 jobs at once per account | Yes (10 is an example) |
| Q9 | A chapter every 8–15 min, never under 2 min; one chapter under 10 min; titles up to 60 characters | Yes |
| Q10 | Delete audio at job end, results after 30 days | Yes |
| Q11 | 2-minute promise counted from 202 to ready; hard stop 15 min per hour | Yes, measured on 10 real episodes |
| Q12 | Test keys with sample chapters and forced failures | Yes |
| Q13 | Skip a prototype; cover the order-of-arrival case with tests | Yes |

## Assumed, not confirmed

- Chapters are written by hand in the editor today, or not at all.
- The upload page already stores the audio in your own storage.
- The web app's look is unknown; the page uses a stand-in.

## Log

- 2 Dec 2026: page drawn, 34 states in 7 groups. Waiting on answers by number.
