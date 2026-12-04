# House rules

Optional. Add one Markdown file per project when it needs rules of its own, for example `my-app.md`.

The file's **first line says how to recognise the project**, from what the request is about, not the folder:

```
Recognise it: the request is about My App itself (its screens, its API, its admin panel).
```

Below that, write anything the skill should do differently for that project:

- where its pages live and how they are shared
- where its look comes from (a stylesheet, a design system)
- the model names to use for each tier in `MODELS.md`
- an extra step, such as checking a roadmap before starting
- how its builds are verified

When a request matches, the skill reads the file at step 1, and its rules win over the defaults. This README is never read as a rule file.
