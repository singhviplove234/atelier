#!/usr/bin/env python3
"""Writing check - does this text carry the known signs of machine-written prose, or break the plain-language rules?

  python writecheck.py <text file> [more files] [--kind web|product|article|email|ad|social|docs|release|report]
                       [--lang en|de|ru|fr|<other code>] [--global] [--plain] [--json]

Read-only. Standard library only. Makes no network call and writes no file.

Two levels. FIX: a sign with no good reason to stay (chatbot talk left in, a placeholder, a tracking
mark, a formula phrase). LOOK: a word or pattern that is often a sign but has honest uses (a literal
"landscape", a real list of three); each one is changed, or kept with a reason.

--global  the text is for readers in more than one country, or will be translated
--plain   the text goes somewhere that does not show Markdown (an email body, a form field, a caption)
--lang    the language of the text (default en). German, Russian and French have their own phrase lists
          (references/writing-languages.md). Any other code gets only the rules that do not depend on the
          language: marks left from the making, blanks, Markdown, emoji, labelled lists, dates. The rules
          on heading case, dashes and quotation marks are English typography and are left out.

The lists come from the pages named in references/writing.md. A word is matched as a whole word and
only as listed: its synonyms are not on the list. Passing this check does not make a text good, true or
"human". It only removes known faults; the facts and the reader come first.

Exit code: 0 no FIX line, 1 at least one FIX line, 2 not run (the reason is printed),
3 no FIX line but NOT CHECKED: the language has no phrase list, so only the language-free rules ran.
Exit 3 is not a pass.
"""
import json, re, sys

I = re.I
FIX, LOOK = "FIX", "LOOK"

def W(words):
    return r"\b(?:" + "|".join(words) + r")\b"

