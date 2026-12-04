# screens-before-code

Design an app, a feature or a fix as one HTML page before any code is written. The page draws every screen and every state at its real size and in your app's own look. You decide by number ("state 14 is off"), then the build copies decisions instead of making them.

## What it does

It runs nine steps, in order. You can start at any step, and a step that is already done is never redone:

1. **Find where you are.** It reads your project: its code, its styles and any design pages it already has.
2. **Grill.** It interviews you until every decision is settled. It uses Matt Pocock's `grilling` skill, or a built-in copy if his skills aren't installed.
3. **Ground.** It sets your app's look: your real styles, or three directions to pick from if the app is new.
4. **App map.** It lays out every screen and where each one leads.
5. **Draw.** It makes a feature page: every state drawn and numbered, with the rules, what each piece does, what can go wrong, the build list, and questions with its own picks.
6. **Decide.** You answer by number, or say "go with your picks".
7. **Prototype.** It runs Matt Pocock's `prototype` skill, but only when a drawing can't answer the question.
8. **Hand off.** A build list per page, in order, with every state covered.
9. **Close.** After the build, it checks every state against its number.

Before you see any page, a **review pass** checks every drawn state through four lenses: UX, craft, taste (does it look AI-made?) and words. A fresh reviewer does it, using these skills when they are installed:
- [ui-ux-pro-max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) for UX
- [impeccable](https://github.com/pbakaus/impeccable) for craft
- [unslop](https://github.com/heydamir/unslop) or [design-taste-frontend](https://github.com/Leonxlnx/taste-skill) for taste
- [humanizer](https://github.com/blader/humanizer) for words

If one isn't installed, a short built-in checklist takes its place. Your look and your decisions always win: a finding that would change them becomes a question on the page. Each finding is listed in `review.md` beside the page.

Every card on the page says what it means "In plain words" and gives an example, and every page ends with a word list. Someone who isn't technical can decide from it.

It works for phone apps, desktop and web apps, websites, apps on several devices, AI chats, and things with no screen at all (APIs, command lines, background jobs). For those it draws what reaches a person.

## Actions

Ask for one step by name, or for nothing and it runs the whole thing from wherever your project is:

```
/screens-before-code                    the whole run
/screens-before-code grill <idea>       settle the decisions only
/screens-before-code draw checkout      the feature page, every state
/screens-before-code fix <what's wrong> a fix sheet, before and after
/screens-before-code review <page>      only the review pass
/screens-before-code handoff            the build list
```

Also `ground`, `map`, `decide`, `prototype`, `close` and `show`. In Codex it's `$screens-before-code review`. In any chat, just say it ("only review the checkout page").

## Who it is for

Anyone about to build something people will see: solo builders, small teams, and people building for a client. It is how I design every feature in my own apps before writing code.

## Install

Clone the repo and copy the skill folder into your agent's skills folder:

```bash
git clone https://github.com/FRodman19/curious-builder.git
cp -R curious-builder/skills/screens-before-code ~/.claude/skills/
```

For Codex, copy it into `~/.codex/skills/` instead. Other agents that read a `SKILL.md` work the same way.

Recommended: Matt Pocock's skills, for the grilling and prototype steps, and the five review skills linked above. In Claude Code, Pocock's skills install with:

```bash
claude plugin install mattpocock-skills@claude-plugins-official
```

## First run

Open your project and say what you want to design, in plain words: "design the checkout", "draw every state of the sign-up", "I have an app idea, let's plan it". The skill starts with questions, not a drawing.

## Seeing the pages

- **Claude with artifacts:** it publishes the pages as a private link.
- **Any tool with a terminal (Codex, Claude Code, OpenCode):** it runs a small local server (`scripts/serve.py`, Python standard library, nothing to install). It gives you an address on your computer and a board page with a live preview of every page.
- **Chat only (no terminal):** every page is one self-contained file. Download them and double-click `pages.html`.

## Examples

`examples/` holds finished pages made with the skill. Open them in a browser:

- **tandem-full-run:** a whole run on a made-up shared shopping list for two flatmates. It has the decisions, three looks, the Ground, the app map, two feature pages, a fix sheet, the logic prototype and the hand-off. Start at `pages.html`.
- Three single-feature runs: an API with no screen, a pricing website, and an API with a screen behind it.

## Make it yours

Put a file in `house-rules/` to add your own project's rules, such as its model names, where pages live or a step it must never skip. `house-rules/README.md` says how.

## Credits

The method is mine (Curious Builder). The grilling and prototype steps are Matt Pocock's ([mattpocock/skills](https://github.com/mattpocock/skills), MIT). See [CREDITS.md](CREDITS.md).
