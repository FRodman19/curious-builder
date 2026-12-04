# Build list: Keeping both phones the same

From the decided page `index.html` beside this file (20 states). Pieces the build ticks. Every state maps to at least one. Tiers from MODELS.md: the order rules are the hard part.
Tiers: strongest = the best model you have, mid = a mid model, small = a small one (MODELS.md in the skill).

**Part 1 · one change, end to end**

| Id | Piece | What it is | States | Tier | Status |
|---|---|---|---|---|---|
| SY-01 | The change message | Tag, kind, item, made-at | 1 One change, start to finish | mid | to do |
| SY-02 | Save and number | Server saves in order, numbers without gaps | 1 One change, start to finish; 15 Tandem’s server is down | strongest | to do |
| SY-03 | Live to an open phone | Push to every open phone after all sends are saved (prototype finding) | 1 One change, start to finish | mid | to do |
| SY-04 | Catch up from a number | “I have up to 41” | 3 Opening the app later: catching up | mid | to do |

**Part 2 · the order rules**

| Id | Piece | What it is | States | Tier | Status |
|---|---|---|---|---|---|
| SY-05 | Queue on the phone | Kept through restarts, sent in order | 8 No signal: changes wait on the phone; 9 Signal back: the waiting changes go across; 15 Tandem’s server is down | strongest | to do |
| SY-06 | Newest wins | By time made (last contact + stopwatch); loser kept; a later tick brings an item back | 4 Two changes to one item: the newest wins; 5 Bought after it was removed; 9 Signal back: the waiting changes go across | strongest | to do |
| SY-07 | Same item twice | Exact names, ignoring capitals | 6 You both add the same thing | strongest | to do |
| SY-08 | Done once | Tags; resend after 10 s | 7 The same change sent twice: done once; 16 A slow answer | strongest | to do |

**Part 3 · saying no**

| Id | Piece | What it is | States | Tier | Status |
|---|---|---|---|---|---|
| SY-09 | Sign-in | Quiet renewal, then ask | 10 Signed out: sign in again, nothing lost | mid | to do |
| SY-10 | Who is on the list | Every change checked; invite links | 11 A phone that left the list tries to change it; 17 The invite link; 18 A third person taps the link | mid | to do |
| SY-11 | Limits | 80 characters, 60 changes a minute | 12 An item that is far too long; 13 Too many changes too fast | mid | to do |
| SY-12 | App version | Update needed | 14 An old version of the app | mid | to do |

**Part 4 · people and data**

| Id | Piece | What it is | States | Tier | Status |
|---|---|---|---|---|---|
| SY-13 | Bundled notifications | One a minute, none when open | 2 Sam’s phone is closed: one bundled buzz | mid | to do |
| SY-14 | Delete an account | Erase person, keep items unsigned | 19 Leaving, and deleting an account | mid | to do |
| SY-15 | What is stored | Exactly the contract, nothing more | 20 Everything Tandem keeps about you | mid | to do |

**Every state is in a piece:** yes, 20 of 20.
