# kodst1920no23303: Polish General Staff (NDWP Division II) to Military Attaché in Stockholm, 7 July 1920: Kod St I cipher telegram 23303 (Sz. No. 28539/II) recalling the attaché effective 15 July for financial reasons (CAW-WBH I.301.8.640/4 p. 92, catalogue 7040)

Status: read in part (`18 / 25 = 72.0%` exact cipher words deducting all open-code and Grade-C holes; `18 / 24 = 75.0%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 8.56` key-permutation and `z = 8.61` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 4, PDF p. 92 (Sz. No. 28539/II, disp. 23303)`
- **Source URL:** https://web.archive.org/web/20200703135132id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_4.pdf#page=92
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Stockholm, 1920-07-07)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted in 4-digit `rzymdwa` groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 6053): 0-9 -> 3871905264 (fit score 87.92, margin 76.12)
- **Measured length:** `43` four-digit groups (`43` distinct), `42` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Z [dnie][m] [15] lipca zostaje Pan odwołany ze względu w [...]y finansow[ych] i przeznacz[o]ny do dyspozycji Oddział. 2 Naczdow. [Na] przyjazd następcy czeka[ć]. [Pismo] w drodze.

### English Translation (`translation.md`)

> Effective [15] July you are recalled for financial reasons and placed at the disposal of Division II of the Supreme Command. Await [the] arrival of your successor. [Letter] en route.

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I dispatch 23303 (Sz. No. 28539/II) to the Polish Military Attaché in Stockholm notifying him that effective 15 July he is recalled for financial reasons and placed at the disposal of Division II of the Supreme Command, instructing him to await his successor's arrival while a written order is en route.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no23303`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no23303 --check`: `18/24` valued words exact (`75.0%`), `7` total holes (including `1` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no23303`: evaluated on Polish reading with English translation
- `targets/kodst1920no23303/control.py`: 5,000 random 10-digit keys (`z = 8.56`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 8.61`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- L4 G1: 4?70 — 2nd digit obscured by punch hole (possibly 0, 2, 3, 5, 6, 8, or 9; bottom rim slightly obscured) — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 7 bracketed or open hole(s) (1 unvalued/Grade-C Kod St I code spans [...] and 6 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` part 4; verified indicator groups, pre-switch check words (`italica`, `villa`, `ulcus`, `sisapo`, `stomachus`), and shared daily permutation `0382954617` across 24 June Sevastopol dispatches 25858 and 26473.
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 28539/II`), and surrounding pages in `I_301_8_640_4.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 23303`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `1` unvalued code units.
