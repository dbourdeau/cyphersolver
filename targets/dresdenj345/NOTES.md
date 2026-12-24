# The cipher pages of Dresden Mscr.Dresd.J.345, ff. 249r-259r

Status: read (ff. 249r-259r, the whole cipher part). Ff. 252r-259r were added on 24 December 2026 from issue #3549, see the section "Ff. 252r-259r"; ff. 249r-251v: record check of 18 December 2026, accepted by the maintainers on 21 December 2026, PR #3010; written up: docs/dresdenj345.html.

Larry Beck and Sonny Panesar, with ChatGPT, applied the adjacent alphabet on f. 248v to recipes on ff. 249r and 249v. The earlier review verified the line replays and sampled the divider marks. The sure-word figures are 150 of 154 on f. 249r and 155 of 156 on f. 249v. The latter includes the two legible words *in iren*, whose meaning remains uncertain. The four cipher lines beginning f. 250r open a third text: they announce the seven planetary characters drawn below them, and the continuation below the drawings goes on with the same text. Two measures, kept apart on the page: 1,463 of 1,470 signs carry a value (7 unread), and 305 of 310 words are sure in the two recipes. Catalogue 1164 covered the further cipher leaves after f. 251v; they are read since 24 December 2026. Historical medical claims belong to the manuscript. The alphabet and literal sign replays accompany the latest divider transcriptions.

Source submission and review: https://github.com/dbourdeau/cyphersolver/issues/787

## Continuation on ff. 250r–251v

Andrew Beling, with AI agents, read 62 further cipher rows with the same facing alphabet. The new text starts below the seven planetary drawings on f. 250r, names the twelve zodiacal angels, and explains how to form their seals from their names. The next passages describe the herb `solis` and writing in the moon’s circle. The figure at the top of f. 251v completes the last instruction. Twelve lines on the lunar herb follow it. The original figures above describe the earlier evidence. For the continuation, the three literal tables cover 1,806 letter signs, with seven unresolved or alternative glyph positions.

The first 20 rows were transcribed by visual sign shape and hashed locally before applying the filed key. The next 30 rows were transcribed with the key known. The frozen common-word test gives 39 matches against a maximum of 9 in 1,000 shuffled alphabets. One reader made the initial two passes. The final twelve rows on f. 251v were recorded separately with the same alphabet known. A second reader independently transcribed eleven sample lines before comparison. The two transcriptions agree on 257 signs after folding letter variants. Another 19 have compatible alternatives. The second reader missed one visible e on f. 251r.22. The printed Agrippa parallels were consulted after the first replay. [Sources and replay](continuation/SOURCES.md) · [German reading](continuation/reading.md) · [English translation](continuation/translation.md).

## Ff. 252r-259r and the plain copy (issue #3549, 24 December 2026)

Tarruck Wheeler, with Claude Opus 5.6, read the 14 remaining pages of cipher with the same alphabet: 15 recipes and three notes on herbs. Ducat gold out of lead, silver, mercury out of metals, a mist, ram's horns that people believe they have, rings against enemies, a root against gunshot, a steel mirror. [Literal rows](leaves252-259/literal.tsv) · [German](leaves252-259/reading.md) · [English](leaves252-259/translation.md).

- **Count** (`python leaves252-259/count.py`): 391 lines, 2,564 words, 12,131 letter signs. Four words have one doubtful sign: 2,560 of 2,564 sure (99.8%). The contributor also marks 37 slips of the writer; with those as holes it is 98.4%.
- **New in the cipher:** on ff. 252r-253r, 270 words run from right to left.
- **A plain copy of the whole cipher part** stands in ordinary German writing on ff. 259v-266v of the same volume ([text](leaves252-259/plain-copy.md)). The contributor transcribed the cipher first. Our own count: 81% of the cipher words stand in the copy in the same order after the spelling is levelled, at most 3% when the words of the copy are shuffled. The copy also gives a word for most doubtful places on ff. 249r-251v ([list](leaves252-259/open-places.md)). The older readings and counts are left as they were.
- **A second alphabet:** the 22 signs drawn on f. 250r stand for a to z, and the angels' seals are made with them ([table and seals](leaves252-259/table-and-seals.md)). 14 of the 22 letters are proven by the names, as reported.
- **Not compared with the scans by us:** the library's site showed a bot check. The literal rows are letters, one letter for one sign; the signs themselves were not submitted as separate stand-in rows. No person who reads old German handwriting has checked them.

## Transcription doubts

