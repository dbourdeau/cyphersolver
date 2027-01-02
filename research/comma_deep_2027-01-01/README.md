# CoMMA, deeper search (started 1 January 2027)

Status: in progress. Follows `research/comma_pilot_2026-12-28/`. Data: `comma-project/deep-jsonl` on Hugging Face (CC-BY 4.0),
machine text of 32,763 manuscripts, kept outside the repo in `C:\Users\dbour\comma_data\`.

## Finds so far

`finds.json` holds thirteen entries. Twelve are places in the vowel-to-next-consonant cipher; the other is a string of single letters in a
printed Sidonius (Troyes 2471), in print since 1856 and with no explanation found. All but Le Mans 157 (machine text only) were checked on
the page image. Known before: Francais 344 (read by others), Berlin Phill. 1689 (Rose 1893), Latin 8307 (as a gloss manuscript). Latin 16505
has the same sentence in clear. For Latin 10600, Saint-Omer 248 bis, Arras 890, Troyes 1182, Le Puy 4, Troyes 1380 and Latin 15105 no earlier reading was found, but the
studies most likely to hold one have not been seen, so none is called new.

## Steps

| Step | State |
|---|---|
| 1 Skipped writing | 427,144 gaps listed for the 27,763 further books, not reviewed |
| 2 Odd lines in clean surroundings | all books ranked. Known finds: about 9 of 26 never reach the book ranking, so it misses many |
| 3 Invented signs | top 170 of 10,053 runs looked at: scribbles, upside-down pages, misread Greek. A weak test: the reader turns unknown signs into letters |
| 4 Second reader | not run on the collection. In the recall test two readers differ on 77% of coded words and 10% of untouched ones, so disagreement is a usable signal |
| 5 Colophons, flyleaves, margins | done as part of the ranking (place codes) |
| 6 Plain twins | finished: 2,861 of 6,000 odd lines have a plain twin. `twin_sub.py` tests for letter substitution (score 6 or more: 50 real, 0 in mismatched controls), and the 50 are spelling variants and misreadings. The 110 highest-ranked lines that differ most from their twin were read, the rest skimmed: Greek, capitals, lunar letters, damaged lines, and the Troyes 2471 letter string. No cipher in a twin |
| 7 Strings of single letters | 685 rows in 156 books sampled: alphabets, organ and geometry letters, Bible quotations cut to first letters. Only Troyes 2471 stands out |
| 7 Dots, acrostics | top 60 dotted rows are music, calendars, alphabets. Acrostics: 79 real rows hold a common name or word against 65 in shuffled controls; the clear ones are author or dedication acrostics, not ciphers |
| 7 Single coded words | `wordscan.py` finished on all 33 files: nothing new. The longer vowel+1 words and every page with 3 or more coded words were looked at in machine text. They are books already on our list (Latin 7299A, 7497, 13090, 14167, 7161, Phill. 1689, Troyes 1182) or misreadings and Roman numerals. The other keys give about as many pages as the wrong control keys, or read as plain Latin and French with misread vowels |
| 7 Syllables in reverse order | `sylscan.py`, `rank_syl.py` finished on all 33 files: nothing found. 12 lines hold three or more turned words, against 14 for the control (letters turned inside each syllable). Passages of six lines with four or more: 49 against 40. The ones read in context are badly misread pages or ordinary text. Planted lines (`recall_syl.py`): six turned lines show four or more words in 87%, 76% and 51% of cases with 0%, 5% and 10% of letters misread. One turned line, or one word, is mostly missed |
| 7 Words written backwards | `backscan.py`, `rank_back.py` finished on all 33 files (1 Jan 2027, later the same day): nothing new. The scan follows, letter by letter, how much better a page reads from right to left, so wrong word breaks and misread letters cost little; it covers turned words, turned lines, and both with the vowels moved one on. 202,885 stretches; the best 45 of two rankings were read in the list, nine in context. Two are real, both found without being looked for: the Lord's Prayer backwards in BnF Latin 7161 f. 88v (5th in the ranking; already in the December list), and the heading of a poison recipe in BnF Francais 640 f. 55r, *Venin orrible tuant si on marche sur une table ou estrieu* (known: printed in the Making and Knowing edition, whose translation turns the English round too). The rest are Greek, upside-down or ruined pages, calendars, letter diagrams and the chant letters *aeuia*. The `reversed` rows of `wordscan.py` were also grouped by line and page: only Latin 7161 stands out. Munich Clm 13501 view 180 (*aitneipas*) was looked at on the image: ink showing through the leaf. With moved vowels as well, the real key gives no more than the wrong keys |
| 7 Number ciphers | `numscan.py`, `rank_num.py` finished on all 33 files: nothing new. Runs of six or more numbers (figures, Roman numerals, ordinals) were turned into letters with six alphabets: 12,320 runs, 1,738 after calendars and counting are taken out, 83 above the margin. All 83 were looked at in the list and 19 pages in context: calendars, chronicle and lunar tables, indexes, accounts. Two are real and long known, Bede's example *caute age* (3 1 20 19 5 1 7 5, in De temporum ratione) in Valenciennes 174 f. 45v and Oxford, St John's College 17 f. 67r, found without being looked for. Planted texts pass the filter and the margin in 75% of cases at 12 numbers and 98% at 40 (63% and 94% with one number in ten misread); at 8 numbers about half. Not covered: numbers mixed with words, one number for a whole word, keys with several numbers for a letter |
| Recall test with planted ciphers | run on page images, see below. Not run in text alone |

Real keys do not beat the wrong control keys overall (books with an excess of 2 or more: real 133, control 288). The finds came
from reading lines picked by letter profile (many b f k p x, almost no vowels), not from the score.

## Sources that needed Chrome

Gallica single images; `archivesetmanuscrits.bnf.fr`; IRHT single pages (its robots.txt refuses bots: no bulk fetch).
Persee pages are images inside a script-loaded page. BStK Online was down on 1 January 2027.

## Leads outside CoMMA, from Steinmeyer and Sievers IV

- Vienna, ONB 311, f. 103v (s. XII part): recipes for telling the sex of an unborn child, "mit geheimschrift". Prior art not searched.
- Munich, Clm 3860a, f. 7r: a gloss over *obsecrationem* in a script Steinmeyer could not read. Closed: BStK 470 (search extract only)
  lists two glosses in neume secret writing.

BStK Online and the Augsburg gloss wiki did not answer on 1 January 2027, from here or by a separate fetch.

## Recall test on page images

Fake ciphers were planted in images of real pages, and the whole page was read again from the start.

**Whole pages** (`scripts/recall_page.py`, `recall_score.py`, `recall_runs.py`): 25 Gallica pages from 25 books (s. IX-XV) at the size CoMMA used.
The coded words are built from letters cut from the same page (k borrowed from another page where the page has none). Each page is put back
into its book and scored with the sweep's own code. Passages found among the first 1,000 of each ranking:

| Planted | n | old ranking (`rank_lines.py`) | new ranking (`rank_runs.py`) |
|---|---|---|---|
| one coded word in a line, vowels moved on | 50 | 0% | 0% |
| a whole line, vowels moved on | 50 | 84% | 74% |
| three lines running, vowels moved on | 25 | 40% | 100% |
| words written backwards, any length | 125 | 0% | 0% |
| the same letters pasted in again, or nothing changed (controls) | 250 | 0% | 0% |

`rank_runs.py` was written after seeing 11 of the pages; on the 14 others it finds 75% of lines and 100% of three-line passages. The raw line
scan flags 100% of whole coded lines and 36% of single coded words. The word scan finds the right key for 4% of single words (backwards: 12%).

**Backwards words, second scan** (`scripts/recall_back.py`, 1 Jan 2027): planted in machine text, not in images, in 300 pages. Share of planted passages
strong enough to have been read in the list (strength 30, or 26 with about half the longer words turned):

| Planted (each word turned) | 0% misread | 10% | 20% | 30% |
|---|---|---|---|---|
| two words | 0% | 0% | 0% | 0% |
| four words | 11% | 1% | 0% | 1% |
| one line | 50% | 20% | 8% | 1% |
| three lines | 98% | 89% | 57% | 30% |

Whole lines turned give the same within a few points. Coded words on page images are misread more often than plain ones, so the right-hand columns are
the safer guide. The lists also keep at most three pages a book and stop at 45 rows. The 0% in the table above is for the older rankings, not this scan.
For backwards words with moved vowels the list was not read down to strength 30, so no share is given.

**Single words** (`scripts/recall_img.py`, lines read one by one, 25 pages, 509 words): read exactly 6% coded, 32% when the same letters are
pasted in again. Where that paste came back perfect (162 words): 8% of the coded twins (4-13% over pages). A first run on images at 60% of
the size gave the same 6%. Two readers (CATMuS 1.6.0 and 1.5.0) differ on 77% of coded words, 44% of pastes, 10% of untouched words.

Limits: pasting damages words by itself (15% of letters wrong in a pasted line, 2% in an untouched one); two cipher types only; the quality
grade of the new lines is assumed to be "Good". Our reading differs from the CoMMA text by 4% of letters (median); for one page (NAL 1436) by about
65%, probably a different page of the book.

## What the new ranking found

`rank_runs.py` over all 3,520,691 flagged lines: 14,575 runs. The top 700 were looked through as machine text, the rest only for long words that
decipher. Known cases stand at the top (Latin 7299A, 7497, 6943, 16505, 15105, Francais 571). Five more, checked on the image, are in
`finds.json`: Saint-Omer 248 bis (a note on 4 August 1413), Arras 890, Troyes 1182, Le Puy 4, and Berlin Phill. 1689 (solved by Rose in 1893).
No earlier reading of the first four was found; the specialist literature on them has not been seen.
Write-ups: `targets/saintomer1413` and `targets/vowelnotes` (Arras, Troyes 1182, Le Puy, Latin 10600, 15105, 16505) and `targets/clairvauxfool` (Troyes 1380).

**The last two possibles of the pilot, checked on the image on 1 January 2027: both are cipher.** Troyes 1380, f. 15r: an Old French saying,
*Qui tant promet que nul ne creit, manace que nul ne crient, dune que nient retient: fol*. BnF Latin 15105, last leaf: pen trials with the verse
*Nec mapa tu terge nasum occulosque fluentes*, twice (do not wipe nose and eyes with the cloth). Written up in `targets/clairvauxfool` and `targets/vowelnotes`. Troyes shows a weakness of the scans: where x is misread as r, the words
do not decipher, and the line ranks low.

**Done since:** reversed syllables, number ciphers and words written backwards, all with nothing new (table above). Use `rank_runs.py` for anything longer than one line.
Images: IRHT does not want bots, so open its pages singly in a browser; BnF's openapi.bnf.fr caps an image at 1,500 px high.

Digits for vowels (1,577 rows): 1-5 read as a e i o u gives 16 common words, wrong orders 17 on average; nothing. The 18 acrostic pages: the
clear ones are names or titles in plain letters.

Printed coded glosses as a second test: 4,533 candidate words from Steinmeyer and Sievers (OCR of volumes II, IV and two scans not
identified by volume) looked up in all books dated to 1300 gave two real hits, NAL 241 and St Gallen 552 (both known). Too few for a rate.

## Seven more ways of searching the text (1-2 January 2027)

All on the CoMMA text of all 32,763 books, no images. Each search was run beside controls (wrong keys, wrong orders) and tried on planted
passages. **No unread cipher was found.** Scripts are in `scripts/`, the full output stays outside the repo (`comma_data/seven/`).
Only the top of each list was read, so "nothing" means nothing among the best-scoring rows.

| search | scripts | result | planted passages found again |
|---|---|---|---|
| 1. Scribes saying a text is hidden | `announce.py`, `rank_announce.py` | about 3,000 passages, likeliest types read; no unread cipher | not measured |
| 2. Stock phrases in cipher, misreadings allowed | `cribs.py`, `rank_cribs.py`, `recall_cribs.py` | 21,098 rows; real keys no better than wrong ones (top scores 11 against 8). Known ciphers came back | 6-8 letters 74 / 41 / 19 / 6% at 0 / 15 / 30 / 45% misread; 12-30 letters 96 / 92 / 62 / 26% |
| 3. Dots for vowels, or vowels left out | `wordmaps.py`, `bare2.py` | dots: 729 real, 475 control, only abbreviations. No vowels: 19 rows, one known cipher (Francais 571), the rest bad machine text | dots 7 / 18 / 68% for 3 / 6 / 12 words; no vowels not measured |
| 4. Any simple substitution, 3 or more odd lines | `anykey.py` | 109,059 passages; about 115 of the best read; lists, print misread, Hebrew in Latin letters, grammar | 12 lines 64-93% clean, 29-71% at 10% misread, 14-36% at 20%; 3 lines 43% clean, 10-31%, 0-8% (14 passages a test, so rough) |
| 5. Greek letters or runes misread as Latin ones | `wordmaps.py`, `recall_maps.py` | no better than controls; n for u, Middle English, Occitan, and a hand read throughout as *cc* for *a* (Latin 5048, 10308) | 3 / 6 / 12 words: Greek capitals 15 / 55 / 75%, small Greek 8 / 25 / 53%, runes 5 / 27 / 62% |
| 6. Other orders of words and lines, swapped letters | `orders.py`, `rank_orders.py`, `wordmaps.py` | fewer rows for reversed words than for controls; lines upwards gives rhymed verse, countdowns and genealogies | swapped pairs 32 / 63 / 85% for 3 / 6 / 12 words; word order not tested at the final cut-off, and weak at the one tested |
| 7. Numbers mixed with words, several numbers a letter | `nums2.py` | first version found nothing among words and its recall was poor, so it was loosened and run again: 28 rows of mixed numbers, 42 long runs; star tables, gospel tables, place lists, accounts, countdowns | numbers among words at score 5: 18 / 42 / 73% for 6 / 10 / 16 numbers |

Limits: machine text that is badly wrong hides a cipher from all of these. Latin 13360 f. 93r, a known one, was missed by search 3 because its
line is not in the CoMMA text in usable form. Passages of one or two lines in an unknown key are out of reach of search 4.

Seen on the way (machine text only, images not looked at; page numbers are image views, not folios): Latin 14283 view 86, a donor's name in the letters of the verses; Troyes 729 and
Sainte-Genevieve 79, the author's name in the chapter initials; Latin 6752 view 93, advice on making one's own memory signs; NAL 634 views 192-193,
secret alphabets in a Lull text; Toulouse 2884 view 30, rhymes that read backwards. Francais 2967 view 73 (Calais, 16th century) ends *nous vous
escripvons le demourant en chiffre*: the cipher part is not in the text, and the letter is not in our records.
