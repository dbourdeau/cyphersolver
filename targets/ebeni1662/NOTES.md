# István Ebeni, Simon Kemény and a Bánffy, May-June 1662: three Hungarian letters in invented signs (Sibiu, Benigni collection; DECODE R4945, R4946, R4947)

Status: read. 721 of 740 cipher words by the strict count (97.4%): R4947 231 of 241 (95.9%), R4945 349 of 357 (97.8%), R4946 141 of 142 (99.3%). Catalogue 11319.
Key state: recovered from the ciphertext alone. 26 signs, one for each letter (one sign for gy); no nulls, no code words, word division kept.

## What did not go to plan (read first)
- **There is no second transcription.** A blind second reader (an AI agent) was set up, but its run ended before it wrote anything, and none was made afterwards. The signs rest on one reader, who went back to enlarged crops for every doubtful sign. No agreement rate can be given.
- **That reader was not blind to the language.** A modern pencil gloss, "Edes Ebenyi uram", stands over the first three words of R4947 and gives ten letters away, and many words can be recognised while the signs are being copied. The transcription was written by shape label (`SIGNS.tsv`), but the reader knew what many words said.
- **The held-out letter was therefore held out from the key only.** The solver never saw R4946; the transcriber had. The test shows that the key built on two letters reads the third; it is not a test of the transcription.
- **Three slips of typing were corrected on the image after the test,** all on pages the key was built from (A30 "iuni", B05 "czazar", E22 a lost last sign). The held-out pages were not touched. Line-end joins and the size of the hole in A31 were also marked. The frozen transcription is in `verification/heldout_R4946/`.

## Documents
Romanian National Archives, Sibiu, J. Benigni von Mindenberg collection, photographed in DECODE (records 4945-4947).
| DECODE | shelfmark | what it is | cipher signs |
|---|---|---|---|
| R4947 | Benigni_07-01 | Simon Kemény to István Ebeni, "Medgyes", 27 May 1662; two pages, all cipher; cover to Ebeni, endorsed as Simon Kemény's, black seal | 1,350 |
| R4945 | Benigni_06-01 | István Ebeni to a Bánffy, his *komám*, Szamosújvár ("uivar"), 14 June 1662; one page and a postscript on the outer side; cipher with clear words | 1,834 and 4 lost |
| R4946 | Benigni_06-02 | István Ebeni to Simon Kemény, Szamosújvár, 14 June 1662; one page and a postscript on the outer side; cipher with clear words | 708 |

**Catalogue corrections.** The entry has all three as letters to Ebeni from an unnamed writer, c. 1662-1663. Only R4947 is addressed to him. R4945 and R4946 are his own letters, signed in cipher ("ebeni istvan"), and the pencil notes on them say as much. All three are dated 1662 in cipher.

## How the key was found
1. Signs were transcribed by shape label from the photographs.
2. A letter model (4-grams with spaces) was made from 1,191 pages of *Régi magyar levelestár, XVI-XVII. század* (MEK 06208), leaving out both letters by Ebeni in it (nos. 211 and 219). No run of five words of these letters occurs in it. The text is not included here (`solver/buildlm.py` rebuilds it).
3. Simulated annealing (`solver/anneal.c`, `solver/solve.py`) was tried first on ten made-up ciphers of the same length (3,782 signs) with 3% wrong signs, from letters kept out of the model: 99.4% or more of the letters came back in all ten.
4. On R4947 and R4945 the solver scored -1.88 per sign and gave the same key from all eight starts; on five shuffles of the same signs its best was -3.63 (`solver/solve.log`). It fixed 23 signs.
5. Three rare signs were set from context in the same two letters: H = gy (hogy, ugy, negyedik; the solver could not offer a pair), r = j (jövetelit, jönenek), C = c (before z, and alone in contentalom, commendans). They are marked in `key.tsv`.

## Held-out test
Plan, pass mark, key and transcription were hashed and the manifest's hash stamped by FreeTSA (RFC 3161, 21 Dec 2026, 21:06:01 GMT) before R4946 was decoded by script. Measure: share of cipher words of three or more letters found in the period word list. Pass mark 0.50 and above all of 1,000 keys with the same values permuted. **Result: 0.690 of 113 words against a best permuted key of 0.062: pass.** The build pages gave 0.664. Files in `verification/heldout_R4946/`; this is our own form of the test, not `tools/holdout`. `solver/common.py` differs from the frozen copy in one line (a local path).
The three key values set from context are part of the frozen key.

## What the letters say
After Prince János Kemény was killed in January 1662, his son Simon led what was left of the party that looked to Vienna against Mihály Apafi, the prince the Ottomans had set up. Imperial garrisons held Kolozsvár and Szamosújvár.
- **R4947.** Simon Kemény tells Ebeni that the relief has not come through no fault of his, that he is working for it day and night, that the paid men at Szamosújvár must be kept, and that Ebeni should pay them this once from his own purse against repayment. The German officers spoil his case at court: the commandant of Kolozsvár has written twice that the Turk has stopped shooting and wants to leave.
- **R4945.** Ebeni tells Bánffy that Apafi has tried to win him over through László Rhédey and Ferenc Keresztesi, and that he put them off. The camp knows everything through agents at Bánya. He has food for two or three months but little wine, suffers insults and losses from the Germans, and does not expect them to hold Kolozsvár: they are building wagons night and day. The Germans at Bethlen plunder the Emperor's own supporters.
- **R4946.** Ebeni hopes for the Germans, but little from "the bishop's" coming. Most of the letter clears up a family quarrel: he denies having warned Simon Kemény not to write to Péter Kemény. He asks Simon to send Péter a *clavis*, a cipher key.

