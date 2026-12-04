# Build list: Add something once, and it’s on both phones

From the decided page `index.html` beside this file (19 states). Pieces the build ticks. Every state maps to at least one. Tiers from MODELS.md.
Tiers: strongest = the best model you have, mid = a mid model, small = a small one (MODELS.md in the skill).

**Part 1 · the list on one phone**

| Id | Piece | What it is | States | Tier | Status |
|---|---|---|---|---|---|
| LI-01 | Empty list, waiting for Sam | Banner, empty state | 1 First open, before Sam joins | mid | to do |
| LI-02 | The list | Items, squares, who-line | 2 The list in use | mid | to do |
| LI-03 | The add bar | Type, Enter, amounts, empty Enter | 3 Typing an item; 12 Enter with nothing typed | mid | to do |
| LI-04 | New item highlight | Top of list, “just now” | 4 Added: it’s on the list | mid | to do |
| LI-07 | Tick and undo | Got it section, undo bar | 7 Ticking an item in the shop; 8 Undo puts it back | mid | to do |
| LI-08 | Clear | Clear with undo | 9 Clearing “Got it” | mid | to do |
| LI-14 | Android | Same list, Android chrome | 19 The list on Android | mid | to do |

**Part 2 · two phones**

| Id | Piece | What it is | States | Tier | Status |
|---|---|---|---|---|---|
| LI-05 | Arrives on the other phone | Live updates, viewer is black | 5 On Sam’s phone: it arrives; 13 Notifications off: it arrives silently | strongest | to do |
| LI-06 | Bundled notifications | At most one a minute | 6 On Sam’s phone: one bundled notification; 13 Notifications off: it arrives silently | mid | to do |
| LI-09 | Newest change wins | Removed-but-shown line, Put back | 10 Sam removes what you just ticked | strongest | to do |
| LI-10 | Same item twice | Merge exact matches | 11 You both add the same thing | strongest | to do |
| LI-11 | Offline and catching up | Yellow bar, queue, send later | 14 No signal in the shop; 15 Signal back: it all goes across | strongest | to do |
| LI-12 | Server unreachable | Red bar, retry | 16 Tandem can’t be reached for a while | mid | to do |
| LI-13 | Flatmate gone | Left / former flatmate | 17 Sam moved out; 18 A former flatmate deleted their account | mid | to do |

**Every state is in a piece:** yes, 19 of 19.
