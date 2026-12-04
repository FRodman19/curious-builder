# The review pass

Every page gets one review before the person sees it: the Ground, each feature page, each fix sheet. It is what turns a correct page into a solid one. It catches the screen that works but looks generic, the state a person could not use, and the words that sound machine-made.

It reviews **the drawn screens**: the product. It does not restyle the page around them.

## Who reviews

A fresh reviewer that did not draw the page. If your tool can start a subagent, start one with no stake in the drawing, give it the page's path, this file and the Ground, and ask for the findings list below. Give it the strongest model your tool has (see [../MODELS.md](../MODELS.md)). If your tool cannot start one, do the pass yourself as a separate step: reread the page as a stranger, state by state, before fixing anything.

**Hand the reviewer the skills.** A reviewer you start often cannot see your skill list. Before starting it, check which lens skills are installed (`ui-ux-pro-max`, `impeccable`, `unslop`, `design-taste-frontend`, `humanizer`) and give it the path of each one's `SKILL.md`, with the instruction to read and use them for their lens. Use the built-in checklist only for a lens whose skill is not installed. In testing, a reviewer given only this file used the checklists for every lens even though all five skills were installed.

## The four lenses

Use the installed skill for each lens when it is in your skill list. When it is not, use the built-in checklist below it, so the pass never stops. Say once which you used: *"Review pass: UX with ui-ux-pro-max, craft with impeccable, taste with unslop, words with the built-in checklist."*

### 1 · UX: can a person use every state? (`ui-ux-pro-max`)

With the skill: search its UX guidelines for each kind of thing on the page (forms, lists, navigation, feedback, empty and error states, touch targets, accessibility), one outcome at a time, and check each state against what comes back.

Built-in checklist:
- Every press target is at least 44 × 44 points on a phone, 24 × 24 pixels on a desktop, and far enough from its neighbour that a thumb cannot hit both.
- Every action answers: pressed, working, done, or failed. No state leaves the person unsure whether it worked.
- Empty, loading, error, offline and "too much" (a long name, a hundred items) each have a state, and each says what to do next.
- One main action per screen, and it is the easiest thing to find.
- Text is readable: body at least 16 px on a phone (15 px desktop), contrast at least 4.5 : 1, and nothing says what it means by colour alone.
- Labels say what happens ("Send the link", not "Submit"). Errors say what went wrong and how to fix it, in the person's words.
- Back, cancel and undo exist wherever a step can be regretted, and a step that cannot be undone says so before, not after.
- The screen matches its platform: the patterns a person already knows on iPhone, Android, Mac, Windows or the web.

### 2 · Craft: is it well made? (`impeccable`)

With the skill: run its `critique` on the page (Nielsen's ten heuristics scored, the priority issues) and its `audit` (accessibility, phone width). App screens are its **Operate** mode: scanability, consistency and the real usage scene come before expression. Its rule "the brief wins" applies: the Ground is the brief.

Built-in checklist:
- One spacing scale, one type scale, one set of corner radii, taken from the Ground. Nothing invented on one state only.
- A clear order on every screen: the eye lands on the most important thing first, then the next.
- Aligned edges. Every element sits on a shared line with something else.
- Real hierarchy from size and weight, not from boxes around everything.
- The same thing looks the same on every state (a button, a row, an avatar). Check "every state at once" for the odd one out.
- It reads at phone width without anything cut off, overlapping or scrolling sideways.

### 3 · Taste: does it look made by AI? (`unslop`, `design-taste-frontend`)

With `unslop`: use its list of AI signs and its order of passes (spacing, colour, icons, copy, type, layout, details) as the check, but skip its step that picks a new direction: here the Ground is the direction, so fix the signs inside it. With `design-taste-frontend`: read its anti-slop rules and apply the ones that fit an app screen; on a **website** project, also run its gate and `copy-lint` on the drawn pages. Use whichever is installed, or both.

Built-in checklist. Remove or replace, unless the Ground or the person asked for it:
- The default AI palette (purple to blue gradients, neon on near-black) and gradient text.
- Glass, glow and drop shadows on everything, cards inside cards, every element in its own rounded box.
- Emoji as icons; icons that mix sets or line weights.
- A big centred hero with three feature cards under it, on a screen that is not a landing page.
- Filler content: "Lorem ipsum", "John Doe", "Acme", fake round numbers (10,000+ users), stock praise. Use real content or plainly tagged example content.
- Decoration that says nothing: badges, pills and kickers with no job, sparkles, arrows that point nowhere.
- Every screen the same safe template. Each screen should look like it was designed for its job.

### 4 · Words: does it sound like a person? (`humanizer`)

With the skill: run it on every word a person will read in the drawn screens (labels, empty states, errors, notifications) and on the page's notes and questions.

Built-in checklist:
- No inflated words: "seamless", "effortless", "powerful", "robust", "elevate", "unlock", "delve", "journey".
- No "not just X, it's Y", no groups of three for rhythm, no em dashes as decoration, no rhetorical questions.
- Short, plain sentences. The same word for the same thing on every state (the word list on the page is the source).
- Screen text sounds like the app talking to one person; notes sound like a colleague explaining.

## Two rules the review never breaks

1. **The Ground and the decisions win.** A finding that would change the app's look or a decided answer is not fixed on its own: it becomes a **question with your pick** on the page, tagged on the states it affects. Everything else is fixed.
2. **Bounded, not a loop.** One review, fix every finding in one batch, then one recheck of only what changed. Stop there. A finding still open after the recheck goes to "Still open, and not checked".

## What it leaves

- `review.md` beside the page: one line per finding, numbered, with the state, the lens, what was wrong and what was done (*Fixed*, *Question Q4*, *Left open: why*).
- One line on the page, in `REVIEW` (the template shows it under the header): the lenses run, how many fixed, how many became questions. Example: *"Reviewed by a fresh agent: UX, craft, taste, words. 14 fixed, 2 became questions."*
- Anything the review could not check (a real device, a screen reader, real data) is listed in "Still open, and not checked".

**Done when** all four lenses ran, every finding is Fixed, a Question, or Left open with a reason, the recheck passed, and `review.md` exists.
