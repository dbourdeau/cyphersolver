# Telegrams between President Olaya Herrera and Gen. Rodríguez in the Presidency key of 7 June 1932

Status: in progress (maintainer review, 9 Dec 2026, round 28). Six telegrams read in part (295 of 317 cipher words, 0.931 with
probable words as holes); the decoding variant of each telegram was chosen after decoding, the faint leaves were not re-read, and
15 probable words have not been retried. Split from `leticia1932` (one key, one entry).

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

`decryption_1932b.txt`, `reading_1932b.md`, `translation_1932b.md` (split from `leticia1932`). 317 words, 295 certain, 15
probable, 7 unresolved. ff. 134r-135r and 165r pass the 95% rule on their own; f. 168r is short; ff. 15r, 133r and 33r are read
in part.

## Transcription doubts

- f. 15r (very faint ink) - read: in part; checked: image (contributor's agents), decode; three unresolved words.
- f. 133r - read: in part; checked: image (contributor's agents), decode; two unresolved words.
- f. 134r line 6, a group read with 11 letters - read: as transcribed; checked: image (contributor's agents), decode; unresolved.

## Remaining gaps

- GARV..2.2.1 f. 15r and GARV..2.3.2 f. 133r: 5 unresolved words; f. 134r line 6 - blocker: illegible; a re-read at full resolution may settle them.
- 15 probable words - blocker: not-attempted; no re-read of the images or retry of the variants after the decode.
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
