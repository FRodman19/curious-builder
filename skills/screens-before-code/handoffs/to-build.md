# Hand-off, and close

This skill does not build. It turns the decided page into something any builder can follow, and comes back at the end to check.

## The build list
Write `build.md` beside the page (and fill the page's "What gets built" section from the same list, so they agree):

| Id | Piece | States it covers | Tier | Status |
|---|---|---|---|---|
| TK-01 | Empty list | 1, 2 | mid | to do |

- One piece per thing a builder can finish and check alone. Every state appears in at least one piece; a state in no piece is a gap.
- Ids use a short prefix from the feature, numbered.
- **Tier** comes from [../MODELS.md](../MODELS.md), or the project's own model names when its house rules give them.
- Order the pieces in parts: the engine or data first, then the screens, then proof.
- Name what existing code is reused and what must not break.

## Name the next step
Pick the one that fits the project and say it:
- the project's own build process (its house rules say which)
- Matt Pocock's `to-spec` then `to-tickets` then `implement`, when installed
- otherwise: "give `build.md` and this page to your builder, one piece at a time"

## Close, after the build
1. Run the real thing: simulator, phone, browser, terminal.
2. Walk the page's flows (F1, F2…) by real input, and check every state against its number. Take a screenshot or capture per state.
3. Fill **Planned against built** on the page: each state Built, or Different with the reason.
4. Mark the screens Built on the App map.

Done when every state is ticked or explained.
