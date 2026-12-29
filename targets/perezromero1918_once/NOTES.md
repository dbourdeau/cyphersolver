# M. Pérez Romero (Tokyo) to President Venustiano Carranza, two letters in key "ONCE", 18 September 1918 (`perezromero1918_once`)

Status: read in part, open avenues

881 of 957 cipher words come from the key (92.1%). The other 76 have a wrong letter, almost always one, and their sense is clear.

- **Catalogue:** `#12996`
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/101, tomo VIII, PDF pp. 270–275 (Memórica México; legation folios 1979–1984).
- **Correspondents:** M. Pérez Romero (Mexican Legation, Tokyo) → President Venustiano Carranza (Mexico City).
- **Date:** 18 September 1918 (stamped received Palacio Nacional 27 December 1918).
- **Cipher system ("ONCE"):** Period-5 polyalphabetic substitution using five mixed alphabets (`K1..K5`) written without word breaks, with two polyphonic cipher letters (`K3:j = e/p` and `K5:j = o/s`). Both letters open with the key indicator `ONCE` and use the exact same five alphabets.
- **Prior work:** `research/sweep_2026-12-27_ahsedena_4815/make.py` and catalogue `#12996` already record that Daniel Bourdeau solved the five alphabets on PDF p. 270 on 27 December 2026 with a draft of its opening. The present folder independently transcribes and deciphers all 5 cipher pages across both letters (4,735 cipher letters).

## Recovered five alphabets (cipher `a..z` → plain)

- `K1`: `eroalbxcydfzhjuwmgnpiqstvk`
- `K2`: `ueroiazbxcdyfhgjwlmnkpqstv`
- `K3`: `zkilwgtuqersoaybcxdfvhjpmn` (`j` polyphonic `e/p`)
- `K4`: `oabcudlfkhjizmrnpeqsgtvwxy`
- `K5`: `ilguyekrtoavbcwdfzsjxhmnpq` (`j` polyphonic `o/s`)

## Coverage and verification

- **Transcription:** 4,735 cipher letters across both letters (all 5 cipher pages, PDF pp. 270–274; p. 275 carries the signature of Letter 2), split into 16 segments at the 7 single-letter clerk phase slips (marked with pencil slashes on the original scans).
- **Mechanical replay:** `docs/_replay.py perezromero1918_once --check` reproduces all 4,735 cipher letters with `0.0%` unmarked differences: `4,545` exact + `1` `i/y` + `106` declared polyphony = `4,652/4,735` units (`98.2%`), and `784` exact + `1` `i/y` + `96` declared polyphony = `881/957` cipher words (`92.1%`), with `76` bracket-marked words (`83` letters) recorded in both `reading.md` and `replay.tsv`. Because `881/957 = 92.1%` is below the 95% word-level read bar, the target is classified as `read in part`.
- **Statistical control:** `control.py` runs 5,000 independent random permutations of the 5 mixed alphabets against `es-modern` 4-gram LM: real = -2.259439, null mean = -7.913821 (sd = 0.322890), z = +17.51, 0/5000 exceedances, p = 0.000200.

- **Test on the second letter (`letter2_test.py`, write-up of 28 December 2026):** the five alphabets were solved again from letter 1 alone (2,561 letters), without `key.tsv`. Applied unchanged to letter 2, they give the same letter as `key.tsv` in 2,151 of 2,174 places (98.9%); the best of 1,000 shuffled keys scores -6.89 against -2.38. The test was not announced beforehand.

## Transcription doubts

- one letter on PDF p. 270 (c or e) - read: as in ciphertext.txt; checked: image, decode; noted in the review of PR #4742, which compared seven lines of that page.
- the letters of the 76 bracketed words - read: as in ciphertext.txt; checked: image, decode; only those in the 700 letters of p. 271 were compared with the scan a second time (two corrected), the rest are open (see Remaining gaps).

## Remaining gaps

- **76 bracket-marked words across Letters 1 and 2 (`83` single-letter differences, blocker: workable):** All 76 words where the reading differs from the mechanical output of `key.tsv` are marked in square brackets in `reading.md` and enumerated in `replay.tsv`. Most are single-letter clerk/typist slips or OCR/visual misreads on the 5-page typescript (e.g. `Méndez` typed as `mendes`, `Nawashima` typed as `nazashima`/`nawassima`/`napaoima`, `usted` as `usved`/`usoed`, `había` as `hauia`/`sabia`, plus 7 single-letter phase slips marked by pencil slashes on the scans). In the review of PR #4742 (an AI agent, 28 December 2026) 700 letters of p. 271 were compared with the scan: two were copied wrong (`r` for `b`, `c` for `d`), and each had made a bracketed word (*de*, *con*); both are corrected. So some of the 76 are slips of the copy and not of the clerk.

## Escalation

- [x] siblings: Checked neighbouring leaves in `exp. XI/481.5/101` tomo VIII (both letters on pp. 270–275 transcribed in full).
- [x] clear-pages: Checked p. 275 and headers/signatures; no contemporary decipherment is present in the file.
- [x] known-keys: Noted Daniel Bourdeau's prior 27 December 2026 five-alphabet solution and draft opening on p. 270 (`research/sweep_2026-12-27_ahsedena_4815/make.py`, catalogue `#12996`).
- [x] print: Checked DECODE, Cryptiana, Lasry WWI Cipher Repository, and Bernardo Montalvo's AHSEDENA index; no published edition found.
- [ ] key-rebuild: All 130 mappings across `K1..K5` (including polyphonic `K3:j=e/p` and `K5:j=o/s`) are recovered; re-collating the 76 marked words against zoomed page crops remains open to separate typist slips from transcription slips.
- [ ] retry: Re-grade the 76 marked words after scan re-collation to determine whether strict word-level agreement reaches the 95% read bar.

## Open avenues

- Compare the 76 marked words with the scan, one by one. Some will become whole.
