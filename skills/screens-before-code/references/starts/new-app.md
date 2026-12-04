# A new app, nothing built yet

**Grill in full**, starting with the questions everything hangs on:
- who it is for, and what they are trying to get done
- what they would type to find it (an app store search term, a web search): build for a term people already search
- what they do today instead
- the one job the first version must do well, and what it leaves out
- phone, computer, web, or several

**Then the Ground, in three directions** (skip to "A brand exists" below if one does):
1. Pick the two screens that matter most, from the grilling: usually the first screen a new person sees and the screen they will use most.
2. Draw those same two screens in three directions that differ on purpose (for example calm, bold, playful), not three shades of one idea. Each direction names its colours, type and shape.
3. Put the three side by side on one page ([templates/ground.html](../../templates/ground.html), directions mode). The person picks one, or mixes ("A's colours, B's buttons"). When they said "go with your picks", pick one yourself, and say in the reply, in one line, which one and that a single letter switches it: *"I picked A, Morning. Say B or C and I'll redraw in that look."*
4. The pick becomes the Ground: tokens (colours, type scale, spacing, radius), then the components drawn live. Every later page loads its styles from it.

**A brand exists** (a style guide, a logo, a reference app, or another app whose look this one shares): build the Ground from it directly and list only what differs (say, one accent colour). No directions.

**Then the App map** ([templates/map.html](../../templates/map.html)): every screen of the first version and how they connect. Then the first feature page.

**When code starts later**, the Ground's tokens should become the app's tokens (a tokens file the app's theme is generated from), so the page and the app cannot drift apart. Say this at hand-off.
