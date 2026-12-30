# charles1922b: "Charles" to Félix Díaz, 10 November 1922 (CEHM-Carso DCXXI.7.660.2)

Status: no write-up

This letter was first read by George Lasry on The WWI Cipher Repository in December 2026 (his file of 30 Dec 2026,
`research/ww1ciphers_lasry_2026-12-30b`, message 15937). Here it is re-read with a key this repository holds, from our
own transcription of the scan, as a check. Others read it first, so by the project rule (the Perwich 1670 precedent,
`targets/perwich`) there is no page.

Outcome: read from existing decipherment.

## Sources

- CEHM-Carso, Fondo DCXXI (Archivo de Félix Díaz), `DCXXI.7.660.2`, "Charles" to "Muy querido amigo", "Noviembre
  10-1922", three typed pages. Pages 1 and 2 are wholly in clear; the 9 cipher words are on page 3, with pencil names
  in the left margin in a period hand (Ernesto Zorrilla, En San Antonio, Dn Pablo, G. Pous, de la Hoz, Pablo
  González, el ferrocarrilero, Eduardo del Moral).
  Scans: https://visor.cehm.org.mx/assets/docx/fondos/jzd/DCXXI/7/660/2/DCXXI.7.660.2.0001.jpg ... `.0003.jpg`
  (0004 is 404). Saved in `scans/` (git-ignored), fetched 30 Dec 2026 by curl, 2 s apart.

## Key: charles1922 does not read this letter; carlos1924 does

The assignment named `targets/charles1922` (one number per letter, 28 values, from the Berber letter of
September 1921). **It does not fit:** only 24 of the 88 numbers have a value in it, and none of those 24 gives the
letter the carlos1924 table and the period glosses give (`decryption.txt`, column C: `·u···z·` for *Ernesto*).
Its values and this letter's disagree throughout (charles1922 has 18 = a, 49 = z, 89 = o; here 18 = z, 49 = t,
89 = l).

A search of every key file in `targets/` and `research/` for the values the margin gives (Ernesto Zorrilla) found
one table that fits all of them: **`targets/carlos1924/key.tsv`**, the homophonic number table of "Carlos" (who also
signs "Charles", DCXXI.11.1102.1 in that target), with `$` = rr and `%` = ll. With it, and the three values its
`beling/key.tsv` adds (only 98 = h is used here), 87 of the 88 numbers give the glossed names. Credits as carlos1924
records them: key rebuilt from the period notes by Brice Dudout (with Claude agents), values added by Andrew Beling.

The one number carlos1924 does not hold is **28** (in *Don Pablo*); the margin "Dn Pablo" and his file both give p.
It is recorded as his only and not counted as ours.

## Results

| Letter | Cipher words | Read, held key (carlos1924) | His units | Agree | His only | Transcription differs |
|---|---|---|---|---|---|---|
| DCXXI.7.660.2 | 9 (88 numbers) | 8 (88.9%; read under the short-text floor, 1 hole) | 88 | 87 | 1 (28 = p) | 0 |

The transcription agrees with his figure for figure (88 of 88). 28 was re-checked at 4x: a clear 28.

## Files

- `transcription.txt`: our transcription, made before his groups were opened.
- `decode.py`: decrypts it with both tables (column C, charles1922; column K, carlos1924); writes `decryption.txt`
  and `words_DCXXI.7.660.2.txt`; `--check`.
- `compare.py`: comparison with his groups (and the charles1922 value per unit); writes `comparison.tsv`.
- `reading.md`: the Spanish set in the clear sentences, and our English translation.

## Remaining gaps

- 28 in word 04 (*Don [p]ablo*): no value in any held key - blocker: no-key-material (the period margin and his file
  give p; one occurrence). Not written into `targets/carlos1924` (this task edits only its own folder).

## Escalation

- Known keys: charles1922 applied and ruled out; every key file in the repository searched; carlos1924 applied.
- Clear pages: all three pages opened; the margin glosses read and compared.
- Re-check: the one open number re-read at 4x.
