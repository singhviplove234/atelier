# Changelog

## 2.37.0 - generation during design, motion against its sources, a bulletin on Vite
- **Generation (`generation.md`):** rules for a picture, clip, sound or 3D object made by a model during design, through a connected Higgsfield tool: the cost agreed before each job, each result checked, each kept asset recorded in the project folder, and what a generated asset never stands in for. Nothing was generated for this release.
- **Motion (`motion.md`, `scripts/motioncheck.py`):** which kind of motion suits which job, timing from Material Design 3 and Nielsen Norman Group, eight rules read from Apple, W3C, web.dev and MDN on 30 Dec 2026, and a read-only check of a project's style and screen files.
- **Bulletin SB-007:** Vite's development server opened to the network (CVE-2026-140097), with the fixed versions from Vite's own advisory.

## 2.36.0 - colour read against the studies
- **`scripts/colour.py` and `data/colour.json`:** a set of colours read against 32 studies and standards - pairs, sets, partners, regions, product and brand character, status, finish, print - each line with its source and limit. It informs and never decides.
- The findings on sets of colours are averages measured from the rated colour sets of O'Donovan, Agarwala and Hertzmann (2011), which are licensed CC BY-NC-SA. The data itself is not included.

## 2.35.0 - not checked is not a pass
- **`writecheck.py`:** for a language with no phrase list it ends with NOT CHECKED and exit code 3.

## 2.34.0 - voice and tone, the form for the situation, other languages
- **`references/writing-voice.md`:** voice against tone, the four dimensions, the voice card, six ways of saying one thing, a table of situations and the form each takes, error messages.
- **`references/writing-languages.md`:** writing in a language and not across from English, eight decisions to settle per language, what the opened guides say for German and Hindi, and the signs of machine text in German, Russian and French. It says what was not opened.
- **`writecheck.py --lang`:** phrase lists for German, Russian and French; language-free rules for any other language, and it says which it applied.
- **`/pf-write --tone`, `--lang`.**

## 2.33.0 - writing: words from facts, in plain language, without the signs of machine text
- **`references/writing.md`:** substance first, words, form, eleven kinds of writing and the four kinds of documentation, industries, and writing for readers in more than one country. Every rule comes from a named page opened on 29 Dec 2026.
- **`/pf-write`:** writes or checks a text from facts on file and never publishes it.
- **`scripts/writecheck.py`:** read-only, standard library; FIX lines stop a text, LOOK lines are answered. It finds known faults and does not judge whether a text is true.

## 2.32.0 - the old conversation is archived once the new one is proved
- Once the owner has agreed (`archive_old`), a retired conversation or session is archived from the browser after its replacement is proved. Archive only, the right page checked first, nothing archived while it still holds unsaved records. The PM's own old conversation is left for the owner.

## 2.31.0 - the lead replaces every lane; models and instructions kept current
- **The PM seat retires and replaces every lane's sessions by itself,** the Cowork seat as well as the Code session, one half of a lane at a time, once the owner has agreed.
- **The newest model of a lane's tier is looked up at every start;** a session on an older model of its tier is replaced at the next quiet moment.
- **Instructions age with the models:** when a new model is first seen, and at every maintenance run, the project's standing instructions are reviewed with the audit commands. Proposals only; safety and approval rules are not on the list.
- A started conversation that waits at a permission question is named to the owner at once.

## 2.30.0 - a Cowork seat can be started from the browser
- **Correction:** earlier versions said a Cowork conversation cannot be started by another conversation. It can, from the project's page in the browser. Once the owner agrees (`cowork_spawn`), the PM seat starts a retired lane seat's replacement, types `/pf-new`, and reads the proof from the hand-over note in the project folder.

