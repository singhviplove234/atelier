# Token budget - most tokens go to re-reading, so keep what is re-read small

Added 9 Dec 2026, after a month of real usage was measured: 98.5% of the tokens were the session re-loading its own earlier conversation, under 0.3% was new writing, and three long sessions made up 77% of the total. The cure is not shorter answers. It is shorter sessions.

What is true about it (Claude Code's cost page and Anthropic's "Maximizing the value of your Claude Code sessions", both read 9 Dec 2026 - re-check before relying on a number):
- "Claude Code sends your full conversation with every request." and "Stale context wastes tokens on every subsequent message."
- "One long session costs more than the same work spread over a few short ones".
- Re-read text is cheap only while it is cached, and the cache "expires after an hour" on a subscription. After a longer break the next message "misses the cache and reprocesses your full context."
- Changing the model or the effort level in the middle of a conversation "can bust your prompt cache."
- "/compact reads the conversation it summarizes, so compacting a large context is itself a large request. When you want a fresh start instead of continuity, /clear costs nothing."
- A timed task inside a session "fires on its interval even while the session is idle, sending your full context each time."

## The rules
1. **One request, one fresh context.** Everything a build, merge, deploy or harden needs is in files: the request, the spec, the last result. So the Code session starts each new request with an empty conversation (`bridge.md` step 2c types `/clear` first). Nothing is lost, because nothing lived only in the conversation.
2. **A fix round keeps its context only while it is warm.** A re-run of the same lane within an hour of its last result continues in the same conversation. After an hour the cache is gone, so it starts fresh like any other request.
3. **No timers in a working session.** The PM seat waits for the pull-request event or the notice (`handoff.md`), with one long backstop. It never checks on a short interval, and a lane's Code session never runs a loop.
4. **Choose the model before the first message, and leave it.** Which model suits which seat is in `models.md`. A lane that does routine work starts on a lighter model, with a stronger advisor for that session only where it helps (`advisor.md`). Neither is switched mid-conversation: a model is put right only at a fresh start.
5. **Keep noise out of the conversation.** Test and build commands run with their quiet options, or their output is cut to the part that failed. A long report goes to a file and the conversation gets its path and its last lines.
6. **A conversation is replaceable; the files are not.** The project's state is `factory.json` and the files beside it. When a Cowork conversation has grown long, the owner starts a new one in the same project and says `/pf-ship <slug>` or `/pf-board`: it picks up from the files. For a seat in a team project the safe way is `/pf-retire` in the old conversation and `/pf-new` in the fresh one (`handover.md`); a Code session uses `/pf-retire`, then `/pf-link` in the new session. In a team project the PM seat does this for every lane from one command, `/pf-retire lanes` (`handover.md`).
7. **Before walking away from a session that must be kept,** finish the step and let it write its result. If it truly must stay open across a break of more than an hour, `/compact` first; otherwise expect the next message to cost a full re-read.
8. **Measure, do not guess.** Usage is read from the tool's own numbers (the session's usage view, or a usage report over the local logs), by session and by day. A claimed saving is reported only after two builds show it.

## What this does not ask for
- Deleting the factory's rules. Their text is read once per request and is a small part of the total; the gates do not depend on the model's judgement.
- Shorter answers, or skipping verification to save tokens. A gate is never traded for a saving.

## What Anthropic measured about rules like these (added 21 Dec 2026)
Source: "Unhobbling agent harnesses", Lance Martin, Anthropic, 8 Dec 2026 (claude.dev/blog, opened 21 Dec 2026). On its own test set, per ticket: a line telling the agent to check finished work again, cost up 23% with no gain; a reviewer on every tool call, cost up about 89% with no gain in accuracy; delegation made mandatory, up 55%; emphasis words and "be extra careful", up 11%. A shown token budget too small for the job (6,000 for a twelve-ticket shift, with nothing enforcing it) left 41% of the late tickets resolved, against 100% with 40,000. The post calls its numbers illustrative.
What the factory does with it, in everything it writes for a session to read (requests, specs, `AUTO.md`, a project's `CLAUDE.md`, its own rules):
- **Checks sit at the gates, on finished work.** `verify`, the contracts and the security pass run once a piece is done. No line tells a session to check again what a gate already checks, and no seat reviews another seat's every step.
- **A limit that is shown is a real one.** Auto mode shows the hours it truly has (`auto-mode.md`). The factory never shows a session a token count to work down to.
- **Say the goal, the reason and what done looks like.** Steps are written out only where order or completeness matters: hand-offs, gates, anything that cannot be undone, anything that spends money. Those stay as hard stops; the same post says to keep required approvals and to keep hard limits as backstops.
- **No emphasis words.** A rule says when it applies and why.
- **Delegation is offered, not ordered.** A request may say when a helper is worth it; it does not require one.
- **A project's own instructions can have the same audit.** In the project's Code session the owner can run Claude Code's own audit, `/doctor prompt-audit`, after `claude update`. It proposes changes and the owner decides. The factory suggests it and never runs it unasked.
None of this removes a gate (see "What this does not ask for").

## The audit commands, as the same source gives them (added 26 Dec 2026)
"Unhobbling agent harnesses" (Lance Martin, Anthropic, 8 Dec 2026, claude.dev/blog; read again 26 Dec 2026) names three commands, each run after `claude update` inside a Claude Code session:
- `/doctor prompt-audit` - reads a project's own instructions: `CLAUDE.md` and its skills.
- `/claude-api prompt-audit` - run in an agent's working directory; reads its prompts, tool descriptions and skills.
- `/claude-api harness-audit` - reads the harness code, and uses saved problem reports as evidence when the project keeps them.
How the factory uses them:
- They are the owner's to start, in a Code session. The factory names the one that fits and does not run it unasked. For a product whose type is an AI agent (`product-types.md`), the second and third are offered at `/pf-harden`.
- The source does not say whether a command changes files by itself. So its output is read as proposals: each change goes through the project's usual path - a branch, `verify`, review.
- The source's own advice is to measure before and after. A change from an audit is kept only when the project's tests still pass and its measured cost has not risen.
- What the source says to keep stays: required approvals, hard limits as backstops, narrow tools that enforce a boundary, and checks against clear completion criteria with limited retries.
