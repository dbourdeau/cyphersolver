# Julio M. Cervantes to Bernardo Reyes, Saltillo, 18 November 1885: two-digit cipher telegram (catalogue 1446)

Status: read (8 of 8 cipher runs, 110 of 110 two-digit groups, 19 of 19 cipher words).

## 1. Origin of this folder

- Split from `targets/reyes1885/` on 21 Dec 2026 under the rule "one key, one entry" (writeup skill, section 0). The
  round-20 review found the telegram still listed in `reyes1885/profile.json` and shown under "Full texts" on
  `docs/reyes1885.html`, although its key is not the 1885 Reyes-Díaz code of that page. `reyes1885` uses three-digit
  syllable groups and four- and five-digit dictionary words; this telegram uses dot-joined runs of two-digit numbers
  1-86 standing for single letters, with several homophones per letter.
- Initial transcription (`texts/DLI.2.333.1.txt`), initial 30-entry partial key (`key_cervantes_2digit.tsv`, seeded
  from the translated sibling `DLI.2.285.1`), and the initial reading of run 2 (*aprehendasele*) and the stem of run 7
  (*aprehender...*) were contributed by Feng-Yi (Hamilton) Wang (`agp1p7`) with AI assistance (Google Gemini, Anthropic
  Claude) in PR #2670 (18-21 Dec 2026).
- On 22 Dec 2026, Viktor Kvant (`kvant`) with AI assistance completed the key for all 51 distinct codes in
  `DLI.2.333.1`, corrected the three medium-confidence values from PR #2670, and read all eight cipher runs
  (110/110 groups, 100.0%).

## 2. The document

- CEHM-Carso, Fondo DLI (Archivo del General Bernardo Reyes), `DLI.2.333.1`, one page
  ([scan](http://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/2/333/1/DLI.2.333.1.0001.jpg)). "Seccion 1a Numero
  1092": Gen. Julio M. Cervantes, Jefe de la Zona, Saltillo, 18 Nov 1885, to the General commanding the federal forces
  in Nuevo León (Bernardo Reyes), Monterrey. He forwards a telegram of the 16th from Abad concerning "las maniobras del
  Macan[a] Palenque" (clipped slightly at the right margin; transcribed `Macan[do]` in PR #2670) reported by Padrón,
  with eight dot-joined cipher runs in place of the sensitive phrases. No translation is written on the sheet.
- Measured (`python docs/_check_profile.py --measure targets/cervantes1885/ciphertext.txt`): 110 two-digit groups,
  51 distinct, IC 0.0175. Runs of 15, 13, 14, 9, 9, 10, 12 and 28 groups.

## 3. Key completion and corrections to PR #2670

- All 27 high-confidence values from PR #2670 (25 independently attested in `DLI.2.285.1` plus `64=d`, `68=h` from
  *aprehendasele* / *aprehender* in `DLI.2.333.1`) hold without exception across all eight runs.
- All three medium-confidence values from PR #2670 were incorrect (arising from reading run 7 as *aprehenderlo* instead
  of *aprehender al*) and have been corrected:
  - `1`: `s` -> `u` (attested in R1 *prueba* and R8 *efectuarlo*)
  - `5`: `l` -> `a` (attested 6x across 5 runs: R1 *dan*, R3 *a* & *capital*, R4 *informado* — resolving the conflict
    already flagged by `agp1p7` in `key_cervantes_2digit.tsv` — R7 *al*, R8 *efectuarlo* & *reserva*)
  - `35`: `o` -> `l` (attested 4x across 3 runs: R3 *le* & *capital*, R7 *al*, R8 *efectuarlo*)
- Twenty-two previously unmapped numbers in `DLI.2.333.1` were recovered by constrained Spanish word/context
  reconstruction with the 27 high-confidence values fixed (all 51 distinct codes in `DLI.2.333.1` plus `16=o` from
  `DLI.2.285.1` = 52 rows in `key_cervantes_2digit.tsv`):
  - Cross-confirmed across multiple independent positions/runs (10 new + 3 corrected = 13 codes):
    `5=a` (6x, 5 runs), `35=l` (4x, 3 runs), `8=e` (3x, 3 runs: *esta*, *esactitud*, *debida*),
    `1=u` (2x, 2 runs: *prueba*, *efectuarlo*), `6=o` (2x, 2 runs: *informado*, *efectuarlo*),
    `22=e` (2x in R8: *efectuarlo*, *reserva*), `34=c` (2x, 2 runs: *capital*, *efectuarlo*),
    `39=f` (2x, 2 runs: *informado*, *efectuarlo*), `41=t` (2x, 2 runs: *capital*, *efectuarlo*),
    `47=d` (2x in R8: *debida*), `52=s` (2x, 2 runs: *esta*, *esactitud*),
    `59=t` (2x, 2 runs: *esta*, *esactitud*), `77=t` (2x, 2 runs: *esactitud*, *meritos*).
  - Single-occurrence codes uniquely pinned by Spanish lexical and syntactic constraints (12 codes):
    `3=o` (*informado*), `9=u` (*alguna*), `12=i` (*meritos*), `13=u` (*esactitud*, standard 19th-century Mexican
    orthography for *exactitud*), `18=a` (*prueba*), `27=b` (*prueba*), `42=p` (*prueba*), `45=h` (*hay*),
    `51=g` (*alguna*), `57=p` (*capital*), `79=m` (*meritos*), `86=y` (*hay*).
