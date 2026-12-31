# Lot 1: Ogrodzki to Psarski, three letters of 1774 (ZbPop 84, scans 584-590), continuous reading

**State: read in part, letter by letter: 1,022 of 1,139 cipher words by the key alone (No 1 416 of 457, No 2 377 of 414, No 3 229 of 268; counted in the review of PR #5568).** One AI reader made the transcriptions, the readings and the translation. The first transcription was made with the key and the sense in view. A second, blind one was made by two separate AI readers. No person has checked anything.

* Contributed by Krzysztof Atlasiewicz, with Claude (Anthropic). CC BY 4.0 for our files. Images are linked (`scan-links.tsv`), not included.
* The key is not ours: `../key/key_spa_v5.tsv`, unchanged (matched by Malcolm McBratney, PR #1227; identified independently by Brice Dudout; first pointer by Andrew Aymeloglu, #1098). Scan 584 was already read in sentences by Brice Dudout, with three groups corrected by Vincent Johansson (#2635).
* We claim no priority: period clear copies may exist; no edition of these three letters was found.

## What is new
* a continuous reading of scans 585-589 and the clear text of all three letters (`texts-polish.md`, notes in Polish; `texts-english.md`, cipher passages)
* leaf order and dates, from the pencil folios 579-584 and the text running over the page:

| Letter | Date | Pages in order | Folios |
|---|---|---|---|
| No 1 | 8 October 1774 | 584, 585L, 585R, 586L | 579r-580v |
| No 2 | 5 November 1774 | 586R, 587L, 587R, 588L | 581r-582v |
| No 3 | 23 November 1774 | 588R, 589L, 589R, 590 | 583r-584v |

* scan 582 is a second photograph of 585; scan 583 is an unrelated French newsletter from Petersburg, in clear

## Check against print
* **No 2 (586R) summarises a printed letter.** On 5 November Ogrodzki writes that the King wrote to Monet "last month". The King's letter to Monet of 22 October 1774 is in E. Mottaz, Stanislas Poniatowski et Maurice Glayre, Paris 1897, pp. 133-136 (https://archive.org/details/stanislasponiat00glaygoog). It has the same argument in the same order: "ne lui sont pas indifférentes", "depuis dix ans", "en très grande partie la cause des désastres actuels de la Pologne", "s'il avait été depuis longtemps à la place qu'il occupe, les relations politiques ... seraient bien différentes et notre démembrement ne serait pas arrivé". The print was not in our hands or notes before the reading; a reviewer pointed to it afterwards. The reader is an AI, and we cannot exclude that this 1897 book was in its training data.
* **Treaty phrases in No 3 (589L-589R)**, against d'Angeberg, Recueil des traités ... concernant la Pologne, 1862 (https://archive.org/details/recueildestrait01chod, OCR text): "en conséquence du concert arreté pour cet effet" (Austria, preamble, pp. 143-144) is word for word. "depuis la Silésie jusqu'au confluent du San" is shortened and changes the sense: the print has "jusqu'au delà de Sandomir et du confluent de la San" (p. 145). The Netze phrase is a paraphrase (Prussia, art. II, p. 138).
* Against your working transcriptions (dudout/tx_s584, r4, heldout v2, working): 93.5% of the groups agree, 99% on 584; 83 of the 200 differences are only 0 against 8. This is not an error rate for our text.

## Rules used
Dashes at line starts are line marks and cut nothing. A letter a, b, c ... under a number cuts 1, 2, 3 ... letters from the end. The curly mark counts as f (663_f, 585_f). 160½ = ł.

## Second, blind transcription
`transcriptions-second-reader/`. Two separate AI readers (same model family as the first) saw only the page images: no key, no reading, no language or subject. They were told that the 8 may be an open looped sign. Compared with `transcriptions/` as first written, 11 of 3,050 groups differ (0.4%), and 5 more differ only in the cutting letter. On the images the second reader was right in two (589R line 09: 781; 585R line 11: 121; both now corrected in `transcriptions/`); the reading does not change. The others are blotted or ambiguous: 585L 17 (383 / 583), 585R 08 (319 / 369), 586R 16 (180 / 183), 20 (340 / 390) and 23 (368 / 365), 587R 07 (457_b / 457 6) and 12 (1182 / 10182, a blotted digit), 589L 03 (583 / 582) and 10 (693 / 692). Two similar readers can share an error, so this measures agreement, not the error rate.

## Groups changed (written -> read)
28 of 3,050 groups (0.9%): 20 of 2,356 in Nos 1 and 2, 8 of 694 in No 3 (another hand). The blind second reader, without the key, saw the same figures, so the difference is in the writing; whether the clerk slipped or his copy of the key differed is not known.
* A, one digit and confirmed by print or by the same letter: 183 -> 153 (od 10 lat; print "depuis dix ans"); 314 -> 319 (traktat, twice; three times written with 319 on the same page)
* B, one digit, sense only: 139 111 138 -> 339 311 338 (possible); 124 -> 174 (Durand); 620_c -> 630_c (należy, 584 and 589L, two hands; on 584 already in #2635); 109 -> 119 (d'Aiguillon); 543_c -> 583_c (kontynuuie); 70 -> 76 (do); 111 -> 311 (odpowiedź); 345 -> 341 (są); 121 -> 131 (podane im); 451 -> 401 (aby); 606 -> 616 (myśli); 152 -> 153 (błachemi); 360 -> 361 (pokoiu); 734_a -> 534_a (granic); 781 -> 181 (znowu); 156 -> 186 (ostatnie); 19 -> 119 (rezolucyi)
* C, several changes or a null: 1019 79 109 -> 1009 79 108 (Francuskiego); 968 -> 698 (WPana); 807 -> 87 (złego); 390 -> 590 (Króla?)

Open: 585R 12-13 has only "odwłocznie", our "[nie?]" reverses the sense; 585L 17 "175 383 383" (na że że) is read "a [że / nasze?]". The full list is in `texts-polish.md`.

## Groups
| Page | Groups |
|---|---|
| 584 | 386 |
| 585L | 614 |
| 585R | 296 |
| 586R | 550 |
| 587L | 145 |
| 587R | 365 |
| 589L | 511 |
| 589R | 183 |

Total 3,050. `decryptions/` is the unedited output of `python decode.py transcriptions/<file>`, slips left in. `·` = a group with no letters in the key (null or no value).
