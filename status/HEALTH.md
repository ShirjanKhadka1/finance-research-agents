# Daily health check — 2026-12-27 07:55 UTC

> Research only. Not investment advice. This report is generated,
> not hand-written. A value is only as good as its evidence label:
> [local run], [live fetch], or TO VERIFY. Nothing here is a
> recommendation, and no number is invented.

## Overall: FAIL

FAIL: 3 | UNKNOWN: 6 | PASS: 10

## Checks

| Check | Status | Detail |
|---|---|---|
| roster | PASS | PASS: roster consistent (agents, runbooks, README tables all match). |
| README counts: finance-research-agents | UNKNOWN | HTTP 503 for https://raw.githubusercontent.com/ShirjanKhadka1/finance-research-agents/main/README.md |
| README counts: investment-analyst-toolkit | PASS | README carries 2450/2450 matching evidence |
| README counts: financial-research-analyst-agent | UNKNOWN | HTTP 503 for https://raw.githubusercontent.com/ShirjanKhadka1/financial-research-analyst-agent/main/README.md |
| README counts: nepali-capital-market-research | UNKNOWN | HTTP 503 for https://raw.githubusercontent.com/ShirjanKhadka1/nepali-capital-market-research/main/README.md |
| README counts: nepal-market-research | UNKNOWN | HTTP 503 for https://raw.githubusercontent.com/ShirjanKhadka1/nepal-market-research/main/README.md |
| README counts: nepali-business-opportunities | PASS | no counts in README, none in evidence (Markdown repo) |
| README counts: equity-research-playbook | UNKNOWN | HTTP 503 for https://raw.githubusercontent.com/ShirjanKhadka1/equity-research-playbook/main/README.md |
| README counts: ShirjanKhadka1 | PASS | no counts in README, none in evidence (Markdown repo) |
| workflow: finance-research-agents | PASS | no independent CI workflow by design; verification is this health report itself (roster, counts, links) |
| workflow: investment-analyst-toolkit | PASS | latest completed run: pages build and deployment -> success (https://github.com/ShirjanKhadka1/investment-analyst-toolkit/actions/runs/52072037355) |
| workflow: financial-research-analyst-agent | UNKNOWN | no completed non-skipped workflow run found |
| workflow: nepali-capital-market-research | PASS | latest completed run: CodeQL -> success (https://github.com/ShirjanKhadka1/nepali-capital-market-research/actions/runs/50826486340) |
| data: freshness | PASS | latest run 20261227T065839Z is 0.9 hours old |
| data: ledger | PASS | latest summary reports/daily/summary-20261227T065839Z.json parses; 2 symbol(s) fresh, accuracy stated per symbol |
| internal links | PASS | 100 internal link(s) checked, none missing (external links not checked: excluded, see report) |
| security config: investment-analyst-toolkit | FAIL | security config missing: .github/workflows/codeql.yml, .github/dependabot.yml |
| security config: financial-research-analyst-agent | FAIL | security config missing: .github/dependabot.yml |
| security config: nepali-capital-market-research | FAIL | security config missing: .github/dependabot.yml |

## What this job cannot check (recorded, not hidden)

- Email alerts: blocked (Gmail connector not connected). Failure
  visibility is this report + the public workflow run log + dated
  notes under status/failures/. No email alert is claimed.
- Cloudflare cron backup: blocked (Cloudflare access unverified).
  The toolkit's scheduled workflow is the only schedule.
- Dependabot / CodeQL / secret scanning / push protection
  enablement: the GitHub API needs auth for alerts, so this job
  checks config-file presence only; enablement is TO VERIFY in
  each repo's Security tab.
- Ledger-vs-accuracy-report drift: the ledger is only checkable
  locally. From public output this job can only confirm a run
  summary is published and parses. Publishing a ledger summary
  in reports/daily/ on every run is an open owner decision.
- External links: not checked (flaky, rate-limited). Internal
  relative links in the agents repo are checked.
- Live NEPSE data: no documented free public NEPSE OHLCV API
  exists; the scanner stays CSV-only. Nothing in this report
  implies a live NEPSE feed.

## Known blockers (standing)

- Phase 3 scheduled workflow's first run: not yet observed.
  Until it is seen with public output in reports/daily/, the
  schedule is a plan, not a proven fact, and freshness stays
  UNKNOWN.
- Nepal friction re-checks before reliance on a real trade:
  circuit limits (+15%/-15%, user-supplied 28 Oct 2026) against
  a current NEPSE/SEBON notice; broker-58 T+1 example against
  that broker.
- Private repos cannot be listed without a token, and that
  would NOT authorise opening the private Nepse Decode project,
  which stays out of scope regardless.

Research only. Not investment advice. No trade is made by this
system.