**Checks from outside.** Küçük Mehmed Pasha wrote to Simon Kemény from the camp before Kolozsvár on 11 June 1662, and Ebeni wrote to Mihály Teleki from Szamosújvár in September 1662, on a cover that names "Bánfi Dienes" and speaks of his spent provisions, his wine and the commandant of Kolozsvár (*Régi magyar levelestár* nos. 210 and 211). Neither was used for the key.

**People.** The Bánffy of R4945 is taken to be Dénes Bánffy: the cover reads "Banfi Dienes" or "Dijenes", and the September letter spells him "Dienes". "Bánya" is taken to be Nagybánya. "Medgyes" may be Aranyosmeggyes in Szatmár rather than the Saxon town, since Huszt is near and Apafi held Transylvania; the letter does not say. "The bishop", "Oprat" and "Jonak" are not identified.

## Who read them before
A modern hand, not identified, wrote in pencil on the originals: "Edes Ebenyi uram" over the first signs of R4947, a date "1662-1663", and "Ebeni István levele" and "Ebeni István írta" on the others. That reader had at least the greeting and the signatures. No full reading or edition was found: the catalogue vetting of 18 Dec 2026, two web searches, and Benedek Láng's *Real Life Cryptology* (2018), whose appendix lists cipher letters between Teleki and Ebeni, Simon Kemény and Bánffy in *Teleki Mihály levelezése* but none from the Benigni collection. *Teleki Mihály levelezése* II (1661-1663) was not opened.

## Conventions
Readings keep the spelling the key gives (z for sz, cz for cs, i for j, no long vowels). A stands where the standard language has o in several words of R4947 (azak, gyalagok); it is left as written. `count_words.py` counts every cipher word with a bracket as a hole; clear words are not counted. `decrypt.py` writes the unedited output, `replay.py` checks the readings against it.

## Corrections in the readings, each counted as a hole
| place | key gives | read as | ground |
|---|---|---|---|
| R4947 E06 | no | [j]o | crossbar of the i sign missing |
| R4947 E08-09 | szamos ud?vari | Szamosujvari | sign under a blot; "szamos uivari" in E15-16 |
| R4947 E13 | maga ebl | magaeb[o]l | one sign left out by the writer |
| R4947 E19, E22, E24 | alol, min, egyestet | alo[la], min[d], egyestet[ni] | line ends lost at the edge, crease or in a blot |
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
- 3 (R4945 A30, "zaz") - read: 3; checked: image, decode; the key gives zaaz.
- ofn (R4945 A10, "olt") - read: ofn; checked: image, decode; clear as signs, but the sense is not certain ("the two Olt countries", or a slip for olah, the two Romanian lands).

## Remaining gaps
- R4947: seven words with a sign under a blot, blurred, faint or lost at the edge, and three with a slip of the writer (E06 two, E13) - blocker: illegible on DECODE's photographs; a new photograph of the leaf, or the leaf itself, would settle the first seven.
- R4945: tears in the last two lines (tizen, kegemed) - blocker: needs-physical-access, and probably lost.
- R4945: "születnenek", "el", "elevalottanak", "olt" are clear as signs but not sure in sense; "zaaz" and "zolaaia" are slips - blocker: no-key-material (the key is complete; only a parallel text or a specialist in the period's Hungarian would help).
- R4946: "kemeiy", a slip of the writer - blocker: none can lift it; the name is not in doubt.
- Clear words of R4945 lines A01-A02 and R4946 D17-D19 are read in part; they are not cipher and are not counted - blocker: illegible to this reader; someone used to the hand could read more.

## Escalation
- [x] siblings: the key sheets R4950, R4951, R4953 and R4954 of the same collection were looked at: figures, or in R4954 a different set of signs. R4944 is a figure cipher (`targets/benigni05`); R4943 and the other letters are figure ciphers as catalogued.
- [x] clear-pages: covers and outer sides read; they give the names and the pencil notes only.
- [x] known-keys: none in these signs in this repository (teleki1678 uses figures; kemeny1628's R4933 uses letters).
- [x] print: see "Who read them before"; *Teleki Mihály levelezése* II not opened.
- [x] key-rebuild: complete for the 26 signs that occur.
- [x] retry: every doubtful sign looked at again on enlarged crops, 21 Dec 2026.

## Sources and credits
- Photographs: DECODE database (de-crypt.org), records 4945, 4946, 4947, from the Romanian National Archives, Sibiu. They are not included here.
- Letter model: *Régi magyar levelestár, XVI-XVII. század*, ed. Emil Hargittay, Hungarian Electronic Library, https://mek.oszk.hu/06200/06208/.
- Benedek Láng, *Real Life Cryptology: Ciphers and Secrets in Early Modern Hungary* (Amsterdam University Press, 2018), open access.
- Catalogue entry 11319 and its vetting: Daniel Bourdeau, 18 Dec 2026.
- Work by Andrew Beling with AI agents (Claude Opus 5.6), 21 Dec 2026. No person has checked the transcription, key or readings yet.
