---
name: pf-retire
description: "Ends a long-running Cowork conversation safely so a fresh one can carry on its work: works out which seat this conversation is (the PM, a lane's seat, a reviewer or a partner seat), moves anything that lives only in the chat into the project's files, and writes a hand-over note. Use when the user says /pf-retire, 'retire this seat', 'retire this session', 'this conversation is too long', 'start fresh', 'hand over to a new conversation', or wants to cut token use on a long project. The fresh conversation then runs /pf-new. In the PM seat of a team project also /pf-retire lanes and /pf-retire LANE, which retire the other seats from here ('retire all lanes', 'retire the backend lane'); and use it when a line starting 'PF-RETIRE' arrives from the PM seat."
---

# /pf-retire

Read `${CLAUDE_PLUGIN_ROOT}/references/handover.md` first; it is the contract. This file is the order of work.

1. **Which seat am I.** Follow "How a seat knows which seat it is". One clear answer: say it in one line and go on. Several or none: show what was found and ask the owner one question. Never guess.
2. **Anything in flight.** Look for requests this seat started that have no result file, and questions or approvals asked here and not answered. If there are any, say which and ask: wait, or hand over anyway.
3. **Empty the conversation into the files.** Write what was agreed here and is not yet in the spec, the lane file, a question file or the log. Then run the project's own end-of-session routine if its instructions define one. Say in two or three lines what was written and where.
4. **Write `HANDOVER-<seat>.md`** (one per lane when this seat holds several), read it back, and check `project:` matches the folder.
4b. **The PM seat** (`handover.md`, "Retiring the PM seat"): retire it last, after the lane seats. Copy the reviewer names from `PM-SEAT.md` into the note's `also_from:` line, list every lane that has a request in flight, and list every approval this conversation was waiting for.
5. **Stop.** Say: `Seat <seat> is ready to hand over. Start a new conversation in this project with the same folders and say /pf-new. Keep this conversation until the new one confirms.`

## `/pf-retire lanes` · `/pf-retire <lane>` - the PM seat retires the other seats
Only in the PM seat (step 1 tells which seat this is), on the owner's words here. Follow `handover.md`, "The PM retires the lanes", one lane fully done before the next:
a. **Skip** a lane with a request in flight or an open question, and name it.
b. **Its Code session:** `bridge.md` steps 0 to 2, **no `/clear`**, then type `/pf-retire --go --seat <this conversation's link> --ref <ref>`. Wait for the notice, or check once after 3 minutes. Retired means: the session file reads `released` and `HANDOVER-code-<lane>.md` is `open`.
c. **Every Cowork seat, as a pass of its own after the Code sessions** - each lane's Cowork conversation and each reviewing seat on `also_from`, whether or not it has a Code session. Address: the project's own list of seat links, then the last hand-over note's `new:` line, then `SEAT-<lane>.md`. Type `PF-RETIRE <slug> <lane> <marker>` into its conversation and wait for its `PF-LANE` line. No address for a seat, or no list at all: open this project's page in the browser and type `PF-RETIRE <slug> all <marker>` into every conversation listed there except this one and those already done. Retired means: its `HANDOVER-<seat>.md` is `open`.
d. **The replacement:** start the Code session yourself when `code_spawn` is `yes` (`handover.md`, "Starting the replacement"): on the owner's computer, never a cloud environment; before the first message set the model the approved `MODELS.md` names (`models.md`) and then the permission mode Auto; after the link is proved, check all three on the page - runs on the owner's computer, the right model, mode Auto - and hand it no work until they hold. A Cowork seat goes on the owner's list with its model.
e. **The first real use in a project:** do one lane - its Code session and its Cowork seat - show the result, and go on only when the owner says so.
f. **Count before finishing:** every lane and every name on `also_from` is retired or on the owner's list with the reason. A run that retired only the Code sessions is not finished - go back to c.
Finish with the one list for the owner, and log each retire in `factory.json` (`{stage: "retire", lane, event}`).
`/pf-retire lanes` never includes this PM seat. Plain `/pf-retire` here still means this conversation, and only the owner says it.

## When a line starting `PF-RETIRE` arrives (a lane's seat)
`session-link.md`, "A lane seat - when a line starting `PF-RETIRE` arrives": check the project, the lane and the marker against `PM-SEAT.md` (`all` in place of the lane means whichever seat this conversation holds). No match, or this is the PM seat: say it was ignored. Match: do steps 1 to 4 above without asking the owner; with anything in flight write no note and answer `failed`, with the reason in `lanes/<lane>.json` under `question`. Then nudge the PM seat (`PF-LANE <slug> <lane> done <marker>`) and stop.

## Never
- Archive, delete or close anything, or change `PM-SEAT.md`.
- Write a secret, a token or a customer's details into the note.
- Carry on working in this conversation after the note is written, except to answer the owner's questions about it.
- Retire the PM seat from `/pf-retire lanes`, a `PF-RETIRE` line, auto mode or your own judgement.

## After the replacements are proved
`/pf-retire` itself archives nothing. With `archive_old: "yes"`, once a lane's replacement is proved the PM seat archives the old conversation or session from the browser (`handover.md`, "The old one is archived once the new one is proved") and counts them in its report: retired, replaced, archived, left to the owner.
