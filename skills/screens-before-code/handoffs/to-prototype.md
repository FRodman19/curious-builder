# When to prototype, and how

A drawing answers "what does it look like in each state". Some questions it cannot answer:

| Kind | Example | Prototype |
|---|---|---|
| **Feel** | how a camera push-in eases, whether a drag feels right, how fast a list scrolls | a live control the person can move |
| **Logic** | two phones editing one list at once, undo after a long chain, a sync after being offline | a state machine they can push through hard cases |
| **Look** | two layouts the person cannot choose between from pictures | the variants on the real page, switchable |

**Advise one before the build** when the feature looks complicated, when the person is unsure how it will work, or when it plugs into the main app and could disturb what already works. Put it as a question with your pick: *"Two phones editing at once is hard to judge from drawings. Prototype that first? My pick: yes, about an hour, throwaway."*

**Run it with Matt Pocock's `prototype` skill** when installed: it picks the logic branch (a single HTML file the person can drive) or the UI branch (variants on one route), and keeps the code throwaway. If it is not installed, name the question, point to his skill (`claude plugin install mattpocock-skills@claude-plugins-official`), and let the person choose to install it or skip.

**Bring the answer back.** The prototype's verdict goes on the page: the question becomes **Decided, <date>: <verdict>, from the prototype**, and any state it changed is redrawn. The prototype's code stays out of the main branch.

**Sharing it.** Publish the prototype next to the pages it answers, linked from **All pages** and from the feature page header. Name its folder after what it tests (`two-phones/`), never `prototype/`: artifact hosting refuses that name.
