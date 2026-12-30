# factory.json — project state (v2)

One file per project at `<Atelier folder>/<slug>/factory.json`. Every `/pf-*` skill reads it first and writes it back after any state change, appending a `log` entry. When creating a new project and the file already exists, never overwrite it silently: ask "resume or start over?".

## Paths (cross-platform)
Two roots, both OS-neutral and overridable by a user environment variable:
- **Atelier folder** — where projects live (this file, the brief, docs, request/result files). The folder you connect to the Cowork task. Default `~/Atelier` (on Windows `%USERPROFILE%\Atelier`); override with `PF_WATCH_DIR`.
- **Code root** — where the builder checks out each repo on the build machine. Default `~/dev/atelier` (on Windows `%USERPROFILE%\dev\atelier`); override with `PF_CODE_DIR`. A project's `code_path` is `<code root>/<slug>`, and `<code root>/<slug>--<lane>` for a non-PM lane. Paths are written with the host OS's separator; the examples below use `/`.

## Lessons (read first, by every command)
If `<watch dir>/LESSONS.md` exists, read it before doing anything else and apply the active lessons whose "Applies to" names this command or its stage (`learning.md`). A lesson never relaxes a contract or a gate. Say in one line when a lesson changed what was done.

## Approval words (shared by every gate)

Flip a gate **only** on one of: `yes`, `approve`, `approved`, `go ahead`. A reply that contains a yes *and* a change ("yes, but make the header blue") is a change request, not an approval. Anything else that sounds positive (`looks good`, `ok`, `nice`, `ship it`) → ask with AskUserQuestion "Approve the <stage>? (yes/no)". Deploy exception: `gates.deploy` flips on a verified HTTP 200 after the "Deploy now?" answer was Yes — that Yes is the approval.

```json
{
  "name": "my-saas-idea",
  "created": "2026-10-16T10:00:00+05:30",
  "factory_version": "",
  "brief": {
    "one_liner": "", "audience": "", "goal": "",
    "screens": ["Home", "Pricing"],
    "backend": false, "data": "",
    "stack": "Next.js + Tailwind + shadcn/ui (TypeScript); Supabase",
    "deploy_hint": "",
    "size": "small",
    "design_direction": "product",
    "product_type": "web",
    "data_sensitivity": "normal",
    "locales": ["en-US"]
  },
  "handoff": { "mode": "event" },
  "ci": "hook",
  "database": "single",
  "infra": "none",
  "options": { "advisor": "none", "scene_3d": "none", "launch_video": "off", "grow_drafts": "off", "brand_kit": "off", "email": "none", "support": "off", "launch_pack": "off", "feedback": "off", "experiments": "off" },
  "promo": { "brief": "", "video": "" },
  "merge_policy": "ask",
  "ship_mode": "guarded",
  "planning": { "methodology": "", "budget_forecast": "", "documents": [], "dashboard_url": "" },
  "monitoring": { "uptime": "", "errors": "", "alerts": "", "rollback": "", "health_route": "", "status_page": "" },
  "maintenance": { "schedule": "", "last_run": "", "backups": "", "restore_tested": "", "open_pr": "",
    "secret_rotation": [ { "name": "SUPABASE_SERVICE_KEY", "where": "host env var", "scope": "db service", "cadence_days": 180, "last_rotated": "" } ],
    "spend": { "as_of": "", "providers": [ { "provider": "azure", "mtd": "$0.00", "forecast": "$0/month", "free_limit_note": "" } ], "alert": "" } },
  "growth": { "last_run": "", "report_url": "" },
  "brand": { "name": "", "checked": "", "logo": "", "kit": "" },
  "email": { "verified": "" },
  "launch": { "checklist": "", "date": "", "waitlist": "none" },
  "feedback": { "last_run": "", "report": "" },
  "experiments": [],
  "upgraded": { "date": "", "from": "", "items": [] },
  "artifacts": { "design_system_url": "", "design_url": "" },
  "gates": { "plan": "pending", "design": "pending", "build": "pending", "deploy": "pending", "delivery": "pending" },
  "delivery": { "recipient": "", "pack_url": "", "transfer": {}, "accepted": "", "access_after": "" },
  "code_path": "<code root>/my-saas-idea",
  "repo_url": "",
  "pm_lane": "solo",
  "lanes": {
    "solo": { "branch": "main", "code_path": "<code root>/my-saas-idea", "scope": "all", "code_url": "", "request_id": "", "request": "", "result": "", "status": "idle", "approved": false, "pr_url": "", "preview_url": "" }
  },
  "deploy": { "target": "", "chosen_by": "", "request_id": "", "preview_url": "", "live_url": "", "live_tag": "", "rollout": "full", "custom_domain": "", "netlify_site_id": "" },
  "log": [ { "ts": "2026-10-16T10:00:00+05:30", "stage": "design", "event": "created" } ]
}
```

