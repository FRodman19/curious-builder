# Tandem: hand-off to build

Step 8 of Screens Before Code, 3 Dec 2026. Nothing is built. This is what a builder needs, in the order to build it.

## What is decided
- `decisions.md`: 32 decisions (who it is for, how it works, the edges, both feature pages, and two from the prototype).
- `ground/`: the look (direction B). Every screen uses `ground/ground.css` by its class names.
- `map/`: 14 screens and the sync service. Screens 6–10 and 14 are Decided; the rest are Planned and get their own pages later (joining and sign-in, settings, leaving).
- `list-20261202/`: the list, 19 states, decided. Build list in `list-20261202/build.md` (LI-01…LI-14).
- `sync-20261203/`: keeping both phones the same, 20 states, decided. Build list in `sync-20261203/build.md` (SY-01…SY-15).
- The prototype, on the branch `prototype/two-phones` (in this example, copied to `two-phones/` so you can open it): nine walkthroughs that pass. Its script with id `logic` (`resolve`, `step`, `syncAll`) is the order rules, written to be lifted into the real sync code. The page around it is throwaway.

## Build in this order
1. **SY Part 1 and Part 2 (the engine).** The change message, save-and-number, live updates, catch-up, the queue on the phone, newest wins, same item twice, done once. Start from the prototype's logic. Strongest model for Part 2; it is where a mistake loses someone's shopping.
2. **LI Part 1 (the list on one phone).** Empty list, items, the add bar, tick and undo, clear, Android. Mid model.
3. **LI Part 2 (two phones)** on top of the engine: arrives on the other phone, bundled notifications, the removed line with Put back, offline and catching up, server unreachable, flatmate gone.
4. **SY Part 3 and Part 4.** Sign-in, who is on the list and invite links, limits, app version, notifications, deleting an account, what is stored.

## Rules the build must keep (from the prototype)
- The server passes changes to every open phone only after all waiting sends are saved (SY-03).
- An offline change is dated by Tandem's time at the last contact plus the phone's stopwatch (SY-06, decision 32).
- A tick made after a removal brings the item back under Got it (SY-06, decision 31).

## Proof, per piece
Each piece is done when its states look like their numbers on the page, on a real phone, and the page's flows pass by real input: the list page's F1–F5 and the sync page's F1–F6. The 2-second target is timed on two real phones (sync F1).

## Next step
Give each `build.md` and its page to your builder, one piece at a time, in the order above. Test-first fits the engine well: Matt Pocock's `tdd` skill.

When the build is done, come back for step 9: check every state on the real phones against its number, fill **Planned against built** on both pages, and mark the screens Built on the map.

Tandem is a sandbox app made to try the skill, so this run stops here unless someone builds it.
