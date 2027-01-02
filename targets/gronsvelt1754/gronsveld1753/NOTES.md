# gronsvelt1754/gronsveld1753: five letters of the Count of Gronsveld, Dutch envoy at Berlin, 1753 to 1756, in the code of gronsvelt1754

Status: already solved by the office in The Hague, whose clear texts lie beside all five letters; here decoded, not read. Values that do not come from a letter's own clear text give 86 of the 319 cipher words (27.0%). With the whole rebuilt key it is 300 (94.0%), which is a fit. The code is the one found by Brice Dudout in [gronsvelt1754](../NOTES.md) (the States General to Gronsveld, 28 May 1754). New here: three more letter tables of that code, the numbers that call them, and 391 values. The folder stood at `targets/gronsveld1753` when it was submitted (PR #6191, Andrew Beling); the maintainers moved it here on 2 January 2027, because one key has one entry. The sealed files in `unseen/` keep the old name. The class in `profile.json` is "not read": our checker does not let a folder in which every text is decoded, not read, be classed "already solved".

| letter | subject | files |
|---|---|---|
| 20 January 1753 | a rumour he is to look into; someone should play a discontented Briton or Jacobite among the Pretender's adherents at Berlin, who stay under the auspices of Field Marshal Keith | [reading](1753jan20/reading.md) · [translation](1753jan20/translation.md) · [clear copy](1753jan20/clear_text.txt) · [transcription](1753jan20/transcription.txt) · [decryption](1753jan20/decryption.txt) |
| 3 April 1753 | nobody can be sent to Silesia for enquiries; the Princes Corsini brought Keith a letter from the old Pretender | [reading](1753apr3/reading.md) · [translation](1753apr3/translation.md) · [clear copy](1753apr3/clear_text.txt) · [transcription](1753apr3/transcription.txt) · [decryption](1753apr3/decryption.txt) |
| 14 August 1753 | concern at Berlin about the King's designs and his "atrabilious humour" | [reading](1753aug14/reading.md) · [translation](1753aug14/translation.md) · [clear copy](1753aug14/clear_text.txt) · [transcription](1753aug14/transcription.txt) · [decryption](1753aug14/decryption.txt) |
| 18 May 1754 | a request of the merchants Hope and Stedman to the King; a thousand pistoles in presents might help | [reading](1754may18/reading.md) · [translation](1754may18/translation.md) · [clear copy](1754may18/clear_text.txt) · [transcription](1754may18/transcription.txt) · [decryption](1754may18/decryption.txt) |
| 14 February 1756 | two lines in a French letter on the Meuse tolls: a Prince as attentive to his interests as the King will not neglect to use the argument | [reading](1756feb14/reading.md) · [translation](1756feb14/translation.md) · [clear text](1756feb14/clear_text.txt) · [transcription](1756feb14/transcription.txt) · [decryption](1756feb14/decryption.txt) |