| Field | Meaning |
|---|---|
| `name` | kebab-case slug; folder, `code_path` leaf and GitHub repo name |
| `brief.*` | The approved brief; `stack` locks at design approval; `deploy_hint` may name a target from `references/targets/` |
| `brief.data_sensitivity` | `normal` or `high`. `high` (data-sensitive client/financial/personal data) triggers the security CI gate (`security.md` 15) and the handoff guardrail: default mode A, cloud mode B only on an explicit warned yes (`handoff.md`) |
| `handoff.mode` | `event` (A, default — local build, GitHub-event wake) or `cloud` (B — cloud build). Set once before the first build via `/pf-build` (the PM explains both with pros/cons/cost); overridable per run with `--handoff`. See `references/handoff.md` |

| `merge_policy` | `ask` (default — `/pf-merge` asks before each merge) or `standing-yes` (opt-in, per project; the user pre-authorizes merges that are **already approved, fully reviewed and green on the current commit** — e.g. a team project). The standing yes is bounded to merges only; deploy/go-live, pentest scope and client-data go-live always ask regardless. See `pf-merge` §2 and `security.md` 16 (reads use the scoped token, fail closed) |
| `ci` | `hook` (default — the repo's pre-push hook runs `verify`), `self-hosted` or `hosted` (adds the GitHub Actions workflow). Set at plan or by `/pf-setup ci`; passed to the builder as the request's `ci:` line. See `references/verification.md` D |
| `database` | `single` (before go-live) or `split` (separate test and production databases — required from the first build after go-live, and from the first build for `data_sensitivity: high`). Names only. See `references/migrations.md` A |
| `infra` | `none` (default — static and single-service targets), `bicep`, `opentofu` or `compose`: the cloud resources are code in the repo's `infra/`, previewed and applied by the deploy. Required when a project with its own cloud resources is `data_sensitivity: high`, has more than three of them, or is a client delivery. See `references/infrastructure.md` |
| `brief.locales` | The locale list, source locale first. One entry = locale-ready basics only; more than one = full translation machinery and per-locale checks. See `references/i18n.md` |
| `deploy.rollout` | `full` (default) or `canary` (10% → bake → 100% on targets that split traffic; a percentage flag elsewhere). Chosen per deploy. See `references/rollout.md` |
| `monitoring.status_page` | URL of the public status page (client-facing or paid products), hosted on a different provider than the app. See `references/monitoring.md` F |
| `options.*` | The add-ons recorded here — `advisor` (`none`/`economy`/`extra-review`), `scene_3d` (`none`/`shapes`/`model`), `launch_video` and `grow_drafts` (`off`/`on`). Also `brand_kit`, `support`, `launch_pack`, `feedback`, `experiments` (`off`/`on`) and `email` (`none`/`address`/`transactional`/`both`). All off by default; each is defined in exactly one file, listed with every other optional choice in `references/options.md` |
| `promo.*` | Set by `/pf-promo` (`references/launch-video.md`): `brief` (the brief-pack folder), `video` (path of the rendered file from `PROMO-RESULT.md`). Never a gate |
| `ship_mode` | `guarded` (default — `/pf-ship` pauses at every human gate) or `streamlined` (low-stakes `data_sensitivity: normal` only — auto-advance to a preview, pause once at go-live). Streamlined never applies to `data_sensitivity: high`. Overridable per run with `--guarded`/`--streamlined`. See `pf-ship` |
| `auto` | Set by `/pf-auto` (`auto-mode.md`): `{ "grant": "<slug>-auto-<yyyymmddHHMM>", "granted": "…", "until": "…", "hours": 4, "scope": "preview" or "preview+private-live", "status": "running" / "ended" / "stopped", "plan": [ { "item", "stage", "ends": "runs by itself" / "stops for you", "status" } ], "parked": [ { "item", "question", "choices", "why_not_cleared" } ], "answers": [ { "question", "answer" } ], "preapproved": [ { "what", "the user's words" } ] }`. Absent = never used. A gate passed inside a grant reads `approved (auto, <grant>)` |
| `planning.*` | Set by `/pf-plan` (the PM/BA/PO stage, `references/planning.md`): `methodology` (`ship-it`/`agile`/`kanban`), `budget_forecast` (plain forecast under the cost posture — a budget never unlocks paid), `documents` (links to the brief/PRD, architecture, MVP, stack, budget docs + backlog/sprints), `dashboard_url` (the living db-backed progress dashboard for agile/team projects) |
| `gates.plan` | `pending` / `approved` per "Approval words". Set by `/pf-plan` on plan sign-off; precedes `gates.design`. A project started straight at `/pf-design` leaves it `pending` (planning optional for small/solo work) |
| `monitoring.*` | Set by `/pf-monitor` (`references/monitoring.md`): `uptime`, `errors`, `alerts` (the free stack in place, e.g. "App Insights + Monitor email/push"), `rollback` (auto-rollback configured for the target), `health_route` (the `/api/health` path). Not a gate; set after the first deploy |
| `maintenance.*` | Set by `/pf-maintain` (`references/maintenance.md`): `schedule` (e.g. weekly), `last_run`, `backups` (what's in place — GitHub + Supabase daily + any Blob dump), `restore_tested` (last restore-drill result), `open_pr` (current maintenance PR), `secret_rotation[]` (each tracked secret's **name**, location, scope, cadence and last-rotated date — **never a value**; `maintenance.md` E), `spend` (month-to-date actuals vs forecast and free-tier limits per provider, `as_of` date, any `alert` — numbers only, no payment details; `maintenance.md` F). Phase 3 |
| `growth.*` | Set by `/pf-grow` (`references/growth.md`): `last_run`, `report_url` (the latest prioritized next-steps report). Recommend-only. Phase 3 |
| `factory_version` | The plugin version that created or last upgraded the project; written at creation and by `/pf-upgrade`. Empty on a project older than this field — `/pf-upgrade` then checks everything. See `references/upgrade.md` |
| `brief.product_type` | `web` (default), `mobile`, `extension`, `desktop`, `api`, `cli`, `agent` or `store`. For a store, `brief.store_route` is `connector` or `cli` (`store-work.md`). Set at plan time; decides what a screen, a deploy and a health check mean, and which harden passes apply. See `references/product-types.md` |
| `brand.*` | Set by `/pf-brand` (`references/brand.md`): `name`, `checked` (date of the name screening), `logo`, `kit` (paths). Never a gate |
| `email.verified` | Date the sending identity (SPF, DKIM, DMARC) last passed its header check. Set by `/pf-setup email` (`references/email.md`) |
| `launch.*` | Set by `/pf-launch` (`references/launch.md`): `checklist` (where it is kept), `date` (the owner's launch date), `waitlist` (`none`/`on`). Never a gate |
| `feedback.*` | Set by `/pf-feedback` (`references/feedback.md`): `last_run`, `report`. Recommend-only |
| `experiments[]` | One entry per test (`references/experiments.md`): `id` (X1 …), `hypothesis`, `metric`, `start`, `end`, `sample`, `result` |
| `upgraded.*` | Set by `/pf-upgrade`: `date`, `from` (the version it came from), `items` (the `upgrade.md` numbers done) |
| `seats.*` | Set by `/pf-seat` (`seats.md`): `lead` and `names` in the project whose folder holds `seats/`; `home` (that project's name) in any other project built by a seat. Who owns what lives in `seats/SEATS.md`, not here; a `factory.json` is written only by the seat that leads that build |
| `address_list` | Where the project keeps its own list of seat conversation links (`"<file> - <section heading>"`), or `"none"`; set once by the PM seat (`handover.md`) |
| `models` | `"MODELS.md"` once the owner approved a per-seat model list (team projects; `models.md`). `lanes.<name>.model_set` records the model the PM seat last set for that lane's session, and when |
| `retire_after` | `{ "days": 7, "requests": 20 }` when absent, or `"ask"`: when the PM seat treats a lane's Code session as long-running and retires and replaces it by itself (`handover.md`, "A session that has run long") |
| `code_spawn` | `"yes"` once the owner agreed that the PM seat may start a replacement Code session on the owner's computer from the browser (`handover.md`, "Starting the replacement") |
| `spawn_mode` | The permission mode a replacement Code session is started in: `auto` when absent (Claude Code's own auto mode), or another mode's name. `lanes.<name>.started` records what the PM seat read back on the new session's page: `{ "local": true, "model": "<model>", "mode": "<mode>", "at": "<timestamp>" }` (`handover.md`, "Starting the replacement") |
| `brief.brand_from` | The project whose locked brand this build uses unchanged (`brand.md`); empty when the build has its own |
| `gates.*` | `pending` / `approved` per "Approval words". `gates.build` is approved when **every declared lane** is `ok` and merged |
| `code_path` | The PM lane's checkout, `<code root>/<slug>` |
| `pm_lane` | Name of the lane whose seat owns `/pf-merge` and `/pf-deploy` (the first lane in the brief; `solo` on solo projects). A seat identifies itself by the `--lane` it runs with |
| `lanes.<name>` | One per lane. Solo projects have exactly `solo` with `branch: main`. Team lanes use `branch: lane/<name>` |
| `lanes.<name>.code_path` | `<code root>/<slug>` for `solo` and for the PM lane; `<code root>/<slug>--<lane>` for every other lane, so two lanes on one machine never share a working tree |
| `lanes.<name>.scope` | What this lane builds: `all` (solo) or a list of screens/routes from the brief's Lanes line (e.g. `Home, Pricing` or `/api/*`). Written into `SPEC-<lane>.md` → `## Scope` |
| `lanes.<name>.code_url` | Remote Control URL of that lane's Claude Code session, set by `/pf-setup`; empty means "ask the user to type the line" |
| `SEAT-<name>.md` (a file, not a field) | Written by the **Code session** from the `--seat`/`--ref` the Cowork seat puts on its typed line (or `/pf-link seat`); it stays until replaced and lets the Code session send its one-line notice back (`session-link.md`) |
| `PM-SEAT.md` (a file, team projects) | Written by the PM seat (`/pf-lanes seat`, or by itself on `add`/`status`/`merge`/auto start): where the lane seats type their one-line `PF-LANE` nudge. `lanes.<name>.pm_notice` records whether the PM was told; `lanes.<name>.question` holds a lane's open question for the PM |
| `lanes.<name>.session_key` | The `link_key` of `SESSION-<name>.md` that `code_url` was last proved against (`session-link.md`); absent or different means "prove the link again before typing" |
| `lanes.<name>.seat_ref` | The 8-character ref this seat last put on a typed line for that lane (`--ref`); a `PF-NOTICE` must carry it (`session-link.md`) |
| `lanes.<name>.request_id` | Id of the latest request (`<slug>-<lane>-<yyyymmddHHMM>`); the builder refuses a request whose id is not the one Cowork typed |
| `lanes.<name>.request` / `.result` | Paths of `BUILD-REQUEST-<lane>.md` / `BUILD-RESULT-<lane>.md` |
| `lanes.<name>.status` | `idle` → `requested` → `building` → `ok` \| `failed` → `merged` |
| `lanes.<name>.approved` | `true` once the lane's owner approved the build in `/pf-build`; `/pf-merge` requires it |
| `lanes.<name>.pr_url` | PR for `lane/<name>`; empty for `solo` |
| `deploy.target` | A name from `references/targets/`; `chosen_by` ∈ `hint` / `rule` / `user`; `request_id` of the deploy request |
| `deploy.preview_url` / `live_tag` | The last preview deployed (`deploy-rule.md` "Preview first") and the `live-<yyyymmdd-HHMM>` git tag of what is live now (the rollback and changelog marker) |
| `gates.delivery` / `delivery.*` | Set by `/pf-deliver` (`references/delivery.md`): the gate flips only on the recipient's acceptance; `recipient` (name or organization — no contact details), `pack_url`, `transfer` (per-item status), `accepted` date, `access_after` (`ended` or the retained scope). Optional stage — an unstarted delivery stays `pending` and blocks nothing |
| `deploy.live_url` | Set only after the target's health check passes. `custom_domain` set by `/pf-setup domain`. `netlify_site_id` is not a secret and may be stored |
| `log[]` | Append-only; `ts`, `stage` (`plan`/`design`/`build`/`merge`/`deploy`/`harden`/`pentest`/`monitor`/`maintain`/`deliver`/`promo`/`grow`/`setup`), `event`, optional `lane` |

## Who writes what (avoids write collisions when the folder is cloud-synced)

- Each lane's seat writes **only** `lanes/<lane>.json` in the project folder (the same shape as `lanes.<name>` above).
- The **PM seat** is the only writer of `factory.json`. `/pf-lanes status`, `/pf-merge` and `/pf-deploy` first refresh `factory.json.lanes` from every `lanes/<lane>.json`, then act. On a solo project the one seat is the PM and writes both.
- `gates.build` is set back to `pending` whenever any lane writes a new build request; it is `approved` only when every lane is `merged`.

Rules: secrets are never stored here (env var names only). Lane names are kebab-case; `solo` is reserved.

## harden (added 17 Oct 2026)
`"harden": {"request_id": "", "status": "none|requested|ok|failed", "branch": "", "pr_url": "", "budget_met": null, "last_run": ""}` — written by `/pf-harden` (PM lane only).

## security_testing (added 21 Oct 2026 — data-sensitive projects)
`brief.data_sensitivity`: `"normal"` | `"high"` (data-sensitive: client private/financial data). When `high`, a clean `/pf-pentest` is recommended as a required gate before the first client-data deploy.
```json
"security_testing": {
  "status": "none|requested|ok|failed|refused",
  "authorized_targets": [
    { "host": "https://staging.example.com", "owner": "you", "environment": "staging", "data_state": "synthetic", "registered": "2026-10-21" }
  ],
  "pentagi": { "enabled": false, "endpoint": "" },
  "last_request_id": "", "branch": "", "pr_url": "", "critical_high_open": null, "last_run": ""
}
```
Rules: a host is an eligible pentest target **only** while it is on `authorized_targets[]` with `owner: you`, `environment ∈ {staging,dev,local}` and `data_state: synthetic`. A host's `data_state` flips to `real` (and so off-limits to the pentester) once client data is loaded — client data and pentesting never share a host. `pentagi.enabled` makes the pentest run drive your own self-hosted PentAGI (`endpoint`, e.g. `http://localhost:8080`, no secret stored) against the one authorized target, only inside a human-confirmed `/pf-pentest` run, bounded to that host, stopping when the run ends.

## Backlog, progress and activity files (added 22 Nov 2026)
| File in the project folder | Written by | What it is |
|---|---|---|
| `BACKLOG.json` (`PF-BACKLOG v1`) | the PM seat only | Every sprint and task (`backlog.md`); checked by `scripts/backlog-check.py` |
| `lanes/<lane>.json` → `tasks.<id>` | that lane's seat | The lane's task changes, folded into `BACKLOG.json` by the PM seat |
| `PROGRESS-<lane>.json` (`PF-PROGRESS v1`) | code in the Code plugin | Which step the lane's current work is at (`activity.md`) |
| `activity/<lane>.jsonl` | code in the Code plugin | One line per event: names only, never content (`activity.md`) |
A request file may carry `task: <id>`. None of these files is an instruction to any session, and none of them is a gate: gates stay in `factory.json`.

## Where a project's records live (added 21 Dec 2026)
Everything the factory records about a project - `factory.json`, requests and results, hand-over notes, `AUTO.md`, the backlog, progress and activity files, lessons - is a file in the project's folder on the user's computer.
1. **Nothing is recorded anywhere else without a yes.** Before the factory writes about a project to a place that is not that folder - a published page (`control-panel.md`), a note kept by the Claude app, an online notes or task tool - it says where that place is hosted and asks. A no costs nothing: every command works from the files alone.
2. **The folder is the user's choice:** the one they connected for the factory. A folder inside a file-sync service is also copied to that service; say so once when such a folder is chosen.
3. **What no plugin can keep on the computer,** said plainly when asked: the conversation itself is processed and stored by Anthropic's service; work done in a cloud session exists there while it runs; whatever is sent to a host, a database provider, GitHub or another outside service is kept by that service.
4. **A seat that cannot reach the folder stops and says so.** It does not keep its records somewhere else in the meantime.

## Bulletins and alerts in `maintenance` (added 24 Dec 2026)
Two fields, added to `maintenance` by `/pf-maintain` the first time it needs them. A project without them is read as "no bulletin decided yet, alerts unknown".
- `maintenance.bulletins`: `{ "checked_through": "SB-004", "results": [ { "id": "SB-003", "result": "clear", "evidence": ".nvmrc says 22", "date": "2026-12-24" } ] }`. `result` is `clear`, `open`, `not applicable` or `accepted`; `accepted` also carries `reason` and `look_again`. A result is written only with its evidence (`bulletins.md`).
- `maintenance.alerts`: `{ "repository": "on", "since": "2026-12-24", "seen_on": "the repository's Security tab" }`. `repository` is `on`, `off` or `none` (the code host has no such feature).
- `maintenance.schedule` may be a line of text or an object with the task's `cadence`, `task` and `id`. Either is read as "a schedule exists"; an empty value is read as none.

## The learning log - written by every command (added 25 Dec 2026)
Before a reply ends: when the turn brought a fault in this plugin, a workaround, a correction from the user, a wish, a finding or a result, add one line to `<project folder>/learning/LOG-<seat>.jsonl` (`learning.md`, "The learning log"). The line is a record on the user's computer and changes no behaviour. A seat that cannot reach the folder says so and logs nowhere else.

## The shared folder (added 25 Dec 2026)
`shared`: `{ "pointer": "SHARED.md", "group": "", "last_read": [ { "file": "", "size": 0, "changed": "", "at": "" } ] }`, written by the commands that read a company's shared folder (`shared.md`). Absent on a project with no pointer. It holds file names, sizes and dates: no company fact is stored in `factory.json` because of it.

## One home, nothing removed, and a seat that has lost the computer (added 25 Dec 2026)
Three rules about a project's records. Each answers a fault seen on a real run across many conversations of one project on 25 Dec 2026.
1. **One home.** A project's records live in one folder: `<Atelier folder>/<slug>/`, inside the one `Atelier` folder the owner connected for the factory. A command that cannot see that folder asks for it once, by name, and until it is connected writes nothing into any other folder. It does not make a `Atelier` folder or a project folder in whatever folder happens to be connected. A project folder is made only by the command that starts a project, and only inside that one folder.
2. **Nothing is removed because of a rule about where things belong.** Every sentence in this plugin that says where a record is kept, or where it is not kept, is about where to write. It is not an order to delete, move or tidy. A file found in a wrong place - a second `Atelier` folder, a record in the Claude app's project documents, a copy in a downloads folder - is named to the owner with its place and left exactly as it is. Removing it is the owner's decision, asked and answered for that file.
3. **A seat that has lost the computer keeps its work in view.** When a seat's folder tools are missing or its link to the computer is gone, at the start or in the middle of work, it does not carry on as if it could save, and it does not write to the Claude app's project documents or anywhere online. It stops new work, gives each finished record whole in its own conversation under the fixed line `PF-HELD <slug> <seat> <file name>`, and says what is needed: the folder connected again, or a fresh conversation (`/pf-new`). A seat that can reach the folder - the PM seat, or the same seat once it is connected again - saves each held record under its own name on the owner's yes, checks that it arrived whole, and logs it. During auto hours a held record is a parked item (`auto-mode.md`).

## Models, the environment and the long check (added 26 Dec 2026)
- `lanes.<name>.model`: the tier assigned to the lane's Code session (`fable`, `opus`, `sonnet` or `haiku`), from the approved `MODELS.md`. Absent means not assigned: no session is started for that lane by the PM until it is.
- `code_environment`: the name of the environment on the owner's computer that this project's Code sessions run in, as the Claude Code page lists it.
- `lanes.<name>.started` also carries `assigned` (the tier) and `environment`.
- A `log` entry with `stage: "retire"` and an event starting `long check` is written for every lane at every check (`handover.md`).

## Starting a Cowork seat (added 26 Dec 2026)
- `cowork_spawn`: `"yes"` once the owner agreed that the PM seat may start a replacement Cowork conversation in the project from the browser (`handover.md`, "A Cowork seat started from the browser"). Absent: the owner starts it.

## The Cowork seat's start, and models seen (added 26 Dec 2026)
- `lanes.<name>.seat_started`: when the lane's Cowork seat was taken (`/pf-new`), used by the long check.
- `maintenance.models_seen`: the model names this project has recorded, each with the day it was first seen; a new one starts the instruction review (`maintenance.md`).

## Archiving (added 26 Dec 2026)
- `archive_old`: `"yes"` once the owner agreed that a retired conversation or session is archived from the browser after its replacement is proved (`handover.md`, "The old one is archived once the new one is proved"). Absent: the owner archives by hand.

## Writing (added 29 Dec 2026)
- Texts made by `/pf-write` are saved in the project folder under `writing/`, each with the last output of the check beside it. A `log` entry with `stage: "write"` records each one (`writing.md`).

## Generation (added 30 Dec 2026)
- `generation`: `{ "tool": "", "allowed": "ask", "ceiling": null, "spent": 0 }`. `tool` is the generation tool that was connected when one was last used. `allowed` is `ask`, or `no` when the owner has said no generation for this project. `ceiling` is the credits he agreed for the project. `spent` is added up from `design/generated/GENERATED.md` (`generation.md`).