## 2.29.0 - the assigned model, and long sessions replaced as a fixed step
- **A fresh Code session starts on its assigned model:** every lane has a tier (`fable`, `opus`, `sonnet`, `haiku`) in `factory.json`; a project with no approved list gets one before the PM starts any replacement; the model is checked after the proof and put right before any work.
- **A long session is replaced as a fixed, logged step:** before every hand-off, at every status and after every result during auto hours; long is days, requests, or a session that says its conversation was compacted.
- The Code environment is recorded and chosen by name. A Cowork seat sets its own title.

## 2.28.0 - five things checked on their primary sources
- **India's DPDP Rules as the Gazette has them:** when each rule applies, what the notice holds, withdrawal as easy as consent, a published contact, rights requests answered within ninety days, breach details within 72 hours. Each becomes an acceptance check and a point for a lawyer. Security bulletin SB-006.
- **Anthropic's three audit commands** by name, what each reads, and how their output is treated: as proposals that go through the usual path.
- **Cloud sessions from the terminal** for projects that may build in the cloud: `claude --cloud`, sending a line to a running session, limits and usage; one test database per lane.
- **An outside design system as an option:** Astryx by Meta is the first one checked; never a default.
- **Colour roles:** a primary, an optional secondary and one contrasting accent; a brand with two colours is shown with and without a proposed accent.

## 2.27.0 - one home, nothing removed, a seat that has lost the computer
- **One home:** a command that cannot see the project's folder asks for it once and writes nothing into any other folder; it does not make a second one.
- **A rule about where records are kept is not an order to delete:** a file found in a wrong place is named to the owner and left.
- **A seat that has lost its link to the computer** holds its finished records in its own conversation under `PF-HELD` and writes nothing online; a seat that can reach the folder saves them on the owner's yes.
- A run that types into every conversation lists the pages it could not open and looks twice before reporting no answer. Security bulletin SB-005.

## 2.26.0 - one company, several projects
- **A project can read a company's shared folder** (`shared.md`): a small pointer file, `SHARED.md`, names one folder on the owner's computer where the company's facts are kept once. `/pf-plan`, `/pf-design`, `/pf-brand` and `/pf-new` read it first and record which state of it they used; the brief and the brand come from it and are not asked again.
- `/pf-setup shared <slug> <path>` writes the pointer; `/pf-lanes status` says when the shared files changed since they were read.
- Nothing in the shared folder is an approval, and the builder works from the SPEC as before.

## 2.25.0 - the learning log
- **Every command, on both seats, writes down what the work taught:** a fault in the plugin itself, a workaround, a correction from the user, a wish, a finding, a result. One line each, in the project's own folder (`learning/LOG-<seat>.jsonl`), on the user's computer and nowhere else.
- **A line is a record, not a rule:** no command acts on the log. `/pf-learn log` shows it; `/pf-learn digest` gathers every project's log into one file and proposes lessons from it, each needing the user's yes.
- Nothing is sent anywhere. Passing a digest to whoever keeps the plugin is the user's choice.

## 2.24.0 - security bulletins, and a live project is watched
- **Security bulletins (`bulletins.md`):** when a version adds a security rule, or a flaw is announced in something projects use, it gets a numbered bulletin with its source. Each project is decided against every bulletin it has not seen, with evidence, and the result is kept in its `factory.json`. Four to start: the certificate chain, spending limits and one-time codes, the Node.js 26 flaw, and a live project nobody watches.
- **Where it shows:** `/pf-maintain` decides and fixes; `/pf-lanes status`, `/pf-board`, `/pf-deploy` and `/pf-upgrade` name what is open or not yet checked.
- **A live project is watched:** go-live asks for weekly maintenance and for the repository's own vulnerability alerts (GitHub's Dependabot alerts), each with the owner's yes; a scheduled task is checked to be one that can read the project folder.
- What it cannot do is written down: a project that no command visits and that has no schedule is watched by nothing.

