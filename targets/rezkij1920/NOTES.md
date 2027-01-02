# Red 6th Army, places of the radio stations, 17 November 1920 (keyword РЕЗКИЙ)

Status: read in part, 37 of 59 cipher words exact (62.7%), measured on `reading.md`. The words left open
are wrong in every Polish copy, so they need the sender's copy.

## The document

Catalogue 9537. A radiogram of the staff of the Red 6th Army, dated 17 November 1920, 14:20, 199 groups. The heading has
`komandir rezkij` and the end `točka rezkij točka nr 190/1/811/ch`. Four Polish copies are in the Central Military
Archive, Warsaw (CAW-WBH), NDWP Division II:

- the pencil reception of Station 11 (19 November, 10:14, folios 451/I-V): [I.301.8.664/3 pp. 23-27](https://web.archive.org/web/20200703162619id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_3.pdf#page=23), the base here;
- the telegraph copy no. 351 (10:17): [I.301.8.665/1 pp. 40-42](https://web.archive.org/web/20200704022234id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_665_1.pdf#page=40), the one in the catalogue;
- a relay of the 3rd Army (10:15): [I.301.8.664/3 pp. 15-17](https://web.archive.org/web/20200703162619id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_664_3.pdf#page=15);
- a relay of Station 11 (10:18): I.301.8.664/3 pp. 18-19.

Bryce Adams copied them and compared the first two in full; the review did not see the scans: on 30 December 2026 the archive's site did not resolve and the Internet Archive refused requests.

Clear words between the passages: C01 `16 11, 16 11 tčk`; C02 `16 11 20 tčk 334`; C03 `zpt 489`; C04 `307`; C05 `zpt 448`;
C06 `zapiataia`; C07 `zapiataia 513`; C08 `262 439 514`; C09 `tčk`; C10 `385`; C11 the signature line above; C12 `stop`.

## Key

The two additives 164320 and 023461 are added in turn, starting again with the first in each passage. A group of six
figures is then pair, count figure, pair, count figure: the third and sixth figures only count 1, 2, 3 ... 9, 0 through
the passage. A last group with one letter is written without the additive as the pair and 3333. The pairs 01-29 are
letters in the table of the keyword РЕЗКИЙ, by the Polish cipher bureau's rule (I.301.8.631/1 p. 80). `python decode.py`
writes `decryption.txt`.

The additives are those the bureau used on Majkop traffic (see `targets/moskva1920`). Bryce Adams reports that he found
them again from the figures alone, then ranked 3,304 keyword tables. The keyword also stands in clear on the sheets.

## Control

The review (30 December 2026) rebuilt the table from the rule and decoded every group: the same letters as in the issue,
368 of 376 pairs between 01 and 29, and 166 of 185 groups with the count in order. It then scored the 17,649 tables that
Russian word forms of 4 to 12 letters give, with a letter model from the repository's Russian texts: РЕЗКИЙ ranks 1 (z
9.6; the next, РЕВЕГИ, shares three letters of its head). On the same pairs shuffled the best table scores -3.62, against
-2.59. The contributor's script was read and run with 2,000 trials: no random table or random additive came near.

`python validate_ru.py` runs the repository's statistical check with the same Russian texts as letter model: pass (369
letters read, -3.199 against -6.353 for random keys and -4.259 for the best refit on shuffled pairs; six refits only).

## The count

The issue gives 38 of 60, or 36 of 60 with two short forms left out. The review counts 37 of 59: штадив of the
Latvian Division is one word, not two, and обе after латышской is counted as a hole because nobody has explained it.
скараад (C01) and скакрад (C12) are holes, скарад in C12 is exact.

## Transcription doubts

- C01.1, C01.2, C04.1, C04.5, C09.3, C10.5, C12.8 - read: 155052, 046475, 355591, 437384, 179576, 433330, 177736; checked: image (by the contributor only), decode, transcription. Taken from the pencil copy; the telegraph copy lost or changed a figure in each.
- C02.4, C02.6, C07.9, C08.10, C12.28 - read: 290589, 114473, 180417, 132631, 298697; checked: image (by the contributor only), decode, transcription. Taken from the telegraph copy; the pencil copy has a slip in each.
- месчо, армянцкии, бакар, лдпатко - read: as the figures stand; checked: image (by the contributor only), decode, transcription. The wrong figure is the same in every copy the contributor saw. In three of the four
  the pair is one step from the right one, so the slip may be the sender's.

## Remaining gaps

- 22 words with a wrong figure - blocker: needs-physical-access. The four copies agree on the wrong figures; only the
  sender's own copy could settle them.
- обе after латышской, and what скарад stands for in full - blocker: too-short. No other message with them was found.

## Escalation

- [x] siblings - four copies compared by the contributor. The order sent twenty minutes earlier has another key: `targets/polkowyj1920`.
- [x] clear-pages - no gloss on any of the four copies (contributor).
- [x] known-keys - the additives are a known pair; the keyword is in the heading.
- [x] print - one web search by the review for the army, the places and the date (30 December 2026) found no printed text of the message; the Soviet volumes of documents on the southern front were not opened.
- [x] key-rebuild - the table follows from the keyword and the bureau's rule.
- [x] retry - the review marked the reading again letter by letter.

## Credit

Bryce Adams, with Antigravity / Gemini (issue #5429; text CC BY 4.0, scripts MIT): transcription, key, reading and
translation. The Polish cipher bureau of 1920: the additives and the table rule. Daniel Bourdeau: the catalogue entry.
No person has checked the reading.

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [CAW-WBH, I.301.8.665/1, p. 40, 17 November 1920](https://www.ww1ciphers.com/m/15681). 92% of the words of his text stand without brackets. Our own key on our own transcription gives 55% letter for letter. State kept: no higher state by our count.
