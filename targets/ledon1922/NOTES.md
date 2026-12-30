# ledon1922: two letters of Y. Ledón to Félix Díaz, 3 and 9 November 1922 (CEHM-Carso DCXXI)

Status: no write-up

These letters were first read by George Lasry on The WWI Cipher Repository in December 2026 (his file of 30 Dec 2026,
`research/ww1ciphers_lasry_2026-12-30b`, messages 15933 and 15936). Here they are re-read with the grid this
repository holds (`targets/ledon1925`), from our own transcription of the scans, as a check. Others read them first,
so by the project rule (the Perwich 1670 precedent, `targets/perwich`) there is no page.

Outcome: read from existing decipherment.

## Sources

- CEHM-Carso, Fondo DCXXI (Archivo de Félix Díaz).
  - `DCXXI.7.651.1`, "Y. Ledón" to "Sr. don P. H. Suarez, N.O.", "Noviembre 3 de 1922", one typed page; pencil letters
    under the figures of the first cipher word and pencil words in the margin (Cándido Aguilar, Veracruz, plena
    sierra); a pencil "Isauro López"(?) under the signature, not checked.
    Scan: https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/7/651/1/DCXXI.7.651.1.0001.jpg (0002 is 404).
  - `DCXXI.7.659.2`, "Y. Ledón" to "Señor P.H.Rodríguez, N.O.", "Noviembre 9 de 1922", typed in purple, scan 0002;
    scan 0001 is a pencil slip in a period hand (este puerto, Con C. Aguilar, la policia, los petroleros, Con ellos y,
    4 millones de dólares), and a pencil "V. C. Ver." over the place line. Scans `.0001.jpg`, `.0002.jpg` (0003 is 404).
- Scans saved in `scans/` (git-ignored), fetched 30 Dec 2026 by curl, 2 s apart.

## Key used, and whether it is the same grid

`targets/ledon1925/key.tsv` (Ignacio Ledón, 17 April 1925; first ciphertext-only recovery by Andrew Beling, lead by
Daniel Bourdeau): a three-block grid, tens figure 1-3 / 4-6 / 7-9 = block, units figure = column, every number of a
cell the same letter.

**It is the same grid.** All 113 numbers of the two letters fall in cells the 1925 key either holds or leaves empty;
none contradicts it. Numbers the 1925 key does not list but whose cell it holds are read by the cell (`25`, `35` = a;
`27` = i; `29` = u; `54` = t; `56` = p; `51`, `61` = y), and each gives the glossed word.

Differences: three cells are empty in the 1925 key and are used here. They are given by the period glosses on these
letters, recorded in `key_gloss.tsv`: `B3_6` = v (76, 86), `B3_9` = z (79), `B3_4` = ll (74, a single sign for the
Spanish letter *ll*). His file gives `75` = v, `79` = z and `74` = ll, and leaves `76` and `86` unread.

## Results per letter

Cipher words are the typist's hyphen-joined runs, measured with `docs/_check_profile.py --measure` on
`words_<item>.txt`. Units are two-figure numbers, as in `comparison.tsv`.

| Letter | Cipher words | Read by the held grid | Read with the period gloss | His units | Agree | Differ |
|---|---|---|---|---|---|---|
| DCXXI.7.651.1 (3 Nov) | 3 | 2 (66.7%) | 3 (100%) | 38 | 36 | 1 transcription (76/75); 1 his only, ours from gloss (79 = z) |
| DCXXI.7.659.2 (9 Nov) | 7 | 4 (57.1%) | 7 (100%) | 75 | 70 | 3 his only, ours from gloss (74 = ll); 2 ours only (76, 86 = v, he leaves them unread) |

Nothing is taken from his reading: the three values the held grid lacks come from the period gloss on the same
letter (the clerk-slip rule), and his values for them agree.

## Transcription differences with his groups

- 651.02, unit 3: ours `76`, his `75`. Re-checked at 5x: the second figure has the curved top of a 6, unlike the
  flat-topped 5 of `15`, `25`, `35` on the same sheet. Verdict: ours. The same cell (`76`, `86`) is v in 659.01.

## Files

- `transcription.txt`: our transcription, letter by letter, made before his groups were opened.
- `decode.py`: decrypts it by the cells of `../ledon1925/key.tsv` (and, in a second column, `key_gloss.tsv`); writes
  `decryption.txt` and `words_<item>.txt`; `--check` confirms they are current.
- `compare.py`: unit-by-unit comparison with his groups; writes `comparison.tsv`.
- `reading.md`: the Spanish set in the clear sentences, and our English translation.

## Remaining gaps

- None in the reading. The cells v, z and ll rest on the period glosses of these letters, not on the held grid -
  blocker: none outside; recorded in `key_gloss.tsv` and not written into `targets/ledon1925` (this task edits only its
  own folder). "V. C." in the place line is not expanded - blocker: too-short (two letters).

## Escalation

- Sibling key: the 1925 grid applied cell by cell; no conflict.
- Clear pages: both items opened until 404; the period slip (659.2, scan 0001) read and used.
- Re-check: the one disagreement re-read at 5x.