## 2.23.0 - checked findings from outside sources
- Security: a spending limit (or a billing alert) at every paid provider, and one-time codes and resets limited per phone number or address as well as per client (OWASP API Security Top 10, API4).
- Maintenance: the runtime's own security notices are read as well as the packages'; a critical notice for the line in use means a maintenance run now.
- Mobile: the App Store review points a build has to meet, with their guideline numbers.
- Compliance: three rules that depend on the region or the trade - EU price reductions, property advertising in India and in Dubai - each a point for a lawyer.
- Token use: what Anthropic measured about re-checks, per-step reviewers, forced delegation, emphasis words and shown budgets, and how the plugins write their own rules because of it.
- Records: everything about a project stays in its folder; the control panel, which is hosted outside it, asks before it is first published.

## 2.22.3 - the backlog keeps up with the work
- The PM seat now reconciles `BACKLOG.json` with what the project's files prove - progress files, each lane's request, newer results - at the start of `/pf-lanes status`, before and all through auto hours, and before the auto report. Tasks that were never written are added; each status is set from its proof.
- Before, work handed over in plain words or during auto hours could finish without its task being written, and the tracker showed nothing moving.

## 2.22.2 - a replacement session is checked before it gets work
- When the PM starts a replacement Claude Code session it sets the model and then the permission mode Auto before the first message, and afterwards checks three things on the session's page: it runs on the owner's computer and not in the cloud, the model is the right one, and the mode is Auto. A session that fails the check gets no work and goes on the owner's list.
- `spawn_mode` in `factory.json` names another permission mode when Auto is not wanted.

## 2.22.1 - the PM retires every Cowork seat too
- `/pf-retire lanes` now retires every Cowork seat of the project - each lane's conversation and each reviewing seat - as a pass of its own, whether or not the lane has a Code session. Before, a project whose PM does the hand-offs for its lanes had only its Code sessions retired.
- When a seat's address is not in the project's files, the PM opens the project's page in the browser and gives every conversation listed there the retire line; a conversation that is no seat of the project ignores it.
- The command is not finished until every lane and reviewing seat is retired or named on the owner's list.

## 2.22.0 - one command retires the lanes, a model for every seat
- **`/pf-retire lanes`** (and `/pf-retire <lane>`) in the PM seat of a team project: the PM gives each lane's Code session and Cowork seat the retire command itself, skips a lane in the middle of work, starts a replacement Code session on the owner's computer where it can, and ends with one list of what only the owner can do. The PM seat itself is retired by the owner only.
- **A fresh Code session finds its lane by itself after a retire.** `/pf-link` now takes an open hand-over note as its invitation, so no session name has to be typed.
- **`models.md` and `/pf-lanes models`:** a suggested model for every seat by the kind of work it does. In a solo project it is a suggestion; in a team project the PM makes a list, the owner approves it, and the PM sets the lane sessions at a fresh start - never in the middle of work. A replacement session is checked against the list.
- The PM names a lane session that has run long, and retires and replaces a Code session by itself when nothing is in flight.

## 2.21.1 - the PM seat hands over in full
- Retiring and replacing the PM seat now moves everything that belonged to its conversation: its address, the pull-request wake-up, the return addresses of work in flight, and its line in the project's own list of seat links.
- When any seat moves, the PM keeps the project's own list of seat links true, in the way that file is normally changed.

## 2.21.0 - retire a long conversation, carry on in a fresh one
- **`/pf-retire`** works out which seat a conversation is, moves anything that lives only in the chat into the project's files, and writes a hand-over note. It works in a Cowork conversation and in a Claude Code session.
- **`/pf-new`** in a fresh Cowork conversation finds the note, takes the seat over and reports what is waiting. A fresh Code session still uses `/pf-link`, which now reads the note.
- **A guard on `/pf-lanes seat`:** it no longer moves the PM's address from another conversation without the owner saying so.

