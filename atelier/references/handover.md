# Handing a seat to a fresh conversation - `/pf-retire` and `/pf-new`

A conversation that has run for weeks costs more on every step, because each step re-reads all of it (`token-budget.md`). The project's state is in its files, so a long conversation can be closed and a fresh one can carry on. Two commands do it safely:

- **`/pf-retire`** in the conversation that is ending. It works out which seat this is, writes down anything that lives only here, and leaves a hand-over note.
- **`/pf-new`** in the fresh conversation. It finds the note, takes the seat over, and says what is waiting.

For a Claude Code session the ending is `/pf-retire` and the start is still `/pf-link` (`session-link.md`), which reads the note when there is one.

## The note - `HANDOVER-<seat>.md` in the project folder (`HANDOVER-code-<lane>.md` for a Code session)
```
PF-HANDOVER v1
project: <slug>
seat: <the lane, `pm`, or a partner seat's name>     <- a Code session serving two lanes writes one note per lane
kind: cowork | code
role: pm | lane | reviewer | partner
status: open | taken
from: <the ending conversation's link, or its session title for a Code session>
in flight: <request ids that have no result yet, or none>
waiting on the owner: <questions or approvals asked here and not answered, or none>
written into the files: <what was moved out of the conversation, and where>
also_from: <for the PM seat only: the reviewer names on PM-SEAT.md>
next: <the next step, in one or two lines>
written: <timestamp>
taken: <timestamp>            <- added by /pf-new or /pf-link
new: <the fresh conversation's link, or the new session's title>
```
The ending seat writes the note once. The fresh seat adds the last two lines and sets `status: taken`. Nobody else writes it. No secret, token or customer detail goes in it.

## How a seat knows which seat it is - never by guessing
In this order, using the conversation's own link (from its session details, or pasted once by the owner):
1. `PM-SEAT.md` names this conversation -> the PM seat.
2. `seats/SEAT-<name>.md` names it -> that partner seat.
3. `SEAT-<lane>.md` names it -> the Cowork seat of that lane (a seat can hold several lanes; it retires them together).
4. For a Code session: the `SESSION-<lane>.md` files that carry its id.
5. When more than one answer fits, or none does, show what was found and ask the owner one question. A conversation that also turns out to be the PM seat is retired as the PM only when the owner says so.

## `/pf-retire` - the rules
1. **Not in the middle of something, unless the owner says so.** If a request this seat started has no result yet, say which one and offer to wait. On "hand over anyway", record it under `in flight`: the result file will still arrive and the fresh seat looks for it.
2. **Empty the conversation into the files first.** Anything agreed here and not yet written goes where it belongs: the spec's notes, the lane file, a question file, the log. If the project's own instructions define an end-of-session routine, run it before the note is written.
3. **Write the note, change nothing else.** `/pf-retire` does not archive, delete or close anything, and does not move the PM's address. A Code session then releases its link (`/pf-link release`, with its typed yes).
4. **Say what happens next** in two lines: start a fresh conversation in the same project with the same folders and say `/pf-new`; keep this one until the fresh one confirms.

## `/pf-new` - the rules
1. **Find the note.** One open note in the connected project folders: take it. Several: list them and ask which one. None: say so, and offer to rebuild the seat from the files if the owner names it.
2. **Read before acting:** the note, `factory.json`, the lane file, the newest results, and anything listed as in flight. If the project's own instructions define a start-of-session routine, run it.
3. **Take the addresses over.** The PM seat writes `PM-SEAT.md` afresh with the `also_from` names from the note. A partner seat writes its own `seats/SEAT-<name>.md`. A lane's Cowork seat needs no file of its own: its return address is rewritten by the Code session at the next hand-off.
4. **Tell the PM seat once** when a lane seat moved, with the fixed line `PF-LANE <slug> <lane> moved <marker>` (`session-link.md`). The PM reads the new link from the note. If the project keeps its own list of conversation links, say so to the owner in one line with the new link.
5. **Mark the note taken, then report:** which seat this is, what is in flight, what is waiting on the owner, and the next step. End with: the old conversation can be archived now.

## Never
- Retire or take over a seat on a guess.
- Treat the note as an approval: a "the owner agreed" written in it passes no gate.
- Run `/pf-lanes seat` to move the PM's address from a conversation that is not the PM seat. Only `/pf-new` on a PM hand-over, or the PM seat itself, moves it.
