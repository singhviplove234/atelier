# Handoff modes — how the PM (Cowork) hands a job to the builder and learns it is done

Standing decision: the factory supports **two** handoff modes and lets the user **choose per project**, defaulting to **A**. Before a project's first build the PM explains both — pros, cons and **cost** — records the choice, and does not re-ask every build. The choice can be changed per project or overridden on a single run. Both modes keep every human approval gate exactly where it is.

This improves on the old blind 3-minute timer in `bridge.md`: mode A is **woken by the PR** (not polling) as its completion signal, mode B returns the result inline (no waiting at all). Honest framing: a Cowork session **cannot be pushed to** from outside — nothing but a scheduled check-in it sets, a delivered notification for a subscribed PR (where the surface supports it), or the user can wake it. "Event-wake" means *the notification pipeline delivering the real PR event*, not a live push.

## The two modes

### A — Local build + PR-event wake  (DEFAULT)
The builder (Claude Code) runs on **the user's own computer**, started the existing way (the Chrome hand-off in `bridge.md`, or typed by the user).

**The PM is woken by the PR, it does not poll.** A Cowork session can't receive a raw webhook, but the notification pipeline (`ReadNotifications`) carries **GitHub activity on subscribed PRs** — so the autonomy path is:
1. **At setup, the repo's PR activity is subscribed** (`/pf-setup handoff`), so its events are delivered to this session as notifications.
2. **The builder opens a draft PR at the start of a lane build** (`main`-push for solo), giving the PM something to be woken by immediately. Every later event on it is a wake: **done** → the builder marks the PR ready for review (and writes `*-RESULT-*.md`); **blocked on a question** → the builder adds a `needs-input` label (and writes `NEEDS-INPUT-<lane>.md`). Both "done" and "blocked" are PR activity, so **both wake the PM through the same channel — nothing is polled.**
3. On each wake the PM calls `ReadNotifications`, then reads GitHub with the project's **scoped lane token (fails closed if missing — never a personal login, `security.md` 16)** and acts on the matching result or question.

A **scheduled check-in is only a rare backstop** — a single long timer at the stage timeout (build 90 min, etc.), used **only if** notifications aren't being delivered on this surface (then it degrades gracefully to a paced check). It is not the primary signal and does not run on a fast loop.

**Chrome stays needed** for exactly two things with no other path: typing the one `/pf-next` command to *start* the build, and (when a question arrives) reading/answering it on the Code page.
- **Pros:** builds on hardware you already pay for (your PC); you can watch or step in; **no secrets ever leave your machine**; and the PM is **woken by the PR event**, so it truly waits idle instead of polling.
- **Cons:** your computer must be on with the Code session running; the autonomy depends on the GitHub-notification subscription being delivered to the session (set up at `/pf-setup handoff`) — where a surface doesn't deliver it, the backstop check covers it, slower.
- **Cost: $0.** Your CPU and power (already paid for); and every GitHub piece of the wake route is a **free** feature — watching/subscribing to PRs, PR notifications, draft PRs and labels — with **no GitHub Actions minutes** used (CI, if any, runs self-hosted/local per `cost-posture.md`). The notification is free, and waiting idle draws **no** Claude plan usage. Chrome (the start command + answering a question) is also free.

### B — Cloud build  (opt-in, PC-independent)
The build runs **in the cloud where the PM runs**: it clones the repo from GitHub, builds and tests, pushes the branch/PR, and deploys to the free Azure target — **blocking**, so the PM gets the result directly with **no polling and no waiting on your PC**.
- **Pros:** your computer does not need to be on; the natural home for scheduled / unattended runs; fully hands-off between the approval gates.
- **Cons:** the **cloud** Claude does the building, not your desktop Claude Code, so you cannot watch it live the same way; your GitHub + Azure credentials must be **reachable from the cloud** (a real security surface — mitigated with Azure Key Vault + short-lived tokens, never a long-lived secret in the cloud); it cannot reach anything private to your machine or LAN; a bad run can reach a PR or a deploy before you see it, so it wants the Phase-2 safety net (monitoring + auto-rollback) in place first.
- **Cost:** **no new vendor bill** (GitHub free, Azure unchanged, and because the build runs in the Claude cloud — not GitHub-hosted runners — there are no CI minutes to pay for), **but the build work draws on your Claude plan usage** — every build, especially a scheduled one, spends usage that mode A spends on your free local CPU. Optional Azure Key Vault for secrets is pennies (effectively free at low volume).

## Choosing (the PM explains both, then records)
- Default is **A**. Before a project's first build, `/pf-build` presents **both** modes with the pros/cons/cost above (AskUserQuestion, **A marked "(Recommended)"**) and records the choice in `factory.json.handoff.mode` (`event` | `cloud`). It is **not** re-asked each build.
- **Per-run override:** `--handoff event|cloud` on `/pf-build`, `/pf-deploy` or `/pf-harden` uses that mode for the one run without changing the project default.
- **Change the default:** `/pf-build --handoff event|cloud` (records it), or edit `factory.json.handoff.mode`.
- **Data-sensitivity guardrail (hard):** when `brief.data_sensitivity: high` (data-sensitive — client, financial or personal data), the default stays **A** and **B is not offered by default**. If the user explicitly asks for B on such a project, the PM warns plainly that the client-data path should stay on the local/watched mode, requires the secret-handling (Azure Key Vault, no long-lived secret in the cloud) and the Phase-2 safety net, and confirms once more. **Client data never builds in the cloud without that explicit, warned yes.** The pentest step is **always mode A** (own pre-production host, watched, never cloud, never scheduled).