## 2.20.0 - token budget, and projects with threads
- **`token-budget.md`:** eight rules that keep sessions short, because most tokens go to a session re-reading its own history. Each new request now starts the Code session with a fresh context; state lives in files, so nothing is lost.
- **`threads.md`:** what Claude's new projects with threads change for lanes and what they do not. Nothing breaks; a thread hand-off is not offered until it has been tested end to end.

## 2.19.0 - certificate chain check
- **`scripts/cert-check.mjs`:** reads a live site's certificate chain and fails when an authority in it uses an ECDSA P-256 key, ahead of Chrome's announced change on 15 March 2027. Read-only; run after a deploy to a custom domain, at monitoring and in maintenance.
- The advisor page now names the session-only flag, so one project's choice does not change every session on the machine.
- `/pf-upgrade` gains U23.

## 2.18.1 - tools at a locked version
- **A rule for tools run through `npx`:** a tool the build or deploy uses is added to the project at an exact version first, a one-time command names its version, and the install prompt is never skipped for a tool that is not locked.
- Two design references no longer quote a download-and-run install command; they describe the element in words.
- Found by scanning both plugins with a skill security scanner; nothing malicious was reported.

## 2.18.0 - seats that each build, one brand
- **Two seats can each lead their own build** - for example an existing website and a store built from scratch beside it - each with its own project, design and gates, neither touching the other's.
- **One brand, one owner.** A second build borrows the locked brand and uses its colours, type and logo exactly as they are; anything missing is asked for, never invented.
- **Any seat can reach any other seat** listed for the product, not only two.

## 2.17.0 - partner seats
- **`/pf-seat`: two Cowork conversations can look after one product together** - for example one for the website and one for the shop. Each seat owns named things; anything needed from the other seat is a written hand-off in the shared project folder plus one fixed line typed through the browser, in both directions.
- **Nine rules** keep it safe: only the owner of a thing changes it, a hand-off is never an approval, the owner's yes is given in the conversation that acts, no secrets in the files, and every seat reads its inbox first so a missed nudge loses nothing.
- **Atelier builds; it does not run the shop.** Listing and managing a store belong to the store seat, which may run on a different plugin and only has to follow the rules written into the project folder.
- `/pf-upgrade` gains U22 so an existing project can add seats.

## 2.16.0 - online stores on Shopify
- **A new product type, `store`.** Atelier can plan, design, build and ship the theme of a Shopify store: screens designed as sections the owner can reorder, a theme in the platform's own layout, the platform's theme checker as a build gate, and the usual design and web checks.
- **Connector first, Chrome second.** Store work goes through the Shopify connector when the session has it; only what the connector has no tool for, or refuses, is done in the store's admin in Chrome, one approved step at a time. Money, plans, staff and bank details stay in the owner's own hands.
- **Two theme routes.** By default the theme is edited through the connector with no password needed; a theme that must live in a repository ships through the new `shopify-theme` target. Either way publishing waits for the deploy approval and the theme that was live stays as the way back.
- The store's plan, payments, taxes, shipping, domain and catalogue stay with the owner; nothing paid is started and no order, price or customer message is touched without a yes for that one action.

## 2.15.0 - sourced interaction rules, real questions from forums, a launch listing kit
- **Interaction rules.** Eighteen rules for how an interface moves and behaves - how long a movement lasts, leaving shorter than arriving, which properties may animate, feedback, undo, error messages, target size, defaults - each quoting the page it came from. The design table in a build result gains a column for them.
- **Two more content rules**, from the search engine's own self-check: the answer is complete where it is given, and the site stays inside its own subject.
- **Growth loop.** Public forums become a second source of real questions; a ranking move after a core update is never described as a penalty.
- **Launch.** One listing kit reused everywhere and a short list of fitting places, as the owner's own action, with no promise about ranking.
- `/pf-upgrade` gains U21 for existing projects.

