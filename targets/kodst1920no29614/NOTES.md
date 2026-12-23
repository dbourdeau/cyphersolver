# kodst1920no29614: Polish General Staff (NDWP Division II) to Military Attaché in Vienna, 16 July 1920: Kod St I cipher telegram 29614 (Sz. No. 29458/II) suspending permissions for departure/arrival to Poland until recall (CAW-WBH I.301.8.640/5 p. 18, catalogue 6468)

Status: read in part (`10 / 18 = 55.56%` exact cipher words deducting all open-code and Grade-C holes; `10 / 13 = 76.9%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 6.23` key-permutation and `z = 6.15` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 5, PDF p. 18 (Sz. No. 29458/II, disp. 29614)`
- **Source URL:** https://web.archive.org/web/20200703185506id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_5.pdf#page=18
- **Sender & route:** Polish General Staff (NDWP Oddział II) (Warsaw -> Vienna, 1920-07-16)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted in 4-digit `rzymdwa` groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (4185): 0-9 -> 0814529637 (fit score 36.22, margin 38.08)
- **Measured length:** `24` four-digit groups (`24` distinct), `23` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Wstrzymać aż do odwołania [...]anie [...] wojskow[ym] [...]y[m] z [...]iem [...] na przyjazd do Polsk[i].

### English Translation (`translation.md`)

> Suspend until further notice the [...]ing [...] to military [...] with [...] for travel/arrival to Pol[and].

## 3. Cryptanalytic & Historical Notes

Polish General Staff (NDWP Oddział II) Kod St I dispatch 29614 (Sz. No. 29458/II) to the Polish Military Attaché in Vienna ordering suspension until recall of military permits/clearances for travel to Poland.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no29614`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no29614 --check`: `10/13` valued words exact (`76.9%`), `8` total holes (including `5` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no29614`: evaluated on Polish reading with English translation
- `targets/kodst1920no29614/control.py`: 5,000 random 10-digit keys (`z = 6.23`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 6.15`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Line 1 group 2 '0405': 3rd digit is smudged/faint 'o' (0) and 4th digit has a faint/broken top bar, read as '5' — read: as typed/inked on archival sheet; checked: image, decode.
- Line 1 group 5 '6893': 2nd digit is faint on the right side; full digit height favors '8' ('6893'), though visually close to '0' ('6093') — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 8 bracketed or open hole(s) (5 unvalued/Grade-C Kod St I code spans [...] and 3 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` part 5; for circular telegram 32665 (`cat=6498`), verified both Riga copies on PDF pp. 81–82 and distinguished the separate Gdańsk re-encipherment on p. 83.
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 29458/II`), and surrounding pages in `I.301.8.640_5.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 29614`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped or faint typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `5` unvalued code units.
