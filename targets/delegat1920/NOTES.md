# Delegat and the XII Army liaison delegates

Read in part. The report dated 21 January 1921 says a paper had been closed and workers had protested. Its last clause gives **подводную лодку и пулеметы** without a changed letter. The writer reports a submarine and machine guns. The location, attribution and newspaper politics are uncertain. There is no claim that the events happened.

Daniel Bourdeau catalogued [148/d](https://web.archive.org/web/20200703134804id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_657_3.pdf#page=124) as 10643. U numbers are local references to uncatalogued material, including just the eleven fields after the clear change of key in 136/g. The earlier system on that sheet is outside this edition. On p.126 the heading has 19 January, the forwarding stamp 21 January, and the signature no.37 rather than the heading’s 247/d.

## Dispatches

PDF page numbers include the covers. Each row counts one transmission. The last column gives strict words over estimated cipher words. An asterisk marks a decode without a sentence claim.

| ID | Date | PDF part.page | Reading | Words |
|---|---|---|---|---:|
| [10643](texts/10643/ru.txt) | 1920-12-26 (year inferred) | [3.124](https://web.archive.org/web/20200703134804id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_657_3.pdf#page=124) | Krauklis and Ivanov ask about liaison, boundaries, regrouping, reserves and forward positions. They reproach the recipient for remaining silent. [English](texts/10643/en.txt) | 29/54 |
| [U136](texts/U136/ru.txt) * | 1920-12-22 (year inferred) | [3.129](https://web.archive.org/web/20200703134804id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_657_3.pdf#page=129) | After the switch, apparently an instruction to disregard a telegram. Only the final eleven groups use this key. [English](texts/U136/en.txt) | 3/6 |
| [U247](texts/U247/ru.txt) * | 1921-01-19? | [3.126](https://web.archive.org/web/20200703134804id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_657_3.pdf#page=126) | A proposed priority exchange for a teacher captured on the Ubort. Her name and unit remain doubtful. [English](texts/U247/en.txt) | 10/27 |
| [U222](texts/U222/ru.txt) | 1921-01-21 | [3.128](https://web.archive.org/web/20200703134804id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_657_3.pdf#page=128), [3.127](https://web.archive.org/web/20200703134804id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_657_3.pdf#page=127) | The wire reports a newspaper closure and a protest, then the discovery of a submarine and machine guns. Neither report has been corroborated. [English](texts/U222/en.txt) | 13/24 |

## Recovery and test

**Key recovered from ciphertext-only.** Subtract on the six-digit integer, with borrowing modulo a million. Split the result into three two-digit codes. Find the relative shifts by maximizing coincidences of the three pair histograms. On the opening of 10643 and U247 the offsets 444, 10545 and 990343 tie. We use 444 as an origin, without claiming the historical numbering. U136 uses 111. The fit used a Russian language model, then six training adjustments and removal of weak entries. The final version of [the table](key.json) has 27 assigned pairs.

The last 60 groups of 10643 beginning 182999 and all of U222 were set aside. For U222 the rule allowed ten subtractions from 000000 to 000999 in steps of 111, taking the best on every shuffle as well. **666 was selected on that test.** Whole subtraction assigns 179/180 slots. The last fields 581285 and 581507 reduce to the same 580841, чка. The fitting and scoring Wikipedia samples overlap. A second check masking overlaps in a different diplomatic volume still passed.

On U222 the automatic table gives орган, рабочие, протест and и. The revised table gives 13, including закрыта газета and подводную лодку и пулеметы. On the tail the corresponding counts are 7 and 11. The 24 reserved words include 22 of at least three letters. The two raw four-letter hit counts of 111 and 108 exceed the respective maxima 85 and 80 of 100 internal shuffled-training refits. The original fixed-key tests also had no tie in 1,999 pair, field or label shuffles per portion. [Replay the counts](reserve.py).

**Connected texts** (10643 and U222) — 42 of 78 estimated cipher words (36 holes), including 18 from the fit text. U136 and U247 are decoded, not read, and are not counted. The suffix брать immediately after damaged digits may end a longer verb. Its boundary is uncertain despite the exact five letters. The reviewed count includes it. The order to disregard a telegram and the proposed exchange are tentative decodes. Their translations show possibilities only.

## Transcription doubts

- 10643 tail group 16 (p.124) - read: 813619; checked: image, decode, transcription; both loops of the initial 8 are visible. The second reading 313619 costs a four-letter hit. Short 74529 and 81810 stay masked.
- 0845330 (p.126) - read: seven figures; checked: image, decode; no choice of a deleted digit is implicit. Retain the clear tire and zpt.
- 222/e (pp.128, 127) - read: header on 128 first; checked: image, decode, transcription; the second reading agrees on all 60 groups and the signature closes p.127.
- U136 (p.129) - read: 874292 through 871960; checked: image, decode; the name Delegat in clear fixes the change. Two open letters remain.

## Remaining gaps

- 10643 regrouping, general’s name and reproach - blocker: illegible; short groups and no intact parallel. The incomplete line across the test boundary is charged once. George Lasry's ww1ciphers reading (30 Dec 2026) proposes the same restorations and closes none of them (see `lasry_verification.md`).
- U247 name, regiment and capture site - blocker: too-short; the only copy gives inconsistent lengths and isolated forms.
- U136 verb and U222 newspaper and geographical details - blocker: no-key-material; no matching period table or parallel copy identifies the remaining letters beyond conjecture.

## Escalation

- [x] siblings — checked the surrounding dispatches, numerical work and copies by digit runs.
- [x] clear-pages — compared 655/1 pp.33 and 41. The people overlap, the messages differ.
- [x] known-keys — compared Kowalewski’s earlier Delegat, Zara, Kinval and Kaspij. None gives this text.
- [x] print — checked Polish and Russian sources listed in PRIOR_ART.md.
- [x] key-rebuild — compared the automatic and training-edited tables, whole subtraction, pair subtraction and no-carry subtraction.
- [x] retry — replayed both versions over each complete portion and checked the disputed digits against the scan.

## How to check the words

Each folder under `texts/` has the cipher body with abbreviated clear heading and close in `tape.txt`. Lines beginning with @ identify the witness or portion. The first transcription stays as recorded. A second transcription of the same image is labelled second. Other physical copies are labelled copy. In `variants.tsv` the differing runs are zero-based half-open ranges of groups, omitting service markers. For second readings the reference is just the corresponding reserve or copy. These differences alone do not identify who made an error.

The unedited `decode.tsv` gives each pair and output in order. Count slots from one in each witness, including the separator |. A question mark denotes an unresolved letter or digit. The last block, division, identifies the stream used for the edition. In `division.txt` a bare word is literal. In `raw=proposal` only the left side comes from the key. An underscore there means a supplied word. A leading ! marks punctuation, service matter or fill. The right side of each entry produces the reading in `ru.txt`. Its cipher spans alone are measured. Clear addressing and signatures are abbreviated inside ⟨ ⟩. The English in `en.txt` groups related doubts together.

[The word ledger](words.tsv) gives every start and end. Each uncertain word, name excluded from the strict count or editorial completion costs one hole, even when the sense seems clear. An unresolved span of unknown extent counts as one minimum word, marked […] in place. Word division and punctuation are editorial. The denominator estimates surviving words. Neither incomplete beginnings nor interference of unknown length can be converted to a reliable number of lost words.

From the repository root run `python3 targets/delegat1920/replay.py`, `python3 docs/_replay.py delegat1920 --check`, `python3 targets/delegat1920/reserve.py` and `python3 targets/delegat1920/ru_validate.py` (also with `--control`). The first checks hashes, reconstructs every copy, verifies each literal slot and regenerates both the reading and measured shares in memory. The second compares the diplomatic division using two ASCII letters per Cyrillic letter, since the common checker discards Cyrillic. It expands doubtful words to holes over all their observed letters. It omits supplied words with no source digits and retains service tokens, so use the ledger for the strict count. The reserve order rests on the contributor’s local record. No public freeze or registered result is claimed.

The Russian adapter uses the repository validator with a four-letter model built from the Stomoniakov sample. It tests all primary ciphertext, including damaged sections, without pooling copies. A passing score measures language structure. It cannot validate an individual repair.

## Credit and AI disclosure

Craig Vander Galien reviewed this reading. OpenAI Codex recovered the key and prepared the edition. Google Gemini checked the scans and tested the result. All model reviews were internal. Thanks to the Polish intercept staff and Cipher Bureau, CAW-WBH and the Internet Archive for the records, Wikipedia contributors and tttzqw with Gemini 4 Carbon for the Stomoniakov corpus, and the TRUD, NATISK and Rewolucja contributors for replay and Russian validation methods.

## Readings on ww1ciphers.com, from George Lasry's list of 30 December 2026

George Lasry reads these messages further than this target does, or where it had no reading. At his request his readings and credit lines are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md); profile.json credits him. Our own counts (fraction_read) are of our reading and are not raised by his.

- Document 10643 = ww1ciphers m/15046: https://www.ww1ciphers.com/m/15046 (Read: ww1ciphers 0 of 129 code groups with a value (reading with 1 gaps); Cyphersolver part of 42 of 78 words with U222 (NOTES.md)). Credit asked: Craig Vander Galien, table/key and first reading (Cyphersolver, 14 December 2026); George Lasry, fuller reading (ww1ciphers, first 2026-12-28)

## Verification of George Lasry's reading (30 December 2026)

His reading of 10643 (ww1ciphers m/15046) was checked against our transcription and the curated key
([lasry_verification.md](lasry_verification.md), [lasry_verification.tsv](lasry_verification.tsv)). His 129 groups are
ours, and his Russian is our `ru.txt` word for word with the same `[?…]` restorations; his "1 gap in 74 words" counts
those as read. The one word he leaves unbracketed, `происходящую`, needs pair 24 = щ, which is not in the key and
recurs only in U136 where т is expected. Verified: 0 of 24 units. Nothing changes: 10643 stays read in part at 29/54,
`fraction_read` stays 42/78.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [CAW-WBH, I.301.8.657/3, p. 129, 22 December 1920](https://www.ww1ciphers.com/m/15049) (his count: 11 of 11 (deciphered)). 100% of his words stand without brackets; our key on our transcription gives 67% letter for letter. This folder counts words in its own words.tsv, where a word on a rare or probable cell is a hole, and its replay holds the profile to that count. State kept.
- [CAW-WBH, I.301.8.657/3, p. 126, 19 January 1921](https://www.ww1ciphers.com/m/15047) (his count: 44 of 45 (deciphered)). 90% of his words stand without brackets; our key on our transcription gives 67% letter for letter. This folder counts words in its own words.tsv, where a word on a rare or probable cell is a hole, and its replay holds the profile to that count. State kept.
