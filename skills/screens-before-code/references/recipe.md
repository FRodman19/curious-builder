# The feature page, part by part

The model page is a chat panel designed in 72 states across 9 groups. One panel was drawn at its real size with the shipped app's own stylesheet, stepped through state by state, and decided by number before any code. Every part below earned its place on a real page. [templates/feature.html](../templates/feature.html) already has all of them; you fill its data block.

## Contents
1. Header · 2. Done when · 3. Today first · 4. How the good ones do it · 5. The stage · 6. Groups · 7. Rules every state follows · 8. Every state at once · 9. Flows, failures, build list · 10. Questions, then Not checked

## 1 · Header
- An eyebrow: app · feature · date · "a plan, nothing is built".
- The title is one plain sentence saying what the person can now do. Not a feature name.
- One short paragraph that ends with the ask: *"Step through it and tell me the number of any state that is off."*
- A facts row the page counts for itself: number of states, number of groups, how many use real content, the frame size ("Panel 300 × 538, as on a 1440 × 920 window").
- Links to the befores, the research, the Ground and the App map.
- **Section tabs** right under the header, staying at the top while the person scrolls: States, Rules, All states, Research, Flows, When it goes wrong, Contract, What gets built, Words, Questions, Still open. One tab per section that has content, with a count where it helps (states, open questions), and the current section lit. The template builds them; never remove them. A tab jumps straight to its section, landing just under the tabs, with no animation to interrupt. A long page is read by jumping, not by scrolling.

## 2 · Done when
One sentence in a dark band: the whole job, as one thing a person does from start to finish on the real product, and what they get. If you cannot write it, the grilling is not finished.

## 3 · Today first
What the product does now, measured, not remembered. Each state carries a **Today** line ("12 cards in two folds; 3 fit at 1440 × 920"). For a brand-new product, Today is what people do instead (another app, a spreadsheet, nothing), or "New".

## 4 · How the good ones do it
Two or three real products that solve the same thing: what they get right and what we take. Keep it short and specific. Leave it out for a fix.

## 5 · The stage
Three columns:
- **Left, the journey.** Groups, each with numbered states. Click to jump; the current state is highlighted.
- **Middle, the screen.** At its real size, drawn with the Ground's styles (the template paints each state inside its own sealed box, so the app's CSS cannot leak into the page or the page's into the app). Back, Next, arrow keys, and a link per state (`#state-id`) so "look at #offline" works.
- **Right, the notes.** For each state:
  - **In plain words** and **For example** come first, always (see *Plain words* below)
  - **You ask** (only when the person typed or said something)
  - **What you see**: what is on screen, as a short list
  - **What you press**: the one action that moves things on
  - **Today**: how it behaves now
  - **Open**: the question this state needs answered, if any
  - Tags: *Real content* or *Example content*, the build ids, and for an app with a design system, the components and tokens this state uses

For a project with no screen, the labels change: **You send · You get back · What happens behind** (see [kinds/no-screen.md](kinds/no-screen.md)).

On a phone the journey becomes a picker above the screen and the notes go under it.

## 6 · Groups, in this order
1. **The thing itself**: what the person first meets, at rest
2. **A change, start to finish**: the main path, every step
3. **The variants**: the other ways to use it
4. **How it connects**: where it meets other features
5. **Answers that change nothing**: asked, looked, cancelled, nothing applied
6. **When it stops**: errors, refusals, too big, interrupted, undone
7. **Nothing set up yet**: first run, no connection, empty, no permission

Rename groups to fit the feature; keep the order. More than about 80 states means two feature pages, linked from the App map.

## 7 · Rules every state follows
Five to ten one-line rules that make all states one look and one behaviour. Real examples: *Two bubbles: yours on the right, the app's on the left. Nothing else is a bubble.* · *One button row: main action first and filled, second outlined, cancel as plain text.* · *Always something to press: every state that is not finished ends in the button that does the next thing.* · *Time first: any point about the video starts with its time, and the time moves the player.* Add the platform's own rules (Apple, Material) as rules here when they apply.

## 8 · Every state at once
The contact sheet: every state side by side, grouped, scaled to fit. It exists to catch the state that looks different from the rest. Pressing a tile opens that state as a preview over the page, as large as the window allows, with its plain words, ‹ › and the arrow keys to step through, and Close or Esc. The page never scrolls away: the person stays where they were on the sheet.

## 9 · Flows, failures, build list
- **The flows that must work**: F1, F2… each a numbered list of steps by real input, naming the state numbers it passes through. These are the acceptance test.
- **When it goes wrong**: a table of what happens, what the person sees (the exact words), what the product does, and the state number. Every case ends in one plain sentence and a way forward; a failed step changes nothing.
- **What gets built**: pieces with ids (prefix from the feature, `TK-01`), grouped in parts, each naming the states it covers. Filled in at hand-off, sketched at draw time.

## 10 · Words, questions, then Not checked
- **Words on this page** (`TERMS`): every technical word the page uses, each in one plain line. A reader who meets "idempotency" or "exit code" finds it here.
- **Questions for you**: numbered, each with a plain line and an example under it like the states, each worded so "yes" accepts your pick, each with **My pick** and a one-line reason. Once answered, the pick becomes **Decided, <date>: …**.
- **Still open, and not checked**: every state's Open line collected, plus anything assumed and not verified ("Nothing was sent to the real service; the error words come from its documentation"). This is what keeps the page honest.

## Plain words
The reader may never have built anything. Each state and question opens with:
- **In plain words**: what is happening or being decided, one or two short sentences, no jargon. If a word would need explaining, use a simpler word, or put it in the word list.
- **For example**: one concrete picture from everyday life, or from the person's own world (their shop, their phone, their morning). It should make the idea click, not decorate it.

Good: *In plain words:* the export stops and tells you exactly which file is missing and the command that fixes it. *For example:* a sat-nav that says "road closed, turn left in 200 m" instead of "error".
Bad: *In plain words:* non-zero exit code with structured stderr. (Still jargon.)

Read each plain line back as the person would: if they would ask "what does that mean?", rewrite it.

## Contents of a finished page
A finished page is clean and complete: every state drawn, every note filled, the plain lines on every state and question, the word list, flows, failures, build list, questions with picks, Not checked. [examples/](../examples/) holds finished pages: open one before drawing and match its level of detail.

## Drawing well
- **The review pass comes after the drawing.** A fresh reviewer checks every state for UX, craft, taste and words before the person sees the page ([review-pass.md](review-pass.md)). Draw well anyway: the pass catches what slipped, it is not the plan.
- **Never name a helper `top`, `parent`, `self`, `name`, `status`, `length`, `origin`, `history` or `location`.** The data block runs as a top-level script; those names belong to the browser window, the script stops at the first line, and the page is blank with no syntax error. Twice in testing a helper called `top` broke a whole page. `node --check` does not catch it: open the page in a browser.
- **Link files, not folders, and only pages that exist.** Write `../list-20261202/index.html`; a bare folder link opened from a file shows a folder listing. A Planned screen on the map gets no link until its page is drawn.
- **Real size, real look.** A sketch-style mock is a failure when the app has a Ground. When it has none yet, make the Ground first.
- **Show, don't tell.** When the feature changes something (a timeline, a list, a total), draw the change, labelled, not a sentence about it.
- **Real content** from the real product or a real test where it exists; anything invented is tagged *Example content*.
- **Motion, sound, speed.** Animate a state that moves. Give sound a play button. Put a speed target in the flow with how it is measured ("plan in under 15 s, timed from Send").
- **Small text stays crisp.** Draw text as text, never as a picture of text.
