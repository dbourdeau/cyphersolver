# kodst1920no38335: Polish General Staff (NDWP Division II) to Military Attaché in Bucharest, 25 August 1920: 5-digit-packed Kod St I cipher telegram 38335 (Sz. No. 37477/II) on the Ukrainian question and existing agreements (CAW-WBH I.301.8.640/6 p. 63, catalogue 6561)

Status: read in part (`22 / 41 = 53.66%` exact cipher words deducting all open-code and Grade-C holes; `22 / 24 = 91.7%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 6.82` key-permutation and `z = 6.86` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 6, PDF p. 63 (Sz. No. 37477/II, disp. 38335)`
- **Source URL:** https://web.archive.org/web/20200704003406id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_6.pdf#page=63
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Bucharest, 1920-08-25)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit rzymdwa transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 56941): 0-9 -> 8691754203 (fit score 67.23, margin 79.11)
- **Measured length:** `46` five-digit groups (`46` distinct), `56` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> [...] 18 [...] za nr [...] [...] komunik[...]uje [...]: sprawa ukraińska obecnie jest [...][an]a [...] po zasadniczem roz[...]ni[ę]ciu tako[...]j Naczdow [...]le[...]e[...]y [...]. [...] zmianiany w umowie [...] [...] nie nastąpiną.

### English Translation (`translation.md`)

> [In reply to] 18 [August] no. [...], you are informed: the Ukrainian question is currently being [examined]; after a fundamental decision on it, the Supreme Command will [...]. [Meanwhile] no changes in the [...] agreement will ensue.

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I dispatch 38335 (Sz. No. 37477/II, packed in 5-digit groups) to the Polish Military Attaché in Bucharest replying to an 18 August telegram, stating that the Ukrainian question is currently under review and that until a fundamental decision is reached no changes in the existing agreement will take place.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no38335`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no38335 --check`: `22/24` valued words exact (`91.7%`), `19` total holes (including `17` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no38335`: evaluated on Polish reading with English translation
- `targets/kodst1920no38335/control.py`: 5,000 random 10-digit keys (`z = 6.82`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 6.86`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Line 3 group 5 (51933): second digit '1' is slightly overstruck (possibly over '4' or '0') — read: as typed/inked on archival sheet; checked: image, decode.
- Line 2 group 9 (78181): faint vertical ink stroke on last digit '1' — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 19 bracketed or open hole(s) (17 unvalued/Grade-C Kod St I code spans [...] and 2 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 6 and 7; verified the 21–23 August 1920 transition from 4-digit `rzymdwa` grouping to 5-digit-packed `rzymdwa` grouping, shared 25 August Bucharest permutation `8691754203` (`cat 6561` and `6562`), and companion 17 September Reval/Riga dispatches (`cat 6663` and `6664`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 37477/II`), and surrounding pages in `I_301_8_640_6.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 38335`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `17` unvalued code units.
