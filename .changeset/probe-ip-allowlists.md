---
"witify-skills": minor
---

`migrate-forge-server` now finds the third parties that only accept the old server's IP. The inventory lists every external service the app calls from the server and gives each a read-only probe; the rehearsal runs the probes from the old and the new server and shows the two answers side by side. A service refused from the new server alone has an IP allowlist (a Google API key restricted to IP addresses, a payment gateway, a partner's SFTP, a remote database's firewall): you add the new IP before the real transfer, which is blocked until the probe passes or you accept the gap. The last phase re-runs the probes on the production site and reminds you to remove the old IP when the old server is archived. Before this, such a service kept refusing the new server after the migration and nothing said so.