RULES = [
 # (level, code, what to do, pattern, flags)
 (FIX, "chat", "talk meant for the person who asked, left in the text",
  r"\bI hope this helps\b|\bOf course!|\bCertainly!|\bYou'?re absolutely right\b|\bWould you like me to\b|\bis there anything else\b|\blet me know if\b|\bhere(?:'s| is) an? (?:more )?(?:detailed|concise|revised|updated) \w+|\bas an AI language model\b|\bas a large language model\b|\bI'?m sorry, but\b", I),
 (FIX, "cutoff", "a statement about the model's own knowledge date",
  r"\bas of my last (?:knowledge|training) update\b|\bup to my last training\b|\bknowledge cut-?off\b", I),
 (FIX, "placeholder", "a blank that was never filled in",
  r"\[(?:Your|Insert|Add|Company|Name|Date|URL|Link|Title)\b[^\]\n]{0,60}\]|\bINSERT_[A-Z_]+|\b20\d\d-(?:xx|XX)-(?:xx|XX)\b|\blorem ipsum\b", 0),
 (FIX, "artefact", "a mark a chatbot or its link tracking left behind",
  r"contentReference|oaicite|\bturn\d+(?:search|view|news|image)\d+|utm_source=(?:chatgpt\.com|openai|copilot\.com)|referrer=grok\.com", I),
 (FIX, "note", "an instruction to an editor, left in the text",
  r"\b(?:Add|Check|Verify|Confirm)\b[^.\n]{0,80}\bbefore (?:publishing|publication|submitting)\b|\b(?:Editor|Drafting|Submission) note\b", I),
 (FIX, "hedge", "a disclaimer about what the sources do not say",
  r"\bbased on available information\b|\bWhile specific details are (?:limited|scarce)\b|\bnot widely (?:available|documented|disclosed)\b|\bin the (?:provided|available) (?:sources|search results)\b|\bmaintains a low profile\b|\bkeeps (?:his|her|their) personal details private\b", I),
 (FIX, "importance", "importance is claimed, not shown - say what happened or what it does",
  r"\bstands as an?\b|\b(?:is|as) a testament\b|\ba testament to\b|\b(?:a|an|the) (?:crucial|pivotal|vital|significant|key) (?:role|moment)\b|\b(?:underscor|highlight)(?:es|ing|s) (?:its|the|their|his|her) (?:importance|significance)\b|\breflects broader\b|\bsetting the stage for\b|\bevolving landscape\b|\bfocal point\b|\bindelible mark\b|\bdeeply rooted\b|\bkey turning point\b|\b(?:marks|represents) a shift\b|\b(?:has|have) shaped (?:conversations|discussions|debate)\b", I),
 (FIX, "promo", "brochure wording - give the fact a reader could check",
  r"\bboasts\b|\bvibrant\b|\bnestled\b|\bin the heart of\b|\bgroundbreaking\b|\brenowned\b|\bdiverse array\b|\bnatural beauty\b|\bexemplif(?:y|ies)\b|\bshowcas(?:e|es|ed|ing)\b|\bcommitment to\b", I),
 (FIX, "vocabulary", "a word machine text overuses - rewrite the sentence around the fact, do not swap in a synonym",
  W(["delve", "delves", "delving", "tapestry", "testament", "pivotal", "meticulous", "meticulously", "intricate", "intricacies", "interplay", "garner", "garners", "garnered", "bolstered", "deep dive", "fostering", "aligns? with", "enduring", "emphasizing"]) + r"|(?:^|(?<=[.!?]\s))Additionally\b", I | re.M),
 (LOOK, "vocabulary", "often a sign; keep only in its plain or literal sense",
  W(["crucial", "enhance", "enhances", "enhanced", "enhancing", "highlight", "highlights", "highlighting", "landscape", "robust", "underscore", "underscores", "underscoring", "valuable", "rich", "profound", "featuring"]), I),
 (FIX, "attribution", "an unnamed authority - name the source or drop the claim",
  r"\bIndustry reports\b|\bObservers have (?:cited|noted)\b|\bExperts (?:argue|say|believe|agree)\b|\bSome critics argue\b", I),
 (LOOK, "attribution", "is every one of these sources named in the text?",
  r"\b(?:several|many|numerous) (?:sources|publications|studies|experts|reviewers|scholars)\b|\b(?:studies|research) (?:show|shows|suggest|suggests)\b", I),
 (LOOK, "association", "say the relation outright (was, ran, taught, owns)",
  r"\b(?:closely |widely |particularly )?(?:associated|connected) with\b|\bin (?:connection|association) with\b", I),
 (FIX, "parallel", "a contrast with a view nobody stated - say the thing itself",
  r"\bnot (?:just|only|merely)\b[^.?!\n]{0,90}\bbut\b|\b(?:It|This|That)(?:'s| is) not (?:just |only |about )?[^.?!,;\n]{1,60}[,;] (?:it|this|that)(?:'s| is)\b|\bno [^,.\n]{1,30}, no [^,.\n]{1,30}, just\b", I),
 (LOOK, "parallel", "a 'rather than' contrast - is the other side something anyone claimed?",
  r"\brather than\b", I),
 (FIX, "summary", "a closing line that repeats the section",
  r"(?:^|(?<=[.!?]\s))(?:In summary|In conclusion|To sum up|Overall),", re.M),
 (FIX, "formula", "the 'despite its strengths it faces challenges' ending",
  r"\bDespite (?:its|these|their)\b[^.\n]{0,80}\bchallenges\b|\bfaces (?:several|numerous|significant|a number of) challenges\b|^#{1,6}\s*(?:Challenges and \w+|Future (?:Outlook|Prospects))\s*$", I | re.M),
 (FIX, "tail", "a comment hung on the end of the sentence with -ing; state it as its own fact or cut it",
  r",\s+(?:highlighting|underscoring|emphasizing|ensuring|reflecting|symbolizing|contributing to|cultivating|fostering|encompassing|enhancing|showcasing)\b", I),
 (LOOK, "copula", "would 'is' or 'has' say this?",
  r"\b(?:serves|functions|operates) as an?\b|\b(?:marks|represents) (?:a|an|the)\b|\b(?:features|offers) (?:a|an)\b", I),
 (LOOK, "stiff", "a plainer word exists (use, wrote, moved, tried, start, buy, help, about)",
  W(["utili[sz]e", "utili[sz]es", "utili[sz]ed", "utili[sz]ing", "authored", "relocated", "attempted", "commence", "commenced", "purchase", "assist", "approximately"]), I),
 (FIX, "dash", "a spaced long dash used for punch - use a comma, colon, brackets or two sentences",
  r"\s\u2014\s", 0),
 (FIX, "list", "a list whose every item opens with a bold label - write sentences, or a plain list",
  r"^\s*(?:[-*\u2022]|\d+\.)\s+\*\*[^*\n]{1,60}\*\*", re.M),
 (FIX, "emoji", "an emoji opening a heading or a list item",
  r"^\s*(?:#{1,6}\s*|[-*\u2022]\s+)[\U0001F300-\U0001FAFF\u2600-\u27BF]", re.M),
]

