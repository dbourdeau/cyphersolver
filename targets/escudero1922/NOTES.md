# escudero1922: three letters of M. Escudero to Félix Díaz, October to December 1922 (CEHM-Carso DCXXI)

Status: no write-up

These letters were first read by George Lasry on The WWI Cipher Repository in December 2026 (his file of 30 Dec 2026,
`research/ww1ciphers_lasry_2026-12-30b`, messages 15922, 15942, 15947). Here they are re-read with the key this
repository holds (`targets/escudero1921`), from our own transcription of the scans, as a check. Others read them
first, so by the project rule (the Perwich 1670 precedent, `targets/perwich`) there is no page.

Outcome: read from existing decipherment. Our key gives more than his groups do: he reads only the figures, and
leaves the reversed-letter words unread; with the reversed-letter alphabet of `escudero1921` every letter word reads.

## Sources

- CEHM-Carso (Centro de Estudios de Historia de México Carso), Fondo DCXXI, Archivo de Félix Díaz.
  - `DCXXI.6.624.2`, Escudero to "Señor P. H. Suarez", "Octubre 5" [1922], one typed page, stamped OCT 12 REC'D and
    OCT 2? ANS'D; pencil gloss at the foot "Almirante / Amador Cárdenas".
    Scan: https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/6/624/2/DCXXI.6.624.2.0001.jpg (0002 is 404).
  - `DCXXI.7.672.1`, Escudero to "Sr. D. W.... R...", "Nov. 20" [1922], two typed pages; pencil glosses over most
    cipher words and in the left margin. Scans `.0001.jpg`, `.0002.jpg` (0003 is 404).
  - `DCXXI.7.682.1`, Escudero to "Señor P. H. Suarez", "Dic. I" [1 Dec 1922], stamped DEC 19 ANS'D. Scans 0001 and
    0003 are two narrow slips in a period hand with the cipher words in clear (Caraveo, San Luis Potosí, Hermanos
    Gatay, Juan Espinosa, levantados a 350 en la sierra de Oaxaca al mando de Vidal Tenorio, ... Constitución del 57,
    ... García Cuéllar, Mena, Gatay), written on Western Union forms whose printed versos are 0002 and 0004. The
    letter is 0005-0006 (0007 is 404).
- Scans saved in `scans/` (git-ignored). Fetched 30 Dec 2026 by curl, 2 s apart.

## Key used

`targets/escudero1921/key.tsv`: Escudero's two alphabets, used mixed: the reversed letters `W=a V=b ... A=w 9=x 8=y 7=z`
and the numbers `14=a ... 40=z`. Credits as that target records them: the two alphabets and their mixed use from
research/hunt_2026-12-23/mexico5 (Daniel Bourdeau), the first reading of DCXXI.3.247.2 with them by Andrew Beling;
the reversed-letter layer alone is also in `targets/escudero1923` (Brice Dudout).

`key_extension.tsv` (ours, this session): values the held key does not give, found in DCXXI.7.682.1 only:
`01 = x` (Oaxaca, México), `02 = y` (Gabay), `03 = z` (Espinoza, Domínguez, Jiménez), and figures written as the
figure plus four (`07-09-04` = 350, `09-11` = 57). Each is confirmed by the period slip filed with the letter. His file
leaves all of them unread (`·`), so nothing here is taken from his reading.

## Results per letter

Cipher words are the typist's hyphen-joined runs (or letter runs), measured with `docs/_check_profile.py --measure`
on `words_<item>.txt`. Units are his units (each figure one unit, each run of letters one unit), as in `comparison.tsv`.

| Letter | Cipher words | Read, held key | Read, with extension | His units | Units agreeing | Ours only | Transcription differs |
|---|---|---|---|---|---|---|---|
| DCXXI.6.624.2 (5 Oct) | 3 | 3 (100%) | 3 | 16 | 15 | 1 (`UWFTSKWE` = cardenas) | 0 |
| DCXXI.7.672.1 (20 Nov) | 23 | 23 (100%) | 23 | 40 here (33 in his count) | 11 | 22 (every letter run) | 7 |
| DCXXI.7.682.1 (1 Dec) | 55 | 45 (81.8%) | 55 (100%) | 381 | 364 | 17 (4 letter runs, 13 extension units) | 0 |

Read means the word gives a Spanish word or name that fits the clear sentence; typing slips are read and noted in
`reading.md` (*vieca* for Viesca, *sanantinio*, *regin*, *jinenez casto*, *consd*, *igal*, *carayeo* where the slip
has Caraveo). In DCXXI.7.682.1 the ten words left by the held key are 682.03, .04, .06, .08, .14, .22, .35, .40,
.47, .55.

## Transcription differences with his groups

All in DCXXI.7.672.1, all in the reversed-letter words he leaves unread (so no value of his is affected). Each was
re-checked on the scan at 3-6x (PIL crops); verdicts are in `comparison.tsv`:

- 672.04 `FSKTOUOIK` (his `TSMTOUOIK`): ours, F and K clear at 4x; pencil gloss "rendición".
- 672.07 `ÑSRSE` (his `NSRSC`): ours, tilde and final E clear; gloss "Jefes".
- 672.09 `ÑSFUODI` (his `NSEUODI`): unresolved; the second and fourth signs are under the pencil gloss. Ours gives the
  glossed *ejército*.
- 672.11 `WKDOQCI` (his `WKDOFOI`): ours, Q with its tail and C at 6x; gloss "antiguo".
- 672.13 `S23S32I6O34I` (his `S23S62I6O34I`): unresolved; the figure after the second S is crossed by pencil. 32 gives
  *ejército*, 62 is outside the key.
- 672.16 `PSFKWKTS7` (his `PSFKMTSCI`): ours, at 4x; gloss "Hernández".
- 672.17 `WFOEDSI` (his `WKOLDSI`): ours, at 4x.
- 672.15 `UWEDCMI`: our first reading had O for the fifth sign; his C is right (4x), corrected before the count.

DCXXI.6.624.2 and DCXXI.7.682.1: no disagreement in the figures (15 and 364 units agree; his `O2`, `O3`, `OI`, `II`
are our `02`, `03`, `01`, `11`).

## Files

- `transcription.txt`: our transcription, letter by letter, made from the scans before his groups were opened.
- `decode.py`: decrypts it with `../escudero1921/key.tsv` (and, in a second column, `key_extension.tsv`);
  writes `decryption.txt` and `words_<item>.txt`. `python decode.py --check` confirms they are current.
- `compare.py`: unit-by-unit comparison with his groups; writes `comparison.tsv`.
- `reading.md`: the Spanish from our decryption, set in the clear sentences, and our English translation.

## Remaining gaps

- 672.09 (N or Ñ, F or E) and 672.13 (32 or 62): doubtful signs under the period pencil gloss - blocker: illegible
  (the gloss covers the type on the only sheet); both readings give the glossed word, so the count does not change.
- DCXXI.7.682.1, the ten words that need `key_extension.tsv`: read here, but not by the held key - blocker: none
  outside; the extension is consistent and confirmed by the period slip. It is recorded here and not written into
  `targets/escudero1921` (this task edits only its own folder).

## Escalation

- Siblings: the held key of `escudero1921` and `escudero1923` applied; the period slips of DCXXI.7.682.1 read and used
  to confirm the extension.
- Clear pages: every page of each item opened until 404 (0001-0006 for 682.1).
- Re-checks: every disagreement with his groups re-read at 3-6x.
- Key rebuild: the values 01-03 and the figure rule found from the letter itself.
