# Security bulletins - how a running project hears about a rule or a flaw found after it was built

Added in 2.24.0 (24 Dec 2026). A project keeps running long after the version of the plugin that built it. When a later version adds a security rule, or a flaw is announced in something projects use, a project built earlier does not have the fix and nobody has been told. A bulletin closes that gap: one numbered entry per finding, decided for every project, with the result recorded in the project's own `factory.json`.

Newest bulletin: SB-007

## What a bulletin is
- One row in the table at the end of this file: a number, the day, the version that carries the rule, a level, the risk, which projects it can affect, the check that decides it, what to do, and the source with the day it was opened.
- It is written in the same release that adds a security rule to a reference (`security.md`, `attack-checks.md`, `web-checks.md`, `monitoring.md`, `maintenance.md`, and `compliance.md` where the rule protects data). A release that adds such a rule and no bulletin is incomplete.
- It is a finding with a source. A claim from a video, a post or a guide becomes a bulletin only after the primary source was opened.
- Numbers only go up. A bulletin is not edited to mean something else; a correction is a new bulletin that names the old one.
- The level is `critical` (can be used against a live product today, and the fix exists) or `high` (everything else that earns a bulletin).

## Deciding a bulletin for one project
For each bulletin above the project's `maintenance.bulletins.checked_through`:
1. Read "Affects". When the project plainly is not of that kind (no custom domain, no paid provider, another runtime), the result is `not applicable`, with the fact that shows it.
2. Otherwise run the check in the row. It reads; it changes nothing.
3. Record `clear`, `open` or `not applicable` with the evidence (a file and its line, one line of a command's output, a line of a result file) and the date. A result with no evidence is not recorded.
4. Set `checked_through` to the newest number decided.

A project whose `checked_through` is empty was built before bulletins existed: every bulletin is decided for it once.

## Where the check runs
| Command | What it does with bulletins |
|---|---|
| `/pf-maintain` | Decides every bulletin not yet decided, as the first step of each run, and looks again at each `open` one. A fix goes on the maintenance branch like any other finding |
| `/pf-lanes status` | Reads the "Newest bulletin" line above and the project's `maintenance.bulletins`, and prints one line when the project is behind or has an `open` one. Decides nothing |
| `/pf-board` | Shows the same count for every project, in the conversation and on the panel |
| `/pf-deploy` | Before the go-live question, names every bulletin that is `open` or not yet decided |
| `/pf-upgrade` | Lists them in its assessment, below U1-U23 |

The line the owner sees: `Security: <n> bulletin(s) not yet checked for this project, <m> open (<numbers>). /pf-maintain <slug> checks and fixes them.` With nothing behind and nothing open, no line is printed.

## An open bulletin
- It is reported to the owner the first time it is found, in plain words: what could happen, whether this project is affected and how that was seen, what the fix is and who does it.
- A `critical` one is reported at once by whichever command finds it, and that command says a maintenance run is due now.
- The fix follows the project's usual path: a maintenance branch, `verify`, review, the normal deploy. A bulletin does not let a change skip a gate.
- It stays `open`, and is named at every status, until evidence shows it fixed. The owner may accept a risk instead: that is recorded as `accepted` with the owner's reason and a date to look again, and it is still named at each maintenance run.

## What this cannot do
- A bulletin reaches a project only when a command of this plugin runs in it. A live project that no command visits and that has no maintenance schedule is watched by nothing in this plugin. That is why go-live sets up the schedule and the alerts (`maintenance.md`, "A live project is watched").
- Bulletins cover what was learned and checked for this plugin. They are not a feed of every flaw announced anywhere; the package and runtime checks of each maintenance run are (`maintenance.md` A).
- A bulletin arrives with a new version of the plugin. A project is checked against it only after that version is installed.

## The bulletins
| No. | Day | From version | Level | Risk | Affects | Check | What to do | Source |
|---|---|---|---|---|---|---|---|---|
| SB-001 | 9 Dec 2026 | 2.19.0 | high | From 15 March 2027 Chrome intends to stop trusting certificate authorities whose keys are ECDSA P-256; a site whose certificate chains to one is shown a full-page warning | A live site on a custom domain | `node scripts/cert-check.mjs <host>` (`monitoring.md` A4); `FAIL` is `open` | A new certificate from the host or the certificate provider; the factory reports it and changes no DNS or certificate | Chrome security team, blog.google, 3 Dec 2026, read 9 Dec 2026 |
| SB-002 | 21 Dec 2026 | 2.23.0 | high | A service billed by use has no spending limit, so abuse or a fault runs up a bill; a code or a reset link can be sent to one phone number or address any number of times | A product that calls a service billed by use, or sends one-time codes or reset links | `security.md` rules 16 and 17: each such provider is listed with its limit or billing alert; sending is limited per target and a code is dead after a few wrong tries | The owner sets each limit in the provider's own console (`founder-steps.md`); the per-target limits are a build item | OWASP API Security Top 10 (2023), API4, opened 21 Dec 2026 |
| SB-003 | 21 Dec 2026 | 2.23.0 | critical | Node.js 26.x before 26.15.1 has a critical memory-corruption flaw in `JSON.parse()` (CVE-2026-143945), with no workaround | A product whose runtime is Node.js 26.x; 24.x and 22.x are not affected | The runtime's version on the live host and in the repo (`.nvmrc`, `engines`, the host's setting, the container image), as in `maintenance.md`, "The runtime itself" | Move to 26.15.1 or later, run `verify`, redeploy, restart every Node.js process | nodejs.org notice, last updated 17 Dec 2026, opened 21 Dec 2026 |
| SB-004 | 24 Dec 2026 | 2.24.0 | high | A live product with no maintenance schedule and no repository alerts is checked by nothing between visits, so a flaw announced after go-live stays unseen | Every live product | `maintenance.schedule` names a task that exists and can read the project folder, and `maintenance.alerts.repository` is `on` (`maintenance.md`, "A live project is watched") | Set the weekly schedule and switch the repository's alerts on, each with the owner's yes | GitHub Docs, "About Dependabot alerts", opened 24 Dec 2026 |
| SB-005 | 25 Dec 2026 | 2.27.0 | high | A rule about where records are kept was read by running conversations as an order to delete, and conversations that had lost the computer wrote their records online or nowhere; seen on a real run of a tool with the same kind of rules | Every project, most of all one with several conversations | Both seats run this version or later (the plugin version named in the newest result file); no record of the project sits only in the Claude app's project documents or in a second `Atelier` folder | Install this version on both seats; a record found in a wrong place is named to the owner, left where it is, and brought into the project folder on the owner's yes | The maintainer's record of that run, 25 Dec 2026, read 25 Dec 2026 |
| SB-006 | 26 Dec 2026 | 2.28.0 | high | India's DPDP Rules: the rules on notice, withdrawal of consent, a published contact, rights requests, breach reporting and erasure apply eighteen months after publication on 13 November 2025, which law firms give as 13 May 2027 | A live product that collects personal data from people in India | `compliance.md`, "India: what the Gazette text of the DPDP Rules adds": each point is present as an acceptance check in the SPEC and on the live product | Add the missing points through a normal build before that day; each is a point for the owner's lawyer | Gazette notification G.S.R. 846(E), Ministry of Electronics and Information Technology, read 26 Dec 2026 |
| SB-007 | 30 Dec 2026 | 2.37.0 | critical | Vite's development server, when it is opened to the network, lets anyone who can reach it run code on that computer and read files outside the project (CVE-2026-140097). The US cyber agency has listed it as used in real attacks since 11 Dec 2026. Security press reports that sign-ins for coding tools were taken this way; the researchers' own page was not read | A project whose lockfile holds `vite` 4.0.0 to 6.4.5, 7.0.0 to 7.3.7, 8.0.0 to 8.1.6, 8.2.0 to 8.2.4 or 8.3.0 to 8.3.6, or `vite-plus` up to 1.5.0, and whose development server is started with `--host` or a `server.host` setting | The resolved `vite` and `vite-plus` versions in the lockfile; `--host` and `server.host` searched for in the `package.json` scripts and the Vite config | Move to 6.4.6, 7.3.8, 8.1.7, 8.2.5 or 8.3.7 or later (`vite-plus` 1.5.1); lines 4 and 5 have no fixed release of their own. Remove `--host`, run `verify`. If the server was open on an affected version, the owner signs out of his coding tools and in again, and replaces the keys that computer held | Vite's advisory GHSA-p4f5-76q4-ffq7 and the entry in CISA's catalogue of exploited flaws, both opened 30 Dec 2026 |
