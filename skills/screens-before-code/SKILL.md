---
name: screens-before-code
description: "Screens Before Code — design an app, a feature or a fix as one HTML page that draws every screen and every state at its real size, in the project's own look, before any code is written. It grills the decisions out of the person first, then draws, then hands off to prototype and build. Use it whenever someone wants to design, plan, spec, redesign or map an app, a screen, a flow, a feature or a fix; asks how something should look or work; wants mockups of every state, a screen map, a flow page or a design system for a new app; or is about to build something people will see and nothing is designed yet. Backends, APIs, command-line tools, agents and background jobs count too: the skill draws what reaches a person. One step can be asked for by name, such as review, draw, fix or handoff."
---

# Screens Before Code

By Frank, Curious Builder. Credits: [CREDITS.md](CREDITS.md).

A person decides faster and better by pointing at "state 14 is off" than by reading a spec. So every screen and every state is drawn at its real size, in the app's real look, and decided by number **before** any code exists. The build then copies decisions instead of making them, and nothing is built twice.

The page never comes first. Decisions come first (grilling), then the drawing, then the build. A vague one-line request is the start of a grilling, never the start of a drawing.

## Actions

The person can ask for one step by name. In Claude Code they type `/screens-before-code <action>`, in Codex `$screens-before-code <action>`, and anywhere they can just say it ("only review the checkout page"). With no action, run the whole run from wherever the project is.

| Action | What it does | Steps |
|---|---|---|
| *(none)* | The whole run, starting at the first step not yet done | 1 → 9 |
| `grill <idea or feature>` | Settle the decisions and write `decisions.md`. Draws nothing | 1, 2 |
| `ground` | The look: three directions for a new app, or the Ground from its code. Then the review pass | 1, 3 |
| `map` | Every screen and how they connect | 1, 4 |
| `draw <feature>` | The feature page, every state. Grilling shrinks to a check. Then the review pass | 1, 5 |
| `fix <what is wrong>` | A fix sheet: Before and After per state. Then the review pass | 1, 5 (fix mode) |
| `review <page>` | Only the [review pass](references/review-pass.md) on a page that exists | the pass |
| `decide` | Read the person's answers, mark them Decided on the page and in `decisions.md` | 6 |
| `prototype <question>` | Matt Pocock's prototype for a question a drawing cannot answer | 7 |
| `handoff` | The build list per page, in order | 8 |
| `close` | After the build: check every state against its number | 9 |
| `show` | Show the pages: publish, serve on this computer, or give the files | Showing the pages |

Every action starts with a quick step 1, so it uses the look and decisions that exist and never redoes them. It runs only its own steps, then ends with **You are here** and what comes next. An action for a step whose input is missing (a `handoff` with nothing decided) says what is missing and offers the step that makes it.

## The run

Every run takes these steps in this order, in every kind of project. A step can be small; it is never skipped. Each step ends on something checkable, written after **Done when**.

**Start at any step.** A step that was already done, here or elsewhere, counts as done: find it, name it in one line, and move on. The person may already have grilled the feature (a `decisions.md`, a spec, an issue, a long chat), may already have a look (a Ground, a design system, a live app), or may only want the drawing: *"show me how this screen would look"*, *"draw every state of the checkout"*. Then step 1 still runs (it is how you know what is done), grilling shrinks to checking the decisions cover what the page needs, and the run starts at the step asked for. Never redo a finished step to fill in the run: gaps you find become questions with your pick on the page. The same holds the other way: someone can ask for the whole run, from an idea to the hand-off.

### 1 · Find where you are

Look before you ask. Read the project: its code, its styles or theme, its existing design pages, its README or agent notes. Then decide four things:

1. **The kind of project**, and read its file: [mobile](references/kinds/mobile.md) · [desktop or web app](references/kinds/desktop-web.md) · [website](references/kinds/website.md) · [several devices](references/kinds/multi-device.md) · [AI or chat](references/kinds/ai-chat.md) · [no screen: backend, API, command line, job](references/kinds/no-screen.md) · [anything else](references/kinds/any-other.md). A project can be two kinds (a phone app with a sync backend): read both.
2. **The starting point:**

   | Start | Read |
   |---|---|
   | New app, nothing yet, or only a brand | [starts/new-app.md](references/starts/new-app.md) |
   | Existing app, styles in its code | [starts/from-code.md](references/starts/from-code.md) |
   | New feature on an app that has a Ground | nothing extra: go to step 5 after grilling |
   | Redesign of a feature, or a fix | [starts/redesign-and-fix.md](references/starts/redesign-and-fix.md) |
   | Someone else's app (a client) | [starts/for-a-customer.md](references/starts/for-a-customer.md) |

