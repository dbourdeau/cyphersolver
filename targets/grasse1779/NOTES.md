# Grasse and Bouillé, 31 March 1779: the same war plan in the "cipher of 1777" (ANOM COL C8 A 76 fol. 191)

Status: in progress. No write-up yet: the one test that passed was the third on the same held-out page, a test on a further letter did not reach the bar (26 Dec 2026), 46 groups of the leaf have no value in the published key, and no key replay has been run.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Split from targets/grassebouille1779 on 26 Dec 2026 (one key, one entry; Lasry, 14 Oct 2026). Fol. 196 (4 August 1779), the same memorandum in Bouillé's code, stays there: a different cipher. Work by Brice Dudout (Europe chiffrée), with AI agents, first added on 28 Oct 2026.

## Document

Archives nationales d'outre-mer, COL C8 A 76 fol. 191, images FRANOM23_C8A_076_0300-0308 (IREL record https://recherche-anom.culture.gouv.fr/ark:/61561/zn401eyzzxyw; images not included, by choice; ANOM allows free reuse of the public data in the documents it holds, with the credit "Archives nationales d'outre-mer (France)", date, reference, author and title, and with the content left unaltered (decision 2018-1, quoted in its letter to the contributor of 23 Nov 2026)). A duplicate of 31 March 1779. The margin reads "Chiffre de 1777 — La Martinique" and "C'est le duplicata du projet de MM. de Grasse et de Bouillé". No decipherment of the time on these images was found.

The leaf keeps the returns announced in the text: landing troops (2,600), siege and field artillery with amounts in clear, and the composition of the squadron (17 vessels, 9,330 men, numbers spelled out in cipher). The squadron table has three frigates and four storeships, the text four and three; both make 17. The clear amounts of images 0305-0307 add to the three totals written on the leaf, 142,464; 669,094; 1,034,494 pounds (added again from the transcription on 26 Dec 2026).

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

**This is not an independent test.** K6 is the third key tried on the same page. After the second try the analyst knew the seven numbers of the page that had no value and what the gloss gives for them. Three of them entered K6 (370 "mu", 788 "ac", 670 "circonstances"), admitted because they align with sure words of fol. 196; without them the word score would be about 0.845, under the bar. The other four (314, 837, 315, 678) are still not in the table. A test on a new passage was run on 26 Dec 2026: next section.

The protocol, the held-out transcription and the scripts are with the contributor, not in this repository, so the order "frozen, then measured" rests on the contributor's record. The K6 run was repeated on the contributor's files on 26 Dec 2026 with the same figures.

## Second passage: Grasse's letter of 4 April 1779 (26 Dec 2026), bar not reached

The maintainers pointed to a clear text of this letter (C8 A 78 fol. 1, "Chiffre de 1777") in E. Lerville, Revue historique des Armées 28-3 (1972), pp. 40-41. Its cipher was already in `targets/martinique1778/cipher_f1_groups.txt`. Protocol and script were hashed before the article was opened (`validation/`). The bar is that of K7, the other test on running text: characters 0.85, words 0.75, both above 200 shuffled keys.

| key | numbers valued | words | characters | best of 200 shuffled keys (words / characters) | verdict |
|---|---|---|---|---|---|
| K6 | 491 of 560 | 0.661 | 0.723 | 0.138 / 0.201 | **not passed** |
| K6 without the 24 values whose record cites this letter | 456 of 560 | 0.588 | 0.659 | 0.116 / 0.213 | not passed |

K6 is far above chance and gives connected French over most of the letter, but it does not reach the bar. 69 of the 560 numbers have no value in it, and some values are only near forms.

Limits:
- Not blind: the maintainers' trial (0.70 of characters) was known. The contributor's agents also had this letter, in cipher, when the key was built; 24 values of K4 and K6 cite it beside fol. 191. The second row leaves them out.
- The print is a modern reading. It has "(défendu) ?" at one place (left out), and at another it prints "Dillon" where K6 gives bi-ro-n (533.485.400). It is not a decipherment of the time.
- The script gives 559 numbers for the contributor's own transcription (`validation/result.txt`). That is a parsing slip: it dropped a "519" followed by a colon. Both transcriptions have 560 numbers and differ at one place: line 5 of image 0001 reads 574 582 on the image, where `cipher_f1_groups.txt` has 674 682. With 574 582: 0.664 / 0.726. That file is not changed here.
- The printed text is not copied into the repository (1972, rights not checked). To repeat the run, type it from pp. 40-41 into a file: `python3 validation/test_k6_grasse.py key_codeM_K6.tsv ../martinique1778/cipher_f1_groups.txt FILE`.

No value was added to K6 from the printed text. It can supply several (519 = nous, for one); a key that takes them needs a new number and another passage to test it.

## Reading

`f191_codeM_reading.txt` ({x} probable, [x] restored by sense, ‹n› unresolved, one word per number, <...> clear in the original); `f191_codeM_transcription.txt` (2,367 groups, 359 distinct); `f191_translation.md`, English, with the same holes marked (26 Dec 2026, by an AI model, not checked by a person).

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
- an independent test of K6 that passes - blocker: workable; the letter of 4 April 1779 did not reach the bar. Lerville (p. 41) says that Bouillé's letter of 31 March 1779 was sent in this code too, and prints its text (pp. 39-40); its cipher original in this code has not been located

## Escalation

- [x] siblings: neighbouring and contemporary ciphered pieces of ANOM C8 A 77-81 and C8 B 15 were sorted by code on 28 Oct 2026; no further deciphered piece in this code was found. Grasse's letter of 4 April 1779 (C8 A 78 f. 1) is in the same code; it sends the memorandum and was used as a test (above), but is not part of this entry
- [x] clear-pages: no decipherment on the images of fol. 191
- [x] known-keys: Bouillé's code (K6 of targets/bouille1778) does not fit; no number has the same value in both tables
- [ ] print: Lerville 1972 read on 26 Dec 2026 (see below); other printed editions and Bouillé's papers not searched
- [ ] key-rebuild: the 41 unvalued numbers
- [ ] retry: after any of the above

Prior work: Edmond Lerville, "Rivalité Marine-Armée de terre à la Martinique en 1779 vue à travers les documents chiffrés", Revue historique des Armées 28-3 (1972), pp. 33-52, https://www.persee.fr/doc/rharm_0035-3299_1972_num_28_3_8627 (pointed out by the maintainers), had already read letters in this code. He prints the two letters that sent this memorandum, Bouillé's of 31 March 1779 (pp. 39-40) and Grasse's of 4 April (pp. 40-41), and says (p. 33) that he worked from papers of the port of Brest and the national archives, a code of the Navy of 1779 among them. He does not print the memorandum.

Web searches of 28 Oct and 26 Dec 2026 found no decipherment of the memorandum. The inventories of the Archives nationales (Marine B4), the BnF and ANOM, consulted by the contributor on 14 Nov 2026, report no plain copy. AN Marine B4 195 is catalogued as holding Bouillé's keys of 1778-1782; it has not been seen, and it is not known whether it holds this one.

The same memorandum, the contributor's French write-up of it included, is on the contributor's own site: https://bdudout.github.io/europe-chiffree/en/documents.html#grasse-bouille-1779.

Note: targets/damas1787 (NOTES, profile and further page) cites this leaf under its old place, "grassebouille1779 code M".