GLOBAL_RULES = [
 (FIX, "date", "a date in numbers reads differently by country - spell the month and give four digits for the year",
  r"\b\d{1,2}[/.]\d{1,2}[/.](?:\d{2}|\d{4})\b", 0),
 (LOOK, "season", "a season or a place-bound time ('this summer') is not the same everywhere",
  r"\b(?:this|next|last) (?:spring|summer|fall|autumn|winter)\b", I),
 (LOOK, "contraction", "an uncommon contraction is hard for a translator",
  r"\b(?:should|could|would|they|might|must)'ve\b", I),
 (LOOK, "subjective", "'simply', 'just' and 'easy' judge the reader - say the step",
  W(["simply", "easily", "obviously", "of course"]), I),
]

LANG_FREE = ("chat", "cutoff", "placeholder", "artefact", "note", "list", "emoji")

LANG_RULES = {
 "de": [
  (FIX, "chat", "talk meant for the person who asked, left in the text",
   r"\bIch hoffe, (?:das hilft|diese Nachricht erreicht Sie wohlauf)\b|\bNat\u00fcrlich!|\bSicherlich!|\bM\u00f6chten Sie\b|\bgibt es noch etwas\b|\blassen Sie mich wissen\b|\bdetailliertere Aufschl\u00fcsselung\b", I),
  (FIX, "cutoff", "a statement about the model's own knowledge date",
   r"\bStand meines letzten Wissensupdates\b|\bBis zu meinem letzten Update\b", I),
  (FIX, "hedge", "a disclaimer about what the sources do not say",
   r"\bbasierend auf verf\u00fcgbaren Informationen\b|\bObwohl spezifische Details (?:begrenzt|rar) sind\b", I),
  (FIX, "importance", "importance is claimed, not shown - say what happened or what it does",
   r"\b(?:dient|steht) als Zeugnis\b|\bspielt eine (?:wichtige|bedeutende) Rolle\b|\bunterstreicht (?:seine|ihre) Bedeutung\b|\bhinterl\u00e4sst (?:einen )?bleibenden Eindruck\b|\btief verwurzelt\b|\bSchl\u00fcsselmoment\b|\bunersch\u00fctterliche Hingabe\b|\bbleibendes Verm\u00e4chtnis\b", I),
  (FIX, "promo", "brochure wording - give the fact a reader could check",
   r"\breiches kulturelles Erbe\b|\breiche Geschichte\b|\batemberaubend\w*|\bunbedingt (?:besuchen|sehen)\b|\bnat\u00fcrliche Sch\u00f6nheit\b|\beingebettet\b|\bim Herzen von\b", I),
  (FIX, "editorial", "the writer's comment on the subject",
   r"\bes ist bemerkenswert\b|\bkeine Diskussion w\u00e4re vollst\u00e4ndig ohne\b", I),
  (FIX, "summary", "a closing line or section that repeats the text",
   r"(?:^|(?<=[.!?]\s))(?:Zusammenfassend|Abschlie\u00dfend|Insgesamt)\b|^#{1,6}\s*Fazit\s*$", re.M),
  (FIX, "formula", "the 'despite its successes it faces challenges' ending",
   r"\bsteht\b[^.?!\n]{0,30}\bvor mehreren Herausforderungen\b|\bTrotz (?:seiner|ihrer|dieser) Erfolge\b", I),
  (FIX, "parallel", "a contrast with a view nobody stated - say the thing itself",
   r"\bnicht nur\b[^.?!\n]{0,90}\bsondern\b|\bes geht nicht nur um\b", I),
  (FIX, "attribution", "an unnamed authority - name the source or drop the claim",
   r"\bBranchenberichte\b|\bBeobachter haben\b|\bEinige Kritiker argumentieren\b", I),
  (LOOK, "connector", "a connecting word the German page lists as overused - is it needed?",
   r"\b(?:dar\u00fcber hinaus|au\u00dferdem|ferner|zus\u00e4tzlich|andererseits)\b", I),
  (LOOK, "vocabulary", "often a sign; keep only in its plain sense",
   r"\bWendepunkt\b|\bVerm\u00e4chtnis\b|\bkulturelles Erbe\b", I),
 ],
 "ru": [
  (FIX, "attribution", "an unnamed authority - name the source or drop the claim",
   r"\u043c\u043d\u043e\u0433\u0438\u0435 \u044d\u043a\u0441\u043f\u0435\u0440\u0442\u044b \u0441\u0447\u0438\u0442\u0430\u044e\u0442|\u0434\u0430\u043d\u043d\u044b\u0435 \u043f\u043e\u043a\u0430\u0437\u044b\u0432\u0430\u044e\u0442", I),
  (FIX, "parallel", "a contrast with a view nobody stated - say the thing itself",
   r"\b\u043d\u0435 \u043f\u0440\u043e\u0441\u0442\u043e\b[^.?!\n]{1,80},\s*\u0430\b|\b\u043d\u0435 \u043f\u0440\u043e\b[^.?!\n]{1,60},\s*\u0430 \u043f\u0440\u043e\b|\b\u043d\u0435 \u0442\u043e\u043b\u044c\u043a\u043e\b[^.?!\n]{1,80}\b\u043d\u043e \u0438\b", I),
  (FIX, "opener", "an opening or filler phrase that says nothing",
   r"\u0432 \u0441\u043e\u0432\u0440\u0435\u043c\u0435\u043d\u043d\u043e\u043c \u043c\u0438\u0440\u0435|\u0432 \u0434\u0430\u043d\u043d\u043e\u0439 \u0441\u0442\u0430\u0442\u044c\u0435 \u043c\u044b \u0440\u0430\u0441\u0441\u043c\u043e\u0442\u0440\u0438\u043c|\u0432\u0430\u0436\u043d\u043e (?:\u043e\u0442\u043c\u0435\u0442\u0438\u0442\u044c|\u043f\u043e\u043c\u043d\u0438\u0442\u044c)|\u0441\u0442\u043e\u0438\u0442 (?:\u043f\u043e\u0434\u0447\u0435\u0440\u043a\u043d\u0443\u0442\u044c|\u0443\u0447\u0435\u0441\u0442\u044c|\u0437\u0430\u043f\u043e\u043c\u043d\u0438\u0442\u044c|\u043e\u0442\u043c\u0435\u0442\u0438\u0442\u044c)|\u043e\u0442\u043a\u0440\u044b\u0432\u0430\u0435\u0442 \u043d\u043e\u0432\u044b\u0435 \u0433\u043e\u0440\u0438\u0437\u043e\u043d\u0442\u044b", I),
  (FIX, "summary", "a closing line or section that repeats the text",
   r"\u043f\u043e\u0434\u0432\u043e\u0434\u044f \u0438\u0442\u043e\u0433\u0438|^#{1,6}\s*\u0417\u0430\u043a\u043b\u044e\u0447\u0435\u043d\u0438\u0435\s*$", I | re.M),
  (LOOK, "vocabulary", "often a sign; keep only in its plain sense",
   r"\b(?:\u043a\u043b\u044e\u0447\u0435\u0432\w+|\u043a\u043e\u043c\u043f\u043b\u0435\u043a\u0441\u043d\w+)\b|\u0442\u0430\u043a\u0438\u043c \u043e\u0431\u0440\u0430\u0437\u043e\u043c|\u043a\u0443\u043b\u044c\u0442\u0443\u0440\u043d\w+ \u043d\u0430\u0441\u043b\u0435\u0434\u0438\w+", I),
 ],
 "fr": [
  (FIX, "summary", "a closing section the French page names as a sign",
   r"^#{1,6}\s*(?:Conclusion|H\u00e9ritage)\s*$", I | re.M),
  (LOOK, "heading", "a heading written as a question",
   r"^#{1,6}\s+[^\n]*\?\s*$", re.M),
 ],
}

