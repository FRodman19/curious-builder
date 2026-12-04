# No screen of its own: backend, API, command line, background job

Something still reaches a person. Draw that, on the same stage, one state per outcome.

| Kind | The middle of the stage | Beside it |
|---|---|---|
| **API or backend** | A console: the request as sent and the reply as returned, status and body, one state per answer, every error its own state | The one screen where a person feels the result, if there is one |
| **Developer-only API** (no app behind it) | The same console. The person is the developer calling it | Their code calling it: a short snippet, and what their program does with each answer |
| **Command line** | The terminal: the command typed and exactly what is printed, one state per outcome | Nothing, or the file it wrote |
| **Background job** | A timeline of events, the current one highlighted | At each step, where a person would notice: a progress line, a badge, a notification |

**Plain words matter most here.** A person who is not a developer reads a console as noise. Every state's *In plain words* says what happened in human terms ("your app asked to add milk; it was added"), and *For example* ties it to something they know ("like a receipt from the till"). Status codes, headers and field names go in the drawing and the word list, never as the explanation.

**The notes change labels** (set `PAGE.rows` in the template): **You send · You get back · What happens behind · Today**.

**Every error is a state** with its exact words and what to do next. An error that does not say what to do next is a bug on the page.

**The contract** goes in a small table below the stage (`CONTRACT` in the template): each field, its type, an example, whether it is required. The data shape before and after, when the job changes stored data. The table never replaces the states.

**States these always have:** success, each invalid input, not signed in or no key, not allowed, not found, too large, too many requests, the service it depends on is down, a timeout, a retry of the same request (does it do the thing twice?), an old client calling a new version.
