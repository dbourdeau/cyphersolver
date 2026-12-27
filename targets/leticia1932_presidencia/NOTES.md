# Telegrams between President Olaya Herrera and Gen. Rodríguez in the Presidency key of 7 June 1932

Status: in progress (maintainer review, 9 Dec 2026, round 28). Six telegrams, 301 of 316 cipher words certain (0.9525, with
probable words as holes, recount of 27 Dec 2026; 298 of 316 on 17 Dec, 295 of 317 before); the decoding variant of each telegram was chosen after decoding, the faint leaves were not re-read, and
10 probable words are left. Split from `leticia1932` (one key, one entry).

Contributed by Brice Dudout (Europe chiffrée), with Claude Opus 5.5 agents (PR #1565, 9 Dec 2026). Text only: the AGN DataViva
images carry no explicit licence and are not reproduced.

## Documents

Six telegrams in the Presidency key (`transcription_presidencia.txt`): GARV..2.2.1 f. 15r (Florencia, 15 June 1932, Col. Rodríguez
to the Presidency telegraphist); GARV..2.3.2 f. 133r (No. 298, 22 Oct), ff. 134r-135r (Olaya Herrera, 23 Oct), f. 165r (No. 359,
27 Oct), f. 168r (the President, 30 Oct); GARV..2.4.1 f. 33r (Olaya Herrera, 17 Nov 1932). No contemporary decipherment found.

## Key

"Clave de la Presidencia de la República con el Coronel Amadeo Rodríguez", Bogotá 7 June 1932 (GARV..2.2.1 f. 6r "Para
transmitir", f. 6v "Para traducir", f. 9r both, ff. 8r-10r the letter of the Presidency telegraphist José Rafael Ramírez M.
explaining its use): a periodic substitution with five alphabets (letter k of each group of five in column k), sent in groups of
ten. `key_presidencia_1932.txt`. Findings (contributor): the "Para traducir" table has four typing slips (F3, Q2, X2, Y2); on
f. 9r the cell T/column 2 is corrected by hand from g to q, and Bogotá's telegrams follow that correction; in June Rodríguez
enciphered with the "Para traducir" table (the two tables swapped), in October with the right one. These modes were chosen
telegram by telegram after decoding, as the one that gives Spanish; they were not fixed in advance.

A second key, "Clave con el telegrafista de la Presidencia ... José Rafael Ramírez M." (Florencia, 21 June 1932, GARV..2.2.1
f. 27r), a simple substitution on 27 letters, is transcribed (`key_ramirez_1932-06-21.tsv`); no telegram in it was found. It is
kept here with the Presidency key it accompanies; a telegram in it would get its own folder.

## Reading

`decryption_1932b.txt`, `reading_1932b.md`, `translation_1932b.md` (split from `leticia1932`). 316 words, 301 certain, 10
probable, 5 unresolved (27 Dec 2026; 298, 13, 5 on 17 Dec; 317, 295, 15, 7 before). ff. 134r-135r, 165r and 15r pass the 95% rule on their own; f. 168r is short; ff. 133r and 33r are read
in part.

## Transcription doubts

- f. 15r (very faint ink) - read: in part; checked: image (contributor's agents), decode; three unresolved words.
- f. 133r - read: in part; checked: image (contributor's agents), decode; two unresolved words.
- f. 134r line 6, a group read with 11 letters - read: 10 letters, the overstruck o/b as one (tlnoobzpjo); checked: image (shape sheet, Brice Dudout, 16 Dec 2026, not independent), decode (gobernador exactly); settled.
- f. 15r line 2 group 1, 10th letter - read: c (was o); checked: image (same sheet), decode (general, one slip); settled.

## Re-read of the open words and shape sheet (issue #2542, 16 Dec 2026)

Brice Dudout's agents (Claude) re-read the 22 open words; a shape sheet of 7 target cells and 4 controls then went to
Brice Dudout, who is not independent (he knows the reading). Three controls were answered correctly; the fourth (a
character struck out with a cross) was a faulty crop: the reader said the crop shows a struck, unreadable character,
so it is removed. Fewer than 8 target cells: recorded here and as a solution step, not as a `sign_check`.

- Applied (checked here on 17 Dec 2026 by decoding with `scripts/dec_pres.py`'s tables): P15 line 2 group 1, 10th
  letter c, not o: 'geuer al' = general (one slip); P134 line 6 group 3 read with 10 letters, not 11 (overstruck o/b
  as one letter): tlnoobzpjo decodes exactly to 'gobernador'; P15 'pr ra' read as one word, para (c confirmed).
  **298 of 316 cipher words certain (0.943)**, from 295/317 (0.931).
- Not confirmed by the sheet, kept probable: llegada (z/x/c), interinamente (t/o/b).
- cónsul (g/p overstrike): the box was left empty, but Brice Dudout wrote "p on a g" beside it. Looked at again on 27 Dec
  2026: a p struck over a g. Both letters leave the word at most one letter off, so it is certain by the rule of this
  folder. Applied on 27 Dec 2026, with sinchiroca and emita, two launch names attested elsewhere (sources in
  `reading_1932b.md`): **301 of 316 (0.9525)**.
- Not applied: the contributor's further level-1 words (informaciones, P134; the P33 re-segmentation 'exteriores
  estudia'; two more not listed in the issue), which would give 301/316 (0.9525) or 302/315 (0.9587). They need
  Bogotá's variant i = n, which was chosen after decoding; the sheet got "another form" on that cell, and the reader
  saw an n struck and replaced by u in the margin gloss to the right. If the cell is u, the contributor's own figure
  falls to 298-299/316. The variant cell needs a reader who has not seen the reading.

## Remaining gaps

- GARV..2.2.1 f. 15r and GARV..2.3.2 f. 133r: 4 unresolved words (ef, intece; tiaje, bia), and remar on f. 134r - blocker: illegible; a re-read at full resolution may settle them.
- 10 probable words, among them informaciones and the P33 'está estudiando' that rest on the variant i = n - blocker: workable; a reader who has not seen the reading for the variant cell and its margin gloss.
- GARV..2.2.1 f. 4r (Florencia, 4 June 1932, before the Presidency key): another key, not identified - blocker: no-key-material.

## Escalation

- [x] siblings: GARV..2.2.1-2.4.1 searched by the contributor; six telegrams in this key found.
- [x] clear-pages: no contemporary decipherment found.
- [x] known-keys: the Presidency key (with its variants), the Ramírez key and the 1931 key tried.
- [x] print: none found.
- [n/a] key-rebuild: the key is a contemporary key sheet.
- [ ] retry: the probable words and the faint leaves, with the variant fixed per sender in advance.

## Maintainer review (9 Dec 2026, round 28)

- Split from `leticia1932` (one key, one entry). Read share 295 of 317 (0.931) with probable words as holes.
- The decoding variant (f. 9r correction for Bogotá, uncorrected table for Rodríguez in October, swapped tables in June) was
  chosen after decoding; no test covers it. A held-out check would fix the variant per sender and apply it to a telegram not
  yet decoded.

**27 Dec 2026, recount.** This was not a blind test: nothing was fixed beforehand for these three words, and we decided to count them under the folder's existing rules after we saw the result.
