# Writing - words a reader can trust (added 29 Dec 2026)

Every command that writes words for someone outside the project follows this file. That covers the copy on a product's screens, a product description, an article, an email, an advertisement, a post, the documentation, release notes and a report. `/pf-write` does it on request; `scripts/writecheck.py` is the check.

## What this is, and what it is not
Text produced by a language model has habits that readers have learned to spot. Wikipedia's editors keep a field guide to them, built from thousands of real cases. That guide says three things this file keeps to:
- The signs are symptoms. The fault underneath is a text that claims importance without a fact, cites nobody, and could be about anything. Removing the words and leaving the emptiness only hides the fault.
- A listed word is listed alone. Its synonyms are not on the list, and a literal use (a real landscape, the underscore character) is fine.
- Nobody can tell machine text from human text reliably, by eye or by tool. So this file is a standard for good writing, not a way to pass a detector.

Two rules follow. A fix is a rewrite of the sentence around a fact, not a swap of one word for its neighbour. And a text is not said to be written by a person when it was not. Where a reader would reasonably wonder how a piece was made, say so; Google's guidance for site owners asks for this.

## Sources, each opened on 29 Dec 2026
| Source | Used for |
|---|---|
| Wikipedia, "Signs of AI writing" (advice page of WikiProject AI Cleanup, as edited 28 Dec 2026) | The signs, and the check's lists |
| GOV.UK publishing guidance, "Clear language" | Plain English: 25 words, five sentences, short words, "must" and "can" |
| US Digital.gov, plain language guide (Plain Writing Act of 2010) | Short words and sections, active voice, present tense, hidden verbs |
| SEC, "A Plain English Handbook" (1998) | Financial writing |
| CDC, Clear Communication Index | Health writing |
| FTC, "Advertising FAQ's: A Guide for Small Business" | Claims in advertising and product copy |
| Nielsen Norman Group, "How Users Read on the Web" (1997) | Web pages are scanned; measured effect of plain wording |
| Google Search, "Creating helpful, reliable, people-first content" (updated 5 Oct 2026) | Articles and site content; saying how content was made |
| Google developer documentation style guide: highlights; "Writing for a global audience" (updated Oct 2026) | Technical writing; writing for the world |
| Microsoft Writing Style Guide, global communications writing tips | Writing for translation |
| Diataxis, by Daniele Procida | The four kinds of documentation |
| W3C Internationalization, "Date formats" | Dates |
One section of the Wikipedia page as read that day (comparisons with penguins) reads like a prank edit and is not used. Not opened, so nothing here rests on them: ISO 24495-1, the rules of ASD-STE100 (its site was read; the standard itself is not public), and advertising codes outside the United States. Advertising law by region is in `compliance.md`.

## 1. Substance first
1. Start from the facts on file: what the thing is, what it does, numbers with their units, dates, names, prices, and where each came from. No fact, no sentence.
2. Say what happened or what it does. Do not say it is important, a turning point, part of a wider trend or a reflection of anything.
3. Name who said it. "Experts", "observers", "industry reports" and "studies show" are not sources. One reviewer is not "critics".
4. State a relation outright: she ran it, he taught there, the firm owns it. "Associated with" and "connected to" hide whether the writer knows.
5. Do not hang a comment on the end of a sentence with an -ing word (", highlighting its ...", ", ensuring that ..."). If it is a fact, give it its own sentence. If it is not, cut it.
6. No contrast with a view nobody held: "not just X but Y", "it is not X, it is Y", "no X, no Y, just Z".
7. No closing paragraph that repeats the piece, and no ending of the form "despite its strengths it faces challenges, but the future looks bright".
8. A list of three is three real things. Two things and a filler is two things.
9. Say nothing about what the sources lack ("details are limited", "based on available information"). Find the fact or leave the subject out.
10. Every link opens the page it claims to, every quoted number is in its source, and no reference is given that was not read.

## 2. Words
- Use "is" and "has". "Serves as", "stands as", "boasts", "features" and "offers" are longer ways to say them.
- Use the short word: use, wrote, moved, tried, start, buy, help, about.
- One word for one thing, all the way through. Changing the word to avoid repeating it makes a reader think the thing changed.
- Promotional words carry no information: vibrant, renowned, groundbreaking, nestled, in the heart of, a diverse array, a commitment to. Readers in Nielsen's study did 27 percent better with the same page written without them, and 124 percent better when it was also short and easy to scan.
- The words the check lists as overused are rewritten around the fact, not replaced by a synonym.

## 3. Form
- Headings in sentence case. A heading says what is under it.
- Bold for the one thing a scanning reader must not miss. No list whose every item opens with a bold label, no emoji opening a heading or a list item.
- A long dash with spaces round it, used for punch, becomes a comma, a colon, brackets or two sentences. The opposite fault is real too: a long text with nothing but commas and full stops. Punctuate as the sentence needs.
- One kind of quotation mark throughout, the kind the place of publication uses.
- Nothing left from the making: no "Certainly!", no "I hope this helps", no note to an editor, no unfilled blank, no tracking mark in a link, no Markdown in a place that shows it as typed.
- Sentences of 25 words or fewer and paragraphs of five sentences or fewer, as GOV.UK asks. Active voice, so the reader knows who acts. Present tense where it is true.

