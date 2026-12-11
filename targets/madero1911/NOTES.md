# madero1911 - two Madero-era telegrams of 24 May 1911 in the R. Domínguez key sheet (catalogue 7102, 7103)

Status: in progress (round-32 review, 9 Dec 2026). 13 read of 22 total cipher words (7102: 5 of 5; 7103: 8 of 17). The
pre-registered measure on the contributor's lot FAILED and the pieces were chosen after it; the 7103 gaps can still be
worked on the image, which this session could not open (proxy), so this is not written up yet.

Contributed by Brice Dudout (PR #1654, 9 Dec 2026), with AI agents (Claude Opus for two transcription passes, Claude Sonnet
for arbitration, protocol, measure and reading). No human palaeographer checked the transcriptions.

## The documents

- **7102**: Francisco I. Madero (Ciudad Juárez) to Alfredo Robles Domínguez, Mexico City, 24 May 1911. Biblioteca Nacional
  de México, Archivo Francisco I. Madero, AMA Ms.M/T.1419 (https://repositorio.unam.mx/contenidos/3212). Two cipher spans,
  30 + 24 letters, in clear Spanish.
- **7103**: F. Werther (Mexico City, via Galveston) to A. Wagner, Hotel Sheldon, El Paso, 24 May 1911, Western Union copy.
  AMA Ms.M/T.1442 (https://repositorio.unam.mx/contenidos/3240). 271 cipher letters in clear Spanish on the captured sheet;
  the catalogue calls it a two-sheet telegram, and the other sheet was not captured.

The BNDM/UNAM images are CC BY-NC-ND 4.0: captured by the contributor in his browser for study and not redistributed.

## The key

The archive key sheet "R. Domínguez" (v22) of CEHM-Carso CMXV.16.1557.1 (Archivo Federico González Garza), as transcribed
by Brice Dudout on 12 Nov 2026 (`contributor_dudout_7102_7105/key_v22_dominguez.tsv`): a digraphic table, a plain letter
written as one of three row letters of its row followed by its column letter. Applied as it is, chosen before decoding:
for 7102 by its addressee, for 7103 by structural fit only (92 % of its letters parse as pairs of the sheet). Outcome
method: read after matching with key from external sources (a sheet in another archive, matched here to these telegrams).

## Result, stated plainly

- The contributor's pre-registered measure (`PREREG-0912.md`, DigiCert RFC 3161 stamp `PREREG-0912.tsr`, 9 Dec 2026
  22:02 UTC; one run, `MESURE-0912.txt`) on six letter telegrams with three sheets gave car 0.516 over 436 decoded letters
  against a best control of 0.266 of 200 shuffled keys: margin +0.250, thresholds 0.85 and +0.30. **Not validated.** The
  frozen inputs it names (the arbitrated transcription file and the key tables as JSON) are not in the repository, so the
  run cannot be repeated here as frozen.
- Only after the measure were the pieces whose output is plainly Spanish read: a post-hoc selection, not validation.

## Readings (`contributor_dudout_7102_7105/reading.md`, `translation.md`)

- **7102**: "Procure evitar vaya gobierno **Oaxaca Félix Díaz**. Debemos apoyar **Benito Juárez**." Try to prevent Félix
  Díaz from going to the governorship of Oaxaca; we must support Benito Juárez. 5 read of 5 cipher words, all 27 pairs fit.
- **7103**: "Número 4 encarga **Barra** ponga su conocimiento **plan {elecciones}** al recibirse **[ejecutivo]** presentará
  **congreso {iniciativa}** de **convocatoria {tres}** meses después **[expídase] [mínimo] [legal]** cinco **noviembre
  primarias dos** semanas después **secundarias** revisión etc quince **[diciembre] [declaración]** acepta a Hernández."
  An election calendar. 8 read of 17 cipher words.

## Checked in the round-32 review (9 Dec 2026)

- Both telegrams re-decoded with the sheet by script (greedy pairing and least-leftover pairing): 7102 as above with no
  leftover letter; every cipher span of 7103 decodes. The earlier note that only "the first 146 of 271 letters" of 7103
  were decoded compared plain letters with cipher letters: the 271 cipher letters give 147 plain letters (the n=147 of
  `MESURE-0912.txt`), and the clear words between the spans complete the calendar. The count is unchanged (8 of 17).
- The 7102 translation was corrected ("vaya gobierno Oaxaca Félix Díaz" is about the governorship of Oaxaca).
- The contributor's second sheet, v12 "Clave G.A.", is the card of `targets/mccarty1911` pair for pair (150 of 150), so
  **7105** (Madero to Vázquez Gómez, 29 May 1911) was moved there, `targets/mccarty1911/dudout_7105/` (one key, one target).
- Not in this target: **7104, 7107, 7108**, tried by the contributor with sheet v19 "Bonilla Gobernadores" (car 0.22-0.57,
  not read; Carranza's relay of 30 May, Ms.M/T.1804, says he lacked the key), and **7106**, a numeric code ("Uso clave
  Secretaría Gobernación"), no key. Their catalogue entries stay open; v19 and the numeric code are other keys.
- Prior art: no reading of these telegrams in the repository (PRs, issues, targets) or in the catalogue entries; the printed
  editions of the Madero archive were not checked for these telegrams.

## Remaining gaps

- 7103: faulty pairs in seven words, the letter of tres, iniciativa - blocker: workable; elecciones, ejecutivo, expídase,
  mínimo, legal, diciembre, declaración; check the letters on the UNAM image (proxy-refused here)
- 7103: the second sheet of the telegram - blocker: workable; not captured; the UNAM viewer is proxy-refused here
- the key: no held-out test of sheet v22 on this traffic - blocker: workable; a glossed telegram in the R. Domínguez key,
  or a decipherment of the time in BNDM or CEHM, would test it

## Escalation

- [ ] siblings: other Robles Domínguez telegrams of May-June 1911 in AMA and in CMXV not searched
- [ ] clear-pages: the second sheet of 7103 not seen
- [x] known-keys: sheets v22, v12 and v19 of CMXV.16.1557.1 tried by the contributor; v22 fits 7102 and 7103
- [ ] print: the printed Madero correspondence not checked for these telegrams
- [n/a] key-rebuild: the sheet is the archive's; no values were added
- [ ] retry: after the image check

## Transcription doubts

- 7103 t?hlcolrh (span 3, second letter) - read: ?; checked: transcription (pass A o, pass B c), decode (to/tc: only to is
  a pair of the sheet, giving e of ejecutivo); not checked on the image here
- 7103 nbhrgdpdyo?d (last span before "meses despues") - read: ?; checked: transcription (pass A c, pass B o), decode (cd =
  s gives tres; the sheet has no row o); not checked on the image here
- 7103 pale typing throughout (c/o) - read: as arbitrated; checked: transcription (two passes); not checked on the image

## Credits

Key sheet: the archive's (CMXV.16.1557.1); sheet transcription by Brice Dudout (12 Nov 2026), earlier used in
`mccarty1911` (v12) and `dallas1911` (v04); catalogue entries 7102-7108 by Daniel Bourdeau.
