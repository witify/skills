---
"witify-skills": minor
---

`pr-summary` no longer reports what was asked unless a ticket says it. The briefing now compares the PR with the code before it, never with the prompt that produced it: the « Demande » bullet, and any check coloured or justified by a gap with a request, appear only when a ClickUp, Linear, or Navark ticket is linked from the PR (body, branch name, commit) or given with the command. Without that formal request, the conversation with an agent, the PR title, and the commit messages are not treated as one, and the briefing only describes what changes compared to before. A linked ticket whose tracker is not connected is linked without being paraphrased.