- No formal blind holdout split is claimed: `DLI.2.333.1` is a single 110-group telegram whose 25 `DLI.2.285.1` codes
  independently pin 59/110 (53.6%) of all positions, and the remaining 51 positions lock together across the eight runs
  via 13 multi-occurrence homophones and exact grammatical transitions into the surrounding clear Spanish (*remita + le
  a esta capital*, *para que informado con esactitud y si hay meritos para aprehender al Palenque proceda a efectuarlo
  con la debida reserva*).
- `python3 targets/cervantes1885/replay_cervantes.py` deterministically reproduces all 8 runs (`110/110 = 100.0%`).

## 4. Full decoded text

- R1 (`28.5.38.7.62.51.9.61.14.42.30.1.2.27.18`): `dan alguna prueba`
- R2 (`23.81.82.11.68.17.73.64.14.74.11.67.2`): `aprehendasele`
- R3 (`35.2.5.8.52.59.7.34.14.57.10.41.5.35`): `le a esta capital`
- R4 (`4.38.39.3.30.31.5.28.6`): `informado`
- R5 (`8.52.7.55.59.10.77.13.64`): `esactitud`
- R6 (`45.14.86.79.17.82.12.77.15.74`): `hay meritos`
- R7 (`23.81.82.11.68.17.73.64.2.30.5.35`): `aprehender al`
- R8 (`22.39.2.34.41.1.5.30.35.6.55.15.73.62.7.47.8.50.10.47.14.63.17.74.22.63.53.5`): `efectuarlo con la debida reserva`

See `reading.md` for the full integrated Spanish reading and `translation.md` for the English translation.

## Second copy (issue #4061, 25 Dec 2026)

A second copy of the eight runs, made before this folder was opened, agrees in all 110 groups. Aligning DLI.2.285.1 with its translation of the time again gives 25 codes, all as in `key_cervantes_2digit.tsv`; they cover 59 of the 110 places. The other values rest on the Spanish; twelve of them occur once. In that telegram the clear word *palanca* is given as *Dávila*, so this office used cover words. *Palenque*, *Padrón* or *Macan…* here may be cover words too; nothing proves it.

Copy and check: Brice Dudout, with Claude agents. No person has compared the figures with the scan.

## Transcription doubts

Visual verification of `DLI.2.333.1.0001.jpg` was carried out by AI vision sessions only (PR #2670 and this 22 Dec 2026
re-check; no independent human eye-check was performed on the scan). All 110 cipher digits are crisp and unambiguous on
the high-resolution CEHM scan.

- `Macan[a/do]` (clear text, line 5, right edge) - read: Macana; checked: image, decode, transcription; clear text, so the key does not bear on it; the right margin of the
  scan clips immediately after `Macan` with an ascending/rounded terminal stroke compatible with `a` (`Macana`) or
  `do` (`Macando`, PR #2670's reading); does not affect any cipher group.
- `padron` (clear text, line 6, before R1) - read: Padrón; checked: image, decode, transcription; clear text, so the key does not bear on it; written in lowercase in the
  copy (`á que se refiere padron`), functioning as the informant's surname (*Padrón*).

## Remaining gaps

- Unattested code numbers in the 1..86 table (34 numbers not appearing in `DLI.2.285.1` or `DLI.2.333.1`) - blocker: no-key-material; all 110 groups (51 distinct codes) of `DLI.2.333.1` are read (100%).

## Escalation

- [x] siblings: Fondo DLI swept in PR #2670 (about 190 scans); `DLI.2.285.1` provided 25 independent code values.
- [x] clear-pages: the sheet itself is part clear; the clear words fix the grammar around each run. No written decipherment on it.
- [x] known-keys: the 1885 Reyes-Díaz code, `diaz1886`, and `reyes1886` are distinct systems.
- [x] key-rebuild: extended from 30 values (PR #2670) to 52 values (all 51 codes of `DLI.2.333.1` + `16=o` from
  `DLI.2.285.1`), correcting 3 prior medium-confidence values (`1`, `5`, `35`).
- [x] print: not searched beyond the catalogue vetting; the telegram is read in full.
- [x] retry: the completed key replays 110 of 110.
- [x] solver: constrained Spanish reconstruction over the 22 open codes + 3 medium codes with the 27 high-confidence
  values fixed solved all 8 runs (110/110 groups, 100%).
- [x] image-check: all 110 cipher numbers re-verified against `DLI.2.333.1.0001.jpg` (AI vision only).
