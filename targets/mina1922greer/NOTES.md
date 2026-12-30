# mina1922greer: J. Mina to R. W. Greer, Mexico, 21 March 1922 (CEHM-Carso DCXXI.4.420.2)

Status: no write-up

This letter was first read by George Lasry on The WWI Cipher Repository in December 2026 (his file of 30 Dec 2026,
`research/ww1ciphers_lasry_2026-12-30b`, message 15782). Here it is re-read with the Mina key this repository holds
(`targets/mina1922`), from our own transcription of the scan, as a check. Others read it first, so by the project rule
(the Perwich 1670 precedent, `targets/perwich`) there is no page.

Outcome: read from existing decipherment.

## Sources

- CEHM-Carso, Fondo DCXXI (Archivo de Félix Díaz), `DCXXI.4.420.2`, "México, Marzo 21 de 1922", to "Mr. R. W.
  GREER, N. Orleans", signed J. Mina, stamped "APR 5 - 1922". One typed page with 18 hyphenated cipher runs.
  Scans: https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/4/420/2/DCXXI.4.420.2.0001.jpg and `.0002.jpg`
  (0003 is 404). 0002 is a second, paler image of the same typed sheet (the same clogged type and blots), not a
  separate copy, so it gives no independent check. Saved in `scans/` (git-ignored), fetched 30 Dec 2026 by curl.
- Pointer: `research/hunt_2026-12-21/cehm/held.json` (Daniel Bourdeau) lists the letter with the Mina 1922 key.

## Key used

`targets/mina1922/key.tsv` (key found by agp1p7, PR #2860) with the values `targets/mina1922/ariza_letters/key.tsv`
adds (Brice Dudout with Claude agents: B = d, D = b, C = c, and the full blocks, so 7 = h and 20 = x). The key is
built of runs: 33-37 = a-e, 9..1 = f-n descending, 11-22 = o-z, 04-09 = i-n, and letters read backwards (E..A = a..e,
Z = o, W = r, V = s). Three values this letter uses are in neither file; we give them from the structure of the key
(`key_extension.tsv`), not from his file:

| Sign | Value | Ground |
|---|---|---|
| 03 | h | 04..09 = i..n run one step down; *dicho* |
| 0 | ñ | 9..1 = f..n run one step on, before 11 = o; *Acuña* |
| T | u | letters backwards from Z = o (W r, V s held, so U t, T u); *guarnición*, *Panuncio* |

His file gives the same three values. No key cell differs between our key and his reading.

His file also gives values to the figures of run 05 (24 = 1, 25 = 2, 26 = 3, and the blotted group = 5). Our key has
nothing for them; they are recorded as his only and not counted as ours (the clear earlier in the same letter has
"del 25 al 31 del actual", which fits his values).

## Results

42 cipher words (our division of the 18 runs, measured: `words_DCXXI.4.420.2.txt`), 249 signs, 39 distinct.

| Letter | Cipher words | Read, held key | Read, with key_extension.tsv | Holes |
|---|---|---|---|---|
| DCXXI.4.420.2 | 42 | 36 (85.7%) | 40 (95.2%) | run 05 (dates), *Tierr[e]* (typing slip) |

Comparison with his 241 groups (`comparison.tsv`, 250 aligned rows): 232 agree, 5 transcription differs, 9 ours only,
4 his only, 0 key differs. Every difference was re-checked at 4x:

- ours (13): unit 1 and unit 24, clogged 8s he leaves as `?` / `1?`; units 30-31, the line ends "Z-3-37-" (*Leal*)
  where he has 16; units 52-53, "1633" typed without a hyphen, = 16-33; seven typed C's (in *Acuña*, *Francisco*,
  *Alexchao*, *Pancho*, *Panuncio*, *proclama*, *colorada*) his groups leave out; unit 202, a pencil tick after 15 he
  takes as a typed 1.
- unresolved (1): unit 60, an overtyped blot (28 or 26) in the dates of run 05.
- his only (3): units 59, 63, 64, his values for figure groups.
- his (0).

## Files

- `transcription.txt`: our transcription, made before his groups were opened.
- `key_extension.tsv`: the three values from the key's structure.
- `decode.py`: decrypts with the held key and with the extension; writes `decryption.txt` and
  `words_DCXXI.4.420.2.txt`; `--check`.
- `compare.py`: comparison with his groups, with the re-check verdicts; writes `comparison.tsv`.
- `reading.md`: the Spanish set in the clear sentences, and our English translation.

## Remaining gaps

- Run 05, the dates "25 28? 33 3 26 24" (*del [..] al [..]*): figures outside the held key - blocker:
  no-key-material (his values fit the clear of the same letter, but they are his, and the second group is blotted).
- Run 17, *Tierr[e]*: the typist wrote 37 (e) for a; no gloss or clear copy - blocker: no-key-material (the clerk-slip
  rule needs a gloss of the same message; none here).
- Run 12, *Alexchao*: decrypts cleanly but is not checked as a name - blocker: not-attempted (person check outside
  this task).

## Escalation

- Known keys: mina1922 and its ariza_letters additions applied; three values from the key's own structure.
- Clear pages: both images opened; 0002 is the same sheet.
- Re-check: every difference re-read at 4x; one left unresolved.