## 2.14.0 - a measured design check and five more security rules
- **Design-match checker.** A read-only script compares each built screen with the image of its approved design and reports how alike they are, where they differ most and whether the page length changed. The number goes beside each screen in the design table; it guides the reviewer and never replaces reading the screen.
- **Five more security rules**, each quoting the page it came from: a password reset that answers the same way for any email, fields only the server may set, other sessions ended after a reset, picture metadata removed on upload, and paid access that follows the subscription's state.
- **Off-site presence** now names pages made on other sites only to carry a link back as link spam, quoting the search engine's own policy.
- `/pf-upgrade` gains U20 for existing projects.

## 2.13.0 - what a live tracker reads, guided owner steps, and three new checks
- **Activity log and step marks.** The Code plugin now records each step of a linked session by itself: names only, never a command, a prompt, a file's content or a value. It starts nothing and cannot block or fail the work. `/pf-link` switches it on for a checkout and every request checks it is on. This replaces the earlier promise that the Code plugin runs nothing by itself with a narrower one: its one hook is a read-only logger.
- **Step marks.** Each build, deploy, merge, hardening pass and security test marks which step it is at, in a `PROGRESS-<lane>.json` file. Work given in plain words marks its steps too.
- **Backlog file.** Every project keeps its sprints and tasks in one `BACKLOG.json`, with a checker script. `/pf-plan` creates it and the commands that move work keep it current.
- **Guided owner steps.** A job only the owner can do (a sign-in, a code, a token, a consent, a payment) is walked through page by page, with every value that is not a secret prepared and each step confirmed. The plugin never types or reads a secret.
- **Security checker.** A read-only script fails a build on four things a program can decide for certain: a database view that can skip row level security, a predictable random function making something that guards access, proxy trust left wide open, and a login token verified without a fixed algorithm. Twenty attack rules sit beside it, each written from a primary source and quoting it.
- **Web platform checker.** A read-only script fails a web build on eleven outdated or harmful patterns: deprecated browser features, a page that stops people zooming, a page with no language set, a focus outline removed with nothing in its place. Each rule quotes the page it came from.
- **India data-protection section** in the compliance checklist, taken from the government's own explainer and flagged for a lawyer's sign-off.
- `/pf-upgrade` gains U18 and U19 for existing projects.

## 2.12.0 - audit of the hand-off rules
- **Seats that review but do not build** (security, architecture, operations) can now nudge the PM too: `/pf-lanes seat --also <names>`. They record it in their own log only.
- **A long-running conversation re-reads the hand-off rules before every hand-off**, so it does not keep working the old way after an update.
- **Fixed two rules that disagreed** about when a Code session may open a question dialog: with a return address saved the question goes to the Cowork seat; without one it says so first.
- The reference a notice must carry is now written down by the Cowork seat, not kept in memory. A stopped auto run is no longer treated as running. The security-test hand-off carries the return address too.

## 2.11.0 - terminal work goes to the Code session, not to you
- **You are not handed commands to run.** Anything that amounts to "run this in a terminal" - a PowerShell or shell command, starting or checking a program, reading a log - goes to the linked Code session, which runs it and reports back.
- **What still comes to you** is only what needs a person: a password, sign-in or code; an administrator or permission prompt; a decision; an action under your personal sign-in where the project's own scoped token is the rule.
- Before handing you any step, Atelier says in one line why a session cannot do it.

## 2.10.0 - lane seats tell the PM
- **Team projects:** when a lane's Cowork seat finishes a build, is approved and waiting to be merged, has a question, or finishes a task the PM gave it, it types one fixed line into the PM seat's conversation. The PM no longer has to keep checking its lanes.
- **`/pf-lanes seat`** records where the PM can be reached; the PM seat also writes it by itself when it is missing.
- The nudge is a reason to look, never an instruction: `/pf-lanes status` reads the lane files, and a nudge merges, deploys and approves nothing.
- If the PM could not be told, the lane says so at once and names the one command that fixes it.

## 2.9.1 - author named
- The author is now named in the licence, the README and both plugins' details. No other personal or project details were added, and nothing about how Atelier works has changed.

