---
name: pf-write
description: "Writes or checks words meant for readers outside a Atelier project - the copy on a product's screens, a product description, an article, an email, sales copy, a post, documentation, release notes, a report - from facts on file, in plain language, for the industry and the regions it is for, and free of the known signs of machine-written text. Use when the user says /pf-write, 'write the copy for the product', 'write the product description', 'write the docs for the product', 'write the product's release notes', 'check this text for signs of AI writing', or 'rewrite this so it does not read as machine-written'. Supports --check for a text that already exists. It never publishes or sends anything."
---

# /pf-write [slug] <what to write> [--kind <kind>] [--region <regions>] [--lang <code>] [--tone] [--check <file>]

Read first, every time:
- `${CLAUDE_PLUGIN_ROOT}/references/writing.md` - the contract. This file is the order of work.
- `${CLAUDE_PLUGIN_ROOT}/references/writing-voice.md` - the ways of saying one thing, and which form fits which situation.
- `${CLAUDE_PLUGIN_ROOT}/references/writing-languages.md` - when the text is in, or will be put into, a language other than English.
- The project's voice card in `BRAND.md`, when it has one (`writing-voice.md`, section 3). None: the default voice, and offer once to write the card.
- `${CLAUDE_PLUGIN_ROOT}/references/compliance.md` for the regions and the industry, when the text makes a claim, sells, or goes to a list of people.

## 0. `--check <file>`
Only steps 4 to 6, on the text as it is. Report what the check found and what was changed. A text the owner wrote is not rewritten beyond the lines the check names, unless he asks.

## 1. Five lines before any sentence
Write them down, asking the owner once for what is missing:
1. The reader: who, and what they already know.
2. What they should know or do after reading.
3. The kind (`writing.md`, section 4) and where it will appear. A place that does not show Markdown gets `--plain`.
4. The regions, and the variety of English. More than one country, or a translation later, gets `--global`.
5. The industry, and who answers for its claims.
6. The situation and the way: the row of `writing-voice.md`, section 5, that fits, and the way from its section 4. The moment decides before the brand does: bad news, money, law, a risk and an error are said directly or formally.
7. The language. Not English: settle the eight decisions of `writing-languages.md`, section 2, first, and name who will read the text as a native reader.

## 2. Facts on file
List every fact the piece will use, each with where it comes from: the project's own files, a page opened today (name it and the day), a measurement, the owner's words. A claim with no source is left out or put to the owner as a question. Nothing is filled in with general statements to reach a length.

## 3. Draft
Follow the row for the kind, the industry's lines and, with `--global`, section 6. Start with what the reader most needs. Stop when the facts run out.

With `--tone`, write the same text in two or three of the ways and name each. Every variant carries the same facts. The owner picks; a choice meant to hold goes on the voice card.

## 4. Check
Save the draft as a file and run:
`python3 ${CLAUDE_PLUGIN_ROOT}/scripts/writecheck.py <file> --kind <kind> [--lang <code>] [--global] [--plain]`
- The check has phrase lists for English, German, Russian and French. For any other language it applies only the rules that do not depend on the language and says so: report that to the owner in those words, not as a pass. The check then ends with NOT CHECKED and exit code 3.
- Every FIX line: rewrite the sentence around its fact. Swapping the word for a near one is not a fix, and the check is run again after every round.
- Every LOOK line: change it, or keep it and write the reason in the record.
- Three rounds that still leave a FIX line: stop, show the owner the lines, and say why they resist. Usually a fact is missing.
The check runs where the file is. When this session cannot run a script, apply section 7 of `writing.md` by reading, line by line, and say that the script was not run.

## 5. Read as four people
The reader in the furthest region; an editor who doubts every sentence; the owner of the brand; whoever answers for the claims. One line each on what they would stop at, and the change made.

## 6. Hand over and record
Show the owner the text, the facts it rests on, and anything left as a question. Save it in the project folder under `writing/` with the check's last output beside it, and log `{stage: "write", event: "<what> (<kind>): <words> words, check clean"}`. A fault in this command or in the check goes into the learning log (`learning.md`).

## Never
- Publish, send or post. That takes the owner's yes for that piece.
- State a fact, a number, a quotation or a source that is not on file, or keep a reference that was not read.
- Present the text as written by a person when it was not, or promise that it will pass a detector.
- Approve a regulated statement (finance, health, law). Say who has to.
- Call a text in another language ready when nobody who reads that language well has read it. Say that it still needs that reader.
