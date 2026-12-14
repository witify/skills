---
"witify-skills": patch
---

`witify-docx` now sets the non-breaking spaces of Québec typography on its own: `para()`, `bullet()`, `table()`, figure captions and the subtitle go through a new `fr()` helper (before `:` `$` `%`, inside `« »`, thousands separators, no space before `?` and `!`), so content is written with plain spaces and no after-the-fact pass is needed. Such a pass used to wipe the cover: assigning `run.text` on a template run deletes the cover background and the page break after it. Placeholder and footer replacement now go through `set_text()`, which refuses those runs, and the verification step fails when page 1 lost its cover picture.
