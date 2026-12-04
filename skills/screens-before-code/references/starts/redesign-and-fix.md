# A redesign, or a fix

Both start from **Today, measured**: capture every current state of what is changing, from the real product (screenshots, or the exact printed output for a no-screen kind). Those captures sit beside the page as files.

## A redesign
- Grill on what is wrong today and what must stay. Users already know the current feature; name what they would miss.
- The feature page shows each new state with its **Today** capture one click away (set `before` on the state in the template: the stage shows Before and After side by side).
- Reuse what works: the hand-off says which existing code stays and which presentation goes.

## A fix
Grilling is one round of two questions: *what is wrong* (reproduce it yourself first, never only from the report) and *what does right look like*.

The fix sheet is the feature template in fix mode (`PAGE.mode = 'fix'`):
- only the states the fix touches, each with **Before** (the bug, reproduced, real capture) and **After** (drawn)
- one line per state saying how the fix will be proven ("undo after a plan restores 14 cuts; checked by a test that fails today")
- no "how the good ones do it", no rules section unless the fix changes a rule

A batch of fixes is one sheet with a group per fix. A fix that turns out to need new behaviour is a feature: say so and switch to a feature page.
