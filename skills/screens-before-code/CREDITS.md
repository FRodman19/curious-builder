# Credits

**Screens Before Code** is Frank's method (Curious Builder): the whole app designed in HTML with AI, every screen and every state, before any app code is written.

## Matt Pocock

This skill is the middle of three steps, and the first and third are Matt Pocock's:

- **grilling**: the relentless interview that settles every decision before anything is drawn. Step 2 of the run.
- **prototype**: throwaway code that answers the question a drawing cannot (logic you have to feel, or looks still split). Step 7.
- **to-spec**, **to-tickets**, **implement**: one way to carry a decided page into code after the hand-off.

Install them in Claude Code with one command:

```
claude plugin install mattpocock-skills@claude-plugins-official
```

Source: https://github.com/mattpocock/skills · newsletter: https://www.aihero.dev/s/skills-newsletter

[references/grilling.md](references/grilling.md) holds a copy of his `grilling` skill, used only when his skills cannot be installed, so this skill never stops dead. It is used under his MIT licence, reproduced here:

```
MIT License

Copyright (c) 2026 Matt Pocock

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## The review pass

[references/review-pass.md](references/review-pass.md) asks five other people's skills to review every page when they are installed. Their text is not copied here; the built-in checklists are our own short versions, used only when a skill is missing.

- **ui-ux-pro-max** (UX guidelines), by Next Level Builder: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- **impeccable** (`critique`, `audit`), by Paul Bakaus: https://github.com/pbakaus/impeccable
- **unslop** (finds and fixes AI-looking UI), by Damir Sokolovsky, CC BY 4.0: https://github.com/heydamir/unslop
- **design-taste-frontend** (tasteskill, anti-slop), by Leonxlnx: https://github.com/Leonxlnx/taste-skill
- **humanizer** (removes the signs of AI writing), by Siqi Chen: https://github.com/blader/humanizer

## Anthropic's skill-creator

This skill was written and tested with Anthropic's `skill-creator`: every test prompt was run with and without the skill before it was shared. The tests are kept beside the skill, not inside it, so a test run cannot read its own expected answers.