3. **Which page is next:** Ground, App map, feature page or fix sheet (see [The four pages](#the-four-pages)).
4. **The size of the grilling:** a fix is one round of two questions; a feature is rounds until every branch is settled; a new app is the full grilling, starting with who it is for and what they would search to find it.

Also check two things:
- **House rules.** If [house-rules/](house-rules/) holds a file for the project **the request is about** (its first line says how to recognise it), read it now. It can add steps, such as a roadmap gate, and its rules win over the defaults here. Go by what is being designed, not by the folder you happen to be working in: a new, separate idea raised while sitting in one project's folder is not that project.
- **Matt Pocock's skills.** Look in your skill list for `grilling` and `prototype` (often `mattpocock-skills:grilling`).

**Done when** your first lines say, in plain words: the kind, the start, what is already done, the page that comes next and the grilling size. Example: *"This is a new feature on an existing phone app with its look in the code. Decisions are already in the spec you linked, so grilling is only a check. Next is a feature page."*

### 2 · Grill

If `grilling` is installed, invoke it, giving it what step 1 found. If it is not: say once, *"This works best with Matt Pocock's skills (grilling and prototype). Install them with `claude plugin install mattpocock-skills@claude-plugins-official`."* If the person cannot or will not, run the built-in copy in [references/grilling.md](references/grilling.md), with its credit line.

Whichever runs, make sure the tree covers what the page will need:
- who the person is, what they are trying to get done, and where they start (the real first screen, not the feature's first screen)
- every path through it, including the ones that change nothing
- every way it stops: no connection, nothing set up, refused, empty, too big, interrupted, undone
- what exists today, and what must not break
- for a project with no screen, or a kind not on the list: the three questions in [kinds/any-other.md](references/kinds/any-other.md)

Facts are your job: look them up, never ask the person for what the project can tell you. Decisions are theirs.

**Done when** nothing on the tree is open or silently assumed, the person confirms, and the decisions are written to `decisions.md` beside where the page will live. Anything the person wants to leave open becomes a question with your pick on the page.

**When the person says the grilling is done** ("I've been grilled", "go with your picks", "draw it"), believe them and go to drawing in this same reply. Write what they gave you to `decisions.md`, and turn every gap you still see into a question with your pick on the page, tagged on the states it affects. Never answer "draw it" with another round of questions: the page is where the remaining questions get decided, by number. The one exception is a request that contradicts the real project (it asks for something the product cannot do, or that the code shows does not exist). Then stop, say what clashes in one or two lines, and ask that single question.

### 3 · Ground, if the app has none

The Ground is the app's look as a page: colour, type, spacing, the components drawn live. Every later page takes its styles from it, so pages always look like the app. Follow the start file from step 1 and [templates/ground.html](templates/ground.html).

Before the person sees the directions or the Ground, run [the review pass](references/review-pass.md) on them.

**Done when** the Ground page exists, its review pass is done, and the person has picked or confirmed it.

### 4 · App map, if the app has none

Every screen of the app and how they connect, each with its status (Designed · Decided · Building · Built) and a link to its feature page. Use [templates/map.html](templates/map.html). For a new app this is the first page the person really reads. For an existing app without one, draw only the screens around the feature now; the map grows feature by feature.

**Done when** every screen the feature touches is on the map.

### 5 · Draw

Read [references/recipe.md](references/recipe.md) before drawing: it is the anatomy of the page, the order of the groups, the notes beside each state and the sections below the stage. Copy [templates/feature.html](templates/feature.html) and fill its data block. A fix uses the same template in fix mode (see [starts/redesign-and-fix.md](references/starts/redesign-and-fix.md)).

- Draw in the Ground's real styles, at real size, with real content where it exists. Tag each state *Real content* or *Example content*.
- Every decision from grilling becomes one or more numbered states. Every way it stops is a state in the "When it stops" group.
- A question grilling left open is a **question with your pick**, never a guess drawn as fact.
- Flag any question a drawing cannot answer as *Needs a prototype*: **feel** (a drag, a camera move), **logic** (two devices at once, an undo), or **look** (two layouts still split). See [handoffs/to-prototype.md](handoffs/to-prototype.md).

Check it before anyone sees it: open the page in a browser, step through every state, look at "every state at once" to see it is one look, and load it at phone width.

Then run **[the review pass](references/review-pass.md)**: a fresh reviewer looks at every drawn state through four lenses (UX with `ui-ux-pro-max`, craft with `impeccable`, taste with `unslop` or `design-taste-frontend`, words with `humanizer`, or the built-in checklists when one is not installed). Fix the findings in one batch, recheck once, and fill `REVIEW` on the page. A fix sheet gets the same pass. Then show it: see **Showing the pages**.

**Done when** every decision is on a numbered state, every failure has a state, the page passes the check above, the review pass is done (`review.md` beside the page, `REVIEW` filled), and the person has the link or the file path.

### 6 · Decide

The person answers by number. Redraw any state they call off, on the page, not in code. Mark each answered question *Decided* with the date. On a page someone else reads, their answers may come from the page itself (see [starts/for-a-customer.md](references/starts/for-a-customer.md)).

**Done when** no question is open, or the person says "go with your picks", which marks every pick Decided.

### 7 · Prototype, when advised

Before the build, say plainly when a prototype should come first: the feature looks complicated, the person is unsure how it will work, or it plugs into the main app and could disturb what already works. Put it to them as a question with your pick. If they agree, follow [handoffs/to-prototype.md](handoffs/to-prototype.md).

**Done when** each *Needs a prototype* question has a verdict on the page, or the person chose to skip it.

### 8 · Hand off

Turn the decided page into a build list beside it and name the next step. Follow [handoffs/to-build.md](handoffs/to-build.md). This skill does not build.

**Done when** the build list exists, every state maps to at least one piece, and the person knows exactly what to run next.

### 9 · Close, after the build

Come back when the build is done. Check every state on the real thing (simulator, phone, browser, terminal) against its number. Fill *Planned against built* on the page and mark the screen Built on the App map.

**Done when** every state is ticked Built, or listed with the reason it differs.

## You are here

End **every** reply in a run with one line, so nobody is left wondering what to do next:

> **You are here:** Draw (5 of 9) · **Next:** answer the questions by number, or say "go with your picks".

## The four pages

| Page | How many | What it holds |
|---|---|---|
| Ground | one per app | The look: colours, type, spacing, components drawn live. All other pages load their styles from it |
| App map | one per app | Every screen, how they connect, each one's status and link |
| Feature page | one per feature | Every state of one feature at real size: the recipe |
| Fix sheet | one per fix or batch | Only the states the fix touches, Before and After |

**Keep everything.** Never delete a page, a round or its decisions. A new round is the same folder updated in place (the decisions log keeps the history) or a new dated folder; old pages stay. They are the record of why the product looks the way it does, and the examples people learn the method from.

**The bar for a finished page** is in [examples/](examples/): open one before you draw and match its level of detail.

**Where pages live.** Use the project's own design folder if it has one. Otherwise `screens/` at the project root: `screens/ground/`, `screens/map/`, `screens/<feature>-<yyyymmdd>/`, `screens/fix-<name>-<yyyymmdd>/`, each with its `index.html` and `decisions.md`. Pictures sit beside the page as files, never embedded, so pages stay light.

**Showing the pages.** The pages are plain HTML files and never depend on one tool. Use the first of these that the tool you are running in can do, and say which in one line:
1. **It can publish pages** (Claude's Artifacts, or a host the project already uses): publish the `screens/` folder as one link that opens `index.html`.
2. **It has a terminal** (Claude Code without Artifacts, Codex, OpenCode, Cursor, any agent CLI): run `python3 <this skill>/scripts/serve.py screens --open` and give the address it prints. It shows the folder on this computer only, on the first free port from 8400. `pages.html` is the board: every page as a card with a live preview, by step ([templates/pages.html](templates/pages.html)).
3. **Chat only, no terminal** (ChatGPT, a web chat): give each page as one file to download and open by double-click. A chat canvas that previews HTML can show one page at a time.

So that 3 always works, every page stands alone: paste the Ground's CSS into the page (`#appcss`) as well as pointing at `ground.css`, keep data inside the page, and never fetch a local file the page needs to draw. Fonts from the web may fall back to system fonts offline; the page must still read well. Links between pages name the file (`../list-20261202/index.html`, never `../list-20261202/`): a folder link opened from a file shows a folder listing. Link only pages that exist; a Planned screen has no link until its page is drawn.

**What opens first.** When the pages are shared as one link, it opens on the feature page being decided now, not on a list of steps: that page holds the states, the questions with picks and links to everything else. Keep a `pages.html` board ([templates/pages.html](templates/pages.html)) with every page in the order it was made (decisions, Ground, map, each feature and fix, prototype, hand-off), each with its status and a live preview, and put an **All pages** link first in every feature page's header (`PAGE.links`). The link's `index.html` points at the page being decided; move it when the next one is drawn.

## Models

Which model does what is in [MODELS.md](MODELS.md): the strongest model the person has draws the page and does the grilling.

## Words on the page

The page is read by people who have never built software: a client, a founder, a viewer on their phone. If they cannot follow a state, they cannot decide it, and the whole method fails. So:

- **Every state and every question opens with two lines.** **In plain words**: what is happening or being decided, in one or two short sentences a twelve-year-old would follow. **For example**: one concrete picture from everyday life or from the person's own world. Then come the screen and the details.
  - A state, an API refusing a repeated request: *In plain words:* the app asked twice by mistake, and the second ask is ignored so the item is not added twice. *For example:* pressing the lift button five times still calls one lift.
  - A question, about exit codes: *In plain words:* when the export stops, should it tell other programs why, with a number? *For example:* like a delivery note saying "returned: wrong address" instead of only "not delivered".
- **Every technical word gets explained once,** in the page's word list ("Words on this page"), in one plain line. Use the plain word in the notes whenever one exists ("the reply", not "the response payload").
- **Name things by what people see** in the app ("notifications", not "webhook config").
- **Every error state says** what went wrong and what to do next, in the words the person will actually read.
- **Numbers are real** or marked as examples.

This holds for every kind of project, and matters most for the ones with no screen: an API, a command line or a background job is where a non-technical reader gets lost first.