- f. 249r lines 3, 8, 14 and 24 - read: helfe?, st?delin, so?l and tugen?; checked: image as described by the contributor or prior review, decode; The contributor checked the sign shapes against the facing alphabet. The quantity on line 18 remains open as a separate mark.
- f. 249v heading and f. 250r first sign - read: krei? and ?un; checked: image as described by the contributor or prior review, decode; The filed proxy rows preserve both open signs. The alphabet separates i and y. In the [follow-up sign check](https://github.com/dbourdeau/cyphersolver/issues/787#issuecomment-7077603313), the contributors checked all 123 positions transcribed I against the facing alphabet: 63 on f. 249r, 54 on f. 249v and six on f. 250r. None securely showed the closed-loop sign labelled y with two dots.
- ff. 250r–251v continuation - read: `Ba[?]biel`, `ers[s|t]`, `zei?h` and further doubtful forms; checked: image, decode, transcription; The final leaf also leaves the initials of [t|?]elern and [h|k]eiter open. The eighth angel’s name probably has `r` by the comparative list and an r-like curve in red ink. The filed literal retains the hole. The same-reader image comparisons, editorial joins and sense-based readings are listed in the [sign checks](continuation/adjudication.tsv).
- ff. 252r-259r - read: le[g]ſ (253r.17), e[s] (255v.17), far[b]en (257r.34), hol[t]e (257v.22); checked: image (contributor), decode; The plain copy has Legs, es, farben, holtz.
- f. 252v line 1, a weight sign before xv - read: not identified; checked: image, decode (contributor); The plain copy has the same sign.
- f. 255r line 5 - read: ſicherlich; checked: image, decode (contributor); The plain copy has "lächerlich". Both are clear.

## Remaining gaps

- damaged cipher signs and quantity mark - blocker: illegible; Four uncertain letters of the first recipe, one in the second, the clear quantity mark and the first sign on f. 250r remain uncertain in the filed proxy rows.
- first sign of the third text on f. 250r - blocker: illegible; [?un], Nun by sense, the one hole of the four opening lines (17 of 18 words read; see the record check below). The plain copy has "Nun" (issue #3549).
- doubtful signs in the continuation on ff. 250r–251v - blocker: illegible; The unresolved strokes and botanical terms remain marked in the [continuation](continuation/reading.md).
- initials on f. 251v.02 and .04 - blocker: illegible; Heavy ink leaves two alternative readings.
- table on f. 258v - blocker: no-key-material; A row of five ringed signs over "Gabriel" and the wheel under the table are not explained.

## Record check against the read bar, 18 December 2026

Done by one of our AI agents (Claude Opus 5.5), from the files only; no image was opened and no person has checked it. No sign, value or word of the readings changes.

- **The f. 250r opening.** Larry Beck and Sonny Panesar identified these four lines. Their `editorial-notes.md` says that they "stand as the opening of a third text", that seven diagrams follow, and gives the joined German, "[?un] wil ich dir ſchreiben der ſiben planeten karacter, zuo erst den ſaturnum, darnach die andern nach ordnung", and the English, "[Now?] I will write out for you the characters of the seven planets, first Saturn, then the others in order". They asked to "retain them as a separate, partial item and exclude them from the second recipe's translation and word count". This check keeps the lines as a separate item and out of the recipes' translations and counts, as they asked. It differs from them on one point: it proposes "read" for the item instead of "partial". The reason is that the continuation, read in December under Andrew Beling's direction, now carries the rest of the third text that Beck and Panesar recognised, so the four lines no longer stand alone, and 17 of their 18 cipher words are read. The text is now in `250r-reading.md` and `250r-translation.md`, copied unchanged from their note and credited to them. The one hole is the first word, whose first sign is doubtful. That is read under the short-text floor (under 40 words, at most 2 holes), and counted with the continuation as one text the third text is 397 of 405 words (0.980), so the class does not rest on the floor. Whether the item should be "read" or stay "partial" as they asked is for them and the maintainers to decide.
- **The counts, by words.** f. 249r 150/154, f. 249v 155/156 (the contributors' counts), f. 250r lines 1-4 17/18, continuation 380/387. `research/reading_audit/v10_relabel.py` gives 0.962, 0.994, 0.944 and 0.941. The continuation's 0.941 is low only because that script scores the editorial marks for drawings ([figures], [terminal marks], [drawing on verso], [dark mark], [℞]: 10 holes) and counts each two-letter alternative ([s|t], [u|w], [b|d], [h|k]) as two words. Without those, the same script gives 0.979. If the uncertain-sense phrases (herſehen de, eins gleichs lang, ſchottenlen ktig) were counted as holes too, it would still be about 0.96.
- **The four conditions.** (1) Every document is at or over 95%, or within the short-text floor. (2) No gap is untried: every Escalation step is done. (3) Every document in the target is covered: the two recipes, the opening of the third text and its continuation to the ruled blank on f. 251v. (4) What stays open is illegible or doubtful signs. So the class is read for ff. 249r-251v. The key is the manuscript's own alphabet.
- **Scope, for the maintainers.** The cipher section of the manuscript runs on after the ruled blank, to about f. 259r (catalogue 1164, vetting of 3 November 2026: images 509-523). This target is read only as far as f. 251v. If the maintainers count the whole cipher section as one target, the class goes back to read in part until those leaves are read. Catalogue 1164 is where they stay open now.
- **Decision, 21 December 2026 (PR #3010).** The maintainers accept "read" for ff. 249r-251v. The four lines of f. 250r stay a separate item, as Beck and Panesar asked, and are recorded as read under the short-text floor with a reading review of grade B. The leaves after f. 251v stay open under catalogue 1164. (Read since 24 December 2026, issue #3549.)

## Escalation

- [x] siblings: The facing alphabet and the opening on f. 250r were identified.
- [x] clear-pages: The known key is on f. 248v; no separate clear copy was claimed then. The plain copy on ff. 259v-266v was found on 24 December 2026 (issue #3549).
- [x] known-keys: The facing archive alphabet was applied to the original 53 rows.
- [x] print: The manuscript alphabet supplied the reading. Agrippa’s lists were compared after replay to evaluate uncertain names.
- [x] key-rebuild: No conjectural sign assignments were added to the manuscript’s key.
- [x] retry: The revised red-divider rows were replayed under the known key.
- [x] continuation replay: The same alphabet reproduces the three continuation tables. The section ends at the ruled blank on f. 251v.

## Licence of ff. 252r-259r

Tarruck Wheeler's transcription, reading and translation, with the text of the plain copy, are under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), stated in issue #3549. This does not cover the library's images (Public Domain Mark 1.0); none are in this folder.
