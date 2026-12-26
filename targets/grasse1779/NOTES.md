# Grasse and Bouillé, 31 March 1779: the same war plan in the "cipher of 1777" (ANOM COL C8 A 76 fol. 191)

Status: in progress. No write-up yet: the one test that passed was the third on the same held-out page, 46 groups of the leaf have no value in the published key, and no key replay has been run.

Split from targets/grassebouille1779 on 26 Dec 2026 (one key, one entry; Lasry, 14 Oct 2026). Fol. 196 (4 August 1779), the same memorandum in Bouillé's code, stays there: a different cipher. Work by Brice Dudout (Europe chiffrée), with AI agents, first added on 28 Oct 2026.

## Document

Archives nationales d'outre-mer, COL C8 A 76 fol. 191, images FRANOM23_C8A_076_0300-0308 (IREL record https://recherche-anom.culture.gouv.fr/ark:/61561/zn401eyzzxyw; images not included, no reuse licence found). A duplicate of 31 March 1779. The margin reads "Chiffre de 1777 — La Martinique" and "C'est le duplicata du projet de MM. de Grasse et de Bouillé". No decipherment of the time on these images was found.

The leaf keeps the returns announced in the text: landing troops (2,600), siege and field artillery with amounts in clear, and the composition of the squadron (17 vessels, 9,330 men, numbers spelled out in cipher). The clear amounts of images 0305-0307 add to the three totals written on the leaf, 142,464; 669,094; 1,034,494 pounds (added again from the transcription on 26 Dec 2026).

The text is that of fol. 196 with small changes of wording ("Projet remis à la cour par" / "Projets remis par"; "des entreprises des Anglois" / "des entreprises angloises") and revised tables in August: 64-gun ships (60 here), corvettes 195 men (200), storeships 300 (400), total 9,220 (9,330).

## Cipher and key

A numerical nomenclator, the "cipher of 1777" (called code M in the work notes), about 850 numbers; 688 = de, 656 = le, 508 = s. It is not Bouillé's code of fol. 196: of the 519 numbers of key.tsv there and the 404 here, 240 occur in both tables and none has the same value (compared on 26 Dec 2026).

- K2, 267 values from the minister's dispatches deciphered between the lines at the time (C8 A 77 fol. 31, 20 March 1778, images 0049-0051; fol. 43, image 0072).
- K4 = K2 + 81 values from the numbers and sums of the tables of fol. 191, each attested at least twice.
- K6 = K4 + 56 values from aligning fol. 191 with the reading of fol. 196 (words marked sure there only), and one correction (119 = "o"). 404 values: `key_codeM_K6.tsv`.

K6 was frozen before its test, SHA-256 f6b50eea74d91b08d45fb64ea1588da24f7e90be256674e5f8960c32ac15a1b2. That hash is of the contributor's local file, which has a header line and a column of provenance; `key_codeM_K6.tsv` here holds the same 404 numbers and values without them, so its own hash differs.

## Validation, and its limits

Held-out text fixed in advance: the last deciphered page of the dispatch of 20 March 1778 (C8 A 77 fol. 31, image 0052, 71 groups), not used to build K2, K4 or K6.

| key | words | characters | best of 200 shuffled keys (words / characters) | verdict (bar: both 0.85, above the controls) |
|---|---|---|---|---|
| K2 | 0.775 | 0.708 | 0.056 / 0.292 | failed |
| K4 | 0.859 | 0.790 | 0.042 / 0.251 | failed |
| K6 | 0.887 | 0.872 | 0.028 / 0.185 | passed |

**This is not an independent test.** K6 is the third key tried on the same page. After the second try the analyst knew the seven numbers of the page that had no value and what the gloss gives for them. Three of them entered K6 (370 "mu", 788 "ac", 670 "circonstances"), admitted because they align with sure words of fol. 196; without them the word score would be about 0.845, under the bar. The other four (314, 837, 315, 678) are still not in the table. A test on a new passage in this code is owed; none has been found.

The protocol, the held-out transcription and the scripts are with the contributor, not in this repository, so the order "frozen, then measured" rests on the contributor's record. The K6 run was repeated on the contributor's files on 26 Dec 2026 with the same figures.

## Reading

`f191_codeM_reading.txt` ({x} probable, [x] restored by sense, ‹n› unresolved, one word per number, <...> clear in the original); `f191_codeM_transcription.txt` (2,367 groups, 359 distinct).

Count over words written in cipher, sure words only: **1,218 of 1,303 = 93.5%**; 38 probable, 20 restored, 27 unresolved. Read in part.

How this differs from the figure of 28 Oct 2026 (1,299 of 1,326 words "read in their sense", 98.0%; 1,243 certain):

- probable and restored words are holes under the rule of 19 Nov 2026;
- 20 "idem" and 3 "etc." of the tables are in clear in the original, and were counted as cipher words; now marked <...> and left out (1,326 -> 1,303);
- two words written as sure rest on a number with no value in K6, and are now marked probable: {octobre} (625) and {intelligences} (125). Fol. 196, in the other code, has "à la fin d'octobre" at the same place, itself marked probable there.

The published key does not give the whole reading. 46 groups (41 numbers) of the leaf have no value in K6 (2,321 of 2,367 groups valued). The words at those places are unresolved, probable or restored in the reading: their values come from the sense and from fol. 196, and are not in any key file here. No word-by-word replay of the key against the reading has been run (no `replay.py`).

The reading_review (grade B) is the one of 2 Nov 2026 by Claude Opus 5.5, made when both leaves were one entry; it predates the recount.

## Remaining gaps

- 27 unresolved words - blocker: workable; most are numbers met once. A further letter in this code with its clear text, or the period key, would settle them
- 38 probable and 20 restored words - blocker: workable; the same
- an independent held-out test of K6 - blocker: no-key-material; no other deciphered piece in this code has been found

## Escalation

- [x] siblings: neighbouring and contemporary ciphered pieces of ANOM C8 A 77-81 and C8 B 15 were sorted by code on 28 Oct 2026; no further deciphered piece in this code was found. Grasse's letter of 4 April 1779 (C8 A 78 f. 1) is in the same code and is not part of this entry
- [x] clear-pages: no decipherment on the images of fol. 191
- [x] known-keys: Bouillé's code (K6 of targets/bouille1778) does not fit; no number has the same value in both tables
- [ ] print: see below; printed editions and Bouillé's papers not searched
- [ ] key-rebuild: the 41 unvalued numbers
- [ ] retry: after any of the above

Prior work: web searches of 28 Oct and 26 Dec 2026 found no decipherment. The inventories of the Archives nationales (Marine B4), the BnF and ANOM, consulted by the contributor on 14 Nov 2026, report no plain copy. AN Marine B4 195 is catalogued as holding Bouillé's keys of 1778-1782; it has not been seen, and it is not known whether it holds this one.

The same memorandum, the contributor's French write-up of it included, is on the contributor's own site: https://bdudout.github.io/europe-chiffree/en/documents.html#grasse-bouille-1779.

Note: targets/damas1787 (NOTES, profile and further page) cites this leaf under its old place, "grassebouille1779 code M".