## 2.9.0 - the way back cannot be forgotten
- **Fixed:** the Code session could finish, or stop on a question, and report "the Cowork seat was not notified because there is no seat file". The return address depended on Cowork writing a separate file at each hand-off.
- **The address now travels with the command.** Cowork adds its own link and a reference to the line it types (`--seat ... --ref ...`), and the Code session writes the seat file itself. It stays valid for every later task and question.
- **A hand-off that cannot report back does not start.** `--go` with no return address runs nothing and replies with the exact line to send instead.
- **`/pf-link seat`** gives a session the address before plain-words work and at the start of an auto run.
- With a return address saved, a question goes to the Cowork seat, not to a choice dialog.

## 2.8.0 - auto mode clears the path first
- **Blockers are dealt with before the hours begin.** `/pf-auto` now goes through the work, finds everything that would stop it part-way, and clears it while you are there: your decisions are asked together, your own tasks are walked through, tools that are not ready are fixed. Your own tasks are never items inside the hours.
- **The plan holds only work that runs by itself**, and says honestly when the main work needs more hours than you gave.
- **A specific yes ahead of time:** one named thing (this migration, this resource at this cost) can be approved before the run. Public go-live, real client data, security tests and publishing still cannot.
- **`/pf-link notify`**: the Code session tells Cowork when any work is done or stuck - also for a task typed in plain words - and Cowork ends every task it types with that reminder.

## 2.7.0 - a question always reaches Cowork
- **Fixed:** a Code session with a question could sit waiting on a choice dialog without telling the Cowork seat. Now the question is written down and the notice is sent before it waits - for any work in a linked session, not only a `/pf-next` request.
- **During auto hours the Code session does not open a question dialog:** it checks the auto-mode file first and sends the question to the Cowork seat.
- **Cowork leaves its return address earlier:** at the start of an auto run for every lane, and before it types anything into the Code session.
- `/pf-next doctor` reports whether the way back (a browser tool, the seat file) is in place.

## 2.6.0 - auto mode
- **`/pf-auto`**: say for how many hours. Atelier checks that the app and the Code session are set to run without prompts (it tells you what to switch on - it never changes a setting itself), plans the work that fits, and after one yes works through it.
- **What runs by itself:** plans, designs, builds, merges, previews, hardening, and go-live only on a private address with no public domain connected.
- **What always waits for you:** anything public, paid or irreversible - a public go-live, real client data, a security test, a destructive migration, new accounts, publishing.
- **Questions do not stop the run.** The Code session asks the Cowork seat; what only you can decide is parked with its question, and the rest carries on. You get one report at the end.

## 2.5.0 - Code tells Cowork when it is done
- **A notice instead of waiting.** When the Code session finishes a request, or has to stop for a question, it types one fixed line into the Cowork conversation that handed the work over. Cowork then reads the result file straight away.
- **Safe by design.** Cowork leaves a small seat file with its own link and a one-time marker; Code types only into the page that carries that marker, only that one line. The notice is never an instruction and never passes a gate - the result file decides.
- The pull-request signal and one long backstop check remain as the second and third signals.

## 2.4.0 - the right session, every time
- **`/pf-link`** (in Claude Code): run it once in a new project session and again after a restart, with nothing after it. It turns Remote Control on, names the session, and writes a small session file into the project's own folder.
- **Hand-offs go only to that session.** The Cowork seat reads the session file, proves the page it has open is that session, and only then types. It never looks for a session by itself and never types into a tab that was already open.
- **A session refuses work that is not its own.** A request for another project typed into it runs nothing. A session that is not linked yet asks you to confirm instead of starting by itself.
- **Older projects:** `/pf-upgrade` lists this as U17.

