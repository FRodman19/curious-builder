# Tandem: decisions

Grilled 2 Dec 2026 in three rounds (Matt Pocock's grilling). Each line is decided; the page numbers below are where it gets drawn.

## Who and why
1. **For:** exactly two people who share a home and its shopping (flatmates or a couple), each on their own phone. One list, two people. Bigger groups wait.
2. **Found by searching:** "shared grocery list". The store title and the first screen say it.
3. **Beats:** texting each other ("we're out of milk"). Adding must be faster than sending a message, and the other person sees it without asking.
4. **Version 1 does one job:** add an item, see it on the other phone, tick it off in the shop. Not in version 1: prices, splitting the bill, recipes, several lists, aisle order.
5. **Phones:** iPhone and Android from day one. Drawn on iPhone first, Android differences shown where they matter.

## How it works
6. **Joining:** "Invite your flatmate" sends a link through any messaging app; they tap it, install, and land in the shared list. No codes.
7. **Accounts:** no passwords. One-tap sign-in with Apple on iPhone, Google on Android, so the list survives a new phone.
8. **No internet:** adding and ticking always work; changes go across when the signal is back. A small line says "Not synced yet".
9. **Same item changed at once:** the newest change wins, nothing disappears silently, each item shows who touched it last ("Sam ticked this"), and any change can be undone for a few seconds.
10. **Ticked items:** drop to a greyed "Got it" section at the bottom; either person clears them with one tap; they never vanish by themselves.
11. **Notifications:** yes, bundled, at most one a minute ("Sam added milk, eggs, bread"). Each person can turn it off.
12. **Adding:** one text box at the bottom; type, press Enter, it's on both phones. An amount is optional ("2 milk" reads as 2 × milk).

## Edges
13. **Flatmate never joins:** Tandem works alone. The top shows "Waiting for Sam to join" with "Send the link again". Nothing is blocked.
14. **A third person taps the link:** "This list already has two people", with a button to start their own list. A link works once and lasts 7 days.
15. **Moving out:** "Leave this list" in Settings. The one who stays keeps every item and can invite someone new; the one who left starts empty.
16. **Deleting an account:** "Delete my account" in Settings, behind one warning. Their items stay on the flatmate's list, marked "added by a former flatmate".
17. **What leaves the phone:** only items, who added them, and when. No contacts, no location, no ads, no selling data. Said in one sentence in the store listing and Settings.

## The list page (decided 3 Dec)
18. **Dark mode:** not in version 1. The dark colours stay in the Ground for later.
19. **New items:** land at the top of the list.
20. **Undo:** the bar stays 5 seconds, or until your next action.
21. **Same item added twice:** merged into one line when the names match, ignoring capitals.
22. **"Sam removed this":** the grey line stays until you leave the list screen.
23. **App open:** no buzz; the item just appears.
24. **Prototype first:** a throwaway two-phone test of states 10, 11, 15 and 16 before any build.

## Behind the screens (decided 3 Dec)
25. **Newest:** the time a change was made on the phone, corrected to Tandem's clock at the last sync, decides which change wins.
26. **Offline:** changes can wait on a phone with no limit.
27. **Item names:** at most 80 characters, stopped on the phone and refused by the server.
28. **Removed and cleared items:** kept 30 days for Put back, then erased.
29. **The server:** rented, ready-made, with live updates and Apple and Google sign-in. The order rules are Tandem's own.
30. **Prototype:** one throwaway prototype for both pages: two phones, a fake server, an offline switch on each.

## From the prototype (decided 3 Dec)
31. **A tick made after a removal** brings the item back under Got it on both phones, marked "Sam bought this after you removed it".
32. **Offline changes are dated** by Tandem's time at the last contact plus the phone's own stopwatch since then, so changing the phone's clock can't reorder them.
Also from the prototype, a build rule: the server passes changes to every open phone only after all waiting sends are saved (SY-03).

## Next
Step 8 is done: `HANDOFF.md`. Step 9 (close) waits for a build.
