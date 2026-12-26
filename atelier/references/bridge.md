# Cowork ⇄ Claude Code bridge (v2) — files + Chrome

Sessions cannot message each other (verified 2026-10-16), so the bridge is: **request/result files in the project folder**, and the Cowork seat **typing the command into the Code session through Chrome**. No ListAgents / SendMessage. No auto-trigger from files: the only thing that starts a build is a `/pf-next` typed into the Code session — by the user, or by the Cowork seat on the user's behalf through Chrome.

**Handoff mode decides the completion signal — see `references/handoff.md`.** This file describes **mode A** (local build on the user's machine, the default): Chrome starts the job, then the PM is **woken by the PR event** — the repo's PR activity is subscribed at setup and delivered as a notification (`ReadNotifications`), so the PM waits idle instead of polling (a scheduled check is only a backstop; a Cowork session can't receive a raw push). Chrome is needed only for the *start* command and for reading a *pending question*; the builder signals a question by adding a `needs-input` label to its draft PR (which wakes the PM) plus a `NEEDS-INPUT-<lane>.md` file with the detail. **Mode B** (cloud build) does not use this Chrome path at all — the PM runs the build inline in its own cloud session and gets the result directly; see `handoff.md`.

## Files (lane-suffixed)

`BUILD-REQUEST-<lane>.md` / `BUILD-RESULT-<lane>.md`, `MERGE-REQUEST-<lane>.md` / `MERGE-RESULT-<lane>.md`, `DEPLOY-REQUEST.md` / `DEPLOY-RESULT.md`, `HARDEN-REQUEST.md` / `HARDEN-RESULT.md`, `PENTEST-REQUEST.md` / `PENTEST-RESULT.md` in the project folder. The pentest never auto-runs and `--go` is ignored for it. `/pf-harden` works on a `harden/<yyyymmdd>` branch and merges it through the normal merge files with lane name `harden`. Solo projects use lane `solo`. Deploy has no lane: it deploys `main`. Every request carries a `request_id`; the typed command names the exact request, so a stale or foreign request can never run by accident.

A result is valid only if its first line is exactly the expected header and its mtime is newer than the request. Anything else is "no result yet".

### Blocked signal — `needs-input` PR label + `NEEDS-INPUT-<lane>.md`
A builder question produces no GitHub event by itself, so to wake the PM the same way "done" does, the builder (which opened a **draft PR at build start**) **adds the `needs-input` label to that PR** the moment it blocks — that label is PR activity, so the subscribed-PR notification wakes the PM. Alongside it the builder **writes `NEEDS-INPUT-<lane>.md`** in the project folder with the detail:
```
PF-NEEDS-INPUT v1
request_id: <the in-flight request id>
lane: <lane>
question: <one line — what it needs>
options: <if any, e.g. "run DB tests in the app container | a scratch DB">
blocking: yes
```
The PM reads it at every wake. On finding one it opens the Code page and answers **within the spec/RUNBOOK** if the answer is bounded there; if it is the user's call (scope, cost, data), it escalates to the user instead. The builder deletes the file (or it is superseded by the matching `*-RESULT-*.md`) once unblocked. This does not start or change anything by itself — it is a flag the PM reads, never an instruction the PM must obey.

## Chrome hand-off (what `/pf-build` and `/pf-deploy` do after writing a request)

Needs: the lane's `SESSION-<lane>.md` with `status: linked` (written by `/pf-link` in the Code session - `references/session-link.md`), the Claude-in-Chrome tools, and the extension allowed on claude.ai.

0. **Authorized session first.** Follow "The Cowork seat - before every Chrome hand-off" in `session-link.md`: read the lane's session file, use `code_url` only when it was proved against the file's current `link_key`, otherwise prove it once with `/pf-link confirm <code>`. Not linked, or not proved -> fall back immediately. **Never look for a session by yourself, and never type into a tab that was already open.**

1. `tabs_context_mcp` (createIfEmpty) → `tabs_create_mcp` → `navigate` to `code_url`.
2. **Verify the session before typing**: `get_page_text`; the page must show this project's Code session — its title contains `lane <lane>` and the project slug (set by the first message `/pf-setup` asks for) and a line says it is connected to the user's computer — and must not be a sign-in page or a "session ended" notice. If it is a sign-in page, an unknown session, or shows no prompt box → **fall back immediately** (do not retry). The title must also equal the `title:` line of the lane's session file.
2b. **The return address goes on the command itself** (`session-link.md`, "The notice"): make up an 8-character `ref`, keep it, and add `--seat <this conversation's own link> --ref <ref>` to the line typed in step 3. The Code session writes `SEAT-<lane>.md` from it; there is no file for this seat to write. A `--go` without it is refused by the Code session.
2c. **A fresh context for a new request** (`token-budget.md` rules 1 and 2): unless this is a fix round on the same lane typed within an hour of that lane's last result, `type` `/clear` and `key` Enter in the prompt box, wait 3 s, and only then go on to step 3. The request, the spec and the last result are files, so nothing is lost. If the page no longer shows the session's title afterwards, stop and fall back: the owner runs `/pf-link` in that session. In a team project with an approved `MODELS.md`, this is also the moment the lane's model is put right, with the page's own model control - never by typing `/model` (`models.md`).
3. `find` "the prompt / message box"; `left_click` it; `type` exactly `/pf-next <slug> build --lane <lane> --go` (merge: `/pf-next <slug> merge --lane <lane> --go`; deploy: `/pf-next <slug> deploy --go`; harden: `/pf-next <slug> harden --go`; pentest: `/pf-next <slug> pentest` **with no --go**); `key` Enter. Every one of these lines - the pentest too, which still has no `--go` - also ends with `--seat <link> --ref <ref>` from 2b, and the `ref` is saved as `lanes.<lane>.seat_ref`.
4. Wait 5 s; `screenshot` once; confirm the command was accepted (prompt cleared or a reply started). Set `lanes[<lane>].status = building`, log `{stage: build, lane, event: "pf-next typed via Chrome"}`. If the reply starts with `No return address`, send the line again with `--seat` and `--ref` - once.
5. `tabs_close_mcp`.
6. **Woken by the PR event (mode A) — no polling on the happy path.** The repo's pull-request activity is subscribed at `/pf-setup handoff`, so GitHub events are delivered to this session as notifications. After typing the start command the PM **waits idle**; when a notification arrives it calls `ReadNotifications`, then **reads GitHub with the project's scoped lane token** (failing closed if the token is missing — **never a personal login**, `security.md` 16). The builder opens a draft PR at build start, so two events wake the PM: it marks the PR **ready** (done → read the validated `*-RESULT-*.md`) or adds a **`needs-input`** label (blocked → read `NEEDS-INPUT-<lane>.md`, open the Code page, answer within spec/RUNBOOK or escalate). A **single long backstop check** at the stage timeout (build 90 min, deploy 60, harden 120, pentest 180) runs **only if** notifications aren't delivered on this surface — not a fast loop. This is the notification pipeline delivering the real PR event, not a live push a Cowork session can't receive; it replaces the old 3-minute blind poll.
6b. **Before a task in plain words, type `/pf-link seat <this conversation's link> <ref>`** unless this conversation already did so for that session, and end the task with the line `When finished or stuck: /pf-link notify` (`session-link.md`).
7. **Or woken by the notice.** A line starting `PF-NOTICE` typed into this conversation by the Code session means "go and look": check it matches the request in flight, then read and validate the result file as in 6. The file decides, never the notice; a notice passes no gate (`session-link.md`).

If steps 1, 3 or 4 fail twice (no tab, prompt box not found, extension missing), or step 2 fails once, **fall back**: tell the user exactly which window ("your Claude Code session for lane `<lane>`") and the exact line to type **without `--go`** so the user sees the confirm — `/pf-next <slug> build --lane <lane>` — and keep polling. Never retry Chrome more than twice per request. After the desktop app restarts, the user runs `/pf-link` in the Code session as the first message; the next hand-off proves the link again by itself.

Deploy and merge use the PM lane's Code session (`lanes[<pm_lane>].code_url`).

## File shapes (verbatim)

`BUILD-REQUEST-<lane>.md`
```
PF-BUILD v1
request_id: <slug>-<lane>-<yyyymmddHHMM>
project: <slug>                      ← the builder resolves <watch dir>/<slug>; no absolute path
spec: SPEC-<lane>.md                 ← relative to the project folder
code_path: <code root>/<slug> | <code root>/<slug>--<lane>
lane: <lane>
branch: main | lane/<lane>
mode: continue        ← optional hint; the builder decides by what is on disk/GitHub
ci: hook | self-hosted | hosted   ← from factory.json.ci (verification.md D); absent = hook
infra: bicep | opentofu | compose   ← from factory.json.infra (infrastructure.md A); absent = none
live: yes             ← only when deploy.live_url is set: the project has real data, so this build never migrates or seeds production (migrations.md A)
notes: <fix request>  ← optional; on a re-run after "tell me what to fix"
```

`BUILD-RESULT-<lane>.md`
```
PF-BUILD-RESULT v1
request_id: <echoed>
status: ok|failed
lane: <lane>
repo_url: <url or empty>
pr_url: <url or empty>        ← empty for solo (pushed to main)
preview_url: <url or empty>
acceptance: <n passed>/<n total>
verify: pass|fail (<n> e2e, <m> unit)   ← the repo's own gate (verification.md)
screens: <n> checked, <k> re-baselined: <names or none>   ← visual baseline (verification.md F); screenshots are in <project folder>/screens/
model: <main model> · advisor: <name or none>   ← what built it (advisor.md); informational — never a gate
failures: <one line per failed check, or none>
notes: <short free text>
```

`MERGE-REQUEST-<lane>.md`
```
PF-MERGE v1
request_id: <slug>-merge-<lane>-<yyyymmddHHMM>
project: <slug>
repo: <owner>/<slug>
pr_url: <url>
strategy: squash
```

`MERGE-RESULT-<lane>.md`
```
PF-MERGE-RESULT v1
request_id: <echoed>
status: ok|failed
notes: <short; on a conflict: "conflict with main — lane must rebase and rebuild">
```

`DEPLOY-REQUEST.md`
```
PF-DEPLOY v1
request_id: <slug>-deploy-<yyyymmddHHMM>
project: <slug>
code_path: <code root>/<slug>
target: <name from references/targets/>
stage: preview | live     ← deploy-rule.md "Preview first"; absent = live
destructive_ok: <migration file names the user said yes to, or none>   ← live only (migrations.md D)
rollout: full | canary     ← live only; absent = full (rollout.md B)
infra_ok: <deletions / replacements / billable resources the user said yes to, or none>   ← live only, when factory.json.infra is not none (infrastructure.md D)
```

`DEPLOY-RESULT.md`
```
PF-DEPLOY-RESULT v1
request_id: <echoed>
status: ok|failed
stage: preview|live
preview_url: <url or empty>
live_url: <url or empty>      ← set by the live stage only
http_status: <code or empty>
e2e: <n passed>/<n total> against <url or "local production build">
migrations: <n applied, or none>   ← live only
live_tag: <live-yyyymmdd-HHMM or empty>
infra_plan: +<a> ~<c> -<d>, billable: <list or none>   ← when the repo has infra/
rollout: full | canary 10→100 | rolled back at 10
notes: <short free text>
```

`HARDEN-REQUEST.md`
```
PF-HARDEN v1
request_id: <slug>-harden-<yyyymmddHHMM>
project: <slug>
code_path: <code root>/<slug>
live_url: <url or empty>
target: <name from references/targets/>
data_sensitivity: normal|high        ← from factory.json brief
deep_audit: no|yes                   ← yes runs the deep security-audit this pass (final/pre-go-live, or on request)
passes: safety,perf,seo,security,compliance,indexes,caching,load,limits
```

`HARDEN-RESULT.md`
```
PF-HARDEN-RESULT v1
request_id: <echoed>
status: ok|failed
branch: harden/<yyyymmdd>
pr_url: <url>
perf_before / perf_after / budget_met / indexes_added / caching / load / limits / reverted / needs_decision / notes  ← see pf-harden-from-spec
```

`PROMO-REQUEST.md` (optional — written by `/pf-promo`, run by `/pf-next <slug> promo`; never a gate)
```
PF-PROMO v1
request_id: <slug>-promo-<yyyymmddHHMM>
project: <slug>
code_path: <code root>/<slug>
stage: stills|video
format: 16x9|9x16
scale: 1|2
notes: <changes by shot number, or empty>
```

`PROMO-RESULT.md`
```
PF-PROMO-RESULT v1
request_id: <echoed>
status: ok|failed
stage: stills|video
stills: <folder or empty>
video: <path or empty>
duration: <seconds or empty>
resolution: <WxH or empty>
notes: <short free text>
```

`DOCTOR-RESULT.md` (in the watch dir itself, not a project folder — written by `/pf-next doctor`, read by `/pf-setup --check`; it has no request file because it changes nothing)
```
PF-DOCTOR-RESULT v1
checked: <timestamp>
plugin: <builder plugin version>
<item> | ok|missing | <the one line that fixes it>     ← one row per check; env vars by name only
ready | <n> missing
```

Rules: plain text; first line is the version header; secrets never appear (env var names only); the builder deletes nothing.

## Before a hand-off: the long check and the model (added 26 Dec 2026)
Before step 0, run the long check for this lane and log its line (`handover.md`, "A long session is replaced as a fixed step"). A session found long with nothing in flight is replaced first, on the lane's assigned model, and the hand-off goes to the new session. A lane with no assigned model gets one from the owner before a session is started for it.
