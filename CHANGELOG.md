# witify-skills

## 3.10.0

### Minor Changes

- [#58](https://github.com/witify/skills/pull/58) [`a445ca0`](https://github.com/witify/skills/commit/a445ca088feab788c948e1e06112c09a50249535) Thanks [@francoislevesque](https://github.com/francoislevesque)! - The tracker skills now use **Navark** by default instead of ClickUp, which Witify no longer uses; Linear stays available when you say so or the project's agent instructions name it. `sentry-fix` files a Navark issue, names its branch and its commit trailer after the issue (`fix/acme-erp-22v-order-copy-WIT-123`, `Navark: WIT-123`), and links the PR to the issue. `to-spec`, `to-tickets`, `ship`, `code-review`, `qa-path`, `release-checklist`, `pr-summary`, `loom`, and `witify-doctor` read and write Navark issues the same way. Add the server with `claude mcp add --transport http navark https://navark.app/mcp/navark` (or `codex mcp add navark --url https://navark.app/mcp/navark`).

### Patch Changes

- [#55](https://github.com/witify/skills/pull/55) [`d53c59f`](https://github.com/witify/skills/commit/d53c59f66bbc5d32357c2a1e9d05302aa406185f) Thanks [@francoislevesque](https://github.com/francoislevesque)! - `witify-docx` now sets the non-breaking spaces of Québec typography on its own: `para()`, `bullet()`, `table()`, figure captions and the subtitle go through a new `fr()` helper (before `:` `$` `%`, inside `« »`, thousands separators, no space before `?` and `!`), so content is written with plain spaces and no after-the-fact pass is needed. Such a pass used to wipe the cover: assigning `run.text` on a template run deletes the cover background and the page break after it. Placeholder and footer replacement now go through `set_text()`, which refuses those runs, and the verification step fails when page 1 lost its cover picture.

## 3.9.0

### Minor Changes

- [#53](https://github.com/witify/skills/pull/53) [`f925350`](https://github.com/witify/skills/commit/f92535061a64507e98db72d642876ed279aee153) Thanks [@francoislevesque](https://github.com/francoislevesque)! - `migrate-forge-server` now finds the third parties that only accept the old server's IP. The inventory lists every external service the app calls from the server and gives each a read-only probe; the rehearsal runs the probes from the old and the new server and shows the two answers side by side. A service refused from the new server alone has an IP allowlist (a Google API key restricted to IP addresses, a payment gateway, a partner's SFTP, a remote database's firewall): you add the new IP before the real transfer, which is blocked until the probe passes or you accept the gap. The last phase re-runs the probes on the production site and reminds you to remove the old IP when the old server is archived. Before this, such a service kept refusing the new server after the migration and nothing said so.

## 3.8.0

### Minor Changes

- [#42](https://github.com/witify/skills/pull/42) [`f7e46ae`](https://github.com/witify/skills/commit/f7e46ae0e3c61d87e18f6798e81e33824cf13ff4) Thanks [@NicolasSacC](https://github.com/NicolasSacC)! - New `qa-path` skill (user-invoked, `/qa-path`). It writes the document a human walks the app with: ordered journeys through the interface, each with numbered steps in the screen's own words, the behaviour the reader should observe, and numbered questions they answer back by email or in Word. It covers a whole project (the discovery guide a client receives with a new version, built one page first: what the version delivers with sourced numbers and the six changes that matter, the real vocabulary changes in one table, what comes later, the paths, which migrated records to compare, how to answer, and an appendix of every question; the data cases to settle together go to a separate document, and the guide holds a word budget the skill checks), a branch (what the change alters, plus the screens around it), or one feature, and decides the scope from the invocation without asking. It writes from the requirements on the tracker and from the app as it is: every label is confirmed in the templates or translations before a step names it, every number comes from the import report, the database, or the spec, and anything unsourced is marked `À confirmer`. The Markdown lands in `qa/<slug>.md`, uncommitted, and a client-facing path is rendered through `witify-docx` in the `witify-writing-style` voice. One plugin eval covers it: pointed at a ticket with no tracker MCP server, it stops and points at the install step instead of inventing the requirements.

- [#52](https://github.com/witify/skills/pull/52) [`0adbe65`](https://github.com/witify/skills/commit/0adbe6573d69dd1770a6dc242138bf3a0f8f2b7b) Thanks [@NicolasSacC](https://github.com/NicolasSacC)! - `pr-summary` no longer reports what was asked unless a ticket says it. The briefing now compares the PR with the code before it, never with the prompt that produced it: the « Demande » bullet, and any check coloured or justified by a gap with a request, appear only when a ClickUp, Linear, or Navark ticket is linked from the PR (body, branch name, commit) or given with the command. Without that formal request, the conversation with an agent, the PR title, and the commit messages are not treated as one, and the briefing only describes what changes compared to before. A linked ticket whose tracker is not connected is linked without being paraphrased.

- [#43](https://github.com/witify/skills/pull/43) [`8263250`](https://github.com/witify/skills/commit/82632504017b2939502237f9308dee553f892cb8) Thanks [@NicolasSacC](https://github.com/NicolasSacC)! - New `release-checklist` skill (user-invoked, `/release-checklist`). It writes the go/no-go checklist for a production deployment from one prompt: chronological phases of one-line checkboxes owned by the dev team, blocking and non-blocking criteria with thresholds, the decision rule (go, decide again, no-go), the witness records to compare after a data import, and a first draft of every email, client request, and rollback plan. It tells a cutover from a legacy system, the launch of a new app, and the release of a big feature apart from the repo and the invocation, keeps only the phases each one earns, and marks every unsourced value `À confirmer` for the human review. The Markdown lands in `qa/release-checklist-<slug>.md`, uncommitted, and renders through `witify-docx` on request.

## 3.7.1

### Patch Changes

- [#49](https://github.com/witify/skills/pull/49) [`850fe62`](https://github.com/witify/skills/commit/850fe629b4ad3741b1aa2f73a8c8cf658c1cd128) Thanks [@francoislevesque](https://github.com/francoislevesque)! - `migrate-deploy-branches` now takes the default branch out of the check workflows (tests, Larastan, Pint, frontend) when a project joins the release flow, so checks run on `dev` only. The release pull request already brings the default branch the tree `dev` checked, and the runs it triggered waited for an approval, then failed at the merge.

## 3.7.0

### Minor Changes

- [#41](https://github.com/witify/skills/pull/41) [`536d659`](https://github.com/witify/skills/commit/536d659ec93f2fd08f397568ed5947c2a58c801e) Thanks [@NicolasSacC](https://github.com/NicolasSacC)! - New `pr-summary` skill (user-invoked, `/pr-summary`). It writes the briefing a reviewer reads before opening the code of a GitHub PR and posts it at the top of the PR description, in four short bulleted sections: what the PR changes and why; the features to validate by hand, each with a priority (🔴 must look, 🟡 worth a look, 🟢 covered by tests); a side-by-side before/after video of every visual change, captioned with what changed and framing the changed element; and the impacts to flag (breaking changes, migrations, config and env, permissions, dependencies). It is always written in French, and from the whole PR rather than the author's description. The videos are recorded with Claude in Chrome on the base commit first, then on the PR head, merged into one mp4 by a script the skill carries (ffmpeg, with a GIF fallback), and uploaded into the PR through the extension, the one route that needs no human; without it the briefing ships without them and says so. The briefing sits between markers, so re-running replaces it, keeps the reviewer's ticks, and leaves the rest of the description intact.

- [#48](https://github.com/witify/skills/pull/48) [`a5adab0`](https://github.com/witify/skills/commit/a5adab0b668a6bca537b5aec66a654306b9ee08b) Thanks [@francoislevesque](https://github.com/francoislevesque)! - `migrate-deploy-branches` now writes a small caller of the shared Deploy branch workflow of witify/workflows instead of copying the build steps into each project: the build command, the built paths, composer and the Node version become inputs, and a fix to the build lands once for every project. It also covers Laravel Mix projects, the Laravel Pint auto-commit, a dry run before merging, and ends by pointing at the release flow (release pull request, organization rulesets).

- [#47](https://github.com/witify/skills/pull/47) [`f0129bd`](https://github.com/witify/skills/commit/f0129bdb4862e84fc7293c251818802bd1108c11) Thanks [@tibou-tech](https://github.com/tibou-tech)! - New `sentry-fix` skill (model-invoked, fires on a sentry.io link or a Sentry short ID). It takes a Sentry issue to a reviewed PR: it reads the issue, finds the cause, reproduces the error in a test that fails without the fix, fixes it, then, after your go, files the ClickUp task, commits with `Fixes <SHORT-ID>`, opens one PR per fix, and resolves the issue in Sentry with a comment pointing at the PR. The `Fixes` line is what makes the fix appear as an intervention in the Witify client portal, so the skill enforces it and explains the traps that hide a fix from the client: the short ID after a `-` in a branch name, a squash merge that drops the line, a fix pushed straight to `dev`, or a fix stacked on another unmerged branch.

## 3.6.0

### Minor Changes

- [#39](https://github.com/witify/skills/pull/39) [`68a4ea3`](https://github.com/witify/skills/commit/68a4ea38668fa82b611c1f2aed8c491f56718d42) Thanks [@francoislevesque](https://github.com/francoislevesque)! - `ship` no longer duplicates Auto-fix in the Claude desktop app: while Auto-fix is on for the PR, the app owns CI failures, merge conflicts, and review comments, so `ship` runs no feedback waves, polls nothing, and only handles the events the app wakes it with. The five waves still run when the app refuses the switch, and outside the app.

- [`3ae39bb`](https://github.com/witify/skills/commit/3ae39bbb4b70b11a41f33c37008c9104d29a9697) Thanks [@francoislevesque](https://github.com/francoislevesque)! - `ship` now says when to work in an isolated copy of the site, and how to wait for CI and Codex in the Claude desktop app: it uses the `ccd_pr` tools and the monitor in place of `gh pr checks --watch`, and it reports the exact state if the app refuses the monitor.

### Patch Changes

- [#40](https://github.com/witify/skills/pull/40) [`5da38c7`](https://github.com/witify/skills/commit/5da38c7583f83040bdbb9abd6d5dbca68560c2b4) Thanks [@francoislevesque](https://github.com/francoislevesque)! - `sprintify-ui` now documents `BaseLightbox` (sprintify-ui 0.12.34), the full-screen image viewer, in the media catalog and the key component reference.

## 3.5.0

### Minor Changes

- [`9eb4a9c`](https://github.com/witify/skills/commit/9eb4a9ca6e800367c4778177daf6a692944c9627) Thanks [@francoislevesque](https://github.com/francoislevesque)! - `frontend-development`: every button gets an explicit `type`. A button with no `type` inside a form submits it on click, so anything that is not the form's submit now gets `type="button"`. `sprintify-ui` now notes that `BaseButton`'s `type` defaults to `"submit"`.

### Patch Changes

- [#37](https://github.com/witify/skills/pull/37) [`a58fa3e`](https://github.com/witify/skills/commit/a58fa3e3dae4331cf4fa38663732a3f14249fd2f) Thanks [@francoislevesque](https://github.com/francoislevesque)! - `code-review`: the Standards axis now names `CLAUDE.md`, `AGENTS.md` and `.ai/guidelines/` as sources, and includes each skill in `.ai/skills/` whose topic matches the diff. A rule that moves from the guidelines to a skill stays in the review.

## 3.4.0

### Minor Changes

- [#34](https://github.com/witify/skills/pull/34) [`573c052`](https://github.com/witify/skills/commit/573c052c413dbe52dcc425f0fd27804899e035b5) Thanks [@francoislevesque](https://github.com/francoislevesque)! - New `migrate-forge-server` skill: move a Laravel site from an obsolete Forge server to a new one through the Forge API. Upgrade branch with deep verification (PHP 8.3, MySQL 8.4, Node), new server and site, `.env` and deploy script carried over, rehearsal data transfer on `*.on-forge.com`, real cutover with the old site down, cron/daemons/integrations moved, DNS switch on the Witify A record, SSL without a gap. Phase by phase, each ending at a checkpoint. Nine phases with a fixed banner, a fixed checkpoint layout (result table, one 🟢/🟡/🔴 status line, next phase in plain French, one question), the DNS change asked at one explicit moment, a `reader` MySQL user with a generated password stored with the other server secrets, zero-downtime and push-to-deploy on by default, and the copied certificate removed once Let's Encrypt is active.

## 3.3.2

### Patch Changes

- [`202f7bf`](https://github.com/witify/skills/commit/202f7bf32d6931e2dadbe54f23f632b5a09a63db) Thanks [@francoislevesque](https://github.com/francoislevesque)! - `ship` milestone banners now actually show up: the skill requires each banner to be written as visible reply text before the milestone's tool calls. Before, the model could skip it, keep it in its thinking, or replace it with a one-line status sentence, so the boxed `🎫 TICKET n / m` banner never appeared in the transcript.

## 3.3.1

### Patch Changes

- [`4a25b7b`](https://github.com/witify/skills/commit/4a25b7b6fbad650dcab48ce469a267c623ddf8b6) Thanks [@francoislevesque](https://github.com/francoislevesque)! - `witify-writing-style`: hours are written glued to the number (`2h`, `0,5h`, `1h30`), no longer with a space (`2 h`).

## 3.3.0

### Minor Changes

- [`54cdc3b`](https://github.com/witify/skills/commit/54cdc3bdbeb6c7435f735935ad8cdcb98c67b711) Thanks [@francoislevesque](https://github.com/francoislevesque)! - `ship` now prints a boxed banner at each milestone of a run, so the transcript can be scanned without reading the sub-agent chatter: when a ticket starts (`🎫 TICKET n / m`, with the previous ticket's result and the tickets left), when the PR opens (`🚀 PR OUVERTE`, double-lined, with the PR link), and at each Codex wave as the review starts (`👀`), as its findings are fixed (`🔧`, with the fixed, rejected and deferred counts) and when Codex approves (`👍`). A repo without Codex gets a single `⏱` banner when the 15-minute wait runs out.

## 3.2.0

### Minor Changes

- [`26d452c`](https://github.com/witify/skills/commit/26d452c3d3f88d3326e90ec0aae5967eb1d62b9f) Thanks [@francoislevesque](https://github.com/francoislevesque)! - `ship` and `to-tickets` now agree on one way to ship: a ticket set is always one branch and one PR, worked in blocking order. `to-tickets` no longer asks "split PRs or one PR?" and no longer sets a `single-pr` / `split-pr` label on the parent; the parent's title is simply written to be the PR title, and `ship` now uses it as such and hands every implement sub-agent the parent's description, where the set's shared decisions live.

  `ship` also closes a few gaps. It waits at most 15 minutes per feedback wave for Codex and runs CI-only when Codex never reacts, instead of waiting forever on a repo without it. It stops on a dirty working tree rather than stash or commit work it did not make. Its commits follow the repo's own convention and always name the ticket, with review fixes marked `review:` as `fix-review` does. "Analysis only" is now defined: the tickets are still built and the PR opened, but every finding is judged and reported rather than applied. The concurrency rule no longer names a specific repo: `ship` reads the project's domain once per session, treats booking, inventory, sales, payments, queues, collaborative editing and public-crowd domains as ones where race-condition findings are worth fixing, and asks once when the domain is unclear. The README entries for both skills, which still described the old fix-policy question and three-wave loop, are brought in line.

  Three plugin evals cover `ship`: it stops cleanly without a tracker MCP server, it never asks the user to choose a fix policy, and it names its branch `feat/<ticket-id>-<slug>`.

## 3.1.0

### Minor Changes

- [`b05709d`](https://github.com/witify/skills/commit/b05709de02fcad9ab373acb21011a0e8ce033bcf) Thanks [@francoislevesque](https://github.com/francoislevesque)! - `ship` now builds for the long term and runs with less ceremony. The implement sub-agent's brief tells it to search the repo for existing code before writing any and to keep shared logic in the place the repo already centralizes it; the review sub-agent adds a **reinvented wheel** check that compares the diff to the existing code, and any duplicate or bypass of an existing abstraction is a P2 that gets fixed. The fix-policy question at the start is gone: every real, relevant finding worth doing is fixed by default, and the feedback loop runs for up to five waves instead of three. "Worth doing" is now spelled out: rare edge cases, busywork, decisions already made, and concurrency hardening a project does not need are rejected with the reason recorded; most projects rarely have two users on one resource at once, `statim` is the known exception, and the skill asks once for the expected concurrency when the project is unclear. Tickets move to in-progress when their build starts and to in-review when the PR opens, using the statuses the tracker actually offers, and are never marked done.

## 3.0.0

### Major Changes

- [#27](https://github.com/witify/skills/pull/27) [`ae4a999`](https://github.com/witify/skills/commit/ae4a999a802643b1eeddef4a9c7081900e223d0f) Thanks [@francoislevesque](https://github.com/francoislevesque)! - The plugin drops every skill that was a copy, or a near copy, of mattpocock/skills, and the setup step with them. Removed from engineering: `ask-witify`, `codebase-design`, `diagnosing-bugs`, `domain-modeling`, `grill-with-docs`, `implement`, `improve-codebase-architecture`, `prototype`, `research`, `resolving-merge-conflicts`, `setup-witify-skills`, `tdd`, `triage`, `wayfinder`, `wizard`. Removed from productivity: `grill-me`, `grilling`, `handoff`, `teach`, `to-questionnaire`, `writing-for-agents`. The unpublished drafts `claude-handoff`, `implement-spec`, `loop-me`, `retro`, and `wait-what` are gone too. Install them from the upstream repo if you still want them.

  `to-spec` and `to-tickets` stay and no longer depend on `/setup-witify-skills`: they publish straight to **ClickUp** by default, or to **Linear** when you say so or the project's agent instructions name it, always over the tracker's MCP server. If the server isn't connected, the skill stops and tells you how to add it; there is no local-file fallback and no triage label. `to-tickets` now always files its tickets as sub-tasks of a parent (the spec, or one it creates) with native blocking dependencies, and still records the PR mode on that parent. `code-review` stays, with the same tracker rule in place of the setup pointer. `ship` fetches its tickets the same way, still runs `/code-review` per ticket, and drives its implement sub-agents with an inline test-first instruction instead of the removed `/tdd`.

### Patch Changes

- [`1e8244d`](https://github.com/witify/skills/commit/1e8244da74c89304f60e5fa1e793f5d8123e4a39) Thanks [@francoislevesque](https://github.com/francoislevesque)! - README: the intro now says in one paragraph who the skills are for (the whole team: engineering, productivity, migrations) instead of arguing against other frameworks. The **Recommended Companions** section gives each companion a colour-coded status badge, **Essential** or **Recommended**, and opens with [mattpocock/skills](https://github.com/mattpocock/skills) as the one essential: its `grilling` / `grill-me` interview is the step before `to-spec`, and it is where the skills removed from this plugin now live.

## 2.7.0

### Minor Changes

- [#26](https://github.com/witify/skills/pull/26) [`58e2a16`](https://github.com/witify/skills/commit/58e2a166dfed5552d4a8445fc71d396b87fb0ba1) Thanks [@francoislevesque](https://github.com/francoislevesque)! - New `figma-brief` skill (productivity): write a concise brief, a prompt, for generating interface mockups with an AI design tool such as Figma Make. It spends its words on what the tool cannot guess (the business purpose of each screen, the fr-CA vocabulary, one primary action per screen, the business rules that shape the UI, how the screens link for a clickable prototype) and none on pixels, states the global conventions once, gives labels rather than data rows, and delivers the whole brief in one code block ready to paste.

- [#24](https://github.com/witify/skills/pull/24) [`db5ad9c`](https://github.com/witify/skills/commit/db5ad9c97f63c7d1738725f2329d76a57c79d37b) Thanks [@francoislevesque](https://github.com/francoislevesque)! - `witify-docx` and `witify-writing-style` join the productivity bucket, moved here from the private `witify/skills-admin` repo. Neither carries a business secret: `witify-docx` generates a Witify-branded Word document (dark cover page, Helvetica text with Archivo bold headings, logo header, paginated footer) from a committed template and verifies every rendered page, and `witify-writing-style` holds the house rules for client-facing French copy (no dashes or semicolons, one idea per sentence, Québec number and amount formats, vouvoiement, preferred terms, a final grep check). With them comes the brand's source of truth, `brand/` (tokens, fonts, logos, the diagram-design profile), the maintainer script that regenerates the docx template, and `scripts/sync-brand.sh`, which CI runs to keep the skill's generated copies equal to `brand/`. The private admin skills keep building their quotes and agreements on this template; they now depend on this plugin instead of the other way round.

## 2.6.0

### Minor Changes

- [#22](https://github.com/witify/skills/pull/22) [`f103128`](https://github.com/witify/skills/commit/f1031280f0653c7f5d99a03577a26cfd647c3a61) Thanks [@francoislevesque](https://github.com/francoislevesque)! - `fix-review` now confirms the approach before touching code: after triaging the comments, it asks one numbered question per concern, with options and a recommended one (grilling-style), lists what it plans to skip, and waits for your answers before committing, pushing, or replying. It also re-checks outdated threads against the current code (skipping those already satisfied) and recovers from a rejected push with a rebase instead of ever force-pushing.

## 2.5.0

### Minor Changes

- [`094019f`](https://github.com/witify/skills/commit/094019fa90091d504e95cdf85e61bbb160b65c4b) Thanks [@francoislevesque](https://github.com/francoislevesque)! - Moved `witify-docx` out of this repo. The skill, its template, fonts and the maintainer script that regenerates the template now live in the private `witify/skills-admin` repo (admin staff only) and ship through the `witify-skills-admin` plugin; the public `witify-skills` plugin no longer includes it. Users who relied on it here should install the private plugin instead. The `diagram-design` companion recommendation stays, since it is still what `witify-docx` draws its figures with.

### Patch Changes

- [`74a3e71`](https://github.com/witify/skills/commit/74a3e714b2553f58a05ae141abf612956c863af9) Thanks [@francoislevesque](https://github.com/francoislevesque)! - `frontend-development` no longer copies the `tabulation` class list; it links to `https://ui.sprintify.app/llm/tabulation.txt`, now published by sprintify-ui, and adds the rule for tables at the bottom of a `BaseCard` (`tabulation-border-b-0`). `sprintify-ui` lists the new doc next to the component index.

## 2.4.1

### Patch Changes

- [`ac02227`](https://github.com/witify/skills/commit/ac022271f3eebfbd3de6b068e236c4ef3a55633a) Thanks [@francoislevesque](https://github.com/francoislevesque)! - `witify-docx` template layout fixes. The thin teal band at the top of content pages is now a header-anchored shape instead of a page border, so it renders edge to edge in LibreOffice and Word PDF exports instead of stopping at the side margins. List items get 4pt of space after each item (the `contextualSpacing` inherited from python-docx's stock template suppressed it). Heading 1 to 3 spacing before and after grows by 20%. The footer moves from 0.75in to 0.4in from the page bottom, so it no longer touches the last body line on a full page.

## 2.4.0

### Minor Changes

- [`02ec066`](https://github.com/witify/skills/commit/02ec066c41fdf09a9c5f658d4f98dd9f122f85dc) Thanks [@francoislevesque](https://github.com/francoislevesque)! - `witify-docx` can now carry diagrams drawn by the third-party [diagram-design](https://github.com/cathrynlavery/diagram-design) plugin. The confirmation table opens with a new "Diagrammes" row (default `non`); when diagrams are wanted and the plugin is missing, the skill points to the README's new "Recommended Companions" entry, which gives the Claude Code and Codex install commands, and never installs anything itself. A `figure()` helper in the build script inserts a PNG with a numbered caption and refuses SVG.

  The skill ships a Witify brand profile for diagram-design (`template/diagram-profile/witify.md`: white paper, black ink, red accent, teal strong rules and links, Archivo titles, Helvetica labels). The build script installs it into `~/.diagram-design/profiles/` and writes the `.diagram-design` marker in the document folder, so figures come out in the document's palette without any setup.

  `witify-doctor` level 0 gains check 0.5: the diagram-design companion plugin installed and enabled on every harness present, Playwright and Chromium ready for its PNG export, and the Witify profile in place. Any of these missing is `Attention`, never `Blocked`.

- [`eef6443`](https://github.com/witify/skills/commit/eef6443709190070d7632cfe061dff11199dda56) Thanks [@francoislevesque](https://github.com/francoislevesque)! - `witify-docx` now ships the brand as a real Word template, `witify-template.docx`, instead of rebuilding it in code on every run. The generator script only writes content with the template's named styles, and every cover line is live Word text rather than pixels in a rasterized image, so a reviewer can fix a typo in Word. The only runtime dependency left is `python-docx`. The template itself is regenerated by a maintainer script under `.agents/witify-docx/`.

  The cover is redesigned: a grained teal gradient around `#1D373D`, a version line above the title, and a prepared-for / prepared-by block (client, date, author) at the bottom. The output file is named `<title> - v<version>.docx`. Every content page carries a thin teal band flush with its top edge.

  Typography moves to Helvetica for text (bundled with macOS, Arial on Windows) and Archivo bold for headings and the cover title. Archivo Bold is bundled with the skill and installed into the user's font folder on first run. Tables get a default `Witify Table` style: bold header row on light gray with a dark bottom rule, thin gray rules between rows, no vertical borders.

  The skill now opens by proposing the cover values (title, subtitle, version, client, date, author, table of contents) in a single confirmation table before building anything, and a `TOC` option inserts a "Table des matières" page with a Word TOC field after the cover.

### Patch Changes

- [`bc8abbc`](https://github.com/witify/skills/commit/bc8abbccb82e489d2f8d9fd63a5078095bfdf939) Thanks [@francoislevesque](https://github.com/francoislevesque)! - `witify-doctor` now sizes the `witify-skills` version gap at level 0 before reporting it. Both harnesses re-resolve the plugin at the next session start, and a `/plugin` update mid-session leaves the other scopes behind until then, so a single release behind is churn that closes itself — the doctor calls it `Healthy` and says why, instead of opening a decision the user has to answer to make nothing happen.

  More than one release behind still reports: that is a cache that has stopped moving, not a session-start lag. Whether the plugin is enabled, and whether the same skills are installed twice, remain findings at any version.

## 2.3.0

### Minor Changes

- [`ef2b9bb`](https://github.com/witify/skills/commit/ef2b9bb7fe1af12326602e392c94808af8a7bbd5) Thanks [@francoislevesque](https://github.com/francoislevesque)! - `witify-doctor` now checks the Polyscope workspace at level 1. `polyscope.json`, `polyscope-db.sh`, and `polyscope-env.sh` join the artefacts a project should track like sprintify does, and `polyscope.json`'s contents are read: every command in its `setup`, `archive`, and `run` has to resolve, and every `bash <name>.sh` has to name a script the fork actually copied — a workspace that can't be created is a broken onboarding, not a style difference.

  The steps are never compared verbatim. A project with no Horizon to start, another PHP version to isolate, or `npm run production` where sprintify runs `npm run dev` keeps its own shape; only a sprintify step with nothing in its place — a missing `boost:update` leaving a fresh workspace without published guidelines, a missing `migrate-test` leaving its test database unmigrated — is reported as drift.

## 2.2.0

### Minor Changes

- [`4198e57`](https://github.com/witify/skills/commit/4198e5762e06d52c8a8b8ec2a89b26a38d049e10) Thanks [@francoislevesque](https://github.com/francoislevesque)! - New `witify-doctor` skill (engineering, user-invoked): a check-up you validate item by item, organised in **levels** by migration cost so an old fork can start where it stands and climb one rung per session — the doctor never skips a level.

  Level 0 is your machine: Claude Code / Codex memory and personal `CLAUDE.md` / `AGENTS.md` off (we keep instructions in the repo, where every developer sees the same ones), the `witify-skills` plugin current in both harnesses and installed once, the MCP servers the skills need on both sides. Level 1 is hygiene inside a sprintify-derived project: every command in `after-update-checks.md` exists, guidelines point at files and classes that still exist, Boost publishes to both harnesses and is up to date, harness artefacts are tracked and ignored like sprintify's, the three quality workflows are present. Level 2 diffs `.ai/guidelines/` and the tooling against the latest sprintify `dev` (upstream-only, diverged, project-only — with the repo's own rules flagged to keep) and checks that every after-update check runs in CI. Level 3 sizes each PHPStan rule sprintify has that the project lacks by the number of files it would touch, so you pick which to import. Level 4 hands off: base code that predates a sprintify feature goes to `/sprintify-sync`, deploy branches to `/migrate-deploy-branches` (with the Forge repoint spelled out).

  Findings land in an HTML report; every decision is taken in chat, so it works the same on Claude Code and Codex.

## 2.1.0

### Minor Changes

- [`4a89644`](https://github.com/witify/skills/commit/4a896440f0e67f7ce1f2d2e1e89605d88d69db7f) Thanks [@francoislevesque](https://github.com/francoislevesque)! - `/ship` now closes the loop on Codex instead of leaving its comments hanging. When `gh` is installed, each feedback wave ends by replying to every Codex comment — in the comment's own language — with what was decided (fixed, with a commit link; rejected, with why; deferred; or, in analysis-only mode, the judgment itself), then resolving that thread.

  Only threads Codex authored are resolved. A human's thread stays open for `/fix-review`, which still never closes anyone's thread.

- [`4e3d790`](https://github.com/witify/skills/commit/4e3d790b54b94c70b4e7c572a3361f81745366f0) Thanks [@francoislevesque](https://github.com/francoislevesque)! - Synced the vendored skills with upstream [mattpocock/skills](https://github.com/mattpocock/skills) up to `6654f6b`.

  The change you're most likely to feel is in how skills reach for each other. A skill will no longer silently fire a user-invoked skill on your behalf — `code-review`, `to-spec`, `to-tickets`, `triage`, and `wayfinder` now tell you to run `/setup-witify-skills` when the issue-tracker config is missing, instead of running it themselves. Where a skill does reach for another, it says so explicitly ("call the Skill tool with …"), which makes the hand-off visible in the transcript.

  Subagent dispatch is now harness-neutral: `code-review` and `improve-codebase-architecture` no longer name Claude Code's `Agent` tool or its agent types, so they behave the same on Codex.

  `domain-modeling` gets a sharper trigger — it now fires on codebase terminology being discussed, and on a `CONTEXT.md` or ADR being written or edited, rather than on the vaguer "wants to pin down terminology". `diagnosing-bugs` redacts secrets before it reports. `grilling` separates the questions in a round with a rule. `wizard` stopped guessing at how many minutes a step takes.

  Two upstream drafts arrive in `in-progress/`, unpromoted and undocumented for now: `implement-spec` (work a spec's tickets as a task graph, running implementer subagents across the ready frontier into one PR) and `retro` (suggest improvements to the agent's environment after a session — upstream flags it as design notes, not yet functional).

## 2.0.0

### Major Changes

- [`f36a7c1`](https://github.com/witify/skills/commit/f36a7c14fff354ca4f107da28bc49cf952efc124) Thanks [@francoislevesque](https://github.com/francoislevesque)! - Removed the `frontend-design` skill. It was a verbatim copy of Anthropic's skill, and a vendored copy only drifts from the original — install it from the source instead. The README's new **Recommended Companions** section covers it, with install commands for both Claude Code and Codex.

### Minor Changes

- [`1ecaa47`](https://github.com/witify/skills/commit/1ecaa472f408bd84b1e122ae2169227576006a11) Thanks [@francoislevesque](https://github.com/francoislevesque)! - `ship` now names the branch it works on: `feat/<ticket-id>-<slug>` (or `fix/` for a set of bug fixes), so the tracker id and a short description of the change are both readable from `git branch`. When the session already starts on a branch created by a workspace tool — Polyscope's `azure-ant`, a `codex/…` — it renames that branch in place instead of cutting a new one off `dev`, keeping the checkout and base that tool set up.

## 1.12.0

### Minor Changes

- [`b7876d2`](https://github.com/witify/skills/commit/b7876d2e57b594533407aff42cd99cc2483ef775) Thanks [@francoislevesque](https://github.com/francoislevesque)! - Let `/ship` ask how aggressively to handle review findings before it starts, from analysis-only through all priorities, and cap the PR feedback loop at three waves.

## 1.11.1

### Patch Changes

- [`56b3349`](https://github.com/witify/skills/commit/56b334927b5af83574c05efb40a63ced38828b47) Thanks [@francoislevesque](https://github.com/francoislevesque)! - The `/ship` PR footer now offers a ready-to-paste Claude Code prompt to have the PR explained, instead of pointing reviewers at `/teach` — a stateful multi-session learning skill that would scaffold mission and lesson files into the reviewer's repo.

## 1.11.0

### Minor Changes

- [`435d04e`](https://github.com/witify/skills/commit/435d04e412735218f0a79e0a20b7630daff63749) Thanks [@francoislevesque](https://github.com/francoislevesque)! - New `/ship` skill (engineering, user-invoked): the batteries-included `/implement`. Give it a set of tickets and it builds each one with its own implement sub-agent (driving `/tdd`), reviews each with its own `/code-review` sub-agent — reviews run in parallel with the next ticket's build — then opens a PR to `dev` whose description is written in simple French for a reader without context, with a short list of high-level smoke tests and a `/teach` prompt to explore the PR. It then works the PR until CI is green and Codex approves (👀 = review in progress, 👍 = approved), judging each Codex comment before fixing it and asking when in doubt. `ask-witify` now routes to it from the main flow.

- [`6296cf9`](https://github.com/witify/skills/commit/6296cf968d2b7f6b5d5c604a983b74bc4d398d75) Thanks [@claude](https://github.com/claude)! - `witify-docx` now runs anywhere Python does. The cover page is drawn and rasterized by `pymupdf` (which also renders the SVG logo assets) instead of being screenshotted by headless Chrome, so the browser dependency and every hardcoded macOS path are gone; the only requirements are `python-docx` and `pymupdf`. The default output lands in the working directory rather than `~/Desktop`, and the verification step resolves `soffice` from PATH before falling back to the macOS LibreOffice app path.

### Patch Changes

- [`5a4a24e`](https://github.com/witify/skills/commit/5a4a24eb520eefcb9f8dc3584eee2f9bb2d3bbe9) Thanks [@github-actions[bot]](https://github.com/github-actions%5Bbot%5D)! - Sync vendored skills from their upstream repos.

## 1.10.1

### Patch Changes

- [`0fa6c5d`](https://github.com/witify/skills/commit/0fa6c5d6a17bf7cfa94fd6c670e211df1a5b3685) Thanks [@francoislevesque](https://github.com/francoislevesque)! - The README now presents the Claude Code and Codex plugins as joint defaults — one marketplace, install on every harness you use — instead of leading with Claude Code and tucking Codex behind a fold.

## 1.10.0

### Minor Changes

- [`ea58195`](https://github.com/witify/skills/commit/ea5819583db675ae14312e3d7f9e08b792be7230) Thanks [@francoislevesque](https://github.com/francoislevesque)! - The skill set now also ships as a native Codex plugin. Codex ≥ 0.147 accepts `skills` as an array of paths, so `.codex-plugin/plugin.json` lists exactly the three promoted buckets — install with `codex plugin marketplace add witify/skills` then `codex plugin add witify-skills@witify`. The release flow keeps its version in sync alongside the Claude manifest.

### Patch Changes

- [`ea58195`](https://github.com/witify/skills/commit/ea5819583db675ae14312e3d7f9e08b792be7230) Thanks [@francoislevesque](https://github.com/francoislevesque)! - The Claude Code plugin is now the documented default install path. The README leads with the plugin (one install, auto-updating on release) and repositions skills.sh and Laravel Boost as in-project fallbacks for non-Claude harnesses or projects that deliberately fork a skill.

## 1.9.0

### Minor Changes

- [`1a9481f`](https://github.com/witify/skills/commit/1a9481f1b923ae19dcc622e1f7d9dfa73e87ca40) Thanks [@francoislevesque](https://github.com/francoislevesque)! - New `witify-docx` skill (productivity): generate a Witify-branded Word document from a proven template — full-page dark cover with the brand's forest ground and tone-on-tone W watermark, Aptos typography throughout, gray W icon in the header, and a paginated footer. The template encodes the hard-won Word mechanics (theme-font overrides, heading colors, unsplittable table rows, footer tab stops) and ends with a visual verification pass over every rendered page.

## 1.8.0

### Minor Changes

- [`f10dc22`](https://github.com/witify/skills/commit/f10dc223c979e80edb0c9b57d6f72cb98112d5e5) Thanks [@francoislevesque](https://github.com/francoislevesque)! - New **loom** skill (productivity, model-invoked): analyze a Loom video in detail without watching it — transcript with speaker names and timestamps, chapter list, and actual frames inspected via ffmpeg. It fires whenever a loom.com link shows up in a task, grill, or conversation and the video's content matters. The transcript is the map, frames are the evidence: it reads the transcript first, then seeks ffmpeg directly into Loom's signed mp4 over HTTP range requests, so one frame anywhere in a 90-minute recording costs ~2 seconds instead of a full download. Cross-platform (linux, macOS, Windows git-bash) with only curl + ffmpeg required; handles password-protected videos and falls back to yt-dlp for the rare HLS-only ones.

## 1.7.0

### Minor Changes

- [`62f02b5`](https://github.com/witify/skills/commit/62f02b50ebc2fdf421b36bb0002ed0d9f95e39f7) Thanks [@francoislevesque](https://github.com/francoislevesque)! - `to-tickets` and `to-spec` now capture the AFK-agent publishing rules learned from a real run against firstmate:

  - **Label move**: when a source spec carries `ready-for-agent`, splitting it into independently grabbable tickets moves the label down onto those tickets — a childless spec with that label is itself grabbable as one giant unit of work.
  - **Writing for the AFK agent**: an implement session sees only its ticket's description plus its direct parent's, with no tracker access — cross-cutting decisions go in the parent description, every ticket stays self-contained, and a single-PR parent's title doubles as the PR title.

  `to-spec` now states that the `ready-for-agent` label it applies makes the spec the unit an AFK agent implements whole, and points at `/to-tickets` as the pass that moves the label down when Split PR mode is chosen.

- [`2efbfe4`](https://github.com/witify/skills/commit/2efbfe42b05eb32ed2aaaa9d522dc5386543fcf0) Thanks [@francoislevesque](https://github.com/francoislevesque)! - New `migration/` bucket for one-way moves that run once per project, starting with **migrate-deploy-branches**: it takes a project's frontend build off the server, adding a GitHub Actions workflow that builds the assets and force-pushes source + build to `deploy` / `deploy-dev`, then walks you through repointing Forge at those branches and stripping npm out of the deploy script. It enumerates the artifacts to commit by building rather than guessing (a PWA's `sw.js` is the one that gets missed), and swaps the deploy script's `git pull` for a fetch-and-reset, without which a force-pushed deploy branch breaks every deploy.

### Patch Changes

- [`229f189`](https://github.com/witify/skills/commit/229f1894b7f3494e269ebb6410258c138762ef0b) Thanks [@francoislevesque](https://github.com/francoislevesque)! - `sprintify-ui` now documents BaseSelect's built-in empty option and the `<option :value="null">` trap: Vue strips the `value` attribute for null bindings, so the option's text content becomes its submitted value and backend validation rejects it. The fix is labeling the built-in empty option via the `placeholder` prop.

- [`546e3f7`](https://github.com/witify/skills/commit/546e3f79f60a5ed1635e092b75aa081d5e4c3e44) Thanks [@github-actions[bot]](https://github.com/github-actions%5Bbot%5D)! - Sync vendored skills from their upstream repos.

- [`729a506`](https://github.com/witify/skills/commit/729a5065b81c36da0fd78afd5f5734235c7926ce) Thanks [@github-actions[bot]](https://github.com/github-actions%5Bbot%5D)! - Sync vendored skills from their upstream repos.

## 1.6.2

### Patch Changes

- [`3ddbdb8`](https://github.com/witify/skills/commit/3ddbdb84fbd0d325fa8c638e797263ca332d9958) Thanks [@francoislevesque](https://github.com/francoislevesque)! - The maintainer-only `upstream-sync` skill is no longer a skill at all: it now lives as a plain process doc at `.agents/upstream-sync/`, documented in the README's new "Syncing with Upstream" section. Skill installers (Laravel Boost's `boost:add-skill`, skills.sh) discover skills by scanning the repo for files named `SKILL.md`, so removing the marker file — rather than relying on per-installer exclusion flags — is what guarantees internal tooling never ships.

## 1.6.1

### Patch Changes

- [`92ab244`](https://github.com/witify/skills/commit/92ab24495936418be62f1c82fc49484b6f49f906) Thanks [@francoislevesque](https://github.com/francoislevesque)! - Stop the repo-internal `upstream-sync` dev skill from being installed by skill installers. The README's Laravel Boost instructions now use bucket-scoped paths (`witify/skills/skills/engineering` and `witify/skills/skills/productivity`) — Boost's `boost:add-skill` matches every `SKILL.md` in a repo with no exclusion mechanism, so the previous bare `witify/skills` form also installed `.claude/skills/upstream-sync` and unfinished `in-progress/` drafts. For skills.sh, `upstream-sync` is now marked `metadata.internal: true`, which hides it from discovery.

- [`c3bd146`](https://github.com/witify/skills/commit/c3bd1460c1f8490e9c0d5e3c2af21fd703a7dad9) Thanks [@francoislevesque](https://github.com/francoislevesque)! - README: replace the "Why These Skills Exist" essay with a "Making Changes & Releasing" section documenting the changeset-driven release flow.

## 1.6.0

### Minor Changes

- [`4c80813`](https://github.com/witify/skills/commit/4c8081311a044fbb6ffccd97e08dde81b8d84ea8) Thanks [@francoislevesque](https://github.com/francoislevesque)! - Formalize repo maintenance flows:

  - New repo-local **`/upstream-sync`** skill (`.claude/skills/upstream-sync/`) that pulls updates from the upstream mattpocock/skills repo. Its `STATE.md` records the sync point (last-synced upstream commit), the name/bucket mappings, and the adaptation ledger of deliberate local divergences — ledger files are hand-merged, everything else is copied verbatim.
  - Repo-local skills are exposed to Codex through a `.agents/skills` symlink to `.claude/skills`.
  - `CLAUDE.md` now documents the changeset-per-change convention and the release flow (`CHANGELOG.md` is generated, never hand-edited).

## 1.5.0

### Minor Changes

- [#551](https://github.com/mattpocock/skills/pull/551) [`697d4ce`](https://github.com/witify/skills/commit/697d4ce9742da558fd1ba6697c8e9775e2e302dd) Thanks [@mattpocock](https://github.com/mattpocock)! - Add Codex metadata alongside each skill's Claude Code frontmatter so the set works in both harnesses without generated copies.

  - Add an `agents/openai.yaml` beside every `SKILL.md` with Codex UI metadata (`interface.display_name`, `interface.short_description`).
  - Mark every user-invoked skill with `policy.allow_implicit_invocation: false`, the Codex analog of `disable-model-invocation: true`, so Codex excludes it from implicit invocation while explicit `$skill` invocation still works.
  - Document the dual-harness invocation model in `.agents/invocation.md`, `CLAUDE.md`, and the promoted-bucket READMEs.
  - Add `AGENTS.md` as a symlink to `CLAUDE.md` so Codex reads the same repo instructions.

- [#488](https://github.com/mattpocock/skills/pull/488) [`cdec9f6`](https://github.com/witify/skills/commit/cdec9f6eb24dbfe606e3ad9b3eb457ba09210b85) Thanks [@mattpocock](https://github.com/mattpocock)! - Reword how the **`prototype`** skill handles its artifacts around a single idea: **the prototype is a primary source**. Rather than being deleted once it's answered its question, the prototype is captured as runnable evidence on a throwaway branch (`prototype/<name>`) out of main, with a context pointer to it left on the implementation issue — so the main branch keeps only the validated decision while the exploration stays findable. The answer (verdict + question) is still captured durably in an issue/ADR/commit.

- [#536](https://github.com/mattpocock/skills/pull/536) [`42a5b70`](https://github.com/witify/skills/commit/42a5b70fcacc7baff1977b13f3919fb2f63af14e) Thanks [@mattpocock](https://github.com/mattpocock)! - Ship the skill set as a native **Claude Code plugin**. The repo is now its own single-plugin marketplace, so you can subscribe to the promoted skills as a managed, read-only bundle instead of copying editable files:

  ```
  /plugin marketplace add witify/skills
  /plugin install witify-skills@witify
  ```

  `.claude-plugin/plugin.json` gains full marketplace metadata (version, description, author, license, keywords) and a sibling `.claude-plugin/marketplace.json` lists the plugin. `skills.sh` remains the universal installer (and the path for Codex and other harnesses today); a native Codex plugin is deferred — see `.agents/adr/0002-ship-as-a-claude-code-plugin.md` for why.

- [`cefc49a`](https://github.com/witify/skills/commit/cefc49a278d2f90f266e4fd721c99b46107355b5) Thanks [@francoislevesque](https://github.com/francoislevesque)! - Sync with upstream mattpocock/skills and promote two skills:

  - `grilling` now interviews in **rounds**: each round asks the whole frontier of the design tree (every question whose prerequisites are settled), with facts delegated to sub-agents instead of asked. `grill-me`, `grill-with-docs`, `triage`, and `loop-me` inherit the new cadence.
  - `prototype`'s logic branch now builds a **single shareable HTML file** — free-play buttons plus tabbed guided walkthroughs — instead of a terminal app, so non-developers can drive the state model.
  - `writing-great-skills` is renamed to **`writing-for-agents`** and widened to cover anything an agent reads (skills, `AGENTS.md` / `CLAUDE.md`, pointed-at docs). It is now model-invoked; skill-specific mechanics moved to a linked `SKILL-MECHANICS.md`.
  - **`wizard`** is promoted to `engineering/` (model-invoked): the agent generates an interactive bash wizard when it hits steps only a human can perform — infra provisioning, credentials, CI secrets, one-off migrations.
  - **`to-questionnaire`** is promoted to `productivity/`: turn a decision blocked on someone else's knowledge into a Markdown questionnaire for them to fill in.
  - New in-progress skill **`wait-what`**: make the agent re-pitch a message that didn't land, in ASD-STE100 Simplified Technical English and the project's ubiquitous language.
  - `batch-grill-me` is removed — its rounds/frontier behaviour is now `grilling`'s default.

- [#538](https://github.com/mattpocock/skills/pull/538) [`2602257`](https://github.com/witify/skills/commit/260225724133c4a204489599f04642aa089259a0) Thanks [@mattpocock](https://github.com/mattpocock)! - Wayfinder now burns research tickets down with subagents instead of leaving them parked for a separately-launched session.

  Research stays a real ticket type — it's a genuine shared blocker that downstream decisions hang on, and that dependency is exactly what the frontier's blocking edges exist to render. What changes is how it's resolved: because research is AFK, charting doesn't stop and read it. After creating the tickets, the charting session fires a `/research` subagent for each research ticket to burn it down in parallel, capturing the findings on a throwaway `research/<name>` branch with a context pointer. Research tickets are the one exception to _one ticket per session_.

- [#533](https://github.com/mattpocock/skills/pull/533) [`45afd80`](https://github.com/witify/skills/commit/45afd8074a8b7de5fe073845d080fa9dd6c429fa) Thanks [@mattpocock](https://github.com/mattpocock)! - Add a YAGNI scoping filter to the **`improve-codebase-architecture`** skill's Explore step. Instead of scanning the whole repo evenly, it now scopes to where change is actually landing: if you name a direction it takes it, otherwise it reads the last ~20 commit messages to bias exploration toward actively-developed paths. A deepening opportunity in code nobody touches is a refactor you'll never cash in — the leverage only pays off where you keep editing — so the report stops tidying dormant corners of the repo.

### Patch Changes

- [#535](https://github.com/mattpocock/skills/pull/535) [`e74fee8`](https://github.com/witify/skills/commit/e74fee89feb6025a6a74f6282feb7d33b1b6e578) Thanks [@mattpocock](https://github.com/mattpocock)! - Make `/ask-witify` clued-up about `/wayfinder` — the heaviest, most cognitively demanding flow.

  The router now sharpens the two routing mistakes people most often make with wayfinder:

  - **Over-reaching for it.** It's slower and denser than a single grill, so it's flagged as the heaviest flow and reserved for the idea that genuinely won't fit one session — a well-scoped feature belongs on `/grill-with-docs`, not here.
  - **Losing the way at the handoff.** When the map clears, wayfinder hands off, it doesn't build: merge onto the main flow at `/to-spec` (which collapses the map's linked decisions into a buildable plan) rather than looping the map straight into `/implement`. Straight-to-`/implement` is only for efforts that turned out genuinely small.

- [#502](https://github.com/mattpocock/skills/pull/502) [`44eed54`](https://github.com/witify/skills/commit/44eed545186ffd0263e8004867750b80cfddd215) Thanks [@mattpocock](https://github.com/mattpocock)! - Make `/setup-witify-skills` friendlier and align the local-markdown tracker with the current spec.

  - **Triage labels** are now asked about only when the `triage` skill is installed, and then as a single recommended-yes question ("keep the default triage labels?") instead of an override interrogation. When `triage` isn't installed, the section — and `docs/agents/triage-labels.md` — are skipped.
  - **External PRs as a request surface** is no longer a setup question. The GitHub/GitLab templates still carry the flag, defaulted off; a user can flip it in `docs/agents/issue-tracker.md` later.
  - **Domain docs** default to single-context without asking; multi-context is only offered when the repo shows monorepo signals.
  - **Local-markdown tickets** are now one file per ticket under `.scratch/<feature>/issues/<NN>-<slug>.md` — never a single combined `tickets.md`. `/to-tickets` and the local issue-tracker template now agree, and the spec file is `spec.md` (not `PRD.md`) to match `/to-spec`.

  Docs pages for `setup-witify-skills` and `to-tickets` re-synced.

- [#532](https://github.com/mattpocock/skills/pull/532) [`170ad48`](https://github.com/witify/skills/commit/170ad48655825783d0193e850e31a9aac957bb95) Thanks [@mattpocock](https://github.com/mattpocock)! - Reword **`grilling`** for general use. Its description and body no longer scope the interview to a software plan: "this plan" → "this", "enact the plan" → "act on it", and "exploring the codebase" → "exploring the environment". The technique is unchanged; it now reads as a stress-test of any plan, decision, or idea.

- [#534](https://github.com/mattpocock/skills/pull/534) [`7d694b7`](https://github.com/witify/skills/commit/7d694b7ae981ca221a8f759b15273fe7b5dc393e) Thanks [@mattpocock](https://github.com/mattpocock)! - Name the `/wayfinder` unit a **decision ticket**.

  People kept reading a wayfinder ticket as an ordinary _implementation_ ticket — a slice of a build to execute — when wayfinder uses them as **decision tickets**: questions whose resolution is a decision. The skill description and its opening line now introduce "decision ticket" (and say what makes it one), and the `ask-witify` / engineering README wayfinder blurbs and the docs page match — while "ticket" stays the everyday word once the term is established. `CONTEXT.md` records **Decision ticket** as a domain term so the "avoid: ticket" guidance no longer contradicts wayfinder's deliberate use of the word.