## 4. Kinds of writing
| Kind | The reader wants | So |
|---|---|---|
| Web page, landing page | To know in seconds if this is for them | The conclusion first, then detail. Half the words of the first draft. Subheadings that say what follows |
| Product description | To picture it and compare it | What it is, size, weight, material, what is in the box, care, what it does not do. Every claim has evidence on file |
| Article, guide | An answer they could not get elsewhere | Something first-hand: a measurement, a test, a decision and its reason. Who wrote it and how |
| Email, newsletter | To know why it came and what to do | One subject, one action. The subject line says the content. Sent only to people who agreed (`compliance.md`) |
| Advertisement, sales copy | A reason, and no tricks | The overall impression has to be true, not only each word. Proof before the claim is made. Conditions next to the claim, not in small print |
| Social post | Something worth the stop | One idea. The words a person would say aloud. No hashtags as decoration |
| Press release, announcement | The news | What, who, when, where, the price, a contact. A quotation only if a person said it |
| Case study | Proof | The client's problem in their words, what was done, the number before and after, and who confirms it |
| Words on a screen (labels, errors, empty states) | To get on | Say what happened and what to do next. The same word for the same thing on every screen |
| Report, proposal | A decision | The recommendation first, then the evidence, then the options not taken |
| Release notes | What changed for them | Grouped by what the user will notice. Breaking changes first. No list of internal work |

Technical documentation is four kinds with four jobs (Diataxis). Mixing them is the usual fault.
- Tutorial: a beginner learns by doing, step by step, with almost no explanation.
- How-to guide: someone who knows the product reaches one goal. Steps only.
- Reference: accurate, neutral facts laid out like the thing they describe. No instruction, no opinion.
- Explanation: background and the reasons. No steps.

In all four:
- Address the reader as "you".
- Put the condition before the instruction.
- Number the steps of a sequence.
- Use the exact name shown on the screen.
- Describe where a link goes.
- Say nothing about features that do not exist yet.

## 5. Industries
- Finance: write for the investor who will read it, not for the lawyer: short sentences, "you" and "we", a worked example for anything abstract, few defined terms (SEC). Performance, risk and fees are regulated statements: a qualified person approves them.
- Health: one main message at the top, one thing to do, common words, numbers the reader uses, and for any risk both how likely it is and what it means (CDC). Say what is known and what is not. A health or safety claim needs competent scientific evidence (FTC), and medical advice is for a clinician to approve.
- Retail and advertising: see the advertisement row; "free", price comparisons, testimonials and environmental words each have rules (FTC, and each region's own in `compliance.md`).
- Public services: plain English for everyone, including specialists. "Must" for a legal duty, "need" for an administrative step, "can" for a choice (GOV.UK).
- Software: the documentation rules above.
- Property: `compliance.md` holds the rules by region.
- Law, and anything else regulated: the plain-language rules apply to the words; what may be said is for the professional of that field in that country.

## 6. Writing for the world
1. Decide the regions and the variety of English first, and keep its spelling throughout.
2. Short sentences in subject, verb, object order. Translated text runs longer.
3. Keep "that", "who" and "the"; they tell a translator how the sentence is built.
4. One verb where a two-word verb would do. No idioms, no slang, no sport, no humour that depends on the language.
5. No more than two nouns stacked before a noun. "Only" goes directly before what it limits.
6. Spell out an abbreviation the first time. Name the thing again where "it" could mean two things.
7. Dates with the month spelled out and a four-digit year, or year-month-day. "03/04/26" is three different days in three countries.
8. Say the currency and the unit. No seasons for time ("this summer"), no holidays as if everyone keeps them, example names from more than one culture.
9. Tell readers what they can do before what they cannot. "Simply", "just" and "easy" judge the reader and help nobody.
10. What may be claimed, and what must be disclosed, changes by country: `compliance.md`, and where it is silent, ask.

## 7. The check
`python3 ${CLAUDE_PLUGIN_ROOT}/scripts/writecheck.py <file> --kind <kind> [--global] [--plain]`. It reads the text and prints two kinds of line.
- FIX: the text does not go out with one of these in it.
- LOOK: each is changed, or kept with a reason written beside it in the record (a literal sense, a real three, a quoted source).
Then the text is read once as each of: the reader in the furthest region it is meant for, an editor who doubts every sentence, the owner of the brand, and whoever answers for the claims in that industry.
The check finds known faults. It does not know whether a sentence is true, and a text that passes can still be dull or wrong. The facts in section 1 are the work; the check comes after.

## 8. Words on a product's screens (the builder session)
The words a user reads - headings, labels, descriptions, errors, empty states - follow this file. Before the result file is written, the builder runs `python3 scripts/writecheck.py` from its plugin's folder on the file or files that hold the copy, with `--kind web`, and `--global` when the SPEC names more than one country. It fixes every FIX line. It lists each LOOK line it kept, with the reason, in the result's `notes:`. Words the SPEC gives as fixed are not changed: a FIX line in them goes in `notes:` as a question for the PM seat.

## 9. Voice, form and other languages
- How the same thing is said in different ways, the voice card, and which form fits which situation: `writing-voice.md`.
- A text in, or translated into, another language: `writing-languages.md`. The check takes `--lang`.
