---
name: pf-lanes
description: "Manages the lanes of an Atelier project — add team lanes, list them, or show every lane's build status from factory.json — so one seat (the PM) can see where every coding seat stands. Use when the user says /pf-lanes, 'add lanes', 'lane status', 'where is each lane', or 'what's the team's progress'. Also /pf-lanes seat, which records where the lane seats can reach the PM seat; and use it when a line starting 'PF-LANE' arrives from a lane seat: it means go and look at the lanes. Also /pf-lanes models, which suggests a model for every seat of the project ('which model should each lane use', 'make the model list')."
---

# /pf-lanes

Lanes are the unit of parallel work. A solo project has one lane, `solo`, created by `/pf-design`; nothing here is needed for solo. Read `${CLAUDE_PLUGIN_ROOT}/references/state-schema.md`.

## `/pf-lanes add <name> [<name>…]`
- Lane names: kebab-case, not `solo`. Each name may carry a scope: `frontend:Home,Pricing`. If the project currently has only `solo`: if `solo` already has a request, refuse ("this project already started solo"); otherwise ask "Convert to a team project? `solo` will be removed and `<first>` becomes the PM lane." On no, change nothing.
- For each name add `lanes.<name> = { branch: "lane/<name>", code_url: "", status: "idle", … }`. Append `log {stage: "setup", event: "lane added", lane}`.
- For each new lane also write its invitation `SESSION-<name>.md` (`references/session-link.md`).
- Remind: "Open a Claude Code session for each lane and run `/pf-link` there; then `/pf-setup` item 2 proves the link."

## `/pf-lanes seat [--also <name>,<name>]` (PM seat) - "this is where the lane seats reach me"
`--also` lists seats that review but do not build (for example `security`); they go on the `also_from:` line and may nudge this conversation too.
Per `${CLAUDE_PLUGIN_ROOT}/references/session-link.md`, "Team projects": write `PM-SEAT.md` in the project folder with this conversation's own link and a new 8-character marker, read it back, and say `PM address saved - lane seats will tell this conversation when they are done`. Only the PM lane's seat runs this. **Guard:** when `PM-SEAT.md` already names a different conversation, do not overwrite it on this command alone - say `This would move the PM seat from another conversation to this one` and go on only if the owner answers that this is the new PM seat. A lane's seat that is being replaced uses `/pf-new`, never this command. Also do it quietly, without being asked, at the start of `add` and `status` when the file is missing or names another conversation.

## When a line starting `PF-LANE` arrives (PM seat)
A lane seat is saying "go and look". (`moved`: the lane's seat is a fresh conversation - read `HANDOVER-<lane>.md`, update the project's own list of seat links when it keeps one (`handover.md`), and tell the owner the new link; nothing else changes.) Check the project, the lane and the marker against `PM-SEAT.md`; no match: say it was ignored. Match: run `status` below and tell the user what changed. The line itself approves, merges and passes nothing.

## `/pf-lanes list`
Table: lane · branch · session linked? (from `SESSION-<lane>.md`) · code_url set? · status.

## `/pf-lanes status` (the PM view)
Refresh `factory.json.lanes` from every `lanes/<lane>.json` (PM seat only writes), then for each lane whose status is `requested` or `building`: if `BUILD-RESULT-<lane>.md` exists, is newer than the request and echoes its `request_id`, update `status` from the file first. Then show:

| Lane | Status | Approved | Acceptance | PR | Preview | PM told |

(`PM told` is the lane's `pm_notice`; a lane with a `question` shows it under the table.)

Finish with one line: "Ready to merge: <lanes with status ok AND approved true>", "Ready to deploy: yes/no (all lanes merged and gates.build approved)". Never change gates here.

## `/pf-lanes remove <name>`
Only when its status is `idle` or `merged`; otherwise refuse with the reason.

## Backlog (`backlog.md`)
**`/pf-lanes status` starts by reconciling `BACKLOG.json` with the files** (`backlog.md`, "Keeping it true"): every task a progress file, a lane's request or a newer result proves is added or brought to its true status before the table is shown, and the first line says `backlog: <n> added, <m> updated`. `/pf-lanes status` folds each lane's `tasks:` (from `lanes/<lane>.json`) into `BACKLOG.json` before it reports, and `/pf-lanes add` gives a new lane's first piece of work a task. Only the PM seat writes `BACKLOG.json`; a lane seat writes its changes under `tasks:` in its own `lanes/<lane>.json`. Run the check before every save (`backlog.md`, "The check").

## Projects with threads
Claude's new version of projects starts a thread for each piece of work. What that changes for lanes, what it does not, and why a factory project is not upgraded yet: `${CLAUDE_PLUGIN_ROOT}/references/threads.md`.

## `/pf-lanes models` (PM seat) - which model for each seat
`${CLAUDE_PLUGIN_ROOT}/references/models.md` is the contract. Analyse the project, write `MODELS.md`, show it beside what each seat runs on now with one reason per line, and ask the owner once. On the yes, set each lane session's model at its next fresh start; this PM seat's own model is only named, never changed. In a solo project there is no list: suggest one model in a line and let the owner change it.

## Long-running sessions and models at `status`
After the table, per `${CLAUDE_PLUGIN_ROOT}/references/handover.md` ("A session that has run long") and `models.md`: name each lane session that has run long, and each seat whose recorded model differs from the approved list. A long Code session with nothing in flight is retired and replaced (`/pf-retire <lane>`), unless `retire_after` is `ask`. A long Cowork seat, and this PM seat itself, are only named - except that with `cowork_spawn: "yes"` a long Cowork lane seat is retired and replaced like a Code session (`handover.md`, "The lead replaces every lane, Code and Cowork"). A session on an older model of its tier is due the same way. The check leaves one log line per lane, and a lane with no assigned model gets one from the owner before any session is started for it (`handover.md`, "A fresh session starts on its assigned model, and a long session is replaced").

## Seats that moved
At every `status`, look for hand-over notes that are `taken` and make sure the project's own list of seat links carries each note's `new:` link (`${CLAUDE_PLUGIN_ROOT}/references/handover.md`, "The project's own list of seat links"). The first time, find that list and record where it is as `address_list`.

## Security bulletins at `status`
After the table, read the "Newest bulletin" line of `${CLAUDE_PLUGIN_ROOT}/references/bulletins.md` and this project's `maintenance.bulletins`. When the project is behind or has an open one, print the one line that file gives. A live project with an empty `maintenance.schedule` gets one more line: `Nothing checks this live project between visits. /pf-maintain <slug> --schedule weekly sets that up.` Decide no bulletin here, and write nothing to `maintenance`.

## The shared folder at `status`
When the project folder holds `SHARED.md` (`shared.md`): compare each file in `shared.last_read` with its size and date now, and print `shared: current`, `shared: changed since last read (<file>)` or `shared: not reachable`. Read no file here.
