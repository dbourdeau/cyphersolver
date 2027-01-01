# Notes — reyes1911 (Catalogue #13098)

Status: read in part. 109 of 119 cipher words in two telegrams fit the key (91.6%): 83 of 88 in that of 13 January 1911 (94.3%), and 26 of 31 in that of 12 January (83.9%), added on 29 December 2026. One figure stands for two to four letters, so the sense chooses among the readings the key allows.

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

## Source & Context
- **Archive**: Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.5/61, tomo III, PDF pp. 18–20 (folios 511–513).
- **Date**: 13 January 1911.
- **Correspondents**: Lt. Col. Manuel Reyes (Chínipas, Chihuahua) to General Juan A. Hernández (Chihuahua).
- **Prior art**: Listed as unsolved in Bernardo Montalvo's Zenodo index (version 4).

## Cipher Structure
- **Type**: 10-digit polyphonic substitution (`0`–`9`), assigning each Spanish letter (including digraphs `ll=2` and `rr=0`, and `ñ=5`) its last digit in three alphabetical rows:
  - `1`: a, k, l, s
  - `2`: b, ll, t, u
  - `3`: c, m
  - `4`: d, n, v
  - `5`: e, ñ, w, x
  - `6`: f, o, y
  - `7`: g, p, z
  - `8`: h, q
  - `9`: i, r
  - `0`: j, rr
- **Extent**: 454 ciphertext digits in 37 runs between clear words on 3 handwritten sheets (counted in transcription.txt, 28 December 2026).
- **Historical context**: Written during the early Madero uprising in western Chihuahua (Chínipas and Témoris, January 1911), reporting the detention of National Guard officer Teodoro López and suspected complicity of Judge Pedro Ortiz.

## Transcription doubts

- 129111411 (*atrasadas*), 8176 (*hago*), 2564596 (*Teod[o]ro*) - read: as given; checked: image, decode; three numbers copied wrong at first and corrected from the scan (PDF pp. 18-20) in the review of PR #4741.

## Remaining gaps

- c[u]artel (first time), Teod[o]ro - blocker: no-key-material; one wrong figure on the sheet.
- [para] (3 51 3), [solo] (251), [tres] (3) - blocker: no-key-material; the figures do not give these words; they are guesses by the sense.

## Escalation

- [x] siblings: one, the telegram of 12 January 1911 below (added 29 December 2026).
- [x] clear-pages: the author names no clear copy; the neighbouring pages were not searched page by page in the review.
- [x] known-keys: the type (last figure of the place in the alphabet) is known from other Mexican telegrams; compared by script with the key files of the repository, none is the same.
- [x] print: the notes of the author and one repository search; no printed text was found.
- [x] key-rebuild: every number in the text has a value, except those listed above.
- [x] retry: the marked places were looked at again.

## Second telegram in the same key (`beling_t2`, 12 January 1911)

Added by Andrew Beling, with AI agents (29 December 2026), in [beling_t2/](beling_t2/) without altering the original t1 files.

- **Archive:** AHSEDENA, Fondo Operaciones Militares, exp. XI/481.5/61, tomo II, PDF pp. [353](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_61_2.pdf#page=353)–[354](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_5_61_2.pdf#page=354) (folios 464–465), Telegram no. 7, Chínipas, 12 January 1911, Lt. Col. Manuel Reyes to Gen. Juan A. Hernández. Listed as unread (`sin lectura válida`, entry `041`) in Bernardo Montalvo's Zenodo AHSEDENA index (v4/v5); no clear copy found in neighbouring leaves pp. 337–370.
- **Extent & counts:** 141 ciphertext digits (9 distinct digits: `0–7, 9`; digit `8` does not occur) across 14 interspersed runs; **26 of 31 cipher words (83.9%)** fit `key.tsv` directly (**23 of 31, 74.2%, from the image alone** excluding 3 words with doubtful handwritten `1`/`7` or smudged digits settled by the independent t1 key; counting `a[rr]esto` and `a[rr]estado` as read under the `0 = rr` rule of t1), with **5 holes** (`[de]` written `1`, `[que]` written `2`, `[q]ue` written `25`, `[de]` written `1`, and `f[u]erza` written `65971` missing `2 = u`). Combined across t1 + t2: **109 of 119 cipher words (91.6%; 106 of 119, 89.1%, from the image alone)**, 10 holes.
- **Order of the two telegrams:** No. 7 has the earlier date but the higher number, and it speaks of an earlier telegram about the same man, which fits no. 6. One of the two dates may be wrong; we have not settled this.
- **Historical context:** Dated one day before t1 (13 January 1911), reporting the prequel of the Teodoro López case: Reyes explains that he had not previously reported the arrest of National Guard officer Teodoro López because he was awaiting clarification on the contents of the letters to Rufino Soya; López had been held under arrest on half pay since 5 January until being discharged on 12 January by order of the force commander.
- **Transcription doubts (t2):** On the handwritten receiving form, the clerk frequently writes digit `1` with a wide top hook resembling `7` (in `15[1/7]25`, `105[1/7]26` *arresto*, and `1.10[5/3][1/7]2146` *arrestado*, where the fourth digit of *arrestado* is smudged/overwritten). All digits were checked on 2×–3× enlargements of the Memórica scans.
- **Verification:** Mechanical replay (`docs/_replay.py reyes1911 --check`) reproduces both t1 and t2 with `0.0%` unmarked differences. Applying t1's frozen key unchanged to t2 (`beling_t2/control.py`, 5,000 random 10-digit permutations on the unmarked exact-length runs): real match rate `1.0000` across 94 aligned digits in 8 unmarked runs (`z = 7.03`, `0/5,000` exceedances, `p <= 0.0002`).
- **Remaining gaps (t2):** `[de]` (`1`), `[que]` (`2`), `[q]ue` (`25`), `[de]` (`1`), and `f[u]erza` (`65971`) — blocker: `no-key-material`; omitted or slipped digits on the only surviving handwritten copy.

## Credit order (31 December 2026)

George Lasry read the telegram of 12 January first, on ww1ciphers.com, 29 December 2026, 02:04 UTC, with Feng-Yi Wang's key (https://www.ww1ciphers.com/m/255); Andrew Beling's reading here followed at 08:54 UTC. George Lasry reads all 42 groups; the count here (26 of 31 words) keeps to figures that fit the key as written. (request R013 in `research/ww1ciphers_lasry_2026-12-31/`)
