# isabella1523: a cipher postscript from Mantua, September 1523 (ASMn, Archivio Gonzaga, b. 2127, c. 574), key taken from the clear text of the time (c. 573)

Status: no write-up. **The text was already known at the time**: c. 573, the leaf before, has the same postscript in clear. New here: the transcription of the two leaves, the key set out from the pair, and a test of it on lines kept apart. No new reading is claimed.

Contributed by Brice Dudout, with Claude agents (claude-opus-5-6; two second copies by claude-sonnet). No person has checked the signs against the images.

## Documents

Archivio di Stato di Mantova, Archivio Gonzaga, b. 2127, on IDEA Letters (Isabella d'Este Archive, CINECA), [c. 574](https://idealetters.hpc.cineca.it/B2127/D574) and [c. 573](https://idealetters.hpc.cineca.it/B2127/D573).

- **c. 574 recto**: 15 lines, "Posta" and some clear words, the rest in cipher; 434 cipher signs of 35 kinds; eight of them blotted, scraped, struck out or doubtful, in {..} in `transcription.txt`. No date, no signature.
- **c. 573 recto**: 17 lines, all in clear. The same text with small differences of wording: *segnor* for *signor*, *facto* for *fatto*, *a v. ex.* for *ad essa v.s.*, *quantita* and *summa* in the other order, and no *uno* after *secretamente*. Because of these it may be a draft or a fair text made beside the cipher rather than a decipherment of c. 574; which of the two was not settled.
- **Date and people** (inferred, not written on the two leaves): they lie between c. 572, headed 18 September 1523, and c. 576, of September 1523, both from Mantua, signed "Mater Isab. Marchionissa Mantue" and addressed to her son. So the writer is probably Isabella d'Este, the addressee Federico II Gonzaga, the date about the middle of September 1523. Leonello is probably Leonello Pio of Carpi, Renzo probably Renzo da Ceri; neither was checked in the literature.

Images were read in a browser, page by page. One attempt to fetch them by script was refused by the server (403) and was not repeated. The site's guide says that all contents may be consulted freely; no reuse licence was found, so no image is reproduced here.

## System (`key.tsv`)

One sign, one letter, written without word division, with clear words between.

- **a, e, i and o have two signs each**; u and the consonants one.
- **Doubled letters have signs of their own**: ll, gg, nn, bb, mm, rr, uu, ff, one for cch (or cc, ch) and one for ct (or tt).
- **q** has its own sign, followed by the sign for u.
- **3** has no letter. It stands seven times, always at the end of a word or phrase, like a stop.
- **infinito**, in clear, stands where c. 573 has *segnor* (*il infinito Renzo*). It looks like a cover word.

No sign for x was met. Nine signs occur only once (`uses` in `key.tsv`).

## Test

Protocol, script, key and copies were hashed before the measure (`verification/frozen/`, 26 December 2026). A program learned the key from lines 1-8, starting from an empty table; lines 9-15 were kept from it. The key was used exactly as the program wrote it.

| on lines 9-15 | letters agreeing with c. 573 | best of 200 shuffled keys |
|---|---|---|
| first copies (the one planned measure) | **130 of 139, 0.935** | 0.305 |
| second copies (descriptive) | 130 of 140, 0.929 | 0.308 |

The bar set before was 0.85, and 0.30 above the best control: met.

Limits:

- **The held-out lines were not unseen.** The agent that made the first copies had both leaves in view and had matched them by eye before the protocol was written. The second copy of the cipher was made by another agent from the shapes alone, without c. 573.
- The hashes are local; nothing was posted before the measure.
- Some of the nine misses are differences of wording between the two leaves, not faults of the key.
- After the test, eight values were corrected and two added (`status` in `key.tsv`). Most rest on one place each, and the test says nothing for them.

## Transcription doubts

The two copies of c. 574 differ in one plain sign (H or HX, line 1), in E or EE four times, in TH or B once (line 15), and in the blots. All were looked at again enlarged; the first copy, hashed before the comparison, was not changed.

- HX (line 1, *signor*) - read: HX; checked: image; extra strokes seen
- EE (lines 3, 6 twice, 9) - read: EE; checked: image, decode; rounded back and raised top in lines 3 and 6; less clear in line 9, where it stays `{EE?}`
- TH (line 15, *mancara*) - read: TH; checked: image; closed oval with a bar
- sign after S (line 1, *mandato*) - read: struck out by the writer; checked: image; no letter wanted
- m2 (line 2, *come*) - read: `{m2?}`; checked: image; faint; e is wanted, and m2 is ff in line 10: not settled
- blots (line 3 HX, line 6 HX, line 7 R and B) - read: as marked; checked: image; each agrees with c. 573
- sign before TH (line 9, *fantarie*) - read: `{B?}`; checked: image; scraped, not legible; t is wanted
- c. 573 line 11, word before *ha voluto* - read: `[...]` in both copies; retouched

The two copies of c. 573 agree on every word except *el* or *il mantuano* (line 4), *dannificar* or *damnificar* (line 4) and how abbreviations are written out; *le* before *fantarie* (line 10) is blotted and was left open in the first copy. They were made from the same screen captures.

## Prior art (26 December 2026)

- Repository, issues and pull requests, by shelfmark and names: nothing on this leaf. IDEA Letters is named once, as not searched (`research/milan_archives`).
- Tomokiyo, [Ciphers of Isabella d'Este (1510)](http://cryptiana.web.fc2.com/code/isabella.htm): two other alphabets, of Donato de Preti and Jacopo d'Atri. Neither is this one.
- `mantua1524` (Vat. lat. 8214) and pull request #4150 (Vat. lat. 8213, 1517): other signs.
- **DECODE**: the 26 records of Mantuan key sheets (b. 423, R7858-7873 and R7878-7887) were opened, but without a login only thumbnails show, too small to compare signs. Nine list both letters and graphic signs (R7858, 7859, 7860, 7863, 7864, 7865, 7878, 7882, 7883) and so does R7887. **The original key sheet may be among them.** Bb. 424-425 were not seen.
- One web search for the letter: nothing. Luzio's and other editions were not read through.

## Same source, not taken further

b. 1893, cc. 413, 414 and 418 (Augsburg, April 1510) are in cipher with a gloss of the time between the lines. By eye, on c. 418, the alphabet is the one Tomokiyo published in 2018 from Donato de Preti's letter of 9 March 1510. Not transcribed.

## Remaining gaps

- the ten signs whose values were set or corrected after the test, one to three uses each - blocker: workable; another letter in this cipher, or the key sheet, would settle them
- the original key sheet - blocker: workable; DECODE b. 423 with a login, or bb. 423-425 at Mantua
- other pages of b. 2127 in this cipher - blocker: workable; the busta was not paged
