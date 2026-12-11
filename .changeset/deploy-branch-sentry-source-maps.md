---
"witify-skills": minor
---

`migrate-deploy-branches` now carries the Sentry source maps over to CI. Once the build runs in GitHub Actions, a project whose build uploaded its maps with `SENTRY_AUTH_TOKEN` on Forge silently stops uploading them; the skill now has the caller pass the token as a secret with the `sentry-org` and `sentry-project` inputs of the shared Deploy branch workflow, read the slugs from Sentry, and remove the token from the Forge environment.
