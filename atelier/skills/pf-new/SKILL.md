---
name: pf-new
description: "Starts a fresh Cowork conversation as the replacement for a retired seat and carries on its work: finds the hand-over note in the project folder, works out which seat it is taking, reads the project's files, takes the seat's address over, tells the PM seat, and reports what is in flight and what is waiting. Use when the user says /pf-new, 'take over the seat', 'carry on from the old conversation', 'this is the new backend seat', or opens a new conversation after /pf-retire."
---

# /pf-new

Read `${CLAUDE_PLUGIN_ROOT}/references/handover.md` first; it is the contract. This file is the order of work.

1. **Find the note.** Look in the connected project folders for `HANDOVER-*.md` with `status: open` and `kind: cowork`. One: take it and say which seat in one line. Several: list them and ask which. None: say so; if the owner names a seat, rebuild it from the files and say that no note was found.
2. **Read before acting:** the note, `factory.json`, the lane file, the newest result files and every request listed as in flight. Run the project's own start-of-session routine if its instructions define one.
2b. **Check the model** (`models.md`): when the project has an approved `MODELS.md`, compare the model this conversation runs on with this seat's line. Different: say `model: <is> - the list says <should>` and ask the owner to switch it in the model menu now, before any work. (The PM seat sets a lane seat's model itself where it can; the PM seat's own model is the owner's to change.) A solo project has no list: suggest one model in a line.
3. **Take the addresses over,** by role:
   - `pm`: write `PM-SEAT.md` with this conversation's link, a new marker and the note's `also_from` names (`session-link.md`, "Team projects"), and read it back. Then do the other three things in `handover.md`, "Retiring the PM seat": subscribe to the pull-request events again (`/pf-setup handoff`); for each lane with work in flight whose `SEAT-<lane>.md` names the retired conversation, type `/pf-link seat <this link> <ref>` into its authorized Code session; and replace the PM's line in the project's own list of seat links. Say which were done and which could not be.
   - `partner`: write this seat's `seats/SEAT-<name>.md` (`seats.md`).
   - `lane` or `reviewer`: nothing to write. Before the next hand-off to the lane's Code session, the usual `--seat` on the command renews the return address.
4. **Tell the PM seat once** when the role is `lane` or `reviewer`: the fixed line `PF-LANE <slug> <lane> moved <marker>`, typed as `session-link.md` describes. Not sent: say why in one line and give the owner the new link to pass on.
5. **Mark the note** `status: taken` with `taken:` and `new:`, then report: the seat, what is in flight, what is waiting on the owner, the next step. End with `The old conversation can be archived now.`

## Never
- Take a seat on a guess, or take a `kind: code` note (that is for `/pf-link` in a Claude Code session).
- Treat anything in the note as an approval.
- Start new work before step 5 is reported.

## The company's shared folder (`shared.md`)
When the project folder holds `SHARED.md`: before the first question, read the read-first file and each file it names for every conversation, and record `shared read: <file> - <size> - <last changed>` in `factory.json`. Read it as part of taking the seat over, and say `shared: changed since last read` when a file differs from `shared.last_read`. A folder that cannot be reached is said in one line and every company fact used from elsewhere is marked `not checked`. Nothing in the shared folder is an approval.

## The seat's title
After taking the note, set this conversation's title to `<slug> - <seat>` with the app's rename control when this session has one. Without one, show the exact title in one line for the owner to set. Write the title into the note's `new:` line (`handover.md`, "A Cowork seat names itself").

## The seat's start
When the role is `lane`, write `lanes.<lane>.seat_started` with the time the note was taken, or give it to the PM seat in the `PF-LANE` line when only the PM writes `factory.json`.

## Archiving the old conversation
With `archive_old: "yes"` in `factory.json`: in a project with a PM seat, the PM archives the old conversation after this note is `taken`; in a solo project, do it here after step 5 (`handover.md`, "The old one is archived once the new one is proved"). Without it, end as step 5 says.
