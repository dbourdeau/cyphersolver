# Karmen, Black Sea Fleet, February–May 1922

Read in part. The Lwów intercept of April complains that someone and his associates have stirred up intrigues. The proposed customs title needs repair. In May another writer asks when a visit can be expected. On p.80 the clear address names the Black Sea Fleet communications service. The sheets preserve reports, not corroboration of the events.

These seven transmissions have no catalogue numbers that I could find. The numbers below identify the radio or relay. They are offered here as a new cipher with solution. The texts and key may be shown in full. All references are to Polish captures in Centralne Archiwum Wojskowe, Warsaw, NDWP Division II, I.301.8.665. No scans are reproduced.

## Dispatches

PDF page numbers include the covers. Each row counts one transmission. The last column gives strict words over estimated cipher words. An asterisk marks a decode without a sentence claim.

| ID | Date | PDF part.page | Reading | Words |
|---|---|---|---|---:|
| [142](texts/142/ru.txt) * | 8 April 1922 | [3.71](https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=71), [2.18–19](https://web.archive.org/web/20200704052004id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_2.pdf#page=18) | A steamer and press material, followed by a request for a visit and a feared transfer. The proposed post is conjectural. [English](texts/142/en.txt) | 7/24 |
| [196](texts/196/ru.txt) | 10–11 April 1922 | [3.82](https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=82), [3.83](https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=83) | A complaint about interference with work, a request for a direct conversation and a wish for a visit. [English](texts/196/en.txt) | 14/27 |
| [170](texts/170/ru.txt) * | 12 April 1922 | [3.84](https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=84) | A Sulina fragment mentioning the press and an engineer. Both ends are uncertain. [English](texts/170/en.txt) | 3/9 |
| [334](texts/334/ru.txt) | 13 May 1922 | [3.81](https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=81), [3.80](https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=80), [3.80–81](https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=80) | An urgent request for an answer about the prospects and timing of a visit. The personal name is conjectural. [English](texts/334/en.txt) | 8/17 |
| [329](texts/329/ru.txt) * | 28 February 1922 | [3.72](https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=72), [3.73](https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=73) | Possible exchange of gold for lire, followed by references to contraband and literature. The instructions are damaged. [English](texts/329/en.txt) | 5/29 |
| [248](texts/248/ru.txt) * | 7 February 1922 (forwarded 8 February) | [2.28](https://web.archive.org/web/20200704052004id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_2.pdf#page=28), [2.20](https://web.archive.org/web/20200704052004id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_2.pdf#page=20) | A possible crossing involving Constantinople and another port. The sender awaits a reply by radio. [English](texts/248/en.txt) | 4/12 |
| [233](texts/233/ru.txt) * | 5 February 1922 | [2.27](https://web.archive.org/web/20200704052004id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_2.pdf#page=27), [2.26](https://web.archive.org/web/20200704052004id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_2.pdf#page=26) | Scrap gold and a possible payment. Neither the amount nor the proposed intelligence context is secure. [English](texts/233/en.txt) | 3/19 |

## One alphabet

**Key recovered from ciphertext-only.** At the left edge of each printed group, read nonoverlapping pairs. Position 01 through 29 of the [sealed row](key.json) gives зипскомалтбувьцгхшрщдчнеюжяыф. Treat 00 and pairs above 29 as nulls, shown by ·. An odd digit remains open. In February nulls can intervene within a word. In April and May many groups are padded at word ends. A trial permutation forces a letter even at rare positions. Codes 14, 15, 28 and 29 stay outside the strict list despite later support for 28 in лиры and выясни.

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

**Zero-refit blind transfers.** The second transcriber read the additional papers without adjusting the already sealed key. Both p.28 and p.20 give жду по, with ответа on p.20. The proposed Constantinople and Varna readings require interpretation. The word division uses p.28 up to the clear stop, then p.20. In no.233 it uses p.27, leaving out the first rendering from 010608 through 242344. The two tapes are printed separately. These are two additional messages. The April copy on pp.18–19 was found after fitting. It supplies прессу делегатом парохода across the interference in 142 and earns no new words.

**Count** — 44 of 137 estimated cipher words (93 holes) across all bodies. The locked 665/3 list is 35 (24 fit, 11 reserved, 27 at least three letters). On p.82 group 37 reads 030716, пмг. The following оворите belongs to the same damaged word, possibly [поговорите]. Counting говорите from slot 37.3 would create a false word boundary. The second February tape adds снятия and вместе, bringing the total to 37. Five longer transfer words (возможности, ответа, жду, золота, для) bring it to 42. Including по and и gives the ledger’s 44, of which 20 fall outside training. The two totals show the sensitivity to the shortest words. Full support for the longer translations is absent.

## Bureau work

[Part 3 p.85, folio 364](https://web.archive.org/web/20200703170113id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_3.pdf#page=85) has an unfinished frequency form. The tally includes 06 at 31, 08 and 24 at 20 each and high pairs such as 39, 44 and 75. The solution column is blank. The frequencies need not correspond exactly to the surviving pages. Pencil guesses on p.72 give е с т т ч к above 02 23 24 24 09 19. [Part 2 p.27](https://web.archive.org/web/20200704052004id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_2.pdf#page=27) has failed Series G trials. Compare 320610 → лфхк, 031139 → баду, 081006 → вхае and 021024 → ахаш. The annotations show work on the intercept. They cannot establish whether a solution later circulated.

## Transcription doubts

- 3/8 and 01802 (329, pp.72–73) - read: see second in tape.txt; checked: image, decode, transcription; compare the worn lower loop in 329 with the date 28/2. The tick after 01802 looks like a space mark. Read 042327 and 130724 in the two new words. The enlarged 031210 supports the first transcription over 034210. Keep 08020 before QRM and the long 2034061. Retain the struck repeat of зол in the grid.
- 030716 and short or spotted fields (196, pp.82–83) - read: пмг, with no new word at г; checked: image, decode; pencilled loops are not added figures. Keep 02?900, 0306?9, ??0908 and 12620? open.
- 1706, 212 and smudged fields (142, pp.71, 18–19) - read: unresolved digits and interference; checked: image, decode, transcription; the second copy differs before and after the gap. No unmarked splice.
- 132?04, 210?07, 22?944, 1306?0 (170, p.84) - read: unresolved; checked: image, decode; weak typescript and no complete parallel.
- 08020 and 06.124 (334, pp.80–81) - read: 080209 and 061124 from the typescript; checked: image, decode, transcription; fixed before the test. Exclude these positions from the strict words. The last group is short, 10005. The locked mask is 10005?.
- 08292? and 080 (248, pp.28 and 20) - read: incomplete; checked: image, decode, transcription; the copies diverge at the port. Clear question and stop marked by bars.
- 0439, 58 and repeated groups (233, pp.26–27) - read: retain the short groups; checked: image, decode, transcription; both copies show interference and differing versions of the repeated phrase.

## Remaining gaps

- 142 and 170, initial damage, interference, job and names - blocker: illegible; neither the other reception nor the fragment supplies clean digits throughout.
- 196 and 334, titles, verb, name, visit and damaged tails - blocker: illegible; corrupt or doubtful digits in these words, which same-reception copies cannot repair (the key itself is recovered; blocker relabelled from no-key-material at write-up, 15 Dec 2026).
- 329, worn digits, crossed repeat and QRM - blocker: illegible; the two readings of the same impression still disagree.
- 248 and 233, place, payment and service details - blocker: too-short; the variants and the few clear words do not fix the names or amounts.

## Escalation

- [x] siblings — compared the headers, duplicate receptions and group runs across 665. Excluded unlike traffic on 665/3 pp.74–79 and 665/2 pp.21–25 (pp. 74–78 and 21–25 are now in `targets/moroz1922`).
- [x] clear-pages — checked neighbouring forms, the blank solution column and Polish translation samples.
- [x] known-keys — screened the solved books and compared the Series G trials. No period table fit these messages.
- [x] print — checked the ship, archival guides, Russian and Polish publications in PRIOR_ART.md.
- [x] key-rebuild — fit the full permutation and checked rare slots against the other dates.
- [x] retry — reapplied it on every reception and the new transcription. All repairs stay outside the count.

## How to check the words

Each folder under `texts/` has the cipher body with abbreviated clear heading and close in `tape.txt`. Lines beginning with @ identify the witness or portion. The first transcription stays as recorded. A second transcription of the same image is labelled second. Other physical copies are labelled copy. In `variants.tsv` the differing runs are zero-based half-open ranges of groups, omitting service markers. For second readings the reference is just the corresponding reserve or copy. These differences alone do not identify who made an error.

The unedited `decode.tsv` gives each pair and output in order. Count slots from one in each witness, including the separator |. A question mark denotes an unresolved letter or digit. The last block, division, identifies the stream used for the edition. In `division.txt` a bare word is literal. In `raw=proposal` only the left side comes from the key. An underscore there means a supplied word. A leading ! marks punctuation, service matter or fill. The right side of each entry produces the reading in `ru.txt`. Its cipher spans alone are measured. Clear addressing and signatures are abbreviated inside ⟨ ⟩. The English in `en.txt` groups related doubts together.

[The word ledger](words.tsv) gives every start and end. Each uncertain word, name excluded from the strict count or editorial completion costs one hole, even when the sense seems clear. An unresolved span of unknown extent counts as one minimum word, marked […] in place. Word division and punctuation are editorial. The denominator estimates surviving words. Neither incomplete beginnings nor interference of unknown length can be converted to a reliable number of lost words.

From the repository root run `python3 targets/karmen1922/replay.py`, `python3 docs/_replay.py karmen1922 --check`, `python3 targets/karmen1922/reserve.py` and `python3 targets/karmen1922/ru_validate.py` (also with `--control`). The first checks hashes, reconstructs every copy, verifies each literal slot and regenerates both the reading and measured shares in memory. The second compares the diplomatic division using two ASCII letters per Cyrillic letter, since the common checker discards Cyrillic. It expands doubtful words to holes over all their observed letters. It omits supplied words with no source digits and retains service tokens, so use the ledger for the strict count. The reserve order rests on the contributor’s local record. No public freeze or registered result is claimed.

The Russian adapter uses the repository validator with a four-letter model built from the Stomoniakov sample. It tests all primary ciphertext, including damaged sections, without pooling copies. A passing score measures language structure. It cannot validate an individual repair.

## Credit and AI disclosure

Craig Vander Galien reviewed this reading. OpenAI Codex recovered the key and prepared the edition. Google Gemini checked the scans and tested the result. All model reviews were internal. Thanks to the Polish intercept staff and Cipher Bureau, CAW-WBH and the Internet Archive for the records, Wikipedia contributors and tttzqw with Gemini 4 Carbon for the Stomoniakov corpus, and the TRUD, NATISK and Rewolucja contributors for replay and Russian validation methods.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Moroz, Station FIV, to Polonsky, Batum, 5 February 1922](https://www.ww1ciphers.com/m/2966) (his count: 49 of 57 (deciphered)). 34% of his words stand without brackets; our key on our transcription gives 17% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).
- [CAW-WBH, I.301.8.665/2, p. 28, 7 February 1922](https://www.ww1ciphers.com/m/15213) (his count: deciphered). 54% of his words stand without brackets; our key on our transcription gives 46% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).
- [CAW-WBH, I.301.8.665/3, p. 72, 28 February 1922](https://www.ww1ciphers.com/m/15225) (his count: deciphered). 87% of his words stand without brackets; our key on our transcription gives 57% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (decoded, not read).
- [Station BAT to Station REG, 8 April 1922](https://www.ww1ciphers.com/m/15224) (his count: deciphered). 96% of his words stand without brackets; our key on our transcription gives 52% letter for letter. The rest depends on corrections or values we do not have from our own copy. State kept (decoded, not read).
- [Novorossiysk to Kelle, Black Sea Fleet, Sevastopol, 11 April 1922](https://www.ww1ciphers.com/m/2977) (his count: 64 of 67 (deciphered)). 100% of his words stand without brackets; our key on our transcription gives 74% letter for letter. This folder counts words in its own words.tsv, where a word on a rare or probable cell is a hole, and its replay holds the profile to that count. State kept.
- [Station FIK to Station REG, 12 April 1922](https://www.ww1ciphers.com/m/2978) (his count: 20 of 21 (deciphered)). 80% of his words stand without brackets; our key on our transcription gives 70% letter for letter. This folder counts words in its own words.tsv, where a word on a rare or probable cell is a hole, and its replay holds the profile to that count. State kept.
- [Batum to Kelle, Black Sea Fleet, Sevastopol, 13 May 1922](https://www.ww1ciphers.com/m/2976) (his count: 41 of 43 (deciphered)). 100% of his words stand without brackets; our key on our transcription gives 69% letter for letter. This folder counts words in its own words.tsv, where a word on a rare or probable cell is a hole, and its replay holds the profile to that count. State kept.
