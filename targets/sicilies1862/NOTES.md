# Two Sicilies, cipher telegrams sent via the Bavarian legations · catalogue 583

Status: read in part. This edition covers the tail of T19 (29 April 1861) and T20–31 (April–August 1862). It leaves the rest of the file open. The telegrams report on deserters, money, illness and diplomatic business after the fall of Gaeta. One explains an enciphering error. Another refers to a dispensation and a contract.

## Documents and editorial practice

[Bayerisches Hauptstaatsarchiv, Gesandtschaft Wien 1703](https://www.archivportal-d.de/item/AHQUI4ZKIPA4RI3H7YMFTECK5WVJRMK3). The T numbers follow image order, not necessarily date order. Dates come from the covers and receipts. The French forwarding formula is clear. Each folder has the entire cipher sheet's groups by line, the literal output by position, a divided Italian reading and an English translation. The readings enclose cipher passages in ⟦ ⟧. Brackets mark holes and tentative words. Clear matter is outside the count.

The first 15 groups in T19 are copied for continuity only. Group 16, 144, begins a 51-group run in this system. The shift 42 was fitted, not transmitted. T20–31 carry a separate initial indicator. All 834 payload groups in this key enter the validation. The mechanical transcript uses the frozen key throughout. Brackets in the output column give the unresolved cell or high number. Glosses on high numbers are trials even when the mechanical column gives a word. No conjectural high word earns credit. In key.json and the decryption.tsv files 307 *Austria*, 341 and 541 *Imperatrice* stand without a mark: they are guesses from the sentence (issue #3094).

## Key

For an indicator K and group x below 300 use row (x div 10 − K div 10) mod 27 and column (x − K) mod 10. Read the entry in key.json. High numbers keep their literal index. Several differ by 200 at the same proposed value. Initial rows pair ba, be, bi, bo, bu with ab, eb, ib, ob, ub and repeat that vowel order across consonants. Later rows include clusters, single letters and numbers.

The telegrams were divided by number range and repeat structure before pooling. Subtracting the two parts of the first group aligned low runs across training telegrams. Common Italian syllables, ordered rows and repeated endings suggested the values. T29 (training) says a 5 June dispatch used the wrong key. Under 50 the pairs 45 30 twice give 60 followed by 9. Reading their sum as 69 is a conjecture. The 44 before 662 gives 50. This explains the convention internally. It does not identify the dispatch of 5 June.

## Evidence and limits

No second copy, clear decipherment or matching key sheet has been found for Code 2. The covers and receipts document the route and dates. T29 and the three test telegrams all come from the same file.

The table in key.json was fixed locally before the reported test on T23, T28 and T31. The digits had been seen for transcription. No public registration claimed. The original T31 remains in T31/locked.txt. The original test mapped 51/54, 66/70 and 81/86 groups, or 198/210 including punctuation. Of these, 182/185 low groups and 16/25 high groups had entries. These are coverage figures. The early scorer put T23 second. The external Italian lexicon puts all three first among 270 shifts. Permuting blocks of three low groups within each run, keeping high numbers fixed and optimizing the shifts again, gives 2/250 pooled scores at least as high. That test resets at high numbers and cannot confirm any of their meanings. Run `python targets/sicilies1862/control.py` from the repository.

The strict ledger in words.tsv prefixes every withheld word with ?. Each unresolved high word counts as at least one hole. The same applies to a broken syllabic word. No punctuation, accent group, indicator, clear word or initial group from the other system enters the denominator. Old forms such as jeri, dimanda and Gratz stand. Names needing corrections, damaged forms and composite numerals cost holes. Literal digit strings in the ledger simply concatenate the outputs. Run `python targets/sicilies1862/replay.py` to check every output, secure word, translation hole count and profile share.

| Text | Image | K | Secure / estimated words | Holes |
|---|---:|---:|---:|---:|
| T19 tail | 42 | fitted 42 | 18/21 | 3 |
| T20 | 44 | 121 | 15/17 | 2 |
| T21 | 46 | 38 | 20/21 | 1 |
| T22 | 47 | 121 | 25/30 | 5 |
| T23 | 48 | 121 | 12/18 | 6 |
| T24 | 49 | 38 | 22/30 | 8 |
| T25 | 51 | 38 | 16/18 | 2 |
| T26 | 52 | 69 | 23/26 | 3 |
| T27 | 54 | 25 | 11/18 | 7 |
| T28 | 55 | 25 | 23/31 | 8 |
| T29 | 56 | 50 | 17/21 | 4 |
| T30 | 57 | 50 | 23/34 | 11 |
| T31 | 59 | 88 | 24/32 | 8 |

The original strict counts were 245/317 overall and 57/81 on the three reserved telegrams, rising to 246/317 and 58/81 with the T31 scan correction (`100 43 169 48 188` *dispensa*, re-verified at 8x zoom). Correcting a structural one-row shift in column 9 of the row-major single-letter/digit block (`21,7=a` through `25,0=9`: `21,9=c`, `22,9=m`, `23,9=x`, `24,9=8`, removing `25,9=8`) raises the strict counts to 249/317 (78.5%) overall and 59/81 (72.8%) on the reserved set (with T31 at 24/32 = 75.0%, still listed as read in part because nearly every sentence has a hole, and block-shuffle ties in `control.py` dropping from 2/250 to 0/250). Cell `21,5` is kept frozen as `zie` (though `zia` would fit T27 *notizia* and held-out T31 *Annunziata*) so the untouched reserve stays uncontaminated. The 37 breaks in validation.tsv include 12 document boundaries.

The column-9-aligned grid gives T23 *ignoriamo oggetto*, T24 *Rechberg*, T26 *compagnia*, T28 *ripeto arciduca Alberto interamente guarito* and T31 *oggi o domani parte* and *desidera il contratto si faccia qui*. The mention of a dispensation may concern a marriage. The literal forms are Maria Annunzieta, Szecheniy and Vinspear. Possible identifications with Maria Annunziata, Széchenyi and Winspeare remain unverified. T24 has Szechenij. The T31 Munich copy bears Bray's name. No sender's autograph, groom, kinship, papal recipient, emperor or wedding details are established. Neither 340 nor 540 has a frozen value.

## Transcription doubts

- T19 image 42 - read: 37 144 163, checked: image, decode, transcription. No explicit change indicator appears before the fitted tail.
- T22 image 47 - read: 73, checked: image, decode, transcription. The isolated f remains a hole, with no substitution of 72.
- T23 image 48 - read: 112 96 638, 46 40 and 182 74 163 82 212, checked: image, decode, transcription. The last run yields meggiore, retained as doubtful.
- T25 image 51 - read: 268 [140?] 126, checked: image, decode, transcription. The projected value assumes 140 under an overstrike. Pagamenti is withheld.
- T28 image 55 - read: 65 202 35 213, checked: image, decode, transcription. The output gatrica followed by an unknown is left without an inserted s.
- T29 image 56 - read: 45 30 twice and 44 before 662, checked: image, decode, transcription. The arithmetic interpretation of both composites remains marked.
- T31 image 59, f. 185 - read: 100 43 169 48 188 in body positions 41–45 after 88, checked: image, decode, transcription. Compare x1325–1505 y666–710 and x810–947 y710–745 from the top left of the 2200 × 1542 image. The original 180 48 169 45 188 gives si n pe u sa. Compare the ovals of 100 on line 3, 43 on lines 2 and 8 and 48 on line 8. The 3 is least distinct. The later digits give di s pe n sa with no key change. There is no proof of a copying error by Bray.

## Remaining gaps

- Unresolved syllables and high codes including 604, 639, 644, 340 and 540 - blocker: open-codes. No parallel text fixes their values. Every occurrence is recorded in the line tables.
- T25 overstrike - blocker: illegible. The stroke is obscured and there is no undamaged duplicate.
- Spelling defects, numbers and doubtful name forms - blocker: too-short. No second occurrence settles these readings.
- Individual identifications and the purpose of the dispensation - blocker: too-short. The cover does not name the parties.
- ASN Borbone fascio 1668 (Vienna legation key) - blocker: needs-physical-access. The closer Naples lead is not in DECODE; the ten DECODE sheets of fascio 1666 (R9532–R9541) do not match.

## Escalation

- [x] siblings: checked the 60-image file and divided the systems. Compared recurrent addresses, signatures and the related Vienna and Rome traffic.
- [x] clear-pages: checked covers and receipts including images 40, 43 and 60. No parallel reading found.
- [x] known-keys: compared the ten full DECODE sheets R9532–R9541 on 17 Dec 2026 (PR review of #2326): all are alphabetical one-part code lists, none a 27 x 10 shifted syllabary; the S.M., V.E. and punctuation values differ; no match ([PRIOR_ART.md](PRIOR_ART.md)). The method stays key recovered from ciphertext-only.
- [x] print: checked the official inventory, catalogues and phrase searches. No matching text found. The exile correspondence is not exhausted.
- [x] key-rebuild: tested separate row and column shifts, repeated syllables, endings and the unshifted high values.
- [x] retry: revisited doubtful signs, including the T31 variant. Later conjectures have no part in the strict count.

## Credit and AI disclosure

Daniel Bourdeau, working with Claude, found the telegrams for catalogue 583 in Cyphersolver's [Archivportal-D survey of 26 October 2026](../../research/archivportal_d/). Craig Vander Galien used that lead for the transcription, key reconstruction and partial reading of Code 2. No other contributor's lead, key or decipherment was used to reconstruct the table. The Naples records were checked afterwards.

Thanks to the Cyphersolver Italian lexicon contributors, BayHStA and the Bavarian archive portal, Archivio di Stato di Napoli, DECODE and its record contributors. Google Gemini reconstructed the table and proposed the readings. OpenAI Codex checked the scans, controls and word divisions and prepared this edition. On 2 January 2027 two Google Gemini models audited the scans and applied the structural column-9 table alignment. All model reviews were internal.
