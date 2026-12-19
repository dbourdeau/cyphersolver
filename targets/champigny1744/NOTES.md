# Champigny 1744: cipher copy of Commodore Knowles's neutrality notice to the inhabitants of Dominica (ANOM C8 A 56 fols. 57-57v)

Status: read (17 Dec 2026, sure words only: 149 of 155, 96.1%, after the fol. 73 glosses and four digits re-read on a
blind sheet answered by one reader who knows the reading; 145 of 155, 93.5%, without the four digits; issue #2539).
Before: read in part (18 Nov 2026, recounted over cipher words, sure words only: 142 of 155, 91.6%). Was read (Brice Dudout, 28 Oct 2026; 154 of 155 words read in their sense, 142 certain, 7 probable, 5 restored, 1 unresolved; Daniel Bourdeau's 95% rule).

Contributed by Brice Dudout (Europe chiffrée), 28 Oct 2026. Write-up (to be published when the account is restored):
https://bdudout.github.io/europe-chiffree/en/documents.html#champigny-1744
Not in the catalogue; found through the ANOM inventory (IREL), which says of C8 A 56 fol. 54 "une partie de cette lettre n'a pas été décryptée".

## Document

Archives nationales d’outre-mer (Aix-en-Provence), COL C8 A 56 fols. 57–57v, enclosure of the letter fols. 54–56v; images FRANOM23_C8A_056_0103–0104 (IREL). Inventory: “Arrival of the English admiral Knowles at Dominica […] (in cipher, part of this letter has not been decrypted)”.
17 August 1744 (letter, duplicate); Knowles’s notice dates from July–August 1744. Fort-Royal, Martinique → Versailles (colonial office).
Sender: Jacques-Charles Bochart de Champigny, governor general of the Windward Islands (“Pour copie Champigny”). Recipient: Jean-Frédéric Phélypeaux, comte de Maurepas, secretary of state for the Navy.
Record: https://recherche-anom.culture.gouv.fr/ark:/61561/zn401utsvwe. Images not included (IREL, no reuse licence).

Summer 1744, the start of the Anglo-French war in the West Indies. Commodore Charles Knowles anchors at Dominica, then a “neutral” island, and circulates a notice: protection for inhabitants who stay neutral, four louis d’or for every deserter returned, treatment as enemies for anyone hiding his sailors. Champigny, governor general of the Windward Islands, sends a cipher copy to the minister with his letter of 17 August 1744. The letter was deciphered between the lines in Versailles; the enclosed copy never was (“part of this letter has not been decrypted”).

## System and key

Navy code for the Windward Islands (1740s): a numerical nomenclator of about 500 values (1–500), two-part (non-alphabetical), with syllables, letters and some words (205 Dominique, 474 Royal, 3 trois); several numbers for common syllables; numbers in clear underlined. Distinct from the 1761 code (Daniel Bourdeau, mercier1761), the d’Ennery form of 1765 and the Guiana code of 1744–1762.

`key.tsv` (K5) was built only from the contemporary interlinear glosses of six letters of Champigny of 1744
(C8 A 56 fols. 40, 44, 54-56v, 59, 63, 67; about 4,900 groups aligned automatically to the glosses), with four written
decisions on ambiguous groups (393 = i, 296 = ro, 465 = qu, 300 = fa), and frozen (SHA-256 db2f99ee1d2f3259...) before
the validation letter was opened. Comparison with other keys: key1761 (mercier1761) 0 agreements on 69 common groups;
key1765_ennery 1 on 256; Guiana code 1744-1762 (orvilliers1759/dudout) 0 on 150: a different code.

## Validation

Held-out glossed letter never seen before the freeze: C8 A 56 fol. 79 (17 Nov 1744), 566 groups, 263 gloss words.
Strict normalised measure fixed in advance (global letter-by-letter alignment of the decoded string to the gloss; a word
counts only if all its letters match and nothing is inserted inside it): characters 0.894, words 0.814. 200 control keys
(values shuffled between groups): at most 0.578 and 0.122. Criterion: >= 0.85 and >= 0.75 and above every control: met.
Three earlier validations with poorer keys (K1-K3, other held-out letters) had stayed below it (0.76-0.81 / 0.65-0.74).

## Reading

First published decipherment, to our knowledge. 381 cipher groups, 155 words. Published under Daniel Bourdeau’s rule: 95% of the words read in their sense. Here: 154 of 155 words read in their sense (99.4%): 142 certain (91.6%), 7 probable {x} (4.5%), 5 restored from the sense [x] (3.2%), 1 unresolved ‹…› (0.6%). Each probable or restored word is justified in the notes.

Files: `transcription.txt`, `decryption.txt`, `reading.md`, `translation.md`, `key.tsv`.

## Notes

- Context. Champigny’s glossed letter (fols. 54–56v) tells of Knowles’s arrival at the Grande Anse of Dominica with the Superbe (60 guns), two 50-gun ships and frigates, of his sailors deserting to Martinique, and of a feared attack on St Lucia; it announces “a copy of a writing which Mr Knowles circulated in Dominica to offer the inhabitants of that island a neutrality, which they did not accept”. That is our piece.
- Restored from the sense [x] (5). (1) [Knowles]: 381 251 326 110 217 301 = M. ‹251›-no-u-le-s; elsewhere Knowles is 381 25 326 110 217 (25 = K); 251 is probably a malformed 25. (2) [Majesté]: number 222, absent from all glossed letters; “Sa … Britannique” leaves only this word. (3) [arriver]: 13 55 335 300 130 = a-r-ri-fa-r; 300 (fa) for 303 (ve), a slip between neighbouring numbers. (4) [absolument]: 470 (not in the glosses) + so-lu-ment. (5) [d’eux]: 336 306 428 = ce-eu-x; “il demande absolument ce eux la restitution” is ungrammatical, hence d’eux.
- Probable {x} (7). {Britannique}: 391 i t an ni que, 391 standing for -mbr- in “nombre” (280 391): br- probable. {habitans}: 253 = habita (1744 gloss), followed by 436 (ga) instead of 435 (an), a slip between neighbours. {empêcher} ×2: em-pe-296-e-r, 296 = ro in the glosses (35 of 35); the sense requires empêcher. {armés}: 254 (ar, “armements”) + 180, seen once. {traités}: 204 = tr(aités) in a glossed letter of September 1744. {demande}: de-m-433-de; 433 has only one doubtful alignment in the glosses; “comme il demande” echoes “il demande” above.
- Unresolved. “s’ils ‹320›issent comme il demande”: agissent (act) or obéissent (obey); 320 occurs in none of the seven glossed letters examined.
- Identifications and sources. Sender: Jacques-Charles Bochart, marquis de Champigny, governor general of the Windward Islands 1728–1748 (M. Vergé-Franceschi, Les Officiers généraux de la Marine royale 1715–1774, 1990, p. 2097 ff.; Wikipédia, “Jacques-Charles Bochart de Champigny”). Recipient: Jean-Frédéric Phélypeaux, comte de Maurepas, secretary of state for the Navy 1723–1749 (É. Taillemite, Dictionnaire des marins français, 2002, p. 362; J.-P. Zanco, Dictionnaire des ministres de la Marine, 2011). Knowles: Charles Knowles (1704–1777), second in command on the Jamaica station under Chaloner Ogle 1743–1745, active at Antigua, commodore’s broad pennant in the Superb (Naval Chronicle 1, 1799, pp. 100–112; Dictionary of National Biography 31, 1892, pp. 292–294); his presence at Dominica in August 1744 with the Superbe is attested by Champigny’s glossed letter itself (fol. 54).
- Prior work. The ANOM inventory notes the undecrypted part; Daniel Bourdeau’s repository (28 October 2026) holds neither this piece nor this code; no edition known.

## Read share over cipher words only, sure words only (18 Nov 2026)

Rule applied as written in PR #728 (owner's decision of 16 Nov 2026, README Conventions "The read share counts cipher words only"): the share is counted over the words written in cipher, sure words only; a word marked probable {x}, restored [x] or unresolved ‹x›, or carrying one such letter, is a hole; holes are counted by words.

From the reading's own count over the 155 cipher words: 142 certain, 7 probable {x}, 5 restored [x], 1 unresolved.
Sure words only: **142 of 155 = 91.6%**: class **read -> read in part** (was 99.4%). No image re-read. `research/reading_audit/v10_relabel.py` (PR #728 branch) does not reproduce this count: it does not treat {x} or ‹x› as holes, and this reading declares no cipher or clear markup.

## Update of 17 Dec 2026 (issue #2539, Brice Dudout)

A seventh glossed letter of the same code and year, C8 A 56 fol. 73 (16 Nov 1744, 12 views on IREL, record
ark:/61561/zn401c104yw), had not been used for K5. Its glosses, read by an AI agent for Brice Dudout, give three values,
added to `key.tsv` after the freeze and not measured: 222 = majesté ("auprès de sa Majesté" ...239 448 222, "au nom de sa
Mté" 280 239 448 222), 320 = ag ("chagrin" 276 / 320 335 8; "d'agir" 27 320 112 130) and 391 = br (280 alone = "nom", so
"nombre" 280 391 e makes 391 br, not mb). The fol. 73 record and its 12 views were confirmed on IREL on 17 Dec 2026; the
glosses themselves were not read by us (IREL answered 429 on the manifest).

Words that become sure with these values: Majesté (l.2), agissent (l.43; 320 393 213 351 461 = ag-i-s-se-nt, which excludes
obéissent) and Britannique (l.2): 142 -> **145 of 155 = 93.5%**.

Four groups re-read on the image, first by an AI agent, then on a blind sheet of 16 Dec 2026 (9 questions, 6 real and 3
controls of known value, all 3 controls answered correctly) answered by Brice Dudout, who knows the reading (a project
member, not an independent reader; fewer than 8 target signs, so no `sign_check` record, README rule of 25 Nov 2026):
251 -> 25 (Knowles, l.1), 296 -> 276 twice (empêcher, l.12 and l.37), 300 -> 303 (arriver, l.15). With them the key gives
Knouls (= Knowles), empêcher twice and arriver: 145 -> **149 of 155 = 96.1%**, over the 95% bar by one word (148 needed).
The same sheet confirmed 436 (habitans) and 433 (demande) as transcribed: no gain.

Holes left (6): {habitans} (436 on the image, the glosses give 435), {armés} (180, glosses give 441), {traités} (204 183,
glosses 204 441), {demande} (433, no compatible value), [absolument] (470 unattested), [d'eux] (no attestation).

## Transcription doubts

- 251 (l.1 #2) - read: 25; checked: image, decode; blind sheet 16 Dec 2026 (Q8, B. Dudout, not independent) answered 25; Knowles is 381 25 326 110 217 elsewhere.
- 296 (l.12 #8, l.37 #6) - read: 276; checked: image, decode; blind sheet Q1, Q2 answered 276 twice; em-pe-ch-e-r.
- 300 (l.15 #5) - read: 303; checked: image, decode; blind sheet Q7 answered 303; fol. 73 "arriver" = 13 55 335 303 130.
- 436 (l.3 #10) - read: 436; checked: image, decode; blind sheet Q4 answered 436; the glosses would want 435, so {habitans} stays probable.
- 433 (l.45 #3) - read: 433; checked: image, decode; blind sheet Q6 answered 433; {demande} stays probable.
- 243 (l.36 #6) - read: 243 (on); checked: decode; an AI re-read proposes 213 (s, "aucuns"); not on the blind sheet, so the transcription keeps 243, and the reading drops the group without a mark (to settle on the next sheet).

## Remaining gaps

- habitans (l.19), armés (l.17), traités (l.41), demande (l.45): the groups as written give no value that fits; probable by sense - blocker: open-codes; no gloss of 435/436, 180, 183, 433 in the seven glossed letters read.
- absolument (470) and d'eux (336 306 428) - blocker: open-codes; 470 is unattested, d'eux is restored from the grammar.

## Escalation

- [x] siblings: seven glossed letters of 1744 in C8 A 56 (fols. 40, 44, 54-56v, 59, 63, 67, 73) and the held-out fol. 79 used.
- [x] clear-pages: the covering letter fols. 54-56v is glossed; the enclosure has no gloss or clear copy.
- [x] known-keys: key1761 (mercier1761), key1765_ennery and the Guiana code compared: a different code.
- [x] print: no edition known.
- [ ] key-rebuild: other glossed 1744-1745 letters of C8 A 56-57 for 470, 433, 180, 183.
- [ ] retry: an independent reader for the four re-read digits (the margin over the bar is one word).
