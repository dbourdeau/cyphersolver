# Julio M. Cervantes to Bernardo Reyes, Saltillo, 18 November 1885: two-digit cipher telegram (catalogue 1446)

Status: attempted, open (two of eight cipher runs read as words, *aprehendasele* and *aprehenderlo*; the rest not read). No page.

## 1. Origin of this folder

- Split from `targets/reyes1885/` on 21 Dec 2026 under the rule "one key, one entry" (writeup skill, section 0). The
  round-20 review found the telegram still listed in `reyes1885/profile.json` and shown under "Full texts" on
  `docs/reyes1885.html`, although its key is not the 1885 Reyes-Díaz code of that page. The owner decided the split
  the same day. The reason, as checked: `reyes1885` reads three-digit syllable groups and four- and five-digit
  dictionary words; this telegram is written in dot-joined runs of two-digit numbers 1-86 standing for single
  letters, with several numbers per letter (`e` = 2, 11, 17; `a` = 7, 14, 23 in `key_cervantes_2digit.tsv`).
- Moved unchanged (`git mv`): `texts/DLI.2.333.1.txt` (transcription) and `key_cervantes_2digit.tsv` (partial key).
  The coverage check that was `check_cervantes()` in `reyes1885/scripts/replay_1446.py` is now `replay_cervantes.py`.
  `sources.tsv` carries the two rows that were in `reyes1885/sources.tsv`. `ciphertext.txt` (new) holds the eight
  runs, one per line, groups separated by spaces, for measuring.
- All the work below was done by Feng-Yi (Hamilton) Wang (`agp1p7`) with AI assistance (Google Gemini, Anthropic
  Claude) in PR #2670 (18-21 Dec 2026), as part of `reyes1885`. The split itself added no reading.
- Catalogue `1446` was narrowed to this telegram on 21 Dec 2026 (its "known" and "open" fields); the entry stays
  `attempted, open`.

## 2. The document

- CEHM-Carso, Fondo DLI (Archivo del General Bernardo Reyes), `DLI.2.333.1`, one page
  ([scan](http://visor.cehm.org.mx/assets/docx/fondos/jzd/DLI/2/333/1/DLI.2.333.1.0001.jpg)). "Seccion 1a Numero
  1092": Gen. Julio M. Cervantes, Jefe de la Zona, Saltillo, 18 Nov 1885, to the General commanding the federal forces
  in Nuevo León (Reyes), Monterrey. He forwards in clear Spanish a telegram of the 16th from Abad about "las maniobras
  del Macan[do] Palenque", with eight cipher runs in place of the sensitive words. No translation is written on the
  sheet (catalogue 1446: "untranslated").
- Measured (`python docs/_check_profile.py --measure targets/cervantes1885/ciphertext.txt`): 110 two-digit groups,
  51 distinct, IC 0.0175. Runs of 15, 13, 14, 9, 9, 10, 12 and 28 groups.

## 3. The key so far

- `key_cervantes_2digit.tsv` (30 values): seeded from Cervantes's translated telegram `DLI.2.285.1` (Saltillo,
  10 Nov 1885, cipher with its "Traduccion": *Correspondencia*, *lleva*, *mi aprobacion*), then five values (1, 5, 35,
  64, 68) taken from the two words of `DLI.2.333.1` itself. 27 values are graded high, 3 medium.
- `python targets/cervantes1885/replay_cervantes.py`: 64 of 110 positions (58.2%) have a value graded high; 59 of 110
  (53.6%) have a value attested in `DLI.2.285.1`. The figure 64/110 was called "held-out" in `reyes1885`; it is not,
  because two of the high values (64 and 68) come from this telegram's two words. Neither figure is a share of text read.
- Read as words (runs 2 and 7): `23.81.82.11.68.17.73.64.14.74.11.67.2` = *aprehendasele* and
  `23.81.82.11.68.17.73.64.2.30.5.35` = *aprehenderlo* (5 = l and 35 = o are graded medium). The clear context
  ("de su propósito ... y remita", "para ... Palenque proceda á") fits an order to arrest someone.

## Remaining gaps

- Runs 1, 3, 4, 5, 6 and 8 (85 of 110 groups) not read - blocker: workable. 22 of the 51 distinct numbers have no
  value; a search over the open numbers with the 30 known values fixed and a Spanish model (`lang/`) has not been run.
- More key material - blocker: no-key-material as far as swept: the Dec 2026 sweep of about 190 Fondo DLI scans
  (DLI.2.200-400, DLI.3.440-544) found only `DLI.2.285.1` as a translated telegram in this key.

## Transcription doubts

- none recorded: the transcription was made from the CEHM scan in PR #2670 and has not been checked against the image
  since the split (not checked here).

## Escalation

- [x] siblings: Fondo DLI swept in PR #2670 (about 190 scans); `DLI.2.285.1` is the only translated sibling found.
- [x] known-keys: the 1885 Reyes-Díaz code and the 1886 table (`diaz1886`) are different systems; `reyes1885/PRIOR_ART.md`
  records the War Ministry two-digit key of `reyes1886` (10..98) as distinct from this one (not re-tested in the split).
- [x] key-rebuild: 30 values from `DLI.2.285.1` and the two words.
- [ ] solver: constrained homophonic search over the open numbers with the known values fixed (not tried).
- [ ] siblings beyond the swept ranges: other Cervantes telegrams of Nov-Dec 1885 in Fondo DLI outside DLI.2.200-400
  and DLI.3.440-544 (not swept).
- [ ] print: no published decipherment searched for beyond the catalogue's prior-art pass of 28 Oct 2026.
