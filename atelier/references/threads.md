# Projects with threads - what changes for lanes, and what does not

Added 9 Dec 2026. Claude's new version of projects (beta) puts one conversation in charge - the **project coordinator** - which starts a **thread** for each piece of work. Facts below are from Claude Code's "Claude projects" page and the Help Center article "What are projects?", both read 9 Dec 2026. The feature is in beta and these lines will age: re-read the pages before relying on one.

## What is true about it
- A thread "is a separate session with its own context window that does one piece of work and reports back to the conversation when it finishes." The coordinator "sees what threads report back, not every step they take."
- "Each one is a cloud session unless you let Claude run it on your computer." A local thread "is a Claude Code session in a folder on your computer, connected through Remote Control", and works with that machine's files, tools, settings, hooks and permission rules.
- A **cloud** thread clones the project's repositories and loads their skills, agents and commands, but "Cloud threads don't read permission rules from a repository's `.claude/settings.json`", and hooks from that file do not apply either.
- Threads share the project's instructions; cloud threads also start with its memory and files. A local thread starts with the instructions but not the memory files.
- "Threads run in auto mode when it's available."
- One thread messaging another, or reading another thread's conversation, is not described. Results go back to the coordinator.
- "A project uses your plan faster than a single session does."
- A classic project is not changed unless it is upgraded, and at launch a project with local folders or scheduled tasks cannot be upgraded.

## What this means for a factory project
- **Nothing breaks.** A factory project keeps its state in a local folder, so today it stays a classic project and every hand-off works as before. Do not upgrade a factory project to the new version until this file says the thread hand-off has been tested.
- **A coordinator is the PM seat, a thread is a lane** - the same shape the factory already has. In a new-version project the coordinator can start a lane's thread itself and is told when it finishes, with no typing through the browser.
- **A lane is built only in a local thread.** The builder plugin, its activity hook and the machine's permission rules exist on the owner's computer. A cloud thread has none of them, so a factory lane is never built in one. (Cloud building is hand-off mode B, with its own rules in `handoff.md`.)
- **A thread's report is a notice, never a result.** The result file is still read and validated, and the build, merge and deploy approvals are still the owner's, given in the coordinator's conversation. Auto mode in a thread changes none of that (`auto-mode.md`).
- **Each thread has its own context,** which is exactly rule 1 of `token-budget.md`: one request, one fresh context.
- **Between two projects or two coordinators,** nothing new exists: partner seats (`seats.md`) remain the way they hand work to each other.

## Not yet supported
A hand-off mode that starts lanes as threads. It will be added after it has been run end to end in a test project: starting a local thread with the builder plugin loaded, the session proof (`session-link.md`), the result file, and one approval gate.