## 2.3.0 - sharper reviews
- **Security review runs twice.** One AI review pass finds roughly half of what repeated passes find, so the review is now done by two fresh reviewers and once more on the changed code. A finding needs its trace; a suspicion is never reported as clean.
- **Modern platform first.** Before writing front-end behaviour, Atelier checks whether the browser now does it by itself (dialogs, popovers, transitions, container queries, form hints) and prefers that to a library.
- **A bug fix starts with a test that fails.** Reproduce first, find where it came in, fix the cause, keep the test.
- **The AI-look check.** A list of tell-tale signs of machine-made design, checked before any design or screen is shown to you.
- **Launch checklist:** the sitemap is submitted to both Google Search Console and Bing Webmaster Tools.
- **`/pf-learn reflect`:** Atelier reads its own project record for corrections and problems that repeated, and proposes lessons - each still needs your yes, and nothing leaves your machine.

## 2.2.0 - a one-stop shop
- **`/pf-upgrade`**: bring a project built with an older version up to today's standard. It first shows what the project lacks, then adds what you pick in a safe order - the safety nets before anything else - with no change to what the product does. `--adopt` takes on a repository Atelier did not build.
- **More than websites:** a browser extension, a desktop app, an API, a command-line tool or an AI agent goes through the same stages and gates. Three new targets (`chrome-web-store`, `desktop-release`, `package-registry`) each end at a draft that you publish.
- **Email that arrives:** `/pf-setup email` sets up an address on your domain and the sending identity (SPF, DKIM, DMARC) for mail the product sends, with a header check to prove it.
- **`/pf-brand`** (optional, before design): a name screening for obvious conflicts - not legal advice - three logo directions, and a brand kit in the repository.
- **`/pf-launch`** (optional): a launch checklist read from the project's own record, share images, an honest waitlist with double opt-in, announcement drafts, and a 48-hour watch list. It posts nothing itself.
- **`/pf-feedback`** (optional, after launch): reads what users say, groups it into themes with honest counts, and proposes numbered fixes.
- **Experiments:** `/pf-grow --experiment` tests a change on real visitors when the page has enough of them, and says so plainly when it does not.
- **Support basics:** `/pf-setup support` adds a help page with an FAQ and a contact form with tested failure paths.
- Every addition is optional, indexed in `references/options.md`, and defined in exactly one file.

## 2.1.1 - diagrams before design
- Every product now gets two flow diagrams **before any design is drawn**: the user journey (with its decisions and unhappy paths) and the screen map. They are approved with the plan, the artboards are laid out from the screen map, and at build time they become the SPEC's journey and page diagrams. `/pf-design` writes them itself when a project skipped `/pf-plan`.

## 2.1.0 - it learns
- **`/pf-learn`**: give Atelier a video, a reel, an article, a repository, an incident or a repeated correction. It takes the source in fully, checks each claim against primary sources or on a fixture, and proposes short numbered lessons. An approved lesson is kept in your projects folder (`LESSONS.md`) and followed by every later command on both seats. A lesson can add care but can never relax a contract, a gate, the cost posture or a security rule, and never installs anything.
- **SEO checks:** redirects must resolve in one hop, every public page must be linked from another page, and the build now crawls the site to prove it (no orphan pages, no broken internal links).
- **Growth:** off-site presence suggestions - the listings and honest link sources worth having - as recommendations only.

## 2.0.1 — audit fixes
- Version numbers in the guides now match Atelier's own releases; the "added in" notes are gone.
- The launch-video result file uses one field per line, as the bridge documents; a non-Node product (Flutter, native) can still get a launch video.
- The top-level README now mentions lanes, delivery and the launch video; the builder README lists the bundled security audit.
- The bundled `humanizer` ships without its upstream packaging script.
- The validator's private-wording check stores hashes instead of words.

