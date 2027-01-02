# Bertram Philip Sigismund Albrecht graaf van Gronsveld, Dutch envoy at Berlin, October 1747 to July 1748: nineteen letters in a reconstructed three-series numerical code

Status: already solved (the offices of the time deciphered the letters, and their sheets survive; the key itself is lost and was rebuilt here from the six letters of 1747).

**The letters of 1748 (added 2 January 2027).** Eleven letters and two names in clear letters, of January to July 1748, use the same code: 5,959 numbers. They lie in two places: the Fagel papers, 1.10.29 [inv. 3994](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/3994), and the secret letters of the States General, 1.01.02 [inv. 6687](https://www.nationaalarchief.nl/onderzoeken/archief/1.01.02/invnr/6687). The key made from the letters of 1747, unchanged, gives 2,007 of their 2,311 cipher words (86.8%). All eleven letters had been deciphered by the office at the time; the settled copy of the numbers and what the key gives for it were time-stamped before we opened the office's sheet. The stamps prove those two files and their date; they do not prove the division into words, nor that a sheet was still closed. See "The letters of 1748" below.

**The letters of Gebler (added 2 January 2027).** Thirty-five letters of Gebler, the secretary of the legation at Berlin, of September 1748 to December 1749, use the same code. They stand in the sub-folder [gebler1748](gebler1748/NOTES.md), with 101 further values.

What follows first is the work on the six letters of 1747.

**Result.** Count van Gronsveld-Diepenbroick-Impel served as Envoy Extraordinary of the Dutch Republic to Frederick II of Prussia at Berlin during the closing year of the War of the Austrian Succession. Nationaal Archief, The Hague, 1.10.29 (Fagel papers), [inv. 3940](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/3940) holds six enciphered dispatches and postscripts from Berlin to Griffier Hendrik Fagel between 28 October and 28 December 1747 (19 enciphered pages, 4,301 code groups), together with contemporary clear copies made in Fagel's office. Because the original 1747 key sheet does not accompany the folder, we reconstructed the 464 key values used by these six letters (`key.tsv`), ran an initial blind split-key test before opening four held-out clear copies, later re-audited all 19 cipher pages at 3600-px IIIF resolution — including a full blind second copy of the numbers alone across all 15 remaining pages without the key or clear text (`work/blind_second_copy_3600px.txt`), scripted token-by-token comparison against the files, and scan verification of every difference (`work/readers.tsv`) — and verified every reading mechanically (`decode.py --check`, `count.py --check`, and `replay.py`).

| document | scans (cipher) | code groups | words from key | what it says |
|---|---|---:|---:|---|
| Berlin, 28 Oct 1747 (P.S.) | 11R, 12L, 14R, 15L | 672 | 245 of 249 (0.984) | Dismissed Prussian cuirassier captain van der Dollen (a nephew of Field Marshal Schwerin) and officer van Pletz offer to serve the Republic and reveal Prussian cavalry methods |
| Berlin, 12 Dec 1747 | 17R, 18L, 20R | 548 | 216 of 224 (0.964) | Palatine and Bavarian efforts to obstruct Russian auxiliary troops in the Empire; Saxony's warning against hindering the Empress; Frederick's cooler displeasure; Count Podewils ill with kidney-stone colic after harsh words over the *Uitlegger* affair |
| Berlin, 19 Dec 1747 (P.S.) | 21R, 22L | 569 | 237 of 247 (0.960) | Headed with a clear warning to have only a trusted person decipher it; reports Frederick's guarded reception, the pro-French party pushing him back to war, and begs for urgent Anglo-Dutch action |
| Berlin, 23 Dec 1747 | 25R, 26L | 455 | 154 of 160 (0.963) | Field Marshal Schwerin summoned to Berlin and dining with Frederick; Frederick's gloomy mood; Andrié secretly advising Britain and the Republic not to lose heart |
| Berlin, 26 Dec 1747 | 28R, 29L, 31R | 740 | 314 of 323 (0.972) | Prussia plans to strike Vienna while the French army takes Maastricht (whose plans were sent from Berlin to France); urges recruiting dismissed Prussian officers and Count Seckendorff; whispered warning from a Prussian general that Marshal Saxe will take Zeeland unless defended with flatboats and galleys |
| Berlin, 28 Dec 1747 | 41R-43R | 1317 | 542 of 557 (0.973) | Detailed Prussian three-army war plan (Berlin 30 battalions, Prussia 20-25k, Neisse 40k); Olmütz, Brünn, and Vienna using Schmettau's 1741 map; Keith's map of Finland's frontier; Walrave's plan of Maastricht; Chanclos and Aylva; Keyserling, Golowkin, and Bernes on Russian and Austrian counter-moves |
| **all six** | **19 pages** | **4301** | **1708 of 1760 (0.970)** | |

Every word containing a clerk slip, omitted letter, omitted caret, extraneous caret, wrong whole-word number, or unvalued code (`slips.tsv`) is bracketed in `*_reading.md` and counted strictly as a hole in `count.py`. On `docs/_replay.py`, all six dispatches reproduce with zero silent departures and zero dropped words.

## The letters of 1748

| letter | scans with cipher | signs (with a value) | words read, 1747 key alone | with other 1748 letters | what it says |
|---|---|---:|---:|---:|---|
| 2 January, No. 1 | 3994: 2R to 5R | 1327 (1294) | 402 of 447 (89.9%) | 417 | French and Prussian plans for the spring: Maastricht first, then Stevensweert; Gronsveld would speak with the King in the name of all the allies |
| 9 January | 3994: 9R | 88 (83) | 29 of 38 (76.3%) | 30 | General Walrave is sent to Stettin to see to the harbour and the fort at the mouth of the Oder |
| 13 January | 3994: 12R, 13L, 15R | 424 (413) | 156 of 171 (91.2%) | 160 | The King's health slackens the preparations; ships for trade are being built |
| 19 January, No. 4 | 3994: 17R to 19R | 886 (852) | 334 of 382 (87.4%) | 353 | Two reasons why sending a British plenipotentiary could succeed; a certain La Cueva, who calls himself a nephew of Maupertuis, looks like a French emissary |
| 29 January, No. 6 | 6687: 272R | 7 (7) | 2 of 2 | 2 | One name in a clear French letter: la Cueva (see 19 January) |
| 10 February | 6687: 265R | 170 (162) | 54 of 62 (87.1%) | 55 | The King has sent Grumbkow to Weimar and Gotha to get the troops the late Duke of Weimar left |
| 2 March | 6687: 259R, 260L | 532 (516) | 153 of 177 (86.4%) | 161 | A Dutch soldier, Hermannus Wesendonck, carried off by a Prussian captain in the land of Cleves and sent to Glatz; his wife comes to Gronsveld |
| 16 April | 3994: 34R to 36L | 453 (429) | 194 of 225 (86.2%) | 206 | The military show is a comedy; only Prussian ships can sail for Spain and France, and passports for them are sold |
| 23 April | 6687: 276L, 276R, 277L | 518 (497) | 187 of 215 (87.0%) | 196 | The Sea Powers should act on Prussia only together with Russia |
| 25 June | 6687: 282L, 284R | 236 (231) | 85 of 95 (89.5%) | 87 | The regiments at Berlin must make their field equipage ready and call back the men on leave |
| 29 June | 6687: 285R, 286L, 288R | 524 (500) | 161 of 201 (80.1%) | 173 | Three Hungarian officers in Prussian pay; where Prussia might strike |
| undated, to an unnamed recipient (for the Stadtholder) | 3994: 37R to 39L | 788 (750) | 249 of 295 (84.4%) | 256 | Talks with Mardefeld on Ammon, on Waldeck's march and on the three points of his instruction |
| 7 July | 3994: 75R | 6 (6) | 1 of 1 | 1 | One name in a clear French letter: Andrié |
| **together** | | **5959 (5740)** | **2007 of 2311 (86.8%)** | **2097 (90.7%)** | |

`count.py` makes the first count; `count_second.py` makes the second, which also uses values found in *other* letters of 1748 (`new_values_1748.tsv`). A value from a letter's own office sheet is never counted for that letter. The second figure is given beside the first and decides nothing. Three places are barred by hand because the value goes against the office's sheet: `^465` on 2 March (260L.03), `^543` in the undated letter, and the last `^240` of 23 April.

**What the test was.** The key of 1747, the scoring program and the rules were fixed and time-stamped at 11:50:49 GMT on 2 January 2027 (`test1748/frozen/MANIFEST.sha256`, `.tsr`), and again at 12:55:50 GMT for the letters in inv. 6687 (`MANIFEST2.sha256`). Then, letter by letter: two readers copied the numbers without a key or a clear text; the differences were settled on the image, without the key; the copy and the output of the key were hashed and stamped (`test1748/frozen/settled/SEAL_*`); only then was the office's sheet opened, and the output was scored against it once.

| letter | stamped (GMT) | fit with the office's sheet | best of 500 shuffled keys |
|---|---|---:|---:|
| 13 January | 12:12:28 | 0.856 | 0.424 |
| 19 January | 12:19:04 | 0.851 | 0.513 |
| undated | 12:21:52 | 0.806 | 0.378 |
| 16 April | 12:24:01 | 0.670 | 0.417 |
| 2 January | 12:28:39 | 0.840 | 0.365 |
| 9 January | 12:28:40 | 0.663 | 0.115 |
| 23 April | 13:06:20 | 0.682 whole sheet, 0.810 cipher part | 0.366, 0.414 |
| 25 June | 13:06:20 | 0.575 whole sheet, 0.769 cipher part | 0.343, 0.279 |
| 29 June | 13:06:21 | 0.693 whole sheet, 0.747 cipher part | 0.375, 0.351 |
| 10 February | 13:33:36 | 0.540 whole sheet, 0.629 cipher part | 0.215, 0.236 |
| 2 March | 13:33:36 | 0.771 whole sheet, 0.791 cipher part | 0.240, 0.230 |

The fit is the cosine of four-letter groups. It is lower for the letters in inv. 6687 and for 16 April because the office's sheet there holds the whole letter, its clear passages too. Against the cipher part only, 16 April gives 0.763 (shuffled keys at most 0.397); that figure was made afterwards, to explain the 0.670.

**What had been seen before.** Small views of scans 1 to 11 of inv. 3994, with lines of the office's sheets for 2 and 9 January, had been looked at before the first stamp. Lines of the sheets of 23 April and 25 June could partly be made out in small views before the second stamp. These four letters are therefore no clean test; the other seven are: 13 and 19 January, 10 February, 2 March, 16 April, 29 June and the undated letter. The letters of 10 February and 2 March were found last; of their sheets only the headings had been seen. `test1748/SEEN.md` gives the order of everything.

**Word division** follows a rule written down before the letters after 13 January were read (`test1748/frozen/divide/RULE.md`). A second reader divided all eleven letters by it from the output of the key alone; their division is the one counted.

**Every counted word against the office's sheets.** Of the words the key gave, 31 were taken back because the office has another word there or none (for example *bevestigen*, where the office has *bezigtigen*). Of the 2,007 words still counted, 2,004 are in the eleven letters and three are the two names (*la Cueva* is two words). Of the 2,004, the office confirms 1,994, apart from spelling and endings; 10 say the same thing in other words (*Sijne Koninglijke Majesteit* for *den Koning van Pruissen* and for *het Hof van Pruissen*, *leveren* for *geeven*, *elk andere* for *malkanderen*). One word still counted goes beyond the written rule for spelling, *pruijssis* for *Pruissisch* on 2 March; without it the count is 2,006. Eight words of 16 April had been filled in from the other letters of 1748 before its sheet was found; all eight are right. For the two names, the office wrote "La Cueva" above the numbers of 29 January; for Andrié there is no sheet.

**Files of the test.** The rule file of the second stamp, `freeze2/RULES.md` (SHA-256 8d017e9fcee2f69b5f43f3c65f9bf81778fad4e1c44061f00144256c1c61a6ab in `MANIFEST2.sha256`), is left out; its SHA-256 stands here, and its rules are these. Two blind copies, settled on the image without the key; then the 1747 key unchanged, scored once against 500 shuffled keys, passed when it is above every one; values from the letters in inv. 3994 only as a second figure. `test1748/rules_gronsveld1753/` holds the two rule files of the sealed tests in `gronsvelt1754/gronsveld1753` (submitted as `gronsveld1753`), Gronsveld's letters of 1753 to 1756; they are not used here and are kept with this test because they belong to the same series of tests.

**New values.** The office's sheets and the numbers left open give 144 numbers a value the key of 1747 lacks or has wrong (`new_values_1748.tsv`). They are kept out of `key.tsv`. Of these, 30 stand in two letters or more and mean the same each time. The 93 that belong to the alphabetical list stand in its order in 96.3% of the pairs with the words of 1747 (1000 shuffles: at most 74.9%; `order_1748.py`). Out of place are ^75, ^278, ^313, ^671, ^731 and ^732.

- `^191`: `key.tsv` has *van den*. In 1748 it stands six times, in each place the office has *des* or the sentence takes it, and it lies between `^190` *der* and `^192` *des*. The value of 1747 looks wrong. `key.tsv` was left as it was sealed, so these words are not counted.
- `^408`: `key.tsv` has *is*; on 29 June the office has *kan*, which suits its place in the alphabet better.
- `^778`: `key.tsv` has *geenen*; on 2 March the office has *maenden*, next to `^777` *Maent*.
- `^543` is *Prins* on 10 February. It fits the undated letter too (39L.02: the King "een Prins van ongemeen doorzigt zijnde", a prince of uncommon insight), where the office wrote only "de Koning van Pruissen van ongemeen doorzigt zijnde". There *een* stays uncounted, because the office does not have it.
- A plain number and the same number with a roof are two different codes: `239` *Gotha*, `^239` *eenig*; `201` *Hanover*, `^201` *denzelven*; `465` *den Capitein*, `^465` *min*.
- `^481`: *mijne*, but *mij* in three places.
- `179` is *t*: open in 1747, it stands for *t* in the undated letter too.
- A long flat bar over a number (`¯146` *Jaren*, `¯147` *Jaren*, `¯166` *drie*) is a mark of its own, not the roof.

**Where the letter and the office's sheet differ.** On 29 June the letter has *swanger* (pregnant) spelled out, the King's mind being "pregnant" with a design; the office wrote *zwaer* (heavy). On 2 March the numbers give *U Wel Edele Gestrenge* (`^693`) where the office has *van*, and *aldaar* (`^55`) where it has *alwaer*; after "den brief in" the writer seems to have left a word out. On 25 June the office put *(groot)* in round brackets; no number answers to it. On 19 January the numbers give `606` for Spain in *Spagnard*, on 16 April `656` for *Spagne*; both are as written on the image.

**Folder order.** In inv. 3994 the scans are not always in reading order, and the sheet that belongs to a letter can lie before it: 16R and 17L belong to the letter that begins on 17R. The office's sheet for 16 April is not in inv. 3994 but in the States General's papers (6687, 273R to 274R), received on 26 April 1748; the secret resolution of that day names the letter (1.01.02 inv. 4392, scan 166, read there only in the archive's machine text). All other pages of inv. 3994 were read line by line by two readers: no other cipher.

## How the cipher works

The 1747 Berlin cipher is a numerical homophonic nomenclator in three distinct series (distinct from the later 1754 States General key of `gronsvelt1754`). `key.tsv` records only the 464 code values attested across these six letters; the full size of the original 1747 key sheet is not known because the key sheet itself does not survive in `inv. 3940`.

| series | notation | entries in `key.tsv` | structure |
|---|---|---:|---|
| 1. Letter/digraph alphabet | plain `1`-`200` (dot-separated) | 130 | Static homophonic substitution covering `a`-`z` plus digraphs `en` (`22, 33, 66, 95, 132, 150`) and `ij` (`6, 50`), including `164` (`w` on 31R.01). No table switches occur across the six dispatches. |
| 2. Alphabetical word/syllable list | caret `^2`-`^733` (plus `_262`) | 278 | One-part alphabetical 18th-century Dutch list (`^2 aan` to `^733 ze`), using period spelling (`C` for `Coning / Coninglijke`, `S` for `Saak / Sal / Seer / Senden / Sijn / Soo / Soude`, and verb stems for `ge-` participles such as `^369 gehoort` under `H`, `^494 genomen` under `N`, and `^584 gezonden` under `S`). Includes `^52` (`allen`, completing *uitvallen* on 42R.19 right after `^50`/`^51 alle`), `^400` (`Konde`, 22L.17, marked doubtful against `^410`), and `^458` (`men`, 17R.09 right after `^455 men`). `_262` (`even`, on 43L.14) carries an underline instead of a caret and sits in its exact alphabetical slot between `^249 en` and `^268 Furst van`. Pairwise alphabetical concordance is 0.9903 (38,128 of 38,503 pairs; shuffled null mean 0.5006, z = +24.44, p < 0.002). Many entries double as syllables inside spelled words (`^52 allen`, `^244 eer`, `^388 in`, `^520 om`, `^622 te`). |
| 2b. Numerals, extra word, and Imperial/German entities | caret `^735`, `^737`-`^773`, `^778`, `^791`-`^978` | 36 | `^735 Zee-Mogentheden`, caret numerals `^737 een` through `^773 duisend` (`^742 vier`), one post-numeral word (`^778 geenen`, verified on 21R.15), and Imperial, Austrian, and German courts, estates, armies, and cities (`^791 Duitschland`, `^792 het Duitsche Rijk`, `^798`/`^799 de Keizerinne`, `^809 Keizerlijke Hof`, `^819 den Keizerlijken Extraordinaris Envoyé`, `^832 Keijzerlijke Troupes`, `^841 het Rijk van Oostenrijk`, `^855 Weenen`, `^870 Stenden van het Rijk`, `^872 Keurvorsten van het Rijk`, `^919 Keurvorst van Beijeren`, `^925 Beijeren`, `^930 Koning van Polen Keurvorst van Saxen`, `^934 Saxen`, `^941 Koning van Pruijssen`, `^942 Sijne Koninglijke Majesteit`, `^952 Pruijsse Troupes`, `^954 Pruissische Cavallerije`, `^958 Pruijssen`, `^961 Berlin`, `^978 Het Paltsische Hof`). |
| 3. Unmarked 3-digit non-German entities | plain `367`-`938` (no caret) | 20 | Political and military entities outside the German Empire—Dutch Republic, France, Great Britain, Sweden/Finland, and Russia—written with **no caret** (`367 de Maze`, `374 de Vereenigde Nederlanden`, `377 Staat`, `498 Holland`, `499 Zeeland`, `528 Maestrigt`, `563/564 Vrankrijk`, `566 den Koning van Vrankrijk`, `600 Minister van Vrankrijk`, `613 Frans Leger`, `742 Groot Brittannien`, `743 Engeland`, `856 Zweeden`, `892 Finland`, `917 Rusland`, `926 Minister van Rusland`, `932 Troupes`, `933 Russe Troupes`, `938 St. Petersburg`). Because these carry no caret, they never collide with `^374 ik`, `^377 ik hebbe`, `^498 niet`, `^499 nodig`, or `^742 vier`. |

Where Series 2 ends: the one-part Dutch alphabetical word list runs from `^2` (`aan`) through `^733` (`ze`). `^735` (`Zee-Mogentheden`) and the numeral block `^737`-`^773` follow immediately, then `^778` (`geenen`, verified at 4x zoom on 21R.15) sits between the numerals and the Imperial/German political list (`^791`-`^978`). On 17R.12, `^799` stands for `de Keizerinne` (confirmed by the contemporary office clear copy on scan 0018R), immediately adjacent to `^798` (`de Keizerinne` on 43L.10) inside the Imperial block.

Worked line, 28 December 1747, scan 43 left, line 9 (`1747dec28_transcription.txt`):

    ^675. 14. 45. 52.,  ^179. ^146.  ^247. 16. 17. 11. 48. 40. 45. 71. 74. ^183. ^441.  [16. on next line]
    voor  z   i   e     dat   bij de eerst e   h   o   s   t   i   l   e   de    marsch [e]

    ... voorzie, dat bij de eerste hostile demarsche ...

## Where the cipher differs from the contemporary clear copies

The mechanical decode recovers damaged text and exposes small encipherment slips smoothed over by Fagel's clerk:

- **28 December 1747 (scan 43L, line 9):** the cipher spells out `eerste hostile demarsche` ("first hostile move"). On the office clear copy (scan 40 right, line 13) a physical paper tear and hole destroys the text between `bij de eerst[...]` and `[...] de[m]arsche` (and damages `tegen` and `niet` in the lines below), so the cipher restores the lost word `hostile`.
- **28 December 1747 (scan 43L, line 14):** Gronsveld wrote underlined `_262` (`even`, followed by `^707 wel` = *even wel*, "nevertheless"). On scan 40 right, line 18, the 1747 clerk first decoded `262` as *Brunswyk* (the Series 3 value of unmarked `262`), struck *Brunswyk* out, and wrote `eeven` interlinearly above it.
- **23 December 1747 (scan 26L, line 4):** Gronsveld wrote `^32` (*aangewend*) where `^321` (*heeft*) was meant; on the clear copy (scan 26 right) the 1747 clerk noted `^32` above *heeft*.
- **28 October 1747 (scan 11R, line 4 and line 10):** on line 4 Gronsveld wrote `^288 ^431 ^588` (`geweest maar zijn`, omitting `is` and `Ed:` of the clear copy `geweest is, maer zijn Ed:`); on line 10 he wrote `^430` (*maar*) inside *veldmarschalk*, which the office clerk silently wrote as *Veldmarschalk*.

## Held-out cross-dispatch validation and controls

**Important note on blind vs. post-audit files:** In the initial submission (commit `47fa881`), a training key (`key_train.tsv`: 127 letter codes and 190 caret codes, 317 entries) was frozen from 28 October Sheet 1, 23 December, and 26 December before opening the clear copies of 28 October Sheet 2, 12 December, 19 December, and 28 December (2,774 tokens). After the maintainer reviews of scans 17R, 0042, 0043, and 25R and the 3600-px blind second-copy audit across all 15 remaining pages, `key_train.tsv` was revised accordingly (304 entries: 125 letter codes and 179 caret codes), alongside re-audited held-out transcriptions (2,773 tokens). **Accordingly, the current `control.py` / `control_results.txt` output reflects the post-audit revised `key_train.tsv` and re-audited transcriptions after clear copies had been seen, and is not a pre-inspection blind test.** Both sets of figures (current post-audit files and earlier pre-audit frozen files from commit `47fa881`) are reported side by side below (500 random permutations per test, seed `20261229`):

**Current post-audit revised files (`control_results.txt`, 304-entry revised `key_train.tsv`, 2,773 re-audited held-out tokens):**

| held-out text | tokens | real 4-gram cos | shuffled letter null (mean / max / z) | shuffled caret null (mean / max / z) | joint null (mean / max / z) |
|---|---:|---:|---|---|---|
| 28 Oct Sheet 2 | 339 | 0.4181 | 0.1705 / 0.2111 / +24.27 | 0.2013 / 0.2983 / +6.73 | 0.0869 / 0.1933 / +11.19 |
| 12 Dec 1747 | 548 | 0.6777 | 0.2958 / 0.3374 / +32.43 | 0.3857 / 0.4650 / +10.30 | 0.1646 / 0.2664 / +15.87 |
| 19 Dec 1747 | 569 | 0.7123 | 0.3837 / 0.4378 / +25.49 | 0.4436 / 0.5391 / +8.20 | 0.2388 / 0.3689 / +11.75 |
| 28 Dec 1747 | 1317 | 0.6832 | 0.3474 / 0.3895 / +28.03 | 0.4002 / 0.4875 / +9.01 | 0.2524 / 0.3512 / +13.31 |

**Earlier pre-audit frozen blind run (commit `47fa881`, 317-entry `key_train.tsv` frozen before opening the four held-out clear copies, 2,774 pre-audit held-out tokens):**

| held-out text | tokens | real 4-gram cos | shuffled letter null (mean / max / z) | shuffled caret null (mean / max / z) | joint null (mean / max / z) |
|---|---:|---:|---|---|---|
| 28 Oct Sheet 2 | 340 | 0.4113 | 0.1796 / 0.2128 / +25.39 | 0.1940 / 0.3025 / +6.83 | 0.0910 / 0.1993 / +10.21 |
| 12 Dec 1747 | 548 | 0.6669 | 0.3069 / 0.3614 / +31.90 | 0.3694 / 0.4530 / +9.81 | 0.1747 / 0.2686 / +14.64 |
| 19 Dec 1747 | 569 | 0.7094 | 0.3843 / 0.4521 / +24.07 | 0.4319 / 0.5321 / +8.30 | 0.2338 / 0.3641 / +11.69 |
| 28 Dec 1747 | 1317 | 0.6680 | 0.3543 / 0.3945 / +27.42 | 0.4022 / 0.4807 / +8.37 | 0.2674 / 0.3538 / +11.88 |

All twelve held-out permutation tests in both runs yield `p < 0.0020` (0 of 500 random permutations reach the real score). The separate one-part alphabetical concordance test on all 278 word-list entries (`^2`-`^733`, including `_262 = even`) in the current `key.tsv` gives 0.9903 versus 0.5006 +/- 0.0200 (`z = +24.44`, `p < 0.0020`; pre-audit 284-entry `key.tsv` in commit `47fa881`: 0.9877 vs 0.5014 +/- 0.0196, `z = +24.86`, `p < 0.0020`).

## Historical context

Bertram Philip Sigismund Albrecht graaf van Gronsveld-Diepenbroick-Impel (1715-1772) was dispatched by Stadtholder William IV and the States General to Berlin in late 1747 as the War of the Austrian Succession entered its decisive winter. After French armies overran Dutch Flanders and took Bergen op Zoom in September 1747, the Republic feared both a spring 1748 French siege of Maastricht (which indeed fell to Marshal Maurice de Saxe in May 1748) and a simultaneous Prussian re-entry into the war against Maria Theresa's Austria. Gronsveld's December dispatches report urgent intelligence from his Berlin contacts, including Count Keyserling (Russian envoy), Count Bernes (Austrian envoy), Prussian diplomat Andrié, and an unnamed Prussian general warning of Marshal Saxe's plans against Zeeland and of Frederick's mobilisation at Berlin, East Prussia, and Neisse.

## Source

The letters of 1748: 1.10.29 inv. 3994 (88 scans) and 1.01.02 inv. 6687 (512 scans), both open scans without sign-in; no images are included. Every scan used is in `sources.tsv`. For 1747:

Nationaal Archief, The Hague, 1.10.29 (Fagel papers), [inv. 3940](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/3940), scans 0001-0045 (open public-domain scans; no images are included here). The exact Nationaal Archief IIIF image URL (`.../full/3600,/0/default.jpg` for all 17 cipher scans and `.../full/1600,/0/default.jpg` for clear-only scans), pixel dimensions, and SHA-256 hash of every downloaded file are recorded in `sources.tsv` and `SHA256SUMS.txt`.

| document | cipher scans (reading order) | contemporary clear copy scans |
|---|---|---|
| 28 Oct 1747 (P.S.) | 0011R, 0012L, 0014R, 0015L | 0012R, 0013L |
| 12 Dec 1747 | 0017R, 0018L, 0020R | 0018R, 0019L |
| 19 Dec 1747 (P.S.) | 0021R, 0022L | 0022R, 0023L |
| 23 Dec 1747 | 0025R, 0026L | 0026R |
| 26 Dec 1747 | 0028R, 0029L, 31R | 0029R, 0030L |
| 28 Dec 1747 | 0041R, 0042L, 0042R, 0043L, 0043R | 0039R, 0040L, 0040R, 0041L |

Inv. 3940 also contains a clear letter of 11 November 1747 (scans 0015R-0016R) and an undated office clear copy concerning Count von Podewils (scans 0033R-0034L) whose enciphered original is not in the folder.

## Who deciphered it before

- **The office of Griffier Hendrik Fagel (1747):** contemporary clear copies of all six dispatches survive in `inv. 3940` and are transcribed in `*_clear_copy.txt`.
- **The same office and that of the States General (1748):** their sheets for the eleven letters of 1748 are in inv. 3994 and in 1.01.02 inv. 6687, and are copied in `1748*_clear_copy.txt`.
- **Jacob Houtrouw** (writing as Jake Tschakka) worked in 1.01.02 inv. 6685 to 6687 before us for the letters of L. van Marteville (`marteville1742`, issue #5846, 31 December 2026); his pieces in inv. 6687 are scans 90, 177 and 178. They are in another code and are not touched here.
- For the letters of 1748, no print was found in two web searches aimed at the *Archives de la maison d'Orange-Nassau*, 4th series, and the *Politische Correspondenz*, vol. 6. Neither book was gone through.
- No printed edition of these six dispatches or reconstruction of the 1747 key was found in a short web search.

## Transcription doubts

Following maintainer reviews of scans `17R`, `0042`, `0043` (7 fixes), and `25R` (1 fix), every remaining cipher page (15 pages, 3,226 code groups, including full `42R` and `17R` at 3600 px) was copied a second time blindly from 3600-px 1-bit strips showing numbers and carets only, without key or clear text (`work/blind_second_copy_3600px.txt`), and compared by script against the working transcriptions. Every adjudicated difference is recorded in `work/readers.tsv`. On a follow-up scan check of the blind-copy edits, 13 earlier readings were confirmed and restored (`14R.04` `65`, `14R.06` `45` and `35`, `14R.08` `16` and `47`, `18L.04` `73`, `21R.01` `^178`, `21R.02` `^249`, `21R.04` `54`, `22L.17` `743`, `28R.13` `76`, `31R.08` `66`, and `41R.12` `40`), and a 3x 3600-px zoom of `20R.02` confirmed `17` (wavy top bar and single diagonal leg matching the adjacent `7.`, with no crossbar or descending right stem of `4`, restoring *ter harten*). The table below summarizes the 22 blind-copy ink fixes retained alongside the 8 review fixes on `0043`/`25R` (30 total; 4 retained blind-copy spots remain doubtful and are itemized below):

| page | doc | tokens | raw blind-copy diffs | ink fixes retained (reverted) |
|---|---|---:|---:|---|
| 11R | 1747oct28 | 152 | 6 | 1 (`^436 -> ^430`) |
| 12L | 1747oct28 | 181 | 3 | 0 |
| 14R | 1747oct28 | 212 | 19 | 1 (`^206 -> 206`; 5 reverted to earlier ink) |
| 15L | 1747oct28 | 127 | 9 | 1 (`65 -> 67`, doubtful) |
| 17R | 1747dec12 | 242 | 12 | 1 (`^451 -> ^458`) |
| 18L | 1747dec12 | 278 | 9 | 0 (1 reverted to `73`) |
| 20R | 1747dec12 | 28 | 2 | 0 (1 reverted to `17` on 3x zoom) |
| 21R | 1747dec19 | 277 | 33 (incl. 11 left-crop clips) | 5 (`^181 -> ^481`, `45 -> 46` [doubtful], `^374 -> 33`, `^178 -> ^180`, `48 -> 8`; 3 reverted) |
| 22L | 1747dec19 | 292 | 14 | 4 (`^622 -> ^322`, `^64 -> 64`, `^374 -> ^344` [doubtful], `^410 -> ^400` [doubtful]; 1 reverted to `743`) |
| 26L | 1747dec23 | 148 | 3 | 1 (`974 -> 374`) |
| 28R | 1747dec26 | 316 | 22 | 2 (`68 -> 89`, `^85 -> 85`; 1 reverted to `76`) |
| 29L | 1747dec26 | 280 | 7 | 2 (`29 -> 23`, `^585 -> ^505`) |
| 31R | 1747dec26 | 144 | 13 | 1 (`184 -> 164`; 1 reverted to `66`) |
| 41R | 1747dec28 | 230 | 19 | 0 (1 reverted to `40`) |
| 42R | 1747dec28 | 319 | 69 (22 on lines 13-20) | 3 (`^388 -> 388`, `34 -> 54`, `52 -> ^52`) |
| **15 pages** | **blind copy** | **3226** | **240** | **22 retained (+ 8 review fixes on 0043 & 25R = 30 total; 14 reverted)** |

Key effects of the 30 retained ink fixes: `key.tsv` has 464 entries and 0 unused codes (`^812 -> ^832` *Keijzerlijke Troupes* on 43R.03, `^451 -> ^458` *men* on 17R.09, `^410 -> ^400` *Konde* on 22L.17 [doubtful], `974 -> 374` *de Vereenigde Nederlanden* on 26L.06, `184 -> 164` `w` on 31R.01, and newly discovered caret `^52` `allen` on 42R.19 completing *uitvallen*, with `743` *Engeland* restored on 22L.17). Three former slips left `slips.tsv` (`43L.02` `35` *commando*, `29L.04` `23` *oock*, `42R.19` `^52` *uitvallen*), and sense/homophone fixes were applied on `21R.02` (`^481` *mijne*), `21R.10` (`33` *en*), `29L.09` (`^505` *nog*), `28R.10` (`89`), `43R.10` (`54`), `43L.04` (`25`), `43L.15` (`^586`), `43L.17` (`16`), and `21R.12` (`^180`). Confirmed clerk slips retained verbatim include extraneous caret `^18` (25R.05), omitted carets `206` (14R.05), `64` (22L.10), `85` (28R.10), and `388` (42R.04), wrong-code slips `^430` (11R.10), `^322` (22L.03), `^344` (22L.12, doubtful), and `^180` (43L.19), and letter slips `67` (15L.03, doubtful), `46` (21R.08, doubtful), `8` (21R.14), and `54` (42R.16).

Four doubtful readings flagged in review remain open between two plausible shapes on the 3600-px scans (all logged as `applied_doubtful` in `work/readers.tsv`):

- 67 or 65 (15L.03, token 9, 1747oct28) - read: 67; checked: image, decode, transcription; the second digit shows a horizontal top bar and straight diagonal downstroke resembling 7 in the blind 3600-px copy (work/blind_second_copy_3600px.txt, P04.03) and zoomed crop, whereas 65 (i) fits sollicitatie in the decode and contemporary clear copy; kept 67 as a bracketed slip (sollic[i]tatie) in slips.tsv.
- 46 or 45 (21R.08, token 15, 1747dec19) - read: 46; checked: image, decode, transcription; the second digit closes its lower loop like 6 in the blind 3600-px copy (work/blind_second_copy_3600px.txt, P08.08) and zoomed crop, whereas 45 (i) fits occasien in the decode and contemporary clear copy; kept 46 as a bracketed slip (occas[i]en) in slips.tsv.
- ^344 or ^374 (22L.12, token 10, 1747dec19) - read: ^344; checked: image, decode, transcription; the middle digit shows a triangular crossbar resembling 4 in the blind 3600-px copy (work/blind_second_copy_3600px.txt, P09.12) and zoomed crop, whereas ^374 (ik) fits wil ik in the decode and contemporary clear copy; kept ^344 (hier) as a bracketed slip (wil [ik]) in slips.tsv.
- ^400 or ^410 (22L.17, token 1, 1747dec19) - read: ^400; checked: image, decode, transcription; the middle digit forms a narrow closed oval resembling 0 in the blind 3600-px copy (work/blind_second_copy_3600px.txt, P09.17) and zoomed crop, though a tight 1 (^410) is also possible; both sit in the alphabetical Konde slot between ^398 klaar and ^415 kunnen; kept ^400 in key.tsv and noted ^410 as the alternative.

The doubtful numbers of 1748 stand in the header of each `1748*_transcription.txt`, with the other shapes the image allows. One number was changed after the stamp: 3R.12 of 2 January, where a figure is written over another. The sealed copy has `^178`; the office's *daerom* sent us back to the image, which also allows `^173`. It is now `^173`, and the word is not counted.

## What was checked

- All 19 enciphered pages were transcribed and audited on `3600`-px Nationaal Archief IIIF scans (all 17 cipher scans downloaded at `3600,` px; URLs, dimensions, and SHA-256 hashes in `sources.tsv` and `SHA256SUMS.txt`).
- Following AI-drafted maintainer reviews of scans `17R`, `0042`, `0043`, and `25R`, all 8 catches on `0043` and `25R` were verified and applied, and a full blind second copy of the numbers alone (without key or clear text) was produced across all 15 remaining pages (`3,226` tokens, `240` raw diffs) and archived verbatim in `work/blind_second_copy_3600px.txt` so the comparison can be repeated. After a follow-up scan check of the proposed edits, 13 confirmed earlier readings plus `20R.02` (`17`, verified at 3x zoom on the 3600-px scan) were restored, 4 doubtful spots were marked in `## Transcription doubts` and `work/readers.tsv`, and 30 ink fixes were retained overall.
- `decode.py --check`, `count.py --check`, `control.py`, and `docs/_replay.py gronsveld1747 --check` all pass with zero silent departures and zero dropped words.
- No person has compared the numbers with the images (AI-drafted maintainer reviews spot-checked scans `17R`, `0042`, `0043`, `25R`, and the blind-copy differences across the remaining pages against the Nationaal Archief images).

## Remaining gaps

- 1748: 304 cipher words not read by the key of 1747 alone, in brackets in the `1748*_reading.md` files - blocker: open-codes. For nearly all of them the office's sheet gives the word; the clear text is complete in `1748*_clear_copy.txt`. Another letter in the same code, or the code book, would confirm the single values.
- 3 August 1748: the office's sheet is in 1.01.02 inv. 6687 (293R, 294L; received 13 August), but the letter in numbers was not found. Looked through for it: all 88 scans of inv. 3994, and inv. 6687 from scan 200 to the end (scan 512), the latter in small views - blocker: needs-physical-access.
- An undated office sheet about Count von Podewils in inv. 3994 (84R to 86R) has no letter in numbers beside it either - blocker: needs-physical-access.
- The ordinary (not secret) letters about Germany to the States General of 1748 (1.01.02 inv. 6431 to 6434) have no scans in the finding aid; whether they hold more is not known - blocker: needs-physical-access.
- 1747: 6 unvalued single-occurrence codes (`^88` on 18L.15 for *als voor*, `179` on 42L.12 for *t* in *zedert*, `291` on 41R.15 for *Weenen*, unmarked `312` on 15L.05 for *hebbe* beside `^311 hebbe`, `^567` on 42R.10 for *zo*, and extraneous-caret `^18` on 25R.05 for `18 = n`) - blocker: open-codes; none can be confirmed without the original 1747 key sheet.
- 6 caret-series codes written without a caret on 8 open tokens (`455` three times on 17R.12, 18L.05, 29L.10; `206` on 14R.05; `236` on 31R.07; `337` on 28R.17; `388` on 42R.04; `396` on 42L.01), plus 3 caret-series codes written without carets that collide with letter codes (`2` on 18L.07, `64` on 22L.10, `85` on 28R.10) and 34 other bracketed words affected by encipherer slips, omitted letters, or wrong whole-word numbers (52 bracketed words total, catalogued across 48 rows in `slips.tsv`) - blocker: open-codes; the written figures are plain on the 3600-px scans (with 4 doubtful signs noted above), so the intended wording comes from context and the contemporary clear copies.
- Undated contemporary clear copy concerning Count von Podewils on scans 0033R-0034L of inv. 3940 - blocker: needs-physical-access; no enciphered sheet accompanies this clear copy in the scanned folder.