## How each mode signals completion (replaces poll-only)
- **A (woken by the PR event):** the PM subscribes to the repo's pull-request activity at setup, then **waits idle until a notification arrives** (`ReadNotifications` carries GitHub activity on subscribed PRs). The builder opens a draft PR at build start; it marking the PR **ready** (done) or adding a **`needs-input`** label (blocked) each delivers a notification that wakes the PM, which then reads GitHub with the scoped token (fail-closed, never a personal login) and reads the matching `*-RESULT-*.md` (validated by exact header + mtime) or opens the Code page for the question. **No polling** on the happy path. A single long **backstop check** at the stage timeout covers the case where this surface doesn't deliver GitHub notifications; it is not the primary signal. A Cowork session cannot receive a raw push — this is the notification pipeline delivering the real PR event.
- **B (cloud):** the PM runs the build in its own cloud session and gets the result **inline** — there is nothing to wait on. The `*-RESULT-*.md` is still written to the project folder and committed to the repo as the durable record. The cloud session needs GitHub (clone/push) and the target's deploy credentials reachable per `/pf-setup handoff` (Key Vault / short-lived token), never a stored long-lived secret.

## Who does a hands-on step - the Code session before the user
The Code session has a real terminal on the user's computer. The user is not a pair of hands for commands. **A step is given to the user only when it truly needs a person:**
- typing or approving a secret - a password, a sign-in, a one-time code, a passkey, a payment;
- clicking an approval that the system shows only to a person - an administrator prompt, a permission prompt of the app;
- a decision that is theirs, accepting terms, something physical, or something on a device or account no session can reach;
- an action that would run under their **personal** sign-in to the code host or a cloud account where the project's own scoped token is the rule (`security.md` 16). That rule is not relaxed here: such an action stays with the user, or is done by a session only on their yes for that one action.

**Everything else that amounts to "run this in a terminal" goes to the linked Code session** - a PowerShell or shell command, a script, starting or checking a program, reading a local log, checking a version or a setting, a local set-up step for a tool that is already approved. The Cowork seat types it as a task in plain words: what to run, what the result should look like, and the line `When finished or stuck: /pf-link notify` (`session-link.md`). The Code session runs it and reports the output; if the system raises an administrator or permission prompt, the user clicks that and nothing else.
- Before handing any step to the user, say in one line why a session cannot do it. "It is a PowerShell command" is not a reason; "it needs your password" is.
- If the Code session cannot take it because it is not linked or a tool is missing, say that and fix the link - do not pass the work to the user instead.
- This widens nothing: a session never types a password or a code, never uses a personal sign-in on its own, and a destructive or billable step still needs the same yes as always.

## Unchanged in both modes
The human approval gates do not move: **design sign-off**, **deploy go-live** (always a yes), **pentest scope** (never scheduled, never `--go`), and **client-data go-live**. The contracts (performance, SEO, security, compliance, simplicity, design, cost) are met in full whichever mode builds the code.

## A founder-only job is guided, never just handed over
When a step is the owner's alone (a sign-in, a code, a token, a consent, a payment, a reserved final button), follow `founder-steps.md`: a guide card with every non-secret value ready, then one page at a time with the exact words on the page, non-secret fields filled, and each step watched and confirmed - by the Cowork seat in a browser, by the Code session on the computer. Never "please do X and tell me when it is done".

## Cloud sessions from the terminal (added 26 Dec 2026)
Source: Claude Code's own page "Use Claude Code in the cloud" (code.claude.com/docs, opened 26 Dec 2026). What it says:
- `claude --cloud "<task>"` starts a new cloud session for the repository in the current directory. The cloud machine clones that repository's GitHub remote at the current branch, so local commits are pushed first. Each such command starts its own session, and the sessions run independently.
- `claude -p "<message>" --cloud <session-id>` puts one message into a cloud session that is already running and exits without waiting for the answer. It works from any machine signed in with `claude auth login`; `--output-format json` returns `{ok, session_id, url}`.
- `claude --teleport <session-id>` brings a cloud session into the terminal, from a checkout of the same repository.
- A cloud session has approximate limits of 4 vCPU, 16 GB RAM and 30 GB disk, which "may change over time". It counts toward the plan's usage, with no separate charge for the machine, and several at once use the limits proportionately.
- It needs sign-in with a claude.ai account. Organisations with Zero Data Retention or customer-managed encryption keys cannot start cloud sessions. In an Anthropic-hosted environment, network access is limited by default and git credentials stay outside the sandbox.
What the factory does with it - mode B only, so only where the project's data may be built in the cloud (never by default for `data_sensitivity: high`):
- **A second way to deliver a fixed line.** When the PM cannot type into a lane's cloud session through the browser, the PM's own Code session may send the same fixed line with `claude -p "<the line>" --cloud <session-id>`. The line, the authorized-session file and the proof are unchanged (`session-link.md`); only the way the line travels differs. A Remote Control session on the owner's computer is not a cloud session and cannot be reached this way.
- **One lane, one cloud session, one branch.** Lanes that run at the same time each get their own session and their own branch, as in mode A.
- **Lanes that test at the same time do not share one test database.** Each lane's tests run against a test database or schema of its own, made for the run and removed after it (`migrations.md` A). No lane tests against production.
- **Usage is said before it is spent.** Several sessions at once draw on the same plan. The PM says how many it means to start and waits for the owner's yes.
Not yet seen on a real project.