CLAIM_RULE = (LOOK, "claim", "a claim like this needs evidence on file before it is published",
  r"\b(?:best|fastest|cheapest|number one|#1|leading|guaranteed|100%|clinically proven|risk-free|free)\b", I)

PLAIN_RULE = (FIX, "markdown", "Markdown marks in a place that will show them as typed",
  r"^#{1,6}\s|\*\*[^*\n]+\*\*|^```|^-{3,}\s*$", re.M)

SMALL = {"a", "an", "and", "as", "at", "but", "by", "for", "from", "in", "into", "of", "on", "or", "the", "to", "with", "per", "via", "is"}


def fail(why):
    print(f"writecheck: not run ({why})")
    sys.exit(2)


def strip_code(text):
    """Blank out code so that names in code are never judged as prose; line numbers are kept."""
    def blank(m):
        return re.sub(r"[^\n]", " ", m.group(0))
    text = re.sub(r"```.*?```", blank, text, flags=re.S)
    return re.sub(r"`[^`\n]*`", blank, text)


def line_of(text, pos):
    return text.count("\n", 0, pos) + 1


def check(text, kind, is_global, is_plain, lang="en"):
    found = []
    body = strip_code(text)
    english = lang == "en"
    rules = list(RULES) if english else [x for x in RULES if x[1] in LANG_FREE] + LANG_RULES.get(lang, [])
    if is_global:
        rules += GLOBAL_RULES if english else GLOBAL_RULES[:1]
    if english and kind in ("web", "product", "ad", "social", "email"):
        rules.append(CLAIM_RULE)
    if is_plain:
        rules.append(PLAIN_RULE)
    for level, code, what, pat, flags in rules:
        for m in re.finditer(pat, body, flags):
            found.append({"level": level, "code": code, "line": line_of(body, m.start()), "text": m.group(0).strip()[:70], "do": what})
    lines = body.split("\n")
    # headings: sentence case (English typography only)
    for n, ln in enumerate(lines if english else [], 1):
        m = re.match(r"\s*#{1,6}\s+(.*\S)\s*$", ln)
        if not m:
            continue
        words = [w for w in re.findall(r"[A-Za-z][A-Za-z'-]*", m.group(1))]
        rest = [w for w in words[1:] if w.lower() not in SMALL and len(w) > 2]
        caps = [w for w in rest if w[0].isupper() and not w.isupper()]
        if len(rest) >= 2 and len(caps) == len(rest):
            found.append({"level": FIX, "code": "heading", "line": n, "text": m.group(1)[:70], "do": "a heading with every word capitalised - use sentence case, unless each word is a name"})
    words = re.findall(r"[^\W_][\w'\u2019-]*", body)
    count = max(len(words), 1)
    per300 = lambda k: k * 300.0 / count
    # quotes: one kind only
    if english and re.search(r"[\u201c\u201d\u2018\u2019]", body) and re.search(r"[\"']", re.sub(r"\w'\w", "", body)):
        found.append({"level": FIX, "code": "quotes", "line": 0, "text": "curly and straight quotation marks in one text", "do": "use one kind throughout, the one the place it is published uses"})
    # long dashes with no spaces: how many
    tight = len(re.findall(r"\S\u2014\S", body))
    if english and tight and per300(tight) > 1:
        found.append({"level": LOOK, "code": "dash", "line": 0, "text": f"{tight} long dashes in {count} words", "do": "more than one in 300 words - most can be a comma, a colon or a new sentence"})
    # no punctuation but commas and full stops, in a long text
    if english and count >= 300 and not re.search(r"[:;()\u2013\u2014]", body):
        found.append({"level": LOOK, "code": "flat", "line": 0, "text": "only commas and full stops", "do": "a long text with no colon, bracket or semicolon anywhere is its own sign - punctuate as the sentences need"})
    # bold scattered through prose
    bold = len(re.findall(r"\*\*[^*\n]+\*\*", body))
    if bold and per300(bold) > 3:
        found.append({"level": LOOK, "code": "bold", "line": 0, "text": f"{bold} bold phrases in {count} words", "do": "bold is for the one thing a scanning reader must not miss"})
    # threes
    threes = [m for m in re.finditer(r"\b[\w'-]+(?: [\w'-]+)?, [\w'-]+(?: [\w'-]+)?,? and [\w'-]+", body)]
    if english and len(threes) >= 3 and per300(len(threes)) > 2:
        for m in threes[:6]:
            found.append({"level": LOOK, "code": "three", "line": line_of(body, m.start()), "text": m.group(0)[:70], "do": "lists of three keep coming - is each one three real things, or two and a filler?"})
    # sentence and paragraph length (plain-language rules)
    paras = [p for p in re.split(r"\n\s*\n", body) if p.strip() and not re.match(r"\s*(?:#|[-*\u2022]|\d+\.|\|)", p)]
    ones = [p for p in paras if len([x for x in re.split(r"(?<=[.!?])\s+", p.strip()) if x]) == 1]
    if lang == "fr" and len(paras) >= 5 and len(ones) * 10 >= len(paras) * 7:
        found.append({"level": LOOK, "code": "paragraph", "line": 0, "text": f"{len(ones)} of {len(paras)} paragraphs are one sentence", "do": "one sentence to a paragraph throughout is a sign the French page names - group what belongs together"})
    for n, para in enumerate(re.split(r"\n\s*\n", body)):
        if re.match(r"\s*(?:#|[-*\u2022]|\d+\.|\|)", para):
            continue
        sents = [s for s in re.split(r"(?<=[.!?])\s+", para.strip()) if s]
        if len(sents) > 5:
            found.append({"level": LOOK, "code": "paragraph", "line": line_of(body, body.find(para.strip()[:40])), "text": f"{len(sents)} sentences", "do": "more than five sentences - split the paragraph"})
        for s in sents:
            k = len(re.findall(r"[^\W_][\w'\u2019-]*", s))
            if k > 25:
                found.append({"level": LOOK, "code": "sentence", "line": line_of(body, body.find(s[:40])), "text": f"{k} words: {s[:44]}", "do": "more than 25 words - split it"})
    found.sort(key=lambda f: (f["level"] != FIX, f["line"]))
    return found, count


