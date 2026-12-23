# kodst1920no38753: Polish General Staff (NDWP Division II) to Gen. Borowski in Gdańsk, 27 August 1920: 5-digit-packed Kod St I operational communique 38753 (Sz. No. 38269/II) on completion of northern operations and prisoners taken (CAW-WBH I.301.8.640/6 p. 44, catalogue 6556)

Status: read in part (`25 / 42 = 59.52%` exact cipher words deducting all open-code and Grade-C holes; `25 / 26 = 96.2%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 6.35` key-permutation and `z = 6.39` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 6, PDF p. 44 (Sz. No. 38269/II, disp. 38753)`
- **Source URL:** https://web.archive.org/web/20200704003406id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_6.pdf#page=44
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Gdańsk, 1920-08-27)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit rzymdwa transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 50531): 0-9 -> 9261034875 (fit score 87.06, margin 114.49)
- **Measured length:** `52` five-digit groups (`52` distinct), `63` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> [...] [...] na północy ukończona. Zdobycz jeszcze nie [...]. Na wschód od [...] [...] [...]e 3 kol[...]ny [...]e [skierowan]e na [...]. [...]ęto [...] 0 jeńców, 13 oficerów, [...] [...]. maszyn. i [...] samochody, od [...] [...] do Dniestru naogół bez zmianian.

### English Translation (`translation.md`)

> [Operations] in the north are completed. Booty has not yet been [counted]. East of [...], 3 [...] columns [were direct]ed toward [...]. [65]0 prisoners, 13 officers, [12] machine [guns], and [4] motor cars were taken; from [...] to the Dniester generally without change.

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I operational communique 38753 (Sz. No. 38269/II, packed in 5-digit groups) sent via Hughes telegraph to General Borowski in Gdańsk reporting the completion of northern operations, enemy columns retreating eastward, capture of prisoners, officers, machine guns, and motor cars, and quiet conditions south to the Dniester.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no38753`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no38753 --check`: `25/26` valued words exact (`96.2%`), `17` total holes (including `16` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no38753`: evaluated on Polish reading with English translation
- `targets/kodst1920no38753/control.py`: 5,000 random 10-digit keys (`z = 6.35`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 6.39`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- L3G8: 41932 (3rd digit slightly faded/misaligned '9', verify vs '6') — read: as typed/inked on archival sheet; checked: image, decode.
- L5G3: 40660 (1st digit overtyped, '4' vs '6' vs '8') — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 17 bracketed or open hole(s) (16 unvalued/Grade-C Kod St I code spans [...] and 1 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 6 and 7; verified the 21–23 August 1920 transition from 4-digit `rzymdwa` grouping to 5-digit-packed `rzymdwa` grouping, shared 25 August Bucharest permutation `8691754203` (`cat 6561` and `6562`), and companion 17 September Reval/Riga dispatches (`cat 6663` and `6664`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 38269/II`), and surrounding pages in `I_301_8_640_6.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 38753`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `16` unvalued code units.
