# Atelier (Cowork plugin)

Takes an idea all the way: **plan → design → build → deploy → harden → monitor → maintain → grow**, and keeps it running afterward. Works for one Cowork seat or a team of seats (one seat is the **PM**). You're involved only at approval gates and at the few steps a human must do. Nothing is ever compromised on quality or security to save cost (`references/recommendations.md`).

## The pipeline at a glance
`/pf-plan` (PM/BA/PO: requirements, budget, lanes, methodology, docs) → `/pf-design` → `/pf-build` (per lane) → `/pf-merge` → `/pf-deploy` → `/pf-harden` → `/pf-pentest` (data-sensitive only) → `/pf-monitor` → then the ongoing loops `/pf-maintain` and `/pf-grow`. **`/pf-ship` runs the whole chain** and pauses only at your gates; **`/pf-board`** shows every project at a glance.

## Commands

| Command | Who | Does | Stops for |
|---|---|---|---|
| `/pf-setup` | each seat, once | One-time setup: `/pf-setup project <slug>` stands up the whole toolchain for a project (Code session, GitHub, the chosen platform's CLI/auth, DB, tokens, handoff, monitoring, backup). Opens pages in Chrome, pre-fills what's safe, you type secrets and click submit | each step |
| `/pf-plan <idea>` | PM | PM/BA/PO: interviews for the full requirement, forecasts the budget (under the cost posture — a budget never unlocks paid), decides solo vs team lanes and creates them, picks a methodology, writes the product docs (PRD, architecture, MVP, stack, budget) + a living dashboard, audits the plan under eleven roles with its own method (`plan-audit.md`) | plan sign-off |
| `/pf-design <idea>` | any seat | Brief (incl. lanes + deploy hint) → Claude Design artboards from the shared Design System, to the chosen **design direction** | your approval of the design |
| `/pf-lanes add/list/status` | PM | Declare team lanes; see every lane's state. If you have your own team-lane standard skill, lanes run inside it; otherwise the built-in lane steps are used | — |
| `/pf-build [--lane x]` | each lane's seat | Writes `SPEC.md` (incl. **`## Diagrams`** — app, every page, every feature diagrammed; the builder refuses to build without them) + `BUILD-REQUEST-<lane>.md`; hands off by the chosen **handoff mode** (A: build on your machine, wake on the GitHub event; B: build in the cloud, result inline) and runs `/pf-next` on the Code side | your approval of the lane's build |
| `/pf-merge --lane x` | PM | Merges an approved lane's PR into `main`; flips the build gate when all lanes are merged | "merge?" |
| `/pf-deploy` | PM | Picks the platform by **fit** across providers (`references/platform-selection.md`), asks "deploy now?", deploys `main`, runs the health check, and **auto-rolls-back** a bad deploy (app only, never the DB) | "deploy now?" |
| `/pf-harden` | PM | After deploy: safety-net tests, speed budget on the live site, SEO, defensive security, DB indexes, free caching, local k6 load test, hosting-limits check; one commit per fix on a PR; nothing paid is created | "harden now?", "merge + redeploy?" |
| `/pf-pentest` | PM | Data-sensitive only: authorized adversarial test against a pre-production staging host with synthetic data | explicit yes, every run (never `--go`) |
| `/pf-monitor` | PM | Free uptime + error monitoring + alerts to you, and confirms auto-rollback | — |
| `/pf-maintain [--schedule]` | PM | Keeps it patched, re-checks the contracts for drift, verifies backups + runs a **tested restore**; proposes a PR (never auto-merged for sensitive) | your merge |
| `/pf-grow [--schedule]` | PM | Reads Search Console/GA4/Clarity, proposes the next SEO/content/conversion fixes; changes nothing on its own | — |
| `/pf-deliver` | PM | Final stage for a product built for someone else: checks the repo's docs (architecture + every diagram, runbook, admin guide, changelog), assembles the delivery pack from recorded proof, walks the ownership transfer with secrets rotated afterwards | recipient's acceptance — and every account change is your click |
| `/pf-write` | any seat | Writes or checks words for readers outside the project - screen copy, a product description, an article, an email, sales copy, documentation, release notes - from facts on file, in plain language, for the industry and regions, and runs `scripts/writecheck.py` for the known signs of machine-written text. Never publishes |
| `/pf-promo` | PM | Optional, after go-live: a short launch video made by Atelier itself — brief pack, a numbered storyboard you approve, review stills, then the render on your build machine (browser + ffmpeg, no graphics card) | never a gate; you approve each step and you publish it |
| `/pf-learn <source>` | PM | Learns from a video, reel, article, repository, incident or repeated correction: takes it in fully, checks every claim, and proposes short numbered lessons that every later command follows (`references/learning.md`) | each lesson needs your yes; a lesson can never relax a contract or a gate |
| `/pf-upgrade <slug>` | PM | Brings a project built with an older version up to today's standard: read-only assessment, then the picked items in a safe order through the normal build path — no change to what the product does. `--adopt` takes on a repository the factory did not build | what to upgrade |
| `/pf-brand <slug>` | PM | Optional, before design: name screening (not legal advice), three logo directions, a brand kit in the repo | name · logo |
| `/pf-launch <slug>` | PM | Optional, around go-live: launch checklist from the project's own record, share images, an honest waitlist, announcement drafts, a 48-hour watch list. Posts nothing itself | — |
| `/pf-feedback <slug>` | PM | Optional, after launch: reads what users say, groups it into themes with honest counts, proposes numbered fixes; changes nothing on its own | — |
| `/pf-auto [<hours>]` | PM | Auto mode: asks for how many hours, checks the app and the Code session are set to run without prompts, plans the work that fits, and after one yes works through it - parking anything only you can decide and carrying on. Go-live happens by itself only on a private address with no public domain; everything public, paid or irreversible waits for you. |
| `/pf-board` | PM | One live control panel of every project — stage, gates, health, maintenance, what's waiting on you | — |
| `/pf-ship <idea|slug>` | PM | The conductor: runs the whole chain, pausing only at the human gates. `ship_mode` guarded (default) or streamlined (low-stakes only) | each gate (or just go-live, streamlined) |

Solo = a team of one: the single lane is `solo`, it pushes to `main`, and `/pf-merge` is never needed.

## How it's built and shipped (handoff modes, event-wake)
`references/handoff.md`. **Mode A (default, $0):** Claude Code builds on your machine, started through **Chrome** (`/pf-next`), and the PM **wakes on the GitHub PR/push event** rather than polling. **Mode B (cloud):** the build runs in the cloud, result inline, no machine needed. You choose per project with pros/cons/cost shown; data-sensitive projects stay on A unless you opt in with the warning. Secrets never leave your machine in A; in B they're reached via Key Vault, never stored. The file bridge (request/result files) stays the durable record and fallback.

## Platform & stack — any provider, free-first
`references/platform-selection.md`. The factory is **not locked to Azure**. For each project it evaluates the real needs and recommends the best-fit platform — Azure, AWS, GCP, Oracle, Vercel, Cloudflare, Netlify, Render, Fly.io, an open-source self-host, or a free static host — the cheapest option that clears the quality/security bar, with pros/cons/cost, and you pick. Targets live in `references/targets/<name>.md` (vercel, azure-static-web-apps, azure-container-apps, cloudflare-pages, netlify, github-pages, aws-amplify, gcp-cloud-run, render, fly-io, oracle); add a provider by adding a file. All build **locally** and upload — no GitHub-hosted build/deploy minutes.

## The contracts — what every build must meet (the quality + security spine)
Each is a hard gate at build (enumerated in `/pf-build` acceptance) and re-checked live by `/pf-harden`:
- **Speed** (`performance-budget.md`) — mobile Lighthouse ≥ 90, LCP ≤ 2.5 s, INP ≤ 200 ms, CLS ≤ 0.1, ≤ 200 KB JS/route, plus a motion-weight budget for motion-led sites.
- **Found everywhere — SEO + AI engines** (`seo-ai-visibility.md`) — metadata, sitemap, robots allow-list for Google/Bing/ChatGPT/Claude/Perplexity, `llms.txt`, JSON-LD, answer-first copy; plus a free measurement foundation (GA4/Search Console/Clarity).
- **Secure by default** (`security.md`) — RLS on every table with isolation tests, Supabase Auth, input validation, rate limits, security headers, secret scan, dependency audit; data-sensitive projects gate on CI. Defensive, own-deployment only — this is not penetration testing (for that, `/pf-pentest`).
- **Simple, handoff-ready code** (`code-simplicity.md`) — the simplest correct version, reuse over reinvention, no dead code, checked before it passes; never at the cost of correctness, security or performance.
- **The right design for each project** (`design-standard.md`) — `/pf-design` picks a **design direction** (brand/product/editorial/marketing) and executes it to an **Apple-grade design** bar with a performant motion layer; Inter/Lucide, WCAG AA, reduced-motion honoured — never Apple's own fonts/symbols, never at the cost of speed or a11y.
- **Legal & compliance** (`compliance.md`) — dependency licences, privacy + consent, terms + data-deletion, no copied assets, attribution/NOTICES, data-subject access/correct/delete, third-party API terms, AI-output provenance; minors/health/financial flagged for a lawyer. Each build also writes a tight **project CLAUDE.md**.
- **Free-first, quality/security never compromised** (`cost-posture.md`, `recommendations.md`) — the cheapest option *from those that clear the bar*; a stated budget never unlocks paid; paid only when a real need forces it, with the price, on a yes.
- **Checkable by anyone, without the factory** (`verification.md`) — every repo has one command, `verify` (lint, types, build, unit + isolation tests, end-to-end, dependency audit, secret scan), wired to a pre-push hook and, for team and data-sensitive projects, a CI workflow. **Every page and feature diagram has an end-to-end test**, each feature's failure path included.
- **Data that cannot be lost by a build** (`migrations.md`) — separate test and production databases once data is real; forward-only, expand-then-contract migrations; a destructive change needs its own yes and a backup first.
- **Seen before it is live** (`deploy-rule.md` "Preview first") — every deploy goes to a preview and passes the e2e suite there before the go-live question; each live release is git-tagged.
- **A repo that explains itself** — architecture, runbook (with a first-response list for incidents), admin guide and changelog are written by every build and handed over by `/pf-deliver` (`delivery.md`).
- **Looks like the design, and keeps looking like it** (`verification.md` F) — every screen is screenshotted at phone and desktop size; the PM compares them with the approved artboards before asking you to approve, and they become a visual baseline that fails the build on any unexplained change.
- **Locale-ready** (`i18n.md`) — dates, numbers and money always go through the locale formatter; full translation machinery only when the plan lists more than one locale.
- **Infrastructure as code, when there is infrastructure** (`infrastructure.md`) — multi-resource cloud setups live in `infra/`, are dry-run at preview and applied only after your yes; deletions and billable resources need their own yes.
- **Flags and canary releases, only when asked for** (`rollout.md`) — typed, server-side, expiring flags; 10% → 100% rollouts on hosts that split traffic.
- **Reviewed twice before it passes** — every build gets a code review and a security review (Claude Code's own review commands where the session has them, otherwise the builder does the same two reviews itself) and fixes Critical/High; plan-first and verify-as-you-go are built in.

## Product shapes the plan knows
- **SaaS** (`saas-blueprint.md`) — tenancy, roles, billing, plans and limits, lifecycle email, admin back-office, account lifecycle and onboarding are decided at plan time and written into the SPEC in full; money paths are treated as data-sensitive and no live charge is ever made by the factory.
- **Mobile apps** (`mobile-release.md`, targets `expo-eas` and `flutter-stores`) — store fees, owner-held developer accounts and review time are stated before the stack is locked; releases go to TestFlight / Play testing, and **Submit for review is always your click**.

## Options — offered only when a project needs or benefits from them (`references/options.md`)
Every optional add-on is indexed in one place with when it is offered, where the choice is recorded and the one file that defines it: team lanes, SaaS blocks, mobile release, extra languages, infrastructure as code, flags, canary, CI, pentest, status page, analytics, delivery — and an **advisor model** for the builder (experimental, measured before it is recommended), a **3D product scene** (loads only after the page; strict size limits), a **launch video** made by Atelier's own renderer (`/pf-promo`), and **growth drafts** (`/pf-grow --draft` writes the new title/intro/FAQ for pages you pick; still approved before anything changes). An option is off until chosen and is offered in one line, once. `/pf-setup options <slug>` shows a project's choices.

## Keep it running (the production-support half)
- **Monitor** (`monitoring.md`) — free uptime + error tracking + alerts (Azure-native default; Sentry/UptimeRobot alternatives, pros/cons shown), PII scrubbed, plus **auto-rollback** on a bad deploy (app only, DB flagged not reverted).
- **Maintain, rotate & back up** (`maintenance.md`) — a schedulable patch/upgrade + drift-recheck pass that proposes a PR, plus two hygiene checks it reports (never commits): **secret rotation** (tracks each key's name + age, guides you through rotating on cadence or on a leave/leak — Claude only ever knows the env-var *name*, never the value) and **spend vs forecast** (reads the real month-to-date bill / free-tier usage per provider and alerts before anything bills, recommend-only). Backup plan: **code on GitHub** (authoritative), **data on Supabase daily + a free off-site `pg_dump` to Azure Blob**, and a **tested restore drill** — a backup you've never restored isn't trusted. Never backs up a secret.
- **Grow** (`growth.md`) — reads the site's own analytics and proposes the next SEO/content/conversion fixes; recommend-only, each chosen item goes through the normal build/harden flow.

## Adversarial testing for data-sensitive projects — penetration testing (`pf-pentest`)
Any project that will hold clients' private or financial data sets `brief.data_sensitivity: high` and gets `/pf-pentest`: an authorized attack-test against a **pre-production staging host of your own, with synthetic data only**, registered via `/pf-setup pentest`. Two versions you keep and choose between with pros/cons — **scanners** (recognized tools, no PentAGI), the **PentAGI agent**, or **both** — recommended per project, a second confirmation before the agent runs. Most gated stage: an explicit human yes every run (never `--go`, never a schedule, never production or real data). Your own self-hosted PentAGI is orchestrated, never bundled. Still not a substitute for a client-authorized third-party pentest before a major launch.

## One bundle (`references/skills.md`)
Everything Atelier uses is inside its two plugins: its own planning audit (`plan-audit.md`), design craft (`design-craft.md`), diagram renderer (`diagram-render.md`) and launch-video renderer (`launch-video.md`), plus three open-source skills shipped under their own licences (`humanizer`, `design-md`, `security-audit` — `THIRD-PARTY-NOTICES.md`). It never asks you to install another skill or plugin.

## How Cowork and Claude Code talk
The bridge is request/result files + **Chrome** driving the Code session (`references/bridge.md`), with the completion signal set by the handoff mode (event-wake in A, inline in B). The trigger is always a typed `/pf-next` command, by you or the seat on your behalf; nothing auto-runs from a file. If Chrome can't do it, the seat tells you the one line to type.

## What Claude never does
Type passwords, tokens or card numbers; click the final submit on account, payment or DNS pages; store a secret anywhere (env-var names only); deploy without "deploy now?" = yes; run the pentest on a schedule or against real data; redistribute a skill whose license forbids it (the three bundled skills ship under their own permissive licenses — `THIRD-PARTY-NOTICES.md`; everything else installs from its own source); or let cost override the quality/security a project needs.

## Folders & files
- Projects (state, brief, spec, docs, request/result files): the connected `Atelier` folder → `<project>/` (with `factory.json`, `lanes/<lane>.json`).
- Code checkouts: `<code root>/<project>/` on each lane's machine.
- Contracts: `references/*.md` (the files named above) + `references/targets/`. State shape: `references/state-schema.md`. Validator: `tests/check.sh`.

## More than websites
A browser extension, a desktop app, an API, a command-line tool or an AI agent goes through the same stages and gates; `references/product-types.md` defines what a screen, a deploy and a health check mean for each, and three targets (`chrome-web-store`, `desktop-release`, `package-registry`) end at a draft the owner publishes. `/pf-setup email` and `/pf-setup support` add mail that arrives and a help page with a contact form; `/pf-grow --experiment` tests a change on real visitors when there are enough of them.

## What the live tracker reads
Two things are kept by code rather than by instructions, so they are the same every time: `BACKLOG.json`, the one list of sprints and tasks (`references/backlog.md`, checked by `scripts/backlog-check.py`), and the Code plugin's activity log and step marks (`references/activity.md`). Neither is a gate and neither is an instruction to any session.

## When only you can do it
Sign-ins, codes, tokens, consents and payments stay yours. The factory guides you through each one page by page: it opens the exact page, tells you what to press in the words on the screen, fills in everything that is not a secret, and checks each step before the next (`references/founder-steps.md`).

## Attack checks and India's data rules
`references/attack-checks.md` holds twenty attack rules, each written from a primary source that was opened and read; four are decided by code in the Code plugin. `references/compliance.md` has a section for products that collect personal data from people in India, taken from the government's own explainer and flagged for a lawyer's sign-off.
