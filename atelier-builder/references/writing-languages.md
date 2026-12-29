# Writing - other languages (added 29 Dec 2026)

Read with `writing.md`, whose section 6 covers English written for readers in several countries. This file is for a text written in, or translated into, another language.

## What is known, and what is not
This file is thin on purpose. A rule is here only if a page that states it was opened on 29 Dec 2026.
| Source | Used for |
|---|---|
| German Wikipedia, "Anzeichen für KI-generierte Inhalte" (edited 14 Dec 2026) | Signs in German |
| Russian Wikipedia, "Признаки сгенерированности текста" (edited 21 Dec 2026) | Signs in Russian |
| French Wikipedia, "Identifier l'usage d'une IA générative" (edited 12 Dec 2026) | Signs in French |
| Mozilla localization style guides: general, German, Hindi | Translating meaning; address, digits, dates |
| Mailchimp Content Style Guide, "Writing for Translation" | Preparing a source text |
| Unicode CLDR, "Plural Rules" | Plurals |
| W3C Internationalization, "Personal names around the world" | Names |
Wikipedia also has such pages in Italian, Portuguese, Finnish, Hebrew, Lithuanian, Serbian, Thai and Chinese; they were not read. It has none in Hindi, Arabic or Spanish. Mozilla's French and Russian pages only point elsewhere, and its Arabic page did not read as a guide to Arabic, so none of the three is used. Nothing was opened on which Arabic, Spanish or French a region expects.

**So: a text in a language that nobody on the project reads well is checked by a person who does, before it is published.** The script and this file do not replace that reader.

## 1. Write in the language; do not carry English across
- Translate the meaning. A sentence that follows English word order, or an English idiom turned word for word, is the first thing a native reader notices (Mozilla).
- A reference to a sport, a holiday or a saying is replaced by one from the reader's own culture, or dropped.
- Brand and product names stay as they are, in their own script. They are not translated or respelled.
- One term for one thing, taken from a list kept for the project, the same in every text.
- Machine translation is a draft for a person to correct, not a text.

## 2. Decisions to settle for each language, before the first sentence
Write the answers in `BRAND.md` under "Voice", one block per language. Where this file gives no answer, the owner or a native reader does.
1. Which variety: of English (United States, United Kingdom, India, Australia, Canada), of French (France, Canada), of Spanish, of Portuguese, of Arabic (the written standard or a spoken variety).
2. How the reader is addressed. Many languages have a formal and a familiar "you", and the choice changes every verb.
3. Script and digits.
4. Quotation marks, the sentence-ending mark, and spacing round punctuation.
5. How numbers, dates, times and money are written.
6. How a person is named and greeted.
7. What stays in English: the brand, product names, technical terms the readers themselves use in English.
8. Direction: Arabic, Hebrew, Urdu and Persian run right to left, and the layout has to follow.

## 3. What the opened pages say
German (Mozilla's guide):
- No "du" to users. "Sie" only where direct address is needed; social media is the exception and uses "du".
- Clear, explaining wording. The infinitive in place of a command.
- A full stop groups thousands and a comma marks decimals. Dates as day.month.year with four digits for the year.
- Idioms get a German equivalent; brand names stay untranslated.
Hindi (Mozilla's guide):
- The respectful form of address, with its verb forms. The familiar form reads as rude to a customer.
- The digits 0 to 9, not Devanagari digits.
- The danda as the full stop.
- Dates as day, the Hindi month name, year.
- Brand names stay in Latin script.
Every language:
- A number changes the noun beside it, and by different rules in each language: English has two forms, Russian four (CLDR). Do not build a sentence by joining a number to a fixed word; write the sentence whole for each case.
- Names: the family name comes first in several countries, some people have one name, some have two family names. Use the full name as the person gave it, and ask how they wish to be addressed (W3C).
- Metric units, spelled out. Money with its three-letter code when more than one currency is in play (Mailchimp).

## 4. Signs of machine text, by language
The faults in `writing.md`, section 1, are the same in every language: importance claimed without a fact, an unnamed authority, a contrast nobody asked for, a summary at the end. The words differ. The three pages agree with the English one on these, and the check carries their phrases:
- German: letter-like openings and chat left in the text; a model's note on its knowledge date; "spielt eine wichtige Rolle" and its kin; brochure words for places; "nicht nur ..., sondern auch"; threes; "Zusammenfassend", "Abschließend", a "Fazit" section; "trotz seiner Erfolge steht ... vor Herausforderungen"; bold, lists and dashes used too much.
- Russian: "многие эксперты считают", "данные показывают"; "не просто X, а Y"; openers such as "в современном мире" and "в данной статье мы рассмотрим"; "важно отметить", "стоит подчеркнуть"; strings of -я/-в participle clauses, often illogical; avoiding the repeat of a word at any cost; false ranges ("от ... до ..."); a "Заключение" section; bold, labelled lists and long dashes used too much.
- French: paragraphs of one sentence throughout; headings written as questions; a closing section named "Conclusion" or "Héritage"; capitals where French titles have none; bold for emphasis; a promotional or evasive tone; the same point returning in several sections.
For any other language the check applies only what does not depend on the language: chat and marks left from the making, unfilled blanks, Markdown, emoji, labelled lists, ambiguous dates.

## 5. The check
`writecheck.py <file> --lang de|ru|fr|<other code> ...`. With a language other than English it leaves out the English word lists, the heading-case rule and the rules on dashes and quotation marks, which follow each language's own typography, and adds that language's phrases where it has them. It prints which rules it applied. A clean result in a language it has no list for means only that nothing was left over from the making.

## 6. Not checked is not a pass (added 29 Dec 2026)
For a language with no phrase list the check ends with the words NOT CHECKED and exit code 3 when it found no FIX line. A session reads 3 as "a reader of the language is still needed", never as clean.