[key](key.tsv) · [copies compared](readers.tsv) · [the sealed test](#the-sealed-test)

> one should try to have someone who could play the part of a discontented Briton or Jacobite, and on that footing could insinuate himself with the adherents of the Pretender

## What was happening

In January 1753 Gronsveld was asked to find out what lay behind a rumour. The letter does not say what the rumour was. A means had been proposed to him from The Hague; he calls it almost impracticable, because of the great enquiries made about all strangers and travellers in Prussia, and proposes another: somebody who plays the discontented Briton or Jacobite and wins the trust of the Pretender's adherents at Berlin. They stood under the protection of Field Marshal Keith, a Scot and a former Jacobite in the service of Frederick II. The letter of 3 April answers a plan to send someone from Berlin to Silesia to make enquiries: it cannot be done, because people are watched too closely. Then comes a piece of news. The Princes Corsini had brought Keith a letter from the "old Pretender", James Stuart, who lived in Rome. Count Puebla, the Austrian envoy, was surprised. They answered that on their way through Vienna they had told Mr Keith about it (Robert Keith, the British minister there), that they had explained to him that they could not refuse the errand in Rome, and that he had seemed content with their reasons.

The letters of August 1753 and May 1754 are about the King himself: whether he has designs that should cause concern, and how a request can reach him now that "they are beginning here to make everything venal". The letters do not say what Hope and Stedman asked for. The letter of 14 February 1756 is about tolls and passports on the Meuse and the Rhine; only one remark about the King is in cipher.

The three Dutch letters are addressed to *WelEdele Gestrenge Heer*, the two French ones to *Monsieur*. They lie among the papers of Griffier Fagel; that of August names the Grand Pensionary as another person.

The envoy is Bertram Philip Sigismund Albrecht, Count of Gronsveld-Diepenbroick-Impel. He signs *van Gronsfeld*, and on 3 April *Le Bn de Gronsfeld* (baron). The draft of 1754 and the folder name `gronsvelt1754` have *Gronsvelt*, the archive has *Gronsveld*.

## Source

Nationaal Archief, The Hague, 1.10.29 (Fagel family). The scans are open on nationaalarchief.nl. No image is included.

| letter | cipher | clear copy of the office |
|---|---|---|
| 20 January 1753 | [inv. 4192](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/4192), scans 3 right, 4 left | scan 4 right |
| 3 April 1753 | [inv. 4203](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/4203), scans 3 right, 4 left (the folder of Calmette's letters from Lisbon) | scan 2 right |
| 14 August 1753 | inv. 4192, scan 9 right | scan 10 right |
| 18 May 1754 | [inv. 4224](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/4224), scans 7 right, 8 left | scan 8 right |
| 14 February 1756 | [inv. 4272](https://www.nationaalarchief.nl/onderzoeken/archief/1.10.29/invnr/4272), scan 5 right (letter: scans 3 right to 6 left) | written above the passage |

All his letters to the Griffier from 1749 to 1758 in these papers were looked through page by page for numbers on 2 January 2027. These five are the only ones that have any. There is no folder of his for 1755.

The clear copies change the spelling (*aen, zig, zoude*) and sometimes the word order, so they are not letter for letter what the cipher says. The numbers of May 1754 and February 1756 are in a clerk's hand, those of 1753 in Gronsveld's own.

## How the cipher works

Numbers without a mark stand for letters and syllables. Numbers with a mark (strokes, caret, caron, bar, two dots) and the plain numbers from about 230 up come from word lists. The words of the lists are Dutch and run in alphabetical order; in the French letter they stand for French words (*20'''* is *commissie*, here *commission*).

There are four letter tables so far. One of them stands from the beginning of a letter; the others are called by a marked number that has no word of its own:

| table | called by | seen in | numbers known | in two letters or more |
|---|---|---|---:|---:|
| start | nothing: it stands until the first call | 20 January, 14 August, 18 May, 14 February | 86 | 21 |
| 824^ | 824^ | 3 April | 51 | 0 |
| 348' | 348' | 3 April | 76 | 0 |
| 821''' | 821''', and ''857 | 3 April, 20 January, gronsvelt1754 | 95 | 62 |

''857 was the one marked number without a value in `gronsvelt1754`. On 20 January it stands at the exact point where the table of that letter begins.

    cipher:  205 26 66 97 111 193 3 122   29 126 145   136 165   155-             216 78 60 105 181
    value:   a   u  s  p  i   c   e s     v  a   n     de  n     Feld-Mareschal   k   e  i  t   h

Gronsveld's own hand of 1753 has a small hooked bar beside the caret; the clerks' hands have only the caret. We take them for one mark: the words under both stand in one alphabetical order. In the transcription the hook is `~`. A dash after the number makes a plural or an ending (*koomen*, *koomt*).

Four numbers add nothing: 455''', 169''' and 557 in and after *atrabilaire*, 455''' also before *qu'un*, and 941 in *atrabilaire* and between *nog* and *toe*. We take them for nulls.

## The sealed test

The key as it stood after the letter of 3 April (his values and ours) was fixed on 2 January 2027 at 11:04 GMT, before any other letter was opened (`unseen/MANIFEST.sha256` with a FreeTSA time stamp). Each of the three other letters was copied twice without a key or a clear text; the copies differ in 9 of 388 signs, all doubts noted by the copyists. The settled copies, what the key gives and our reading were sealed at 11:25 GMT (`unseen/settled/SEAL.sha256`). Only then were the clear copies opened and the scoring program run, once.

| letter | letter signs with a value | placed in the clear copy | 500 shuffled keys, most | verdict by the rule |
|---|---:|---:|---:|---|
| 20 January 1753 | 74 | **61** | 53 | **pass** |
| 14 August 1753 | 12 | 10 | 11 | fewer than 15 signs: not judged |
| 18 May 1754 | 16 | 13 | 19 | **fail** |

**What the pass confirms.** After ''857, 46 of 54 signs are right, 8 undecided; 37 of the 46 are Dudout's values. This confirms his table, not the three new ones. The other 20 signs of that letter stand before ''857 and were read in the wrong table.

The program chose the table for the part before the first call, and chose wrongly: the start table was not known. That is why May failed. In the second half of the January letter, after ''857, the key gave *eenige ont.de.r de a.spices van .n Feld-Mareschal* and, after it, the letters *it* of a name. Our sealed reading has *auspices* and *Keith* as guesses; the clear copy has both.

**14 February 1756** came last. The key enlarged by the three letters was sealed at 11:29 GMT (`unseen/second/`), before that folder was opened. The first look on small pictures missed the passage; when it was found, the words written above it were seen with it, so it is not an unseen reading. Two blind copies are identical. The enlarged key has a value for only 8 of its signs: 6 are placed, shuffled keys reach 7. Too few to judge.

**The rules.** The key is not changed before a letter is scored. Two blind copies are settled on the image; the program then reads once, the results are hashed, and only then the clear copy is opened and scored once. A letter passes when more letter signs are placed than with each of 500 shuffled keys; with fewer than 15 such signs it is not judged. For the second key the start table is in force until the first call, and the program has no choice of table. The two rule files were fixed with the keys; the files can be shown on request. SHA-256: first `abb90fbd07d48c6ae6ace525e5794c87299abc802aacc36c690986624681e047`, second `8f42b964d4cf7af21413d84a2b38061441433708f8067c4e55f7f5aa774793f5`.

With the start table taken from January alone, all 7 signs of August and all 13 of May that then have a value fit; shuffled keys do as well in 24 and 26 of 500. With January and August together 18 of 20 signs of May fit, which 3 of 500 shuffled keys reach. This supports the table but was done with the clear copies open, and no letter has tested it unseen.

## Count

`python3 count.py --check`. A cipher word is one spelled word or one number of the word lists.

| letter | signs | cipher words | values of other letters only | known before the letter was opened | all values (fit) |
|---|---:|---:|---:|---:|---:|
| 20 January 1753 | 201 | 110 | **31 (28.2%)** | 19 (17.3%) | 105 (95.5%) |
| 3 April 1753 | 232 | 76 | **12 (15.8%)** | 5 (6.6%) | 71 (93.4%) |
| 14 August 1753 | 67 | 44 | **18 (40.9%)** | 11 (25.0%) | 42 (95.5%) |
| 18 May 1754 | 119 | 77 | **25 (32.5%)** | 17 (22.1%) | 73 (94.8%) |
| 14 February 1756 | 29 | 12 | **0** | 0 | 9 (75.0%) |
| together | 648 | 319 | **86 (27.0%)** | 52 (16.3%) | 300 (94.0%) |

Our count is the column *values of other letters only*. Of its 86 words, 50 need only Dudout's values as they stand, 52 with those of the April letter added. The tables of 824^ and 348' rest on the letter of 3 April alone. The last column is not a test, because its values come from the clear copy of the same letter.

What supports the values beyond the clear copies:

- **They repeat.** 127 of the 474 values stand in two letters or more, `gronsvelt1754` counted as one, and agree there. In the start table these are 6, 63, 123, 136, 152, 201 *e*, 19, 208, 218 *i*, 8, 131 *t*, 56, 196 *n*, 71, 132 *r*, 26 *m*, 74 *l*, 100 *s*, 144 *a*, 182 *en* and 217 *h*. Where they do not agree we leave the word open: 198 is *a* on 3 April, and on 20 January it stands in a word that should be *hunne*; 192 is *t* in May 1754 (*te*), 80 is *s* in January (*is*) and 125 is *en* in May, and none of the three fits *autant* or *l'est* in February 1756.
- **The word lists are in alphabetical order.** Of 999 pairs of new words under the same mark, 961 stand in order. The list with the caret runs *partye 13, persoon 60, pistoolen 69, plaatse 71, presenten 133, Pretendant 148, reys 357, resolveeren 421, reusseeren 456, slaan 605, speelen 686, spendeeren 688, succes 788, te 837, ten 842, ter 850, tot 959, tragten 978*.
- **The key of gronsvelt1754, unchanged,** has a value for 40 letter signs in the last third of the letter of 3 April. 38 agree with the clear copy; 2,000 shuffled keys agree in 9 at most. The other two (6 and 28) stand in a group that we cannot divide and do not fit it.

## What this adds to gronsvelt1754

His folder is not changed. Three of his values, each on one place and two of them marked uncertain by him, look different with these letters, and the alphabetical order agrees: '''220 is *de* (he has *een de*), '395 is *om* (he has *omp*), '445 is *on* (he has *ont*; here 445' 85 34 is *on-de-r*).

## Two mistakes of ours

With the clear copy of May 1754 open we first read 31 218 211 205 190 196 as *Heeren*, a word it does not have, and left 74 66 75 73 63 91 open. The passage of February 1756 gave 74 as *l*, and both groups then came out as *lieden*: 655'' is *koop*, and the word is *kooplieden*, as the clear copy has it. The same change makes the word of August *atrabilaire*. The enlarged key in `unseen/second/` still has the three wrong values (31, 205, 218).

The other came first. Before the clear copy of 3 April was read, its numbers were tried against 452 key files, that of gronsvelt1754 among them, and the result was written down: "neither letter table fits" (of 1747 and 1754). For 1754 that was wrong. His key is partial and the letter changes tables twice, so a score over the whole letter was at the level of chance. We saw the match only after the clear copy was open.

[gronsveld1747](../../gronsveld1747/NOTES.md) is another code of the same man. Its letter table agrees with none of those used on 3 April (0 of 32, 0 of 66 and 1 of 48 signs).

## Who read it before

- The office in The Hague: the clear copies, and the words above the line in 1756.
- No later reading was found. This repository, and the Zenodo and DataCite records, were searched on 2 January 2027; four web searches (Corsini, Keith and the Pretender in 1753; Hope and Stedman in 1754; Gronsveld at Berlin) found no print of these letters. The volumes for 1753 and 1754 of the *Politische Correspondenz* of Frederick II were not searched.

## What was checked

- Two copies of the numbers of every letter were made from the image without a key or a clear copy (`readers.tsv`): five differences in 235 signs on 3 April, nine in 388 in the three Dutch letters, none in 29 in February 1756. One slip: the instruction to the copyists gave the first three numbers of 20 January as an example, so these three are not blind.
- The clear copies were copied once each. Which number stands for which word was settled by us with the clear copy open.

## Transcription doubts

- `116` (3 April, 4L.09) - read: 116, f; checked: image, decode, transcription. One copyist read 16; the first stroke stands apart, and 16 is *e* three signs later in the same line.
- `20` (3 April, 3R.08) - read: 20, n; checked: image, decode, transcription. One copyist read 25; 20 is *n* also in line 7.
- `106` (3 April, 3R.04) - read: 106, e; checked: image, decode, transcription. A thick dot stands over it; it is taken for a blot.
- `423v`, `902v` (3 April, 4L.04, 4L.05) - read: caron; checked: image, decode, transcription. The caron is narrow and could be two strokes; 423 has a clear caron in 3R.08.
- `357^` (20 January, 3R.11) - read: caret, *reys*; checked: image, decode, transcription. Between caret and hook, which are one mark here.
- `77'` (20 January, 3R.12) - read: one stroke, *minsten*; checked: image, decode, transcription. The stroke could be the tail of a figure above; *minsten* stands just before *Ministre* (78') in the list.
- `269'` (20 January, 4L.06) - read: one stroke, *niemant*; checked: image, decode, transcription. The stroke could be a comma of the line above; 270' is *niet*.
- `189` (20 January, 4L.09) - read: 189, in an open word; checked: image, transcription. The last figure was changed; 185 and 188 are possible.

## Remaining gaps

- 3 April: six numbers for *ici* (165, 172, 50, 128, 760, 13), seven for *et que ce* (221, 6, 5, 12, 63, 28, 75), and 177 before *vieux* - blocker: open-codes. The clear copy gives the sense, but not which number has which value.
- 20 January: 729''' before *na den grond*; 594'' 32 110 189 211 for *kennisse*; 98 72v for *iemant*; 5 198 196 for *hunne*; 33 17 138 189 196 27 191 for *gezinte* - blocker: open-codes. In the last two, known values (a, n; e, s, l, n, t, en) do not spell the word of the clear copy, which may have changed it.
- 14 August: 729''' before *'s Konings*, and 815'' for *Vorst* - blocker: open-codes. 815'' stands between *Landen* and *Lieden* in the list, so the word itself is probably another one with L.
- 14 February 1756: 85 192 55 80 16 for *autant* and 124 125 76 77 for *l'est* - blocker: open-codes. The decipherer changed the word order; in the cipher the two stand before *attentif* and after *qu'il*.
- 18 May: 813- before *sig* and 192 before *alles*, which the clear copy passes over; 209 214 203 208 206 123 for *venael*; 216 182 168 172 for *kans* - blocker: open-codes. In the last two, known values (l, i, e; a, en) do not spell those words.
- All of them need another text in this code, or the code book. No other letter of his in these papers from 1749 to 1758 has numbers.

## Escalation

- [x] siblings: gronsvelt1754 and gronsveld1747.
- [x] clear-pages: the clear copy of each letter.
- [x] known-keys: 452 key files of this repository and ours, for 3 April.
- [n/a] print: see above.
- [x] key-rebuild: three tables, the additions to the fourth and the word lists.
- [x] retry: the open numbers of 3 April tried again with the start table and the enlarged lists.

## Credits

- Brice Dudout, with AI agents: found and rebuilt the code (gronsvelt1754), December 2026.
- Andrew Beling (ajbeling), with AI agents: these letters found, transcribed and matched with that code, three letter tables and the calls rebuilt, January 2027.
