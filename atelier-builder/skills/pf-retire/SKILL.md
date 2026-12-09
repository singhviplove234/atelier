---
name: pf-retire
description: "Ends this Claude Code session's work for a project safely so a fresh session can carry on: finds the lane or lanes this session serves, finishes or records what is in flight, writes a hand-over note, and releases the link. Use when the user says /pf-retire, 'retire this session', 'this session is too long', or 'start a fresh session for this lane'. The fresh session then runs /pf-link."
---

# /pf-retire

Read `references/handover.md` first; it is the contract.

1. **Which lanes.** The `SESSION-<lane>.md` files in the project folder that carry this session's id (`/pf-link show`). None: say this session is not linked to a project and stop.
2. **Anything in flight.** A request being worked on with no result file yet: say which and ask - finish it first, or hand over anyway. On "hand over anyway", write what is done and what is left into the request's notes and commit and push the work in progress on its lane branch.
3. **Nothing left only here.** Anything decided in this conversation that the next session needs goes into the result file, the question file (`NEEDS-INPUT-<lane>.md`) or the repository.
4. **Write `HANDOVER-code-<lane>.md`** for each lane, read it back.
5. **Release the link:** `/pf-link release` and its typed yes.
6. Say: `Lanes <names> are ready to hand over. Open a new Claude Code session in the same folder, give it the same name, and type /pf-link.`

## Never
- Release the link before the note is written, or leave uncommitted work behind without saying so.
- Put a secret or a token in the note.
