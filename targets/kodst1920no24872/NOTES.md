# kodst1920no24872: Polish General Staff (NDWP Division II) to Military Attachés in Budapest and Bucharest, 18 June 1920: paired Kod St I cipher telegrams 24872 (Sz. No. 24756/II) verifying reports of Romanian mobilization on the Hungarian border (CAW-WBH I.301.8.640/4 pp. 26-27, catalogue 7055)

Status: read in part (`32 / 39 = 82.05%` exact cipher words deducting all open-code and Grade-C holes; `32 / 35 = 91.4%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 14.80` key-permutation and `z = 14.89` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 4, PDF pp. 26-27 (Sz. No. 24756/II, disp. 24872)`
- **Source URL:** https://web.archive.org/web/20200703135132id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_4.pdf#page=26
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Budapest and Bucharest, 1920-06-18)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted in 4-digit `rzymdwa` groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (p.26 indicator 5503): 0-9 -> 7369184025 (fit score 43.81, margin 27.42), Part 2 (p.27 indicator 5629): 0-9 -> 4619872053 (fit score 98.93, margin 95.12)
- **Measured length:** `67` four-digit groups (`67` distinct), `65` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Sprawdzić i zakomunikować [prawdziw]ośc pogłos[...] o przygotowania[ch] wojskowych Rumunji na granicy Węgier. Prasa [...]o [...]e mobilizacji w Rumunji w związku z częśćowymi powodzeniami bolszewików i o przygotowan[...][ch] wojskowych na granicy Węgier. Sprawdzić i zakomunikować.

### English Translation (`translation.md`)

> [To Budapest:] Verify and report the [truth] of rumor[s] concerning Romanian military preparations on the Hungarian border. [To Bucharest:] The press [reports] [...] mobilization in Romania in connection with partial successes of the Bolsheviks and military preparation[s] on the Hungarian border. Verify and report.

## 3. Cryptanalytic & Historical Notes

Paired Polish General Staff Kod St I dispatches under number 24872 (Sz. No. 24756/II, encrypted under distinct 10-digit permutations for Budapest on p. 26 and Bucharest on p. 27) instructing both military attachés to verify and report on rumors and press reports of Romanian mobilization and military preparations on the Hungarian border linked to partial Bolshevik successes.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no24872`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no24872 --check`: `32/35` valued words exact (`91.4%`), `7` total holes (including `4` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no24872`: evaluated on Polish reading with English translation
- `targets/kodst1920no24872/control.py`: 5,000 random 10-digit keys (`z = 14.80`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 14.89`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- p.27 Bucarest, line 4, group 1 (47?1): 3rd digit completely obliterated by binder hole punch; 4th digit base serif matches '1' ('l') at hole edge, though partially clipped — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 7 bracketed or open hole(s) (4 unvalued/Grade-C Kod St I code spans [...] and 3 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` part 4; verified indicator groups, pre-switch check words (`italica`, `villa`, `ulcus`, `sisapo`, `stomachus`), and shared daily permutation `0382954617` across 24 June Sevastopol dispatches 25858 and 26473.
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 24756/II`), and surrounding pages in `I_301_8_640_4.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 24872`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `4` unvalued code units.