## 2.0.0 — one bundle
Atelier no longer asks you to install, and no longer fetches, any other skill or plugin. Everything it uses is inside its two plugins.
- **Removed:** the first-run installer (`/pf-bootstrap`), the bundled skill finder (`find-skill`) and the outside-skill catalogue; every "install this plugin" step in setup.
- **Planning audit is Atelier's own** (`references/plan-audit.md`): the idea-stage SWOT, the eleven-role audit and a hard-decision council.
- **Design craft is Atelier's own** (`references/design-craft.md`): direction playbooks, detail, motion, redesigns, brand kits.
- **Diagrams are rendered by Atelier** (`references/diagram-render.md`) with the open-source Mermaid command-line tool, in the project's own colours. The Diagram Design plugin is no longer needed.
- **Launch video is made by Atelier** (`/pf-promo` → `/pf-next <slug> promo`): storyboard you approve, review stills, then a render on your build machine with the bundled renderer (browser + ffmpeg; no graphics card, no outside tool).
- **Reviews are built in:** every build gets a code review and a security review whether or not the session has a review command.
- Mobile apps follow the platform's published guidelines directly; a 3D `model` scene takes a finished file from any 3D tool.
- Still bundled, under their own licences: `humanizer`, `design-md`, `security-audit`.
- **Upgrading from 1.x:** nothing to migrate. Skills you installed earlier are simply no longer used by Atelier; you may keep or remove them. On the build machine, run `/pf-next doctor` once — it now checks the Mermaid tool (and `ffmpeg` only if you make a launch video).

## 1.3.0
- **Options index** (`references/options.md`): every optional add-on in one place — when it is offered, where the choice is recorded, the one file that defines it. Off until chosen; offered in one line, once.
- **Advisor model** guidance for the builder: experimental, machine-wide, and measured across builds before it is recommended.
- **3D product scene** (optional): still image first, the 3D loads on interaction, strict size limits, tested fallback.
- **Launch video** (`/pf-promo`, optional): a brief pack for a motion-graphics tool that runs on your own computer; never bundled, never a gate.
- **Growth drafts** (`/pf-grow --draft`, optional): the new title, description and opening written out for pages you pick; still approved before anything changes, measured after 28 days.
- Numbered review notes (D1…, G1…) so feedback can be given by number.

## 1.2.0
- **Looks like the design.** Every screen is screenshotted at phone and desktop size: a visual baseline that fails the build on an unexplained change, and a design check against the approved artboards before the build is approved.
- **Locale-ready.** Dates, numbers and money always go through the locale formatter; full translation machinery when the plan lists more than one locale.
- **Infrastructure as code** for multi-resource cloud setups: dry-run at preview, applied only after a yes.
- **Feature flags and canary rollouts**, only when a release needs them.
- **Flutter and native store releases** (`flutter-stores` target).
- **Status page and customer notices**; a version-mismatch notice on the control panel.
- Fixed: the SPEC contract had lost its per-heading definitions.

## 1.1.0
- **Diagrams before code.** The SPEC has a ninth heading, `## Diagrams`: the app, every page and every feature is diagrammed before anything is built, and the builder refuses to build otherwise. Rendered with the Diagram Design plugin (required on the Code session).
- **Checks that travel with the repo.** Every product gets one `verify` command wired to a pre-push hook (and an optional CI workflow), with an end-to-end test for every page and feature diagram.
- **Preview first.** Deploys go to a preview and pass the end-to-end suite there before the go-live question; each live release is git-tagged.
- **Data safety.** Separate test and production databases once a product is live; expand-then-contract migrations; a destructive migration needs its own yes and a backup first.
- **`/pf-deliver`.** A handover stage: repo docs (architecture, runbook, admin guide, changelog), a delivery pack built from recorded proof, a guided ownership transfer, and the recipient's acceptance as the final gate.
- **SaaS blueprint and mobile release** (`expo-eas` target) decided at plan time.
- **`/pf-next doctor` and `/pf-setup --check`** verify the whole toolchain in one pass.
- No AI attribution trailers in the repos Atelier builds; optional `apple-look` skill for mobile UI; search-question mining in the growth loop.
