# Bouillé 1778: the governor of the Windward Islands to the minister of the Navy, Martinique, 17 Sept and 5 Dec 1778

Status: read in part (18 Nov 2026, recounted over cipher words, sure words only: no. 238 109 of 116, 94.0%; no. 259 and returns 288 of 301, 95.7%). Was read (Brice Dudout, 28 Oct 2026; two letters and both attached returns, 455 of 458 words read in their sense, 437 certain, 11 probable, 7 restored, 3 unresolved; Daniel Bourdeau's 95% rule).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Contributed by Brice Dudout (Europe chiffrée), 28 Oct 2026. Not in the catalogue. Published write-up:
https://bdudout.github.io/europe-chiffree/en/documents.html#bouille-1778

## Documents

Archives nationales d’outre-mer (Aix-en-Provence), COL C8 A 77, fol. 88 (image FRANOM23_C8A_077_0141) and fol. 101 (images 0162–0164); IREL records: “Lettre chiffrée non décryptée”; “Lettre et pièces jointes chiffrées non décryptées”.
17 September 1778 (no. 238, duplicate) and 5 December 1778 (no. 259, with a return dated 9 December). Fort-Royal (Martinique) → Versailles.
Sender: François-Claude-Amour, marquis de Bouillé, governor general of the Windward Islands. Recipient: Antoine de Sartine, Secretary of State for the Navy.
Images not included (IREL, no reuse licence found).

Ten days after taking Dominica from the British (7 September 1778), the governor general of the Windward Islands writes in cipher that he lacks men to attack other islands; in December he sends the ciphered return of the new garrison. Both letters are marked “not decrypted” in the inventory of the Archives nationales d’outre-mer. They can be read with Bouillé’s cipher table, rebuilt from five other letters of 1779 deciphered in pencil between the lines.

## System and key

Bouillé’s cipher, 1778–1782: a numerical nomenclator of about 850 numbers, syllabic, with homophones (361 = de, 250 = l’, 607 = le, 817 = s) and code names (267 Martinique, 428 Guadeloupe, 138 Dominica). Different from the table of the minister’s dispatches.

Key built only from the pencil glosses of Bouillé's 1779 letters (ANOM COL C8 A 78: fol. 3 no. 173 and no. 175 with its return; fol. 31 no. 281; fol. 144 no. 372 complete; fol. 123 no. 363), 4,991 groups; frozen as K6 (490 values, SHA-256 5734496ac1c200a2e072cae6064b8deff8a21347586cebcfc39feef86650c56b). Numbers 163, 586 and 257 are nulls (they always fall where the sense is complete without them). An archivist's pencil note on C8 A 78 fol. 3 says these letters were deciphered "thanks to the key at the beginning of register Marine B4 195" (Archives nationales); that period table has not been consulted yet.

## Validation

Two passed validations on held-out letters, criterion fixed in advance (>= 0.85 of words and of characters, above the max of 200 permuted control keys). (1) Frozen K4 (379 values) on the glossed letter C8 A 78 fol. 123, no. 363, 11 Oct 1779 (104 groups): 0.865 / 0.850; controls max 0.038 / 0.165. (2) Frozen K6 (490 values) on letter no. 415, C8 A 79 fol. 70, 24 May 1780 (190 groups), against its modern translation (fol. 69v, image 0106): 0.894 / 0.897; controls max 0.182 / 0.174. Two earlier validations with less material failed (0.710 and 0.840 of characters) and are kept in our records. The second return checks against its own row and column sums (total 4,057 present) and agrees with the first.

## Reading

First published decipherment, to our knowledge. Published under Daniel Bourdeau’s rule: 95% of the words read in their sense. For the two letters and the two attached returns (458 words): 455 words read in their sense (99.3%), of which 437 certain (95.4%), 11 probable {x} (2.4%) and 7 restored from the sense [x] (1.5%); 3 unresolved ‹…› (0.7%), all in the heading and the note of the second return: ‹Mote›, ‹366›, ‹vise›. Update of 28 October 2026: second return (image 0164) added, key enlarged and validated a second time.

Files: `transcription.txt`, `decryption.txt`, `reading.md`, `translation.md`, `key.tsv`.

## Notes

- Context. Bouillé took Dominica on 7 September 1778; the letter of 17 September explains why he went no further: he was 817 men short, and every island taken needed a garrison. The first return shows how the Dominica garrison was made up: line troops, Bouillé’s Volunteers (a corps raised in the islands), artillery, militia and men of colour; the second gives the state of the whole Martinique army (4,057 present, 1,031 short of establishment, 45 dead in November).
- Checked by the sums. First return: 26 + 13 = 39; 64 + 81 + 67 = 222; 104 + 4 + 280 + 197 + 145 + 81 + 39 + 222 = 1,072. Second return: every row and column checks (e.g. Auxerrois 1,074 + 1 + 131 + 4 = 1,210; Martinique 1,002 + 93 + 197 = 1,292; dead 13 + 9 + 19 + 3 + 1 = 45), and the two returns agree: detached to Dominica, Viennois 280 and Martinique 197 in both; artillery 16 + 10 = 26 supplied by Martinique. Two encipherer’s slips, repaired by the totals: Viennois “sept cent quatre-vin” = 783 (total 3,188 and row total 1,169); shortfall “quatre onze” = 411 (total 1,031).
- Probable words {x}, with justification. {impatience}: d’+667.665.ti.en.ce; 665 = pa is glossed; 667 = im not attested, the only possible word. {vuide}: vu+568, 568 not attested (period spelling of “vide”). {effectifs}: 594.538.345.ti.f.s; 594 = ef and 345 = c are glossed; 538 is otherwise “sept”: probably a slip. {incessamment}: 260 is not glossed, but the modern translation of letter no. 415 (C8 A 79 fol. 70) renders it “incessamment” (“je compte envoyer 260 à la Grenade”); same position here. {réglées}: ré.26.ées, 26 = gl not attested. {J’ai}: 208, not glossed; opening formula (in clear in no. 238); same number before “attendu” in Damas, 1787. {couleur}: co.108.leur, 108 = u not attested. {huit}: 479.585, 479 = hu glossed, 585 is otherwise “qu’”: homophone or slip. {morts}: 309.707.817, 707 = rt not attested. {envoyés}: 23.683.817, 683 = voyé not attested.
- Words restored [x], with justification. [ministre]: “le 495.re de la guerre m’a annoncées”; the only possible reading. [sans]: 481, not attested; “ne pouvant y mettre une garnison 481 dégarnir la Martinique”; 431 = sans is glossed, 481 would be a homophone. [fin]: “approchent de leur 678”. [Gens]: “701 de couleur”. [gt-trois], [cent]: words left out by the encipherer, given by the totals (above).
- Nulls and unresolved numbers. 163, 586 and 257 are nulls: they always fall where the sense is complete without them (“163 congédiés”, “dé·586·sertés”, “163 total 586”, “Martinique 257: 197”; in letter no. 415: “l’état 163 586 de la situation”). Unresolved: ‹Mote› (309.398, heading of the block “… during the previous month”, probably “movements” or “losses”); ‹366› (in “sick sent 366 to France”); ‹vise› (331.305, in the note “un ‹vise› dans l’artillerie et un gentilhomme renvoyé”).
- Prior work and the period key. The documents are marked “not decrypted” by the inventory; no decipherment on the images or the neighbouring leaves; nothing in Daniel Bourdeau’s repository (28 October 2026). An archivist’s pencil note on C8 A 78 fol. 3 says the 1779 letters were deciphered “thanks to the key at the beginning of register Marine B4 195” (Archives nationales): this period table has not yet been consulted.

## Read share over cipher words only, sure words only (18 Nov 2026)

Rule applied as written in PR #728 (owner's decision of 16 Nov 2026, README Conventions "The read share counts cipher words only"): the share is counted over the words written in cipher, sure words only; a word marked probable {x}, restored [x] or unresolved ‹x›, or carrying one such letter, is a hole; holes are counted by words.

Counted per letter on `reading.md`, elisions as two words (d'impatience = 2), the clear marked ‹clear: …› left out:
- **no. 238, 17 Sept 1778 (f. 88): 116 cipher words, 109 sure, 7 holes** ({impatience}, {vuide}, {effectifs},
  {incessamment}, {réglées}, [ministre], [sans]): **94.0%**, under the bar -> **read in part**;
- **no. 259 with its two returns (f. 101): 301 cipher words, 288 sure, 13 holes: 95.7%**, stays read.

The target goes **read -> read in part** because no. 238 is under the bar. The reading's own total (437 certain of 458
words, 95.4%) is not split by letter, and its 458 differs from the 417 counted here (the reading's unit is not stated);
on either count no. 238 alone is under 95%. One reviewer, counted by a script and checked by eye; no image re-read.
`research/reading_audit/v10_relabel.py` (PR #728 branch) does not reproduce this count: it does not treat {x} or ‹x› as holes, and this reading declares no cipher or clear markup.

The cipher-word recount in the profile counts elisions as two words. The Partyet recount counts an elision as one word.
