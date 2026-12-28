# Díaz to Reyes, August 1890: three telegrams with their clear text, against the 1886 table

CEHM-Carso, Fondo DLI, legajo 13. Scans: `https://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/13/N/1/DLI.13.N.1.000P.jpg`
with N = 2480, 2488, 2491, 2494 (rights reserved by CEHM; not in git; `images.sha256`).

Each of these files carries a clear text written at the time, so the content is not a new reading. What this folder
adds is a check of `../KEY_FROZEN.tsv` against text the table was not built from, and some values.

## Result

Criterion hashed before the groups were looked up: `CRITERION.md`, `CRITERION.sha256`, `python3 -I -B measure.py`,
`result.txt`.

| Telegram | Code groups | Held by the 1886 table | Placed in the clear text | Best of 200 permuted tables | |
|---|---:|---:|---:|---:|---|
| DLI.13.2488.1 (26 August) | 62 | 53 | 52 | 15 | holds |
| DLI.13.2494.1 (August) | 43 | 35 | 35 | 11 | holds |
| DLI.13.2480.1 (22 August) | 16 | 14 | 12 | 6 | reported only |

The one unit not placed in 2488 is 4223 *para*, where the clerk wrote the abbreviation "pa". The two in 2480 are
*ministerio* and *usted*, where the pale gloss was read "Ministro" and "Vd".

The measure places values as substrings in order; it is lenient with short syllables, which is what the permuted
tables are for.

## Values

- Four proposals of `../agp1p7_extension_1889_1909/new_keys.tsv`, made there from context, agree with these clear
  texts: 1230 *clase*, 654 *aprehension*, 4641 *procurar*, 1516 *convenir*.
- `new_values.tsv`: 14 more groups read from the clear texts here (one doubtful, 6183). The 12 dictionary codes
  among them stand in alphabetical order with their neighbours in the frozen table (`bounds.txt`). Each rests on
  these pages only. `KEY_FROZEN.tsv` is not changed.
- `decryption.txt` (`python3 -I -B decode.py`) then gives a value for every group of the three telegrams.
- The clerk of the telegraph wrote the plural mark out as "quintales" (*qq*): "las 1230 quintales" is *las clases*.

## Against the second pass (maintainers' review, 28 Dec 2026)

The values here were compared with `KEY_FROZEN.tsv` and `new_keys.tsv`, not with `../second_pass_2026-12-25/values.tsv`
(Jacob Houtrouw, 25 Dec 2026). That file already has, from other telegrams with a clerk's clear text, 653 *aprehender*, 413 *v*,
3776 *menos* and 300, here, and 2115 *divulgar* and 4580 *pretensión* in `../dli13_ruiz_1890/`; also 1230, 654, 4641, 1516,
1860, 4980 and 4564. So 10 of the 14 values here and 9 of the 11 there are new. **300 is *lla*, not *ll*:** 2494 ends "entren en
e-lla", and the second pass has hue-lla and lla-me. `new_values.tsv` and `decryption.txt` are left as they were hashed.

## DLI.13.2491.1

The consul at Laredo, 21 August: 25 groups of two and three figures. The table rebuilt from DLI.13.2492.1
(`ceron_key.tsv`, branch `ceron-clave1890`) does not fit: 8 of 13, under the best permuted table (10). The clear
text on page 2 does not line up letter by letter with the groups, and no key was rebuilt. Not read here.

## Limits

Not blind: the reader saw the clear texts before typing the groups. One transcription pass, no second reader. The
clear texts in `clear_*.txt` are working copies of what is on the page; 2480 is a pale pencil gloss, and the "dos"
in `clear_2480.txt` is a wrong guess that the cipher does not carry (*de usted mil pesos*). It was left as hashed.
The first digit of the first group of 2488 is an unusual shape; 7492 is in the table as *recibida su carta fecha*,
which is what the clear text says.