def main(argv):
    files, kind, is_global, is_plain, as_json, lang = [], "article", False, False, False, "en"
    it = iter(argv)
    for a in it:
        if a == "--kind":
            kind = next(it, "")
        elif a == "--lang":
            lang = (next(it, "") or "").lower().split("-")[0]
        elif a == "--global":
            is_global = True
        elif a == "--plain":
            is_plain = True
        elif a == "--json":
            as_json = True
        elif a.startswith("--"):
            fail(f"unknown option {a}")
        else:
            files.append(a)
    kinds = ("web", "product", "article", "email", "ad", "social", "docs", "release", "report")
    if kind not in kinds:
        fail("--kind is one of " + ", ".join(kinds))
    if not re.fullmatch(r"[a-z]{2,3}", lang):
        fail("--lang is a language code such as en, de, ru, fr, hi, ar, es")
    if not files:
        fail("give at least one text file")
    out, worst = [], 0
    for path in files:
        try:
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
        except (OSError, UnicodeDecodeError) as e:
            fail(f"{path}: {e}")
        found, count = check(text, kind, is_global, is_plain, lang)
        fixes = sum(1 for f in found if f["level"] == FIX)
        looks = len(found) - fixes
        worst = max(worst, 1 if fixes else 0)
        out.append({"file": path, "lang": lang, "lists": "full" if lang == "en" else ("own phrase list" if lang in LANG_RULES else "language-free rules only"), "words": count, "fix": fixes, "look": looks, "found": found})
    unlisted = lang != "en" and lang not in LANG_RULES
    if unlisted and not worst:
        worst = 3
    if as_json:
        print(json.dumps(out, indent=1))
    else:
        for r in out:
            print(f"{r['file']} [{r['lang']}: {r['lists']}]: {r['words']} words, {r['fix']} to fix, {r['look']} to look at")
            for f in r["found"]:
                where = f"line {f['line']}" if f["line"] else "whole text"
                print(f"  {f['level']:4} {f['code']:11} {where:10} \"{f['text']}\" - {f['do']}")
        print("writecheck: " + ("FIX lines remain" if worst == 1 else f"NOT CHECKED in '{lang}': no phrase list for this language, only the language-free rules ran. A reader of the language is still needed." if worst == 3 else "no FIX line. This removes known faults only; it does not prove the text is true or good."))
    sys.exit(worst)


if __name__ == "__main__":
    main(sys.argv[1:])
