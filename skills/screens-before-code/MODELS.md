# Which model does what

Written as tiers, not product names, so it still holds on Codex, on another provider, or when models are renamed. Map the tiers to what the person actually has.

| Tier | Today, on Claude | Does |
|---|---|---|
| **Strongest** | Fable, or Opus | Grilling, drawing every page, choosing groups and states, judging the page against the app. This is where the quality of the whole run is decided |
| **Mid** | Sonnet | Building from the decided page, filling long lists of similar states once the first few are drawn and approved |
| **Small** | Haiku | Taking screenshots, checking every state renders, counting states against the build list |

**Default:** the strongest model the person has runs steps 1 to 6 (find, grill, Ground, map, draw, decide). Drawing a page is design work; a weaker model draws something that looks finished and is wrong in ways nobody notices until the build.

**On a tight budget:** the strongest available model does the thinking (grilling, the state list, the first three states drawn, the questions), and the mid model draws the remaining states from those and does the build. Say this split out loud in step 1 when you use it.

**On Codex or another provider:** use its strongest reasoning model for the thinking tier and its standard model for the mid tier. The tiers matter, not the names.

When a hand-off names who builds each piece (see [handoffs/to-build.md](handoffs/to-build.md)), name the tier, and the project's own model names if its house rules give them.
