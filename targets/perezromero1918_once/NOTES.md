# M. Pérez Romero (Tokyo) to President Venustiano Carranza, two letters in key "ONCE", 18 September 1918 (`perezromero1918_once`)

- **Catalogue:** `#12996`
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/101, tomo VIII, PDF pp. 270–275 (Memórica México; legation folios 1979–1984).
- **Correspondents:** M. Pérez Romero (Mexican Legation, Tokyo) → President Venustiano Carranza (Mexico City).
- **Date:** 18 September 1918 (stamped received Palacio Nacional 27 December 1918).
- **Cipher system ("ONCE"):** Period-5 polyalphabetic substitution using five mixed alphabets (`K1..K5`) written without word breaks, with two polyphonic cipher letters (`K3:j = e/p` and `K5:j = o/s`). Both letters open with the key indicator `ONCE` and use the exact same five alphabets.

## Recovered five alphabets (cipher `a..z` → plain)

- `K1`: `eroalbxcydfzhjuwmgnpiqstvk`
- `K2`: `ueroiazbxcdyfhgjwlmnkpqstv`
- `K3`: `zkilwgtuqersoaybcxdfvhjpmn` (`j` polyphonic `e/p`)
- `K4`: `oabcudlfkhjizmrnpeqsgtvwxy`
- `K5`: `ilguyekrtoavbcwdfzsjxhmnpq` (`j` polyphonic `o/s`)

## Coverage and verification

- **Transcription:** 4735 cipher letters across both letters (all 5 cipher pages, PDF pp. 270–274; p. 275 carries the signature of Letter 2), split into 16 segments at the 7 single-letter clerk phase slips (marked with pencil slashes on the original scans).
- **Mechanical replay:** `replay.py` reproduces all 4735 cipher letters with 0.0% unmarked differences (`107` single-letter clerk slips marked in brackets, `2.26%`).
- **Statistical control:** `control.py` runs 5,000 independent random permutations of the 5 mixed alphabets against `es-modern` 4-gram LM: real = -2.264800, null mean = -7.913787 (sd = 0.322698), z = +17.51, 0/5000 exceedances, p = 0.000200.
