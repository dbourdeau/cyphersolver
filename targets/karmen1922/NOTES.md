# Karmen, Black Sea Fleet, February–May 1922

Status: read in part. 84 of 116 cipher words across the six counted bodies (72.4%; 92 of 135 across all seven including 233), strict count of 2 January 2027 (44 of 137 in the first edition). 142 and 248 are read; 196, 170, 334 and 329 are read in part; 233 is decoded, not read.

Key state: complete (29 pairs; padding 00 and above 29).

The Lwów intercept of April complains that the head of the customs house and his associates have stirred up intrigues. The customs word needs repair. In May another writer asks when a visit can be expected. On p.80 the clear address names the Black Sea Fleet communications service. The sheets preserve reports, not corroboration of the events.

These seven transmissions have no catalogue numbers that I could find. The numbers below identify the radio or relay. They are offered here as a new cipher with solution. The texts and key may be shown in full. All references are to Polish captures in Centralne Archiwum Wojskowe, Warsaw, NDWP Division II, I.301.8.665. No scans are reproduced.

## Dispatches

PDF page numbers include the covers. Each row counts one transmission. The last column gives strict words over cipher words, by the count of 2 January 2027 (see "Fuller reading, January 2027"). An asterisk marks a decode without a sentence claim.

| ID | Date | PDF part.page | Reading | Words |
|---|---|---|---|---:|
| [142](texts/142/ru.txt) | 8 April 1922 | [3.71](https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=71), [2.18–19](https://web.archive.org/web/20200704052004id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_2.pdf#page=18) | Press sent by the steamer Ignatii Sergeev; the recipient must come, because the sender is to be moved to an office post. [English](texts/142/en.txt) | 20/23 |
| [196](texts/196/ru.txt) | 10–11 April 1922 | [3.82](https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=82), [3.83](https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=83) | A complaint about interference with work, a request to speak with the head of the special section by direct wire and a wish for a visit. [English](texts/196/en.txt) | 20/27 |
| [170](texts/170/ru.txt) | 12 April 1922 | [3.84](https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=84) | A Sulina fragment: press sent by the steamer Ilyich through the engineer. Both ends are uncertain. [English](texts/170/en.txt) | 5/9 |
| [334](texts/334/ru.txt) | 13 May 1922 | [3.81](https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=81), [3.80](https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=80) | An urgent request for an answer about the prospects and timing of a visit. The first name needs repair. [English](texts/334/en.txt) | 11/16 |
| [329](texts/329/ru.txt) | 28 February 1922 | [3.72](https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=72), [3.73](https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=73) | Gold to be exchanged for lire at the market or bank rate; contraband and literature for the recruits. Twelve words are damaged. [English](texts/329/en.txt) | 17/29 |
| [248](texts/248/ru.txt) | 7 February 1922 (forwarded 8 February) | [2.28](https://web.archive.org/web/20200704052004id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_2.pdf#page=28), [2.20](https://web.archive.org/web/20200704052004id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_2.pdf#page=20) | The ways of crossing to Constantinople and the port of Varna are to be found out. The sender awaits a reply by radio. [English](texts/248/en.txt) | 11/12 |
| [233](texts/233/ru.txt) * | 5 February 1922 | [2.27](https://web.archive.org/web/20200704052004id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_2.pdf#page=27), [2.26](https://web.archive.org/web/20200704052004id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_2.pdf#page=26) | Scrap gold and a possible payment. Neither the amount nor the proposed intelligence context is secure. [English](texts/233/en.txt) | 8/19 |

## One alphabet

**Key recovered from ciphertext-only.** At the left edge of each printed group, read nonoverlapping pairs. Position 01 through 29 of the [sealed row](key.json) gives зипскомалтбувьцгхшрщдчнеюжяыф. Treat 00 and pairs above 29 as nulls, shown by ·. An odd digit remains open. In February nulls can intervene within a word. In April and May many groups are padded at word ends. A trial permutation forces a letter even at rare positions. Codes 14, 15, 28 and 29 stayed outside the strict list of the first edition despite later support for 28 in лиры and выясни. The count of January 2027 takes them as they stand in the key.

The April fit used pp.71, 82–83 and 84. We maximized Russian four-letter counts with two trigram terms and a bigram term on *Документы внешней политики СССР* II–IV. Twelve starts of 14,000 swap proposals, seed 19220408. No crib, shift or change to the alphabet after fitting. For verification, [reserve.py](reserve.py) scores unbroken four-letter windows as mean log(count + 0.2) in a Russian Wikipedia sample. It applies the [same 398 refitted permutations](refits.tsv), 199 from shuffling training pairs and 199 from shuffling training groups. It also drops every window seen in April. No refit ties or beats the April winner on any of the following tests, with or without those windows.

| Witness | Hits / windows | Score |
|---|---:|---:|
| May, pp.80–81 as locked | 57/75 | +1.16766 |
| February, pp.72–73 as locked | 54/121 | +0.12373 |
| Same sheets, blind second transcription | 74/117 | +0.86584 |
| Collation retaining 031210 | 76/121 | +0.84201 |
| 665/2 p.28 and p.20, two receptions of one message | 29/36 and 23/26 | +1.53125 and +1.57602 |
| 665/2 p.27 with repeat removed | 46/77 | +0.50850 |
| p.27 in full and p.26 copy | 52/83 and 49/86 | +0.76293 and +0.52049 |

**Zero-refit blind transfers.** The second transcriber read the additional papers without adjusting the already sealed key. Both p.28 and p.20 give жду по, with ответа on p.20. The proposed Constantinople and Varna readings require interpretation. The word division of the first edition used p.28 up to the clear stop, then p.20; now the two are joined (below). In no.233 it uses p.27, leaving out the first rendering from 010608 through 242344. The two tapes are printed separately. These are two additional messages. The April copy on pp.18–19 was found after fitting. It supplies прессу делегатом парохода across the interference in 142. It earned no words in the first edition; since January 2027 the two receptions of 142 are joined (below).

**Count of the first edition (December 2026)** — 44 of 137 estimated cipher words (93 holes) across all bodies. The locked 665/3 list is 35 (24 fit, 11 reserved, 27 at least three letters). On p.82 group 37 reads 030716, пмг. The following оворите belongs to the same damaged word, possibly [поговорите]. Counting говорите from slot 37.3 would create a false word boundary. The second February tape adds снятия and вместе, bringing the total to 37. Five longer transfer words (возможности, ответа, жду, золота, для) bring it to 42. Including по and и gives the ledger’s 44, of which 20 fall outside training. The two totals show the sensitivity to the shortest words. Full support for the longer translations is absent.

## Fuller reading, January 2027

Tarruck Wheeler, with Claude, sent a fuller text of all seven radios with the same key (issue #5833, 1 January 2027). George Lasry had published fuller readings of all seven before, on 27 and 28 December 2026 ([ww1ciphers_lasry.md](ww1ciphers_lasry.md)), and they have nearly all of this text; the contributor says so. New in #5833 are the end of *авансом* in 329 (a proposal), the count, and the table of the two copies of 142.

**Rule of the count.** A word is read when the key gives it as it stands. й for и, a dropped soft sign, one letter for a double and the abbreviation *нач* are the sender's spelling and do not count as holes. One wrong or missing figure makes a hole, because the key was rebuilt and is not a surviving key. The entry *???* of 142 is the comma (зпт), which the other copy has, and the last entry of 334 is padding: so 135 words, not 137. In `division.txt` the mark `~` shows a word that is read but spelled differently.

| ID | Words | Share | State |
|---|---:|---:|---|
| 142 | 20 of 23 | 87% | read |
| 196 | 20 of 27 | 74% | read in part |
| 170 | 5 of 9 | 56% | read in part |
| 334 | 11 of 16 | 69% | read in part |
| 329 | 17 of 29 | 59% | read in part |
| 248 | 11 of 12 | 92% | read |
| 233 | 8 of 19 | 42% | decoded, not read: no whole sentence |
| counted (6) | 84 of 116 | 72% | excludes 233 (decoded, not read) |
| all | 92 of 135 | 68% | |

**Two copies of 142.** A is part 3 p. 71, B is part 2 pp. 18–19. The groups of four words, as the contributor gives them:

| Word | From A | From B | From both |
|---|---|---|---|
| пароходом | пар (030819), хо (1706) | о (06 in 061701), дом (210607) | |
| перевести | с (04 in 041008) | еве (241324), ти (1002 in 431002) | пер (032419) |
| канцелярскую | ярс (271904) | кан (050823), цел (152409), кую (051225) | |
| работа | аб (0811 in 990811) | р (19 in 190740) | ота (061008) |

A has 29 for 21 in the last group of *пароходом*. The review took five more places from B, where A is damaged: *прессу* (031924), *делегатом* (212409 241608 100607), *парохода* (2108), *интригам* (190216 080700), *моя* (070627), and *нев* of *невозможна* (232413). Every one of these groups stands in `texts/142/tape.txt`. **Two copies of 248:** *способы* and *переправы* need p. 20 (061128, 032419 240319), *порт* and *радио* stand on p. 28 (103913, 061908 392102), and *Варна* takes its first letter from p. 28 and the rest from p. 20 (081923). `cipher.py` makes both joined texts.

**Places that stay open.**
- 329, *рынка* or *банка*: the groups 112823 050839 give *бынка*. With 19 for 11 it is *рынка*, with 08 for 28 it is *банка*, George Lasry's word. Each needs one changed pair.
- 329, *авансом*: 081308 / 2034061 / 07. The middle group has seven figures. With 0 and 3 exchanged it gives 23 04 06, so *авансом*. A proposal of the contributor; a hole.
- 329, *с литературой*: the key gives *сч*. The extra pair 22 is left out; the word *с* is counted.
- George Lasry also has *Нечай* (142), *держите* and *заинтересовывайте* (329). Our groups do not give these words whole, so they are holes here.

Not checked: the scans, neither by the contributor for the last reply nor by the review.

## Bureau work

[Part 3 p.85, folio 364](https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=85) has an unfinished frequency form. The tally includes 06 at 31, 08 and 24 at 20 each and high pairs such as 39, 44 and 75. The solution column is blank. The frequencies need not correspond exactly to the surviving pages. Pencil guesses on p.72 give е с т т ч к above 02 23 24 24 09 19. [Part 2 p.27](https://web.archive.org/web/20200704052004id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_2.pdf#page=27) has failed Series G trials. Compare 320610 → лфхк, 031139 → баду, 081006 → вхае and 021024 → ахаш. The annotations show work on the intercept. They cannot establish whether a solution later circulated.

## Transcription doubts

- 3/8 and 01802 (329, pp.72–73) - read: see second in tape.txt; checked: image, decode, transcription; compare the worn lower loop in 329 with the date 28/2. The tick after 01802 looks like a space mark. Read 042327 and 130724 in the two new words. The enlarged 031210 supports the first transcription over 034210. Keep 08020 before QRM and the long 2034061. Retain the struck repeat of зол in the grid.
- 030716 and short or spotted fields (196, pp.82–83) - read: пмг, with no new word at г; checked: image, decode; pencilled loops are not added figures. Keep 02?900, 0306?9, ??0908 and 12620? open.
- 1706, 212 and smudged fields (142, pp.71, 18–19) - read: unresolved digits and interference; checked: image, decode, transcription; the second copy differs before and after the gap. No unmarked splice.
- 132?04, 210?07, 22?944, 1306?0 (170, p.84) - read: unresolved; checked: image, decode; weak typescript and no complete parallel.
- 08020 and 06.124 (334, pp.80–81) - read: 080209 and 061124 from the typescript on p. 80, where both groups stand complete; checked: image, decode, transcription; fixed before the test. *Михаилович* therefore counts: each of its figures stands on a sheet. The tape ends in a short group, 10005 (locked mask 10005?); the typescript has 1??508 and 12 there. Corrected on 2 January 2027: the earlier transcription of p. 80 had taken the faded figures of six groups from the tape, and a third copy listed in `tape.txt` was only a repeat of it; the faded figures are now marked ? and the repeat is removed. No word changes.
- 08292? and 080 (248, pp.28 and 20) - read: incomplete; checked: image, decode, transcription; the copies diverge at the port. Clear question and stop marked by bars.
- 0439, 58 and repeated groups (233, pp.26–27) - read: retain the short groups; checked: image, decode, transcription; both copies show interference and differing versions of the repeated phrase.

## Remaining gaps

- 142: *необходим*, *должность* and the delegate's name *Неч..* - blocker: illegible; both receptions have a wrong figure or interference at these places.
- 196 and 334: *таможней*, *вокруг*, *получении*, *поговорите*, *отдела*, *прямому*, *приезд*; *Борис*, *немедленного*, *обязательного*, *радио*, *приезда* - blocker: illegible; corrupt or doubtful figures, which same-reception copies cannot repair (the key itself is recovered).
- 170: the two first words, the engineer's name and the last figure - blocker: illegible; a fragment in weak typescript with no second copy.
- 329: twelve words with worn or wrong figures and the passage lost to QRM - blocker: illegible; the two readings of the same impression still disagree.
- 248: the end of *Константинополь* - blocker: illegible; both receptions stop at *константинопл*.
- 233: the opening, the amount, the service word and the payment - blocker: illegible; both relays have the same faults.

## Escalation

- [x] siblings — compared the headers, duplicate receptions and group runs across 665. Excluded unlike traffic on 665/3 pp.74–79 and 665/2 pp.21–25 (pp. 74–78 and 21–25 are now in `targets/moroz1922`).
- [x] clear-pages — checked neighbouring forms, the blank solution column and Polish translation samples.
- [x] known-keys — screened the solved books and compared the Series G trials. No period table fit these messages.
- [x] print — checked the ship, archival guides, Russian and Polish publications in PRIOR_ART.md.
- [x] key-rebuild — fit the full permutation and checked rare slots against the other dates.
- [x] retry — reapplied it on every reception and the new transcription. All repairs stay outside the count. January 2027: the two receptions of 142 and of 248 joined, all seven counted again.

## How to check the words

Each folder under `texts/` has the cipher body with abbreviated clear heading and close in `tape.txt`. Lines beginning with @ identify the witness or portion. The first transcription stays as recorded. A second transcription of the same image is labelled second. Other physical copies are labelled copy. In `variants.tsv` the differing runs are zero-based half-open ranges of groups, omitting service markers. For second readings the reference is just the corresponding reserve or copy. These differences alone do not identify who made an error.

The unedited `decode.tsv` gives each pair and output in order. Count slots from one in each witness, including the separator |. A question mark denotes an unresolved letter or digit. The last block, division, identifies the stream used for the edition. In `division.txt` a bare word is literal. In `raw~word` the word is read, with the sender's spelling on the left. In `raw=proposal` only the left side comes from the key. An underscore there means a supplied word. A leading ! marks punctuation, service matter or fill. The right side of each entry produces the reading in `ru.txt`. Its cipher spans alone are measured. Clear addressing and signatures are abbreviated inside ⟨ ⟩. The English in `en.txt` groups related doubts together.

[The word ledger](words.tsv) gives every start and end. Each word with a wrong or missing figure, or completed by the editor, costs one hole, even when the sense seems clear. An unresolved span of unknown extent counts as one minimum word, marked […] in place. Word division and punctuation are editorial. The denominator estimates surviving words. Neither incomplete beginnings nor interference of unknown length can be converted to a reliable number of lost words.

From the repository root run `python3 targets/karmen1922/replay.py`, `python3 docs/_replay.py karmen1922 --check`, `python3 targets/karmen1922/reserve.py` and `python3 targets/karmen1922/ru_validate.py` (also with `--control`). The first checks hashes, reconstructs every copy, verifies each literal slot and regenerates both the reading and measured shares in memory. The second compares the diplomatic division using two ASCII letters per Cyrillic letter, since the common checker discards Cyrillic. It expands doubtful words to holes over all their observed letters. It omits supplied words with no source digits and retains service tokens, so use the ledger for the strict count. The reserve order rests on the contributor’s local record. No public freeze or registered result is claimed.

The Russian adapter uses the repository validator with a four-letter model built from the Stomoniakov sample. It tests all primary ciphertext, including damaged sections, without pooling copies. A passing score measures language structure. It cannot validate an individual repair.

## Credit and AI disclosure

Fuller readings of all seven messages were first published by George Lasry (27 and 28 December 2026). Tarruck Wheeler, with Claude, sent the new count, the table of the two copies of 142 and the proposal *авансом* (issue #5833, 1 January 2027).

Craig Vander Galien reviewed this reading. OpenAI Codex recovered the key and prepared the edition. Google Gemini checked the scans and tested the result. All model reviews were internal. Thanks to the Polish intercept staff and Cipher Bureau, CAW-WBH and the Internet Archive for the records, Wikipedia contributors and tttzqw with Gemini 4 Carbon for the Stomoniakov corpus, and the TRUD, NATISK and Rewolucja contributors for replay and Russian validation methods.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

The percentages and states below are those of 31 December 2026, before the count of January 2027.

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Moroz, Station FIV, to Polonsky, Batum, 5 February 1922](https://www.ww1ciphers.com/m/2966) (his count: 49 of 57 (deciphered)). 34% of his words stand without brackets; our key on our transcription gives 17% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).
- [CAW-WBH, I.301.8.665/2, p. 28, 7 February 1922](https://www.ww1ciphers.com/m/15213) (his count: deciphered). 54% of his words stand without brackets; our key on our transcription gives 46% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).
- [CAW-WBH, I.301.8.665/3, p. 72, 28 February 1922](https://www.ww1ciphers.com/m/15225) (his count: deciphered). 87% of his words stand without brackets; our key on our transcription gives 57% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (decoded, not read).
- [Station BAT to Station REG, 8 April 1922](https://www.ww1ciphers.com/m/15224) (his count: deciphered). 96% of his words stand without brackets; our key on our transcription gives 52% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (decoded, not read).
- [Novorossiysk to Kelle, Black Sea Fleet, Sevastopol, 11 April 1922](https://www.ww1ciphers.com/m/2977) (his count: 64 of 67 (deciphered)). 100% of his words stand without brackets; our key on our transcription gives 74% letter for letter. This folder counts words in its own words.tsv, where a word on a rare or probable cell is a hole, and its replay holds the profile to that count. State kept.
- [Station FIK to Station REG, 12 April 1922](https://www.ww1ciphers.com/m/2978) (his count: 20 of 21 (deciphered)). 80% of his words stand without brackets; our key on our transcription gives 70% letter for letter. This folder counts words in its own words.tsv, where a word on a rare or probable cell is a hole, and its replay holds the profile to that count. State kept.
- [Batum to Kelle, Black Sea Fleet, Sevastopol, 13 May 1922](https://www.ww1ciphers.com/m/2976) (his count: 41 of 43 (deciphered)). 100% of his words stand without brackets; our key on our transcription gives 69% letter for letter. This folder counts words in its own words.tsv, where a word on a rare or probable cell is a hole, and its replay holds the profile to that count. State kept.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [CAW-WBH, I.301.8.665/3, p. 72, 28 February 1922](https://www.ww1ciphers.com/m/15225). 87% of the words of his text stand without brackets. Our own key on our own transcription gives 57% letter for letter. State kept: no higher state by our count.
