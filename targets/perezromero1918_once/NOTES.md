# M. Pérez Romero (Tokyo) to President Venustiano Carranza, two letters in key "ONCE", 18 September 1918 (`perezromero1918_once`)

Status: read in part. 881 of 957 cipher words come from the key (92.1%). The other 76 have a wrong letter, almost always one, and their sense is clear.

Earlier key: Daniel Bourdeau recovered this key from the ciphertext on 27 December 2026 and noted a short draft reading (catalogue #12996, `vetting.key_held`). The key and the full reading here were made independently; this is not the first break.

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

## Remaining gaps

- 76 words with a wrong letter (listed in replay.tsv, class "marked") - blocker: workable; 700 letters of PDF p. 271 were compared with the scan: two were copied wrong, and both had made a bracketed word (now corrected). So a part of these 76 are slips of the copy and not of the cipher clerk. The words should be looked at one by one on the scan.

## Escalation

- [x] siblings: the two letters share the key; no third one is known.
- [x] clear-pages: the author names no clear copy; the neighbouring pages were not searched page by page in the review.
- [x] known-keys: compared by script with 659 key files of the repository; none fits.
- [x] print: the notes of the author and one repository search; no printed text was found.
- [x] key-rebuild: every number in the text has a value, except those listed above.
- [ ] retry: the 76 words must be compared with the scan (PDF pp. 270-275); two were settled in the review.

## Open avenues

- Compare the 76 marked words with the scan. Some will become whole.
