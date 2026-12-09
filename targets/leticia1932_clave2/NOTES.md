# Leticia crisis telegrams in the War Ministry's transposition Clave No. 2, Oct-Nov 1932

Status: read (maintainer review, 9 Dec 2026, round 28): the nine telegrams are deciphered with the Ministry's Clave No. 2,
302 of 306 cipher words (0.987); split from `leticia1932` in this review and written up: docs/leticia1932-clave2.html.

Contributed by Brice Dudout (Europe chiffrée), with Claude Opus 5.5 agents (PR #1565, 9 Dec 2026). Text only: the AGN DataViva
images carry no explicit licence and are not reproduced.

## Documents

Nine telegrams (copies counted once): No. 181 (GARV..2.3.1 f. 57r, Puerto Asís 14 Oct 1932; repeated in the 1931 key as No. 189,
`leticia1932`); No. 16 (2.3.2 f. 116r, 20 Oct); Nos. 14869, 14671, 14573 (2.3.2 ff. 156r, 158r, 162r, 26 Oct); No. 1639
(2.4.1 f. 14r, 10 Nov; called "casi intraducible" on f. 21r); No. 16783 (2.4.1 f. 28r, 15 Nov); Rodríguez's 28-group telegram
(2.4.1 f. 29r, Nov); Oficio #18025 (3.1.4 ff. 178r-179r, 17 Nov). `transcription_clave2.txt`.

## Key

"Clave número 2" of the War Ministry (GARV..2.3.1 f. 24r), with a worked example: the clear is written in rows of twenty letters
and read off in diagonals over each pair of columns, sent in groups of ten (`key_clave2.md`; `scripts/clave2.py` checks itself
against the period example). The telegrams name the key ("Repítole clave No dos").

## Reading

`decryption_lot2.txt`, `reading_lot2.md`, `translation_lot2.md`, `reading_lot2_marked.txt` (split section by section from the
lot 2 files of `leticia1932`). 306 words, 302 certain, 3 probable, 1 unresolved ('ctra', f. 116r): 0.987 with probable words as
holes. No. 1639: the received copy repeats a pair of groups ('vzxlaeanao cnviletonv'); removed, it has the 24 groups announced.
No. 181 and its repeat No. 189 in the 1931 key give the same text.

## Transcription doubts

- No. 1639 repeated pair of groups - read: removed as a transmission repeat; checked: image (contributor), decode (24 groups = 'Palabras 24').
- Rodríguez's 28-group telegram (2.4.1 f. 29r), a struck-out 'l' between s and e in 'icnnepsoo?' (q10 of ../leticia1932/proofreading_c03.txt) - read: not a letter, the grid needs 280 = 28 x 10 letters and dropping one breaks it (tested); reading unchanged; checked: image (Brice Dudout, by eye, 9 Dec 2026), decode.
- Oficio #18025, copy f. 178r repeats 2 groups and drops a letter - read: from the reception f. 179r; checked: image (contributor), decode.

## Remaining gaps

- 'ctra' (GARV..2.3.2 f. 116r) and three probable words - blocker: illegible; transmission slips, no second copy.

## Escalation

- [x] siblings: GARV..2.3.1-2.4.1 and 3.1.4 searched by the contributor for telegrams in this key.
- [x] clear-pages: no contemporary clear; No. 189 (1931 key) repeats No. 181.
- [x] known-keys: Clave No. 2 with its worked example.
- [x] print: none found.
- [n/a] key-rebuild: the key is a contemporary key sheet.
- [x] retry: the doubtful groups re-decoded and proofread (contributor).

## Maintainer review (9 Dec 2026, round 28)

- Split from `leticia1932` (one key, one entry). The nine readings were read as sentences from reading_lot2.md and
  translation_lot2.md; the images were not compared here. Finished as a reading and written up (docs/leticia1932-clave2.html;
  results.json, SOLVED_CATALOGUE row 514; DECODE: not on DECODE, skip recorded).
- Key re-run in the review (9 Dec 2026): `python3 scripts/clave2.py decode` on the groups of No. 181 (transcription line 4)
  passes the f. 24r self-check and gives 'noobstanteddcretomil / seiscientostrecetrei / ntasetiembrepresenta ...', as in
  decryption_lot2.txt. The other eight telegrams were not re-run here.
- Claims review (9 Dec 2026): prior_solution.where, verification, contribution and human_role corrected (they had been
  carried over from `leticia1932`).
