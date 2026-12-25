# eck1533: Leonhard von Eck to Philip of Hesse, three cipher letters of 1533 (catalogue 563)

Status: read; key recovered from ciphertext-only (25 Dec 2026). 528 of 547 cipher words (0.965): 26 August 215 of 225 (0.956), 8 September 149 of 155 (0.961), 26 October 164 of 167 (0.982). Contributed by Jacob Houtrouw with Claude Opus 5.6 (issues #3694 and #3700, CC BY 4.0).

## The letters

Hessisches Staatsarchiv Marburg, Best. 3 (Politisches Archiv Landgraf Philipps), online at digitalisate-he.arcinsys.de:

- 26 August 1533: Nr. 1450, f. 113r and f. 113v (scans 0120 right, 0121 left). Partly in clear.
- 8 September 1533: Nr. 1450, f. 123r (scan 0129 right).
- 26 October 1533: Nr. 1452, f. 101r (scan 0104 right), cover address on f. 101v.

This is another key than the one of `../eck1532` (key sheet of 11 February 1532). No letter is signed. The contributor gives Eck as the writer because Philip's answer to the first begins "Lieber Doctor Egk", and because a later letter in the same cipher is signed "Egk" in the chancery's copy.

## The year

The leaves of Nr. 1450 carry only the day and month and are bound among papers of 1532. The contributor's evidence for 1533: Philip's draft answer of 4 September 1533 to the August letter (Nr. 1452, f. 67), King John of Hungary's offer of 18 July 1533 (Muffat 1857, no. 129), and the English envoy at Munich in September 1533 (*Letters and Papers, Henry VIII*, 6, no. 1115). The October letter has its year in clear.

## The key

`key.tsv`: 56 signs for letters and double letters, 16 for words and names, one null. It was made from the August letter alone by annealing (43 of 48 starts ended on the same key; six signs valued by reading). It then read the September letter unchanged. Afterwards the contributor found the original key sheet (Nr. 1452, ff. 52r and 53r, July 1533): 49 of 50 values agree, one sign was corrected (psi is p, not b), and it gave the signs for *ist*, nn and a second w. The solver is not in the repository; its figures are as reported.

## Earlier decipherments

- Nr. 1452, f. 74r is the chancery's clear copy of the September letter. The contributor found it after the reading and reports all 155 cipher words there, with other spelling.
- A clerk wrote letters over the first eighteen signs of f. 113r; they agree with the key.
- The AI Relay (Google Gemini), working with William L. L. Williams V, had located the cipher letters of Nr. 1450 and reported on those of 26 August and 8 September, dated 1532 there, on 18-19 December 2026 (`../eck1532/PRIOR_ART.md`). No decipherment of them is recorded there.
- None found for the August and October letters. Heyd, *Ambrosius Volland* (1828), p. 105, prints the terms of the contract that the October letter proposes (200 and 200 gulden, for life).

## Checks

- `python decode.py --check`: the key applied again to all 104 lines gives the text of the issues.
- Not checked in the review: the signs against the scans, the key sheet, the chancery copy, the printed books.

## Transcription doubts

Both readings of each page are by the same model: about 99% of some 1,600 signs agree in the two letters of Nr. 1450, 704 of 716 in the October letter. A and B = letter of 26 August, C = 8 September, O = 26 October. "Contributor" = the contributor's AI model on enlarged images; the reviewers of the contribution did not open the scans; for the project's own separate transcription see "Independent re-reading in this project" below. The two transcriptions have not been compared sign by sign.

- seven words at line ends in the fold or under a blot (A07, B03, B04, B05, B07, B20, B24) - read: Tha[nn], peista[nd], pos[t], her[czog], unbedach[t], daselb[s], gened[iger]; checked: image (contributor), decode; the last letters are supplied, holes in the count
- the sign for t without its cross stroke (A10, A20) - read: ll by shape, t by sense (*francforter*, *peistand*); checked: image (contributor), decode; slips of the writer, holes
- single signs badly made or miswritten (A15, C02, C08, C12, C13, C17) - read: *wais*, *alher* (written with o), *auch* (written "aech"), *gleicher* (ch left out), *allerlei* (one syllable twice), *bedenken* (m at the end), *wie* (written "wia"); checked: image (contributor), decode; slips of the writer, holes
- three odd forms (O05, O17, O21) - read: *wue* for wie, *khadstadt* for Khandstadt (Cannstatt), *khmme* for khomme; checked: image (contributor), decode; as written, holes
- blotted or faded signs (O08, O13, O15, O18) - read: *mochte*, *khommen*, *sein*, *gewest*; checked: image (contributor), decode; the words are whole and counted as read

## Independent re-reading in this project (24 December 2026)

Before this folder landed, another session of the project (dbourdeau, PR #3843, closed as a duplicate) worked on the same two letters from the scans of Nr. 1450 (ff. 113r, 113v, 123r) and the key sheet of Nr. 1452 (images 55 and 56). What it adds:

- The key was recovered there separately, from the two words glossed above the first line of f. 113r ("welher gestalt") and from the ciphertext, and then checked against the sheet. It agrees that this is the key.
- Its count, by its own word division and with the plaintext in view: 214 of 229 words of the August letter and 149 of 155 of the September letter as the key gives them (363 of 384). This is not a blind test.
- It found neither the sign for Wirtenberg (six places) nor the sign for E.f.g. (thirteen places) on the Nr. 1452 sheet. Both values come from the context.
- Its doubtful places, for a later comparison: f. 113r L01, L03, L04, L09 (two), L13, L16; f. 113v M03 and B06-B07; f. 123r L01, L08, L12, L14, L15, L22.
- It names one more letter, Nr. 1452 f. 95 (October 1533, images 98 and 99), not transcribed here.
- It dated the letters 1532. The date 1533 given above has the better evidence and stands.

## Remaining gaps

- The last letters of seven words of the August letter - blocker: needs-physical-access; in the fold or under a blot.

## Escalation

- [x] siblings: three letters read with one key. The contributor reports chancery copies of Eck's letters of 14, 19 and 22 September, 14 October and 1 November 1533 in Nr. 1452.
- [x] clear-pages: the clear copy of the September letter found (Nr. 1452, f. 74r).
- [x] known-keys: the key of `../eck1532` does not fit; the key sheet of July 1533 found. Eck's letters of 1531 (`../eck1531`) are in a further key, the sheet of 17 December 1530.
- [x] print: Muffat 1857, Wille 1882, Heyd, Stumpf 1816 searched by the contributor; none prints the letters.
- [x] key-rebuild: done from the August letter.
- [x] retry: signs with a doubt looked at a third time (contributor).
