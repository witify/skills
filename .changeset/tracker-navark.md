---
"witify-skills": minor
---

The tracker skills now use **Navark** by default instead of ClickUp, which Witify no longer uses; Linear stays available when you say so or the project's agent instructions name it. `sentry-fix` files a Navark issue, names its branch and its commit trailer after the issue (`fix/acme-erp-22v-order-copy-WIT-123`, `Navark: WIT-123`), and links the PR to the issue. `to-spec`, `to-tickets`, `ship`, `code-review`, `qa-path`, `release-checklist`, `pr-summary`, `loom`, and `witify-doctor` read and write Navark issues the same way. Add the server with `claude mcp add --transport http navark https://navark.app/mcp/navark` (or `codex mcp add navark --url https://navark.app/mcp/navark`).
