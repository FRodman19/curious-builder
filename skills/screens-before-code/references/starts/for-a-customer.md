# Someone else's app (a client)

The client never sees code, paths or tool names. Everything is in their words.

**Grill in plain language.** Same rounds, same picks, no jargon: "Who opens this app first thing in the morning?" not "Define the primary persona." Ideation is part of the job: when they have an idea, not a plan, the first rounds shape the idea.

**Their brand or none:** see [new-app.md](new-app.md). Directions are drawn on their two most important screens.

**They answer on the page.** Build the page with answers on (`PAGE.answers = true` in the template):
- each question gets **Yes, take your pick** and **Something else** with a short box
- each state gets **This is off** with a line for what is wrong
- **Copy answers** puts everything they marked on the clipboard, to paste into a message, for pages that cannot save

When the page is published as a claude.ai Artifact, make the answers save on the page itself for every viewer: load the `artifact-capabilities` skill and store them in the page's database, then read them back when asked "read the answers". Elsewhere, the Copy answers button is the path.

**Share it:** a link they open on their phone. Before sending, step through it at phone width yourself.

**Follow-up:** after the walk-through, the questions they answered become Decided with the date, and the page is sent again with what changed.

**Never** put the owner's own names, folders, prices or other clients on a client's page.
