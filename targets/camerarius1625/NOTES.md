# Ludwig Camerarius to Axel Oxenstierna, The Hague, February-August 1625: words spelled in numbers in fifteen Uppsala copies (E 379 G), read in part with the table on DECODE R5037, the rest given from the edition of 1881

Status: read in part. Not written up (site items and the reading review are the maintainers'). The key gives 264 of 343 runs of numbers (0.770), in seventeen letters on fifteen records. With the words printed in the edition of 1881 the full text is given as well: 341 of the 343 words are known that way.

| what gives the word | runs | share |
|---|---|---|
| the key alone, on the copy's own numbers | 207 of the 324 runs on the photographs | 0.639 |
| the key, with numbers lost on the photograph taken from the print | 57 more (13 of them on pages DECODE did not serve): 264 of 343 | 0.770 |
| not by the key, but known from the print of 1881 | 77 more: 341 of 343 | 0.994 |
| open | 2 | |

Only the first two rows count as read. The reading files mark the second row ⁺ and the third °.

In 16 of the 77 the print has another number, and with it the key spells the word. In the other 61 neither the copy's numbers nor the print's spell the word printed in brackets: in 40 one letter is wrong, in 9 two or three, and 12 have a number too many or too few. In 40 of the 61 copy and print have exactly the same numbers, error included; in 11 more they agree wherever the copy is legible; 5 stand on pages not served, where only the print's numbers are known.

These letters were printed with their decipherment in 1881. **Our reading is not the first.** Our statement of 14 Dec 2026 that no edition existed was wrong.

## What did not go to plan (read first)
- **We missed the edition.** M. G. Schybergson, *Sveriges och Hollands diplomatiska förbindelser 1621-1630* (Helsingfors 1881), pp. 155-287, prints all these letters with the numbers in full and their meaning in brackets. We found it on 21 Dec 2026 through the Riksarkivet database "Axel Oxenstiernas skrifter och brev".
- **It gave a true test of the earlier reading.** The readings tested are those merged upstream on 14 Dec 2026, a week before anyone here knew of the book. Result below: the strict readings hold; the readings with a marked slip are mostly right in the word but often not in the ending.
- **The transcription was the weak part.** 50 of our definite numbers of 14 Dec were changed (counted in runs whose length did not change), all of them after the print was opened. 157 strict runs became 207 by these changes and by reading numbers first left as "?". How far the photographs support the changes is under "How it was read", step 5.
- **The copies are not all without glosses.** We had said the fifteen carry none, as DECODE does. Three carry a few words, and one an extract with glosses (below).
- **Copies, not originals.** E 379 G is a nineteenth-century working file. The originals (Riksarkivet, Oxenstiernska samlingen, E 577) were not seen.
- **Nineteen runs come from the print alone**: they stand on pages of R5050 that DECODE did not serve.

## Our reading of 14 Dec 2026 against the print
The readings are the ones merged upstream on 14 Dec 2026, before anyone here knew of the book; the frozen file has the same 321 rows. Key, readings and scoring rule were frozen on 22 Dec 2026, 03:39:10 GMT (RFC 3161 stamp): `verification/print_2026-12-22/`, `PLAN_print_test.md`, `MANIFEST.sha256`, `MANIFEST.tsq`, `MANIFEST_digicert.tsr`. The agent that scored had opened no page of the book by then. The agent that found it had: it had looked at pp. 155-156 and matched our number runs with the text layer of the PDF by script, minutes before the stamp. So the stamp does not prove a blind test; the merge of 14 Dec does.

Runs were matched by their numbers and their place, never by the reading. Rerun: `score_print.py`.

| our readings | same word | other ending or spelling | wrong |
|---|---|---|---|
| strict, 157 | 154 (0.981) | 3 | 0 |
| read with a marked slip or gap, 125 | 100 (0.800) | 24 | 1 |
| not read, 39 | | | |

The plan expected at least 0.95 for the strict readings. In the three strict cases that differ (Germani, Spens, Americam; the print has Germaniae, Spensio, Americani) the numbers spell our word. The one wrong reading was *arma* for *forma* (R5068 run 21). Most of the 24 are the envoy's name, Anstruterus with us and Amstruterus in the print, and case endings.

**Key.** In 301 of the 317 printed runs the word has as many letters as there are numbers. There the table gives the printed letter in 2,411 of 2,490 places. The 79 misses are scattered (`key_check.tsv`). The other 16 runs (155 numbers) have a letter too many or too few, so they are misfits and make the true figure a little lower. No value was added or changed: every value in `key.tsv` was ours before the print. Sixteen of the 120 numbers do not occur in the print (16, 18, 25, 36, 43, 54, 72, 76, 78, 85, 96, 97, 103, 109, 115, 117), so they rest on the R5037 table alone.

**Is the print independent?** Not of the table. The unnumbered preface, dated Helsingfors, September 1881, and signed "Utgifvaren", was read on the page image. It thanks Prof. S. F. Hammarstrand for lending his large collection of transcripts of the Swedish government's diplomatic correspondence under Gustavus II Adolphus, and says that he also communicated the key to the cipher in Camerarius's letters to Oxenstierna ("Äfven klaven till den i Camerarii bref till Axel Oxenstjerna begagnade chifferskriften har prof. Hammarstrand meddelat mig"). It does not say where he had the key from. Two things tie the Uppsala file to the edition:
- On R5056 p. 3 the left margin has "expeditio et confoederatio". The numbers beside it spell *conventus*, and the print has the same wrong word, "(expeditio)".
- On R5050 p. 4 a thin line runs under the clear words "exequi priorem illam suam"; the print sets the same words in italics.

So E 379 G is probably Hammarstrand's file, or was used by him. That is an inference; no name is on the sheets and the hands were not compared. The numbers shared in 40 of the 61 words that do not spell, error included, fit it, but they fit slips by Camerarius himself just as well. The test therefore shows that we read the copies and applied the table correctly. It is not separate evidence for the table. That evidence is the sense of the letters.

## Documents
Uppsala University Library, E 379 G. Dates as in the print.

| record | letter | Schybergson | runs | key, copy | key, lost numbers from print | print, copy differs | print, both off | open | share by the key | strict on 14 Dec |
|---|---|---|---|---|---|---|---|---|---|---|
| R5048 | 11/21 February | XIV, 155-158 | 11 | 6 | 2 | 2 | 1 | 0 | 0.727 | 5 |
| R5050 | 5 March n.s. and 4/14 March | XVI-XVII, 162-169 | 27 | 5 | 13 | 0 | 8 | 1 | 0.667 | 4 |
| R5052 | 17/27 March | XIX, 174-178 | 26 | 11 | 5 | 0 | 9 | 1 | 0.615 | 8 |
| R5053 | 18/28 March | XX, 179-183 | 38 | 27 | 2 | 1 | 8 | 0 | 0.763 | 19 |
| R5055 | 4 April n.s. | XXI, 184-186 | 26 | 21 | 2 | 1 | 2 | 0 | 0.885 | 16 |
| R5056 | 1/11 April | XXII, 187-191 | 26 | 13 | 5 | 5 | 3 | 0 | 0.692 | 6 |
| R5057 | 8/18 April | XXIII, 192-196 | 28 | 15 | 8 | 0 | 5 | 0 | 0.821 | 14 |
| R5058 | 10/20 April, and the opening of 15/25 April | XXIV-XXV, 197-203 | 16 | 10 | 2 | 0 | 4 | 0 | 0.750 | 6 |
| R5059 | 15/25 April | XXV, 203-208 | 19 | 14 | 2 | 0 | 3 | 0 | 0.842 | 11 |
| R5060 | 2 May n.s. | XXVI, 209-214 | 26 | 19 | 2 | 1 | 4 | 0 | 0.808 | 14 |
| R5061 | 9 May n.s. | XXVII, 215-217 | 9 | 5 | 2 | 1 | 1 | 0 | 0.778 | 3 |
| R5062 | 6/16 and 18/28 May | XXVIII-XXIX, 218-230 | 36 | 25 | 5 | 3 | 3 | 0 | 0.833 | 21 |
| R5068 | 17/27 June | XXXVI, 251-253 | 35 | 21 | 6 | 2 | 6 | 0 | 0.771 | 18 |
| R5069 | 1/11 July | XXXVII, 254-257 | 13 | 10 | 1 | 0 | 2 | 0 | 0.846 | 9 |
| R5085 | 19/29 August | XLIV, 284-287 | 7 | 5 | 0 | 0 | 2 | 0 | 0.714 | 3 |
| total | seventeen letters |  | 343 | 207 | 57 | 16 | 61 | 2 | 0.770 | 157 |

Our 321 runs of 14 Dec missed three that are on the photographs (R5048 XIV.6 *reges*, R5052 XIX.24 *aula Megapolitana*, R5062 XXIX.12 *libras Anglicas*). With the 19 on the pages not served that makes 343. By the key no letter reaches 0.95: the shares run from 0.615 (R5052) to 0.885 (R5055). A run is one unbroken group of numbers on the copy; some hold two words, and a word split by a line end counts as two runs.

Glosses found on the fifteen copies on 21 Dec 2026 (`verification/print_2026-12-22/glosses.tsv`): the margin of R5056 p. 3 (above); "libras Anglicas" above one run on R5062 p. 6; "generalis conventus?" in the margin of R5069 p. 2, with the question mark, beside numbers that spell *conventus Hagiensis*. R5053 p. 2 also holds an extract from a letter of Prince Radziwiłł with glosses, which goes on in R5054; neither is counted here.

## How the cipher works
Camerarius writes clear Latin and hides two things. Persons and countries get cover names in clear: Gedeon is the King of Sweden, Ulysses the King of Denmark, Severus the Emperor, Sicilia England. Single telling words are spelled in numbers from 1 to 120, one number for one letter.

- Each of 18 consonants (b c d f g h k l m n p q r s t v x z) has four numbers: in order 1-18, backwards 60-43, in order 61-78, backwards 120-103.
- Each of the vowels a e i o u y has eight: 19-24, 30-25, 31-36, 42-37, 79-84, 90-85, 91-96, 102-97.
- There are no numbers for whole words, no nulls and no other signs.

One line, R5060 run 03 (Schybergson p. 209), "nec Ulysses ... tam praeclare coepta":

| number | 15 | 35 | 13 | 60 | 19 | 14 | 47 | 32 | 46 |
|---|---|---|---|---|---|---|---|---|---|
| letter | t | u | r | b | a | s | s | e | t |

*nec Ulysses turbasset tam praeclare coepta*: "and that the King of Denmark had not disturbed what was so excellently begun".

The table (`key.tsv`) is headed "Chiffer för Camerarii brefvexling m. A. Oxenstj. 1623 o.ff." on R5037 f. 1r, in a nineteenth-century Swedish hand. The cover names are on R5040, copied there from a Munich manuscript ("Mannheimska Saml. i Hof-Bibl. i München No 382"), and in brackets in the print. The print's brackets do not always fit the cover name: Andreas, elsewhere the Elector of Brandenburg, is "rex Bohemiae" on pp. 167, 176 and 284; Lentulus, Denmark, is "Angliae" in the letters of 18/28 March and 8/18 April; Menelaus, England, is "Daniae" on pp. 200 and 211; Alcimus, Spain, is "Angliae" on p. 229; Sicambria, Silesia, is "Livonia" on p. 176. The translations follow the cover name and say so in place.

## What was happening
Everything here is from the letters themselves; pages are Schybergson's.

Camerarius served Frederick of Bohemia, the exiled Elector Palatine, at The Hague, and wrote weekly to the Swedish chancellor. In early 1625 England, the Dutch States, Sweden, Denmark and Brandenburg were trying to agree on one Protestant alliance and a war in Germany, to be settled at a congress at The Hague set for 20/30 April (pp. 155-163). Two kings wanted to lead it.

- **Denmark underbids Sweden.** Christian IV offered 4,000 foot and 1,000 horse if England paid for 6,000 foot, as many horse and the rest of the war equipment; the German princes were to bring the army to 20,000 foot and 5,000 horse (pp. 164-165). London accepted. Camerarius kept working for a separate Swedish army that would march into Silesia. He suspected that the King of Denmark had armed for fear of losing the bishoprics won for his son (p. 210).
- **Bethlen Gabor's price.** The Prince of Transylvania would fight again if he was taken into the alliance, no peace was made behind his back, 12,000 foot and 4,000 horse came to Silesia or Bohemia, others also attacked the Emperor, and he got money (p. 175).
- **Leaks.** A councillor, Dr Husanus, was said to have told the Emperor that Gustavus Adolphus had asked for a Baltic port (pp. 176-177). The secret talks of Brandenburg's envoy with the King of France were betrayed by the Frenchman Marescot for Bavarian money (p. 190). A letter from Prince Radziwiłł to Frederick was burnt after reading, at his own wish (p. 194).
- **Deaths and Breda.** James I and Prince Maurice died within weeks of each other (pp. 192, 207), and the congress stalled. Breda was besieged throughout. Its fall was expected in May (p. 230), and in July the Spaniards had razed their siege works and left (p. 256).
- **Money and ships.** England sent the King of Denmark £46,000 and promised £30,000 a month (p. 228). The English fleet was thought to be bound "probably for America" (p. 220), under a commission in the name of Frederick and his wife (p. 229).
- **Mansfeld's camp.** Camerarius visited it at the end of June and had never seen "so bitter a spectacle" (p. 254).

## How it was read
1. 14 Dec 2026: DECODE metadata and images; the R5037 table transcribed, frozen and tested on 32 glossed runs of other copies (200 of 229 letters, 0.873; 1,000 shuffled keys at most 0.314; pass mark 0.85). The test is a consistency check: 26 of the 32 runs come from the compiler's own worksheet R5039, which was not in the frozen plan. R5043 and R5049 agree in 54 of 56 letters. 321 runs decoded and read in context (157 strict).
2. 21 Dec 2026: the readings merged on 14 Dec, the key and the scoring rule frozen and stamped (22 Dec, 03:39 GMT) before the scoring agent opened the print; see above for what the agent that found the book had seen.
3. The seventeen letters transcribed from the page images of the edition: every page viewed, the PDF's text layer used only as a first draft. Runs aligned with ours by number sequence and place.
4. The 136 runs where our numbers and the print differed, and 30 controls, were read again on the photographs by a second agent that had seen neither our numbers nor the print (`reading_blind.tsv`). All 210 control numbers came out right. Runs in which our numbers agreed with the print were not read again apart from the controls, so an error that agrees with the print would not have been noticed.
5. Numbers settled in this order: ours where it agrees with the print; else the second agent's definite number; else our definite number; else "?". So ours was kept against the second agent in six places: R5052 run 10 no. 2 and run 18 no. 6, R5056 run 20 no. 3 and run 24 no. 1, R5062 run 6 no. 8 and run 24 no. 5. Seven runs were settled by the agent that had read the print, looking at the image (R5056 runs 15, 17, 20 and 26, R5058 run 7, R5060 run 10, R5062 run 24); about eight of the changes are in them. A number lost on the photograph is taken from the print and named in `runs.tsv`. Where the copy has another number than the print, the copy's stands, even when only the print's spells the word.
   - **All corrections came after the print was opened.** In runs whose length did not change, 50 definite numbers were changed. In runs aligned anew there are five more, with one number added (R5057 run 23) and one dropped (R5058 run 7).
   - An independent check looked at these places on the photographs, and so did we a second time. Of the 50, the shape supports 32; one of them had been settled wrongly (R5052 run 19, fifth number: 95, not 97) and is corrected. In 18 the shape does not decide. The value kept there is the second agent's (in R5062 run 24 ours, after the print was read); it is also the print's in 16 of the 18.
   - Undecided numbers, those 18 and 25 others, carry "~" in `transcription_R*.txt`; `runs.tsv` gives the alternatives. They stand in 26 runs. Six of these are among the 207 runs the key spells on the copy's own numbers (R5052 run 18, R5056 run 14, R5059 run 1, R5060 run 6, R5062 run 6, R5068 run 11).
6. The key applied to the numbers used (`decryption_R*.txt`, unedited). The word is the one the numbers spell. Where they do not spell it, it is the printed one, marked ° in `reading_R*.md`. Words that need missing numbers from the print are marked ⁺. Where joined groups make one entry, the entry takes the weaker mark.
7. A second agent recounted the runs from the files with its own script, checked 40 random runs on the page images (no error) and compared the whole translation with the Latin; its corrections are in.
8. The clear Latin is the edition's. The translation (`translation_R*.md`) is by an AI agent and has not been checked by a Latinist.

Recount: `python3 replay.py`; `python3 docs/_replay.py camerarius1625` (every difference from the key output marked). The sentence score of `docs/_check_reading.py` is low because its Latin word list lacks the cover names and many ordinary forms (*exspectamus*, *profecturus*, *Gen:tas*); the text is an edited Latin edition.

## Where the printed decipherment is loose
The numbers, ours and the print's, do not spell the word given in 1881 in these places. We follow the numbers where they spell a word.
- p. 188 "expeditio": the numbers spell *conventus*.
- p. 165 "viginti millia peditum": the numbers have no *millia*. "foedus fieri": they spell *foedus enere*, nearer *inire* (open).
- p. 175 "Polacas": they spell *pokolos*, perhaps *Polacos* with k and l exchanged (open).
- p. 204 "Spensio": *Spens*. p. 206 "Germaniae": *Germani*. p. 220 "Americani": *Americam*. p. 187 "Bellinius": *Belinius*.
- pp. 176-177 "Husanum?": the numbers spell *husanum*; the editor's question mark concerns the man, whom we have not identified either.
- p. 188 "10" in *Spensius* and p. 184 "14" in *rex* are misprints or slips of the edition: the copy has 11 (p) and 44 (x).

The full list is `verification/print_2026-12-22/print_vs_key.tsv`.

## Who read this before
- **M. G. Schybergson, 1881**: letters, numbers and decipherment in print. The headings cite the originals ("R. A. Litt. Ill. Virorum", "R. A. coll. Ox."); the preface says he used the transcripts of **Prof. S. F. Hammarstrand**, who also gave him the key. The credit for the first known modern reading is theirs. Open PDF: http://hdl.handle.net/10138/16923.
- The compiler of E 379 G (not named; perhaps Hammarstrand, see above) made the table on R5037 and glossed the runs in most of the copies.
- Oxenstierna's chancery presumably read the originals in 1625; whether they carry decipherments is not known.
- DECODE holds images and metadata (R5037-R5136). Catalogue 332 (Daniel Bourdeau, 22 Sept 2026) listed the volume.
- F. H. Schubert, *Ludwig Camerarius 1573-1651* (1955), was not seen.
- targets/camerarius1630 (Camerarius to Gustavus Adolphus) uses another system.

## A letter of October 1626 in the same table (issue #6012, 1 January 2027; note only, no value or count changed)

Camerarius to the Swedish chancellor, 1 October 1626 (*Kal. Octobris stilo loci*). Copy: BNE Mss/2358, ff. 164r-165v (the numbers are on f. 164v). Printed with the meaning of most numbers in *Ludovici Camerarii ... Epistolae nuper post pugnam maritimam in Suedica navi captae* (1627), p. 10 ([BSB bsb11298520, image 18](https://www.digitale-sammlungen.de/en/view/bsb11298520?page=18)). Found by Carlos Ortega (coforfe) with Claude. It settles the lead held in `research/hunt_2026-12-22/inventories/held.json`.

- The three glossed runs agree with `key.tsv`: *consilirio* (the numbers leave out the *a* of *Consiliario*), *estin*, *aula*.
- The fourth run has no meaning printed over it: 16 81 48 75 32 70 1 41 73 5 88 62 93 = *virtenbergici*, so "qui est in aula Virtenbergici" (who is at the Württemberg court). With it 16 = *v*, a number that the edition of 1881 does not use, has one witness, from the word and not from a gloss.
- The review read page 10 of the print on the library's image and decoded all 32 numbers. The Madrid copy was not opened in the review; the contributor saw 30 numbers in it, with 20 for 10 and 18 for 13.

## Transcription doubts
- 85 numbers lost (page edges, gutters, blots) or not legible (R5056 p. 3, R5058 p. 5, R5062 p. 6, R5068 p. 1 are out of focus) - read: ?; checked: image (two readers), decode, print; the number used is the print's, named run by run in `runs.tsv`.
- 25 places in legible numbers where the photograph seems to show another number than the print - read: the copy's number; checked: image, decode, print; e.g. R5055 run 12, third number 44, print 14 (*rex*: copy right); R5053 run 28, third number 57, print 77 (*Saxonia*: print right). Some stand on blurred pages and may still be misreadings (marked "~"); all are in the note column of `runs.tsv`.
- 43 numbers marked "~" (26 runs, eleven of them on the blurred pages R5056 pp. 2-3 and R5068 p. 1) - read: the value in the transcription; checked: image (two readers and an independent check), decode, print; the alternatives are in the note column of `runs.tsv`.
- 62,112 (R5056 run 24, print 68,113) - read: 62,112; checked: image, decode (*becmo*, print *bello*), print; 112 and 113 cannot be told apart on the photograph.
- 9 (end of R5056 runs 20 and 26) - read: 9; checked: image, decode (*spensm*, perhaps *Spensium*), print (does not have it).
- blotted-out number (R5068 run 12, after the 10) - read: not counted; checked: image, decode (*hagensem* without it), print (has none).
- 9 or 59 (R5061 run 9, first number, at the page edge; print 59) - read: 9, doubtful; checked: image, decode, print; two looks at the image: a heavy bar stands at the page edge before the 9, so a digit stood there, most likely a 5, and a 7 cannot be excluded; with 59 the key would spell *conventus*. The word is counted as a hole.
- 31 (R5052 run 22, fourth number; 21 possible) - read: 31; checked: image, decode (*husanum*), print (31).

## Remaining gaps
- 77 words the key does not give; they are known from the print (marked °). In 16 the print's number is right, in 61 it does not spell the word either. Whether Camerarius, a copyist or the printer slipped is shown only by the originals, Riksarkivet, Oxenstiernska samlingen, E 577 - blocker: needs-physical-access; the originals.
- 85 numbers lost at page edges and in gutters or out of focus, and 43 doubtful ones; 57 words rest on the print for missing numbers (13 of them on pages DECODE did not serve) - blocker: needs-physical-access; the Uppsala sheets or new photographs of them.
- R5052 run 13: *Polacos*, *Polonos* or *Polacas*; the Poles are meant. Copy and print have the same numbers - blocker: needs-physical-access; the original.
- R5050, XVII.18, second word: *inire* (nearer the numbers) or *fieri* (print). DECODE did not serve that page of the copy - blocker: needs-physical-access; the original.
- The origin of Hammarstrand's key, and whether E 379 G is his file - blocker: needs-physical-access; his papers or a dated specimen of his hand.

## Escalation
- [x] siblings: the glossed copies of E 379 G (R5041-R5136) carry the same table. Schybergson prints more letters of 1624-1626, so they can be checked in the same way. On R5054 the table gives 78 of 88 letters of eleven glossed pieces (numbers in `glosses.tsv`, some lost in the gutter).
- [x] clear-pages: glosses on the fifteen copies listed above; the clear Latin is given from the edition.
- [x] known-keys: R5037.
- [x] print: Schybergson 1881. His preface also says that Moser printed letters of Oxenstierna to Camerarius; that print was not looked up.
- [n/a] key-rebuild: the table is complete, 120 of 120 numbers; no value to add.
- [x] retry: every run that differed from the print was read again on the photographs.
- Originals: Riksarkivet E 577, not seen.

## Sources and credits
- M. G. Schybergson, *Sveriges och Hollands diplomatiska förbindelser 1621-1630, belysta genom aktstycken ur svenska riksarkivet* (Bidrag till kännedom af Finlands natur och folk 36, Helsingfors 1881).
- Images and metadata: DECODE (de-crypt.org), records 5037-5136, Uppsala University Library E 379 G. No image is included here, and none of the printed pages.
- Riksarkivet, database "Axel Oxenstiernas skrifter och brev" (originals and dates).
- Work: Andrew Beling (ajbeling), with AI agents: 14 Dec 2026 (three transcribing agents and the reading session), 21 Dec 2026 (one agent for the print, reading and translation, one for the second look at the photographs). No person has checked the transcriptions, the readings or the translation.
