# István Ebeni, Simon Kemény and a Bánffy, May-June 1662: three Hungarian letters in invented signs (Sibiu, Benigni collection; DECODE R4945, R4946, R4947)

Status: read. 720 of 740 cipher words by the strict count (97.3%): R4947 231 of 241 (95.9%), R4945 348 of 357 (97.5%), R4946 141 of 142 (99.3%). Catalogue 11319.
Key state: recovered from the ciphertext alone. 26 signs, one for each letter (one sign for gy); no nulls, no code words, word division kept.

## How the cipher works
Each letter of the alphabet has one sign of its own, and it never changes. The words are kept apart as in ordinary writing. There are no signs for whole names, and none that mean nothing.

The trap is that many signs look like letters or figures but stand for something else: what looks like *h* is v, *a* is h, *d* is n, and 7 is a. A short bar makes a different letter: *d* is n but barred *d* is i; 7 is a but barred 7 is g. A reader who misses a bar gets a wrong word. Hungarian *gy* has a sign of its own in Ebeni's two letters; Simon Kemény writes it with two signs, g and y.

The first five words of R4947, checked on the photograph. The signs are given by their labels in `SIGNS.tsv` (E is the barred t, J the barred 7, q the g with a crossed tail):

| signs | 8 q 8 E | 8 O 8 d D | m y 7 g | h p n n 8 g | c 8 J 4 8 f g 8 q |
|---|---|---|---|---|---|
| letters | e d e s | e b e n i | u r a m | v ö t t e m | k e g y e l m e d |
| English | dear | Ebeni | my lord | I have received | your lordship('s) |

The next word, *levelet*, is "letter": "My dear lord Ebeni, I have received your lordship's letter."

## What was happening
Transylvania lay between the Ottoman and Habsburg empires. Prince János Kemény, who had looked to the Emperor for help, fell in battle on 23 January 1662 [1]. Mihály Apafi, the Ottomans' choice, was now prince. Kemény's followers met at Aranyosmeggyes and chose Simon Kemény as leader; Vienna sent six thousand men to hold the fortresses it occupied. In late April Apafi had to join Mehmed Küçük's siege of Kolozsvár. In May the party asked the Emperor to drive the Turks out or, if he made peace, to have them restored [2].

Simon was the late prince's son [3]. Ebeni signed in February 1662 as captain of Szamosújvár, and Dénes Bánffy as count of Doboka [4].

The letters show this from inside. On 27 May Simon says it is not his fault that help has not come, and that he has an envoy with the Emperor. On 14 June Ebeni writes of offers from Apafi and doubts that the Germans will hold Kolozsvár.

Not known: who carried the letters, whether they arrived, and how they came to Sibiu. The letter itself does not name its Bánffy; the cover reads "Banfi Dijenes", whom we take to be Dénes Bánffy.

[1] *History of Transylvania* II (Ágnes R. Várkonyi), p. 2-242, https://mek.oszk.hu/03400/03407/html/224.html. [2] The same, pp. 2-244 to 2-247, https://mek.oszk.hu/03400/03407/html/225.html. [3] *Erdélyi országgyűlési emlékek* XIII, p. 12. [4] The same, p. 95.

## What did not go to plan (read first)
- **The second transcription covers only part of the letters.** One reader made the full transcription. After the package was built, a second AI reader that had not made it transcribed 25 lines on four pages without seeing it: the postscript of R4945, the postscript and first four lines of R4946, and page 2 of R4947. It worked from the first reader's flattened photographs and sign chart. The two agree on 749 of 806 signs (92.9%). Of the 43 places where they differ, enlargements bore out the first reader at 30 and the second at one (C02, corrected). Twelve stay doubtful; at most four counted words would be lost if all went against this reading. They are listed under `## Transcription doubts`. The rest has one reader only.
- **The first reader was not blind to the language.** A modern pencil gloss, "Edes Ebenyi uram", stands over the first three words of R4947 and gives ten letters away, and many words can be recognised while the signs are being copied. The transcription was written by shape label (`SIGNS.tsv`), but the reader knew what many words said.
- **The held-out letter was therefore held out from the key only.** The solver never saw R4946; the transcriber had. The test shows that the key built on two letters reads the third; it is not a test of the transcription.
- **Slips of typing were corrected on the image after the test:** A30 "iuni", B05 "czazar" and E22 (a lost last sign) on pages the key was built from, and one sign too many at C02 ("irionis") in the held-out letter. The test run again on the corrected transcription gives the same figure. Line-end joins and the size of the hole in A31 were also marked. The frozen key and transcription are in `verification/heldout_R4946/`.
- **The note for the sign r first cited a word from the held-out letter** ("jünenek", miscopied as "jönenek"). Its value, j, was settled after all three letters had been transcribed. R4945 alone supports it (jövetelit, ejel), but it was not chosen blind. It touches 3 of the 113 test words; without them the score is 0.700 of 110.

## Documents
Romanian National Archives, Sibiu, J. Benigni von Mindenberg collection, photographed in DECODE (records 4945-4947).
| DECODE | shelfmark | what it is | cipher signs |
|---|---|---|---|
| R4947 | Benigni_07-01 | Simon Kemény to István Ebeni, "Medgyes", 27 May 1662; two pages, all cipher; cover to Ebeni, endorsed as Simon Kemény's, black seal | 1,347 and 3 lost |
| R4945 | Benigni_06-01 | István Ebeni to a Bánffy, his *komám*, Szamosújvár ("uivar"), 14 June 1662; one page and a postscript on the outer side; cipher with clear words | 1,834 and 4 lost |
| R4946 | Benigni_06-02 | István Ebeni to Simon Kemény, Szamosújvár, 14 June 1662; one page and a postscript on the outer side; cipher with clear words | 707 |

**Catalogue corrections.** The entry has all three as letters to Ebeni from an unnamed writer, c. 1662-1663. Only R4947 is addressed to him. R4945 and R4946 are his own letters, signed in cipher ("ebeni istvan"), and the pencil notes on them say as much. All three are dated 1662 in cipher.

## How the key was found
1. Signs were transcribed by shape label from the photographs.
2. A letter model (4-grams with spaces) was made from 1,191 pages of *Régi magyar levelestár, XVI-XVII. század* (MEK 06208), leaving out both letters by Ebeni in it (nos. 211 and 219). No run of five words of these letters occurs in it. The text is not included here (`solver/buildlm.py` rebuilds it).
3. Simulated annealing (`solver/anneal.c`, `solver/solve.py`) was tried first on ten made-up ciphers of the same length (3,782 signs) with 3% wrong signs, from letters kept out of the model: 99.4% or more of the letters came back in all ten.
4. On R4947 and R4945 the solver scored -1.88 per sign and gave the same key from all eight starts; on five shuffles of the same signs its best was -3.63 (`solver/solve.log`). It fixed 23 signs.
5. Three rare signs were set from context in the same two letters: H = gy (hogy, ugy, negyedik; the solver could not offer a pair), r = j (jövetelit, ejel; five occurrences, three of them in R4946), C = c (before z, and alone in contentalom, commendans). They are marked in `key.tsv`.

## Held-out test
Plan, pass mark, key and transcription were hashed and the manifest's hash stamped by FreeTSA (RFC 3161, 21 Dec 2026, 21:06:01 GMT) before R4946 was decoded by script. Measure: share of cipher words of three or more letters found in the period word list. Pass mark 0.50 and above all of 1,000 keys with the same values permuted. **Result: 0.690 of 113 words against a best permuted key of 0.062: pass.** The build pages gave 0.664. Files in `verification/heldout_R4946/`; this is our own form of the test, not `tools/holdout`. `solver/common.py` differs from the frozen copy in one line (a local path).
The three key values set from context are part of the frozen key.

## A check from outside
This was a partial check: of the key and the decryption, and of the signs on two crops only.

Nithin Nagarajan, with Claude, had the key worked out again from the pencilled greeting and the sign transcription, without the key or the readings (issue #4498, 27 December 2026). All 26 signs agree, H = gy, r = j and C = c among them, and so does every letter of the decryption. On the two crops shown on the page no wrong sign was found in E01, E02, E06, D02 and D03, as far as the crops allow. The transcription as a whole was not checked: the DECODE images are not open to that account.

## What the letters say
After Prince János Kemény was killed in January 1662, his son Simon led what was left of the party that looked to Vienna against Mihály Apafi, the prince the Ottomans had set up. Imperial garrisons held Kolozsvár and Szamosújvár.
- **R4947.** Simon Kemény tells Ebeni that the relief has not come through no fault of his, that he is working for it day and night, that the paid men at Szamosújvár must be kept, and that Ebeni should pay them this once from his own purse against repayment. The German officers spoil his case at court: the commandant of Kolozsvár has written twice that the Turk has stopped shooting and wants to leave.
- **R4945.** Ebeni tells Bánffy that Apafi has tried to win him over through László Rhédey and Ferenc Keresztesi, and that he put them off. The camp knows everything through agents at Bánya. He has food for two or three months but little wine, suffers insults and losses from the Germans, and does not expect them to hold Kolozsvár: they are building wagons night and day. The Germans at Bethlen plunder the Emperor's own supporters.
- **R4946.** Ebeni hopes for the Germans, but little from "the bishop's" coming. Most of the letter clears up a family quarrel: he denies having warned Simon Kemény not to write to Péter Kemény. He asks Simon to send Péter a *clavis*, a cipher key.

**Checks from outside.** Küçük Mehmed Pasha wrote to Simon Kemény from the camp before Kolozsvár on 11 June 1662, and Ebeni wrote to Mihály Teleki from Szamosújvár in September 1662, on a cover that names "Bánfi Dienes" and speaks of his spent provisions, his wine and the commandant of Kolozsvár (*Régi magyar levelestár* nos. 210 and 211). Neither was used for the key. Ebeni's "mohon io az salata" in R4946 is a proverb for acting at once: Teleki writes "Az magyar saláta is, tudod Koma, hogy mohón jó", straight after "nihil procrastinando", to István Naláczy on 21 January 1670 (*Teleki Mihály levelezése* V, no. 19, p. 39). It was found after the reading was made.

**A key was in use.** On 26 February 1662 Ebeni tells Teleki that his letter has come "az clavissal együtt", with the cipher key (*Teleki Mihály levelezése* II, no. 186, p. 253). On 3 March he adds that he wrote the names to Simon Kemény with the key Teleki had sent, and does not know whether Kemény has it (p. 263). Whether that was the key of these letters is not known.

**People.** "Oprat" in R4945 is the name Opra with the accusative ending. Opra led armed men against Ebeni's side: on 25 March 1662 Ebeni asks for him to be frightened off, because every road is cut, and on 8 May he complains of what "az rossz Opra", that bad Opra, does to them (*Teleki Mihály levelezése* II, pp. 271, 288; also pp. 282, 291, 337). The Bánffy of R4945 is taken to be Dénes Bánffy: the cover reads "Banfi Dienes" or "Dijenes", and the September letter spells him "Dienes". "Bánya" is taken to be Nagybánya. "Medgyes" is taken to be Aranyosmeggyes in Szatmár, not the Saxon town: the Kemény party met there and chose Simon Kemény as its leader there on 29 March 1662 (*Erdélyi országgyűlési emlékek* XIII, ed. Sándor Szilágyi, 1888, pp. 12, 20, 137). "The bishop" is taken to be Ferenc Szentgyörgyi, bishop of Vác and the Emperor's envoy, who went into Transylvania without warning at the start of June, came to Apafi's camp on 6 June and wrote from the camp before Kolozsvár on 14 June, the day of Ebeni's two letters (the same, pp. 13, 23, 26, 169). László Rhédey and one Keresztessy were among Apafi's closest men there (p. 26). Ferenc Rhédey wrote to Dénes Bánffy on 15 May 1662 urging him to go over to Apafi (pp. 143-145); this suits "good lord Rhédey" in R4945 and supports Bánffy as its recipient. "Jonak" is not identified.

## Who read them before
**Published first by Mark Vladimir Prizmic**, *Five Transylvanian Cipher Letters of the Seventeenth Century in the Benigni von Mildenberg Collection (Sibiu)*, Zenodo, 14 November 2026 (https://doi.org/10.5281/zenodo.24233444), with the data on 13 November 2026 (https://doi.org/10.5281/zenodo.24204983): transcriptions, decipherments and the key of R4945, R4946 and R4947, and of two other letters. Our work is of 21 December 2026, as far as our notes show without sight of his papers: a second, separate solution. We found it only on 2 January 2027: our search had not covered Zenodo.

A modern hand, not identified, wrote in pencil on the originals: "Edes Ebenyi uram" over the first signs of R4947, a date "1662-1663", and "Ebeni István levele" and "Ebeni István írta" on the others. That reader had at least the greeting and the signatures. No other full reading or edition was found: the catalogue vetting of 18 Dec 2026, two web searches, and Benedek Láng's *Real Life Cryptology* (2018), whose appendix lists cipher letters between Teleki and Ebeni, Simon Kemény and Bánffy in *Teleki Mihály levelezése* but none from the Benigni collection. *Erdélyi országgyűlési emlékek* XIII (1661-1664) was searched in full, by names and by phrases of the letters, and does not print them. *Teleki Mihály levelezése* I-VIII (ed. Sámuel Gergely, 1905-1926; letters of 1656-1679; free scans of the Transylvanian Museum Society, volume II was at https://eda.eme.ro/items/6c4c165b-f4c8-4749-9b72-4c73b2471751, not found on 27 Dec 2026) was searched on 21 Dec 2026, through its table of contents for April to September 1662 and by a spelling-tolerant match of each whole reading against every page. None of the three is printed there: no page shares more than 0.10 of a letter's seven-letter pieces, against 0.94 to 0.99 for a printed page respelt as a control. Volume II does print other letters of the same weeks by both writers, to Teleki (nos. 215, 216, 218, 219, 228, 234, 236), at least one of them (no. 216, Ebeni, 8 May) partly in cipher in the original: the edition sets deciphered passages in italics (volume I, preface). So we know of no reading before Prizmic's beyond the pencil notes; a printing elsewhere cannot be ruled out.

## Conventions
Readings keep the spelling the key gives (z for sz, cz for cs, i for j, no long vowels). A stands where the standard language has o in several words of R4947 (azak, gyalagok); it is left as written. `count_words.py` counts every cipher word with a bracket as a hole; clear words are not counted. `decrypt.py` writes the unedited output, `replay.py` checks the readings against it.

## Corrections in the readings, each counted as a hole
| place | key gives | read as | ground |
|---|---|---|---|
| R4947 E06 | no | [j]o | crossbar of the i sign missing |
| R4947 E06 | hazzankat | hazankat | a z written over another sign |
| R4947 E08-09 | szamos ud?vari | Szamosujvari | sign under a blot; "szamos uivari" in E15-16 |
| R4947 E13 | maga ebl | magaeb[o]l | one sign left out by the writer |
| R4947 E19, E22, E24 | alol, min, egyestet | alo[la], min[t], egyestet[ni] | line ends lost at the edge, crease or in a blot |
| R4945 A30 | ti-en; zaaz | ti[z]en; zaz | tear; one a too many |
| R4945 A31 | ke-ed; zolaaia | ke[gem]ed; zol[g]aia | tear, about three signs; bar missing on the g sign |
| R4946 C01 | kemeiy | Keme[n]y | bar on the n sign |

## Transcription doubts
- m (R4947 E06, "alithassuk") - read: m; checked: image, decode; faint ink.
- 3 (R4947 E06, "hazankat") - read: 3 written over another sign; checked: image, decode; the key gives a doubled z.
- q (R4947 E09, "Szamosujvari") - read: q; checked: image, decode; under a blot, not legible.
- f (R4947 E19, "alola") - read: f; checked: image, decode; crease at the line end, next sign lost.
- 7 (R4947 E25, "folyanak") - read: 7; checked: image, decode; blurred.
- 7 (R4947 E26, "egyetmasakert") - read: 7; checked: image, decode; blurred.
- H (R4945 A22, "kegyes") - read: H (gy), the crossbar plain; checked: image, decode; without the bar it would be h (v) and the word *keves*, "little", which suits the sense; counted as a hole.
- 3 (R4945 A30, "zaz") - read: 3; checked: image, decode; the key gives zaaz.
- ofn (R4945 A10, "olt") - read: ofn; checked: image, decode; clear as signs, but the sense is not certain ("the two Olt countries", or a slip for olah, the two Romanian lands).
- D (R4945 B04, "ottis") - read: D; checked: image, decode, transcription; the second reader has d; the bar may belong to the next sign.
- D (R4946 C02, "clavist") - read: D; checked: image, decode, transcription; the second reader has d; the bar may belong to a neighbour.
- D (R4946 C02, "neki") - read: D; checked: image, decode, transcription; the second reader has d.
- D (R4946 D05, "jövetelinek") - read: D; checked: image, decode, transcription; the second reader has d.
- P (R4946 D02, "jünenek") - read: P (ü); checked: image, decode, transcription; p (ö) is possible; spelling only.
- p (R4946 D03, "örülnem") - read: p, then P; checked: image, decode, transcription; p and P are hard to tell apart here; spelling only.
- p (R4946 D03, "üdö") - read: P, then p; checked: image, decode, transcription; as above.
- P (R4946 D04, "elszalaztük") - read: P; checked: image, decode, transcription; as above.
- P (R4946 D05, "püspök") - read: P, then p; checked: image, decode, transcription; as above.
- r (R4946 D02, D05, "jövesen", "jünenek", "jövetelinek") - read: r; checked: image, decode, transcription; the second reader has x; on the enlargement r is narrow and has no loop, x is looped ("püspök" on the same line).
- a (R4946 D04, "ha") - read: a; checked: image, decode, transcription; a stroke from the line above touches it and makes it look like d.
- J (R4947 F01, "felsegehez") - read: J; checked: image, decode, transcription; the bar may belong to the next sign.
- d (R4947 F05, "ebeni") - read: d; checked: image, decode, transcription; blurred at the edge.

## Remaining gaps
- R4947: seven words with a sign under a blot, blurred, faint or lost at the edge, and three with a slip of the writer (E06 two, E13) - blocker: illegible on DECODE's photographs; a new photograph of the leaf, or the leaf itself, would settle the first seven.
- R4945: tears in the last two lines (tizen, kegemed) - blocker: needs-physical-access, and probably lost.
- R4945: "születnenek", "el", "elevalottanak", "olt" and "kegyes" are clear as signs but not sure in sense; "zaaz" and "zolaaia" are slips - blocker: no-key-material (the key is complete; only a parallel text or a specialist in the period's Hungarian would help).
- R4946: "kemeiy", a slip of the writer - blocker: none can lift it; the name is not in doubt.
- Twelve signs on which two readers differ (Transcription doubts); they are counted as read - blocker: illegible on DECODE's photographs; sharper ones would settle them.
- Clear words of R4945 lines A01-A02 and R4946 D17-D19 are read in part; they are not cipher and are not counted - blocker: illegible to this reader; someone used to the hand could read more.

## Escalation
- [x] siblings: the key sheets R4950, R4951, R4953 and R4954 of the same collection were looked at: figures, or in R4954 a different set of signs. R4944 is a figure cipher (`targets/benigni05`); R4943 and the other letters are figure ciphers as catalogued.
- [x] clear-pages: covers and outer sides read; they give the names and the pencil notes only.
- [x] known-keys: none in these signs in this repository (teleki1678 uses figures; kemeny1628's R4933 uses letters).
- [x] print: see "Who read them before"; *Teleki Mihály levelezése* I-VIII searched on 21 Dec 2026: none of the three is printed there.
- [x] key-rebuild: complete for the 26 signs that occur.
- [x] retry: every doubtful sign looked at again on enlarged crops, 21 Dec 2026.

## Sources and credits
- Photographs: DECODE database (de-crypt.org), records 4945, 4946, 4947, from the Romanian National Archives, Sibiu. They are not included here.
- Letter model: *Régi magyar levelestár, XVI-XVII. század*, ed. Emil Hargittay, Hungarian Electronic Library, https://mek.oszk.hu/06200/06208/.
- Benedek Láng, *Real Life Cryptology: Ciphers and Secrets in Early Modern Hungary* (Amsterdam University Press, 2018), open access.
- *Erdélyi országgyűlési emlékek* XIII, ed. Sándor Szilágyi (Budapest, 1888), https://real-eod.mtak.hu/2898/.
- *History of Transylvania* II, From 1606 to 1830, chapter VI by Ágnes R. Várkonyi (English edition online, Hungarian Electronic Library), https://mek.oszk.hu/03400/03407/.
- Catalogue entry 11319 and its vetting: Daniel Bourdeau, 18 Dec 2026.
- Work by Andrew Beling with AI agents (Claude Opus 5.6), 21 Dec 2026. A second AI agent (Claude Opus 5.5) made the partial blind transcription, recounted the words with its own scripts and reran the held-out test. No person has checked the transcription, key or readings yet.
