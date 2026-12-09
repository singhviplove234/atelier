---
name: pf-retire
description: "Ends a long-running Cowork conversation safely so a fresh one can carry on its work: works out which seat this conversation is (the PM, a lane's seat, a reviewer or a partner seat), moves anything that lives only in the chat into the project's files, and writes a hand-over note. Use when the user says /pf-retire, 'retire this seat', 'retire this session', 'this conversation is too long', 'start fresh', 'hand over to a new conversation', or wants to cut token use on a long project. The fresh conversation then runs /pf-new."
---

# /pf-retire

Read `${CLAUDE_PLUGIN_ROOT}/references/handover.md` first; it is the contract. This file is the order of work.

1. **Which seat am I.** Follow "How a seat knows which seat it is". One clear answer: say it in one line and go on. Several or none: show what was found and ask the owner one question. Never guess.
2. **Anything in flight.** Look for requests this seat started that have no result file, and questions or approvals asked here and not answered. If there are any, say which and ask: wait, or hand over anyway.
3. **Empty the conversation into the files.** Write what was agreed here and is not yet in the spec, the lane file, a question file or the log. Then run the project's own end-of-session routine if its instructions define one. Say in two or three lines what was written and where.
4. **Write `HANDOVER-<seat>.md`** (one per lane when this seat holds several), read it back, and check `project:` matches the folder.
4b. **The PM seat** (`handover.md`, "Retiring the PM seat"): retire it last, after the lane seats. Copy the reviewer names from `PM-SEAT.md` into the note's `also_from:` line, list every lane that has a request in flight, and list every approval this conversation was waiting for.
5. **Stop.** Say: `Seat <seat> is ready to hand over. Start a new conversation in this project with the same folders and say /pf-new. Keep this conversation until the new one confirms.`

## Never
- Archive, delete or close anything, or change `PM-SEAT.md`.
- Write a secret, a token or a customer's details into the note.
- Carry on working in this conversation after the note is written, except to answer the owner's questions about it.
