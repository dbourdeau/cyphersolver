# kodst1920no5626: NDWP Division II to Polish Military Attaché in Bucharest, 5 February 1920: 4-digit Kod St I Hughes telegram Ew/4 No. 5626/II recommending Romania admit, disarm, and intern Gen. Schilling's retreating White Russian units in Bessarabia (CAW-WBH I.301.8.652/2 pp. 16-17, catalogue 6794)

Status: read in part (`26 / 41 = 63.41%` exact cipher words deducting all open-code and Grade-C holes; `26 / 31 = 83.9%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 7.90` key-permutation and `z = 7.94` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.652, part 2, PDF pp. 16-18 (Ew/4 No. 5626/II, disp. 5626/II)`
- **Source URL:** https://web.archive.org/web/20200706015906id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_652_2.pdf#page=16
- **Sender & route:** Polish General Staff / NDWP Oddział II (`Warsaw -> Bucharest`, `1920-02-05`)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution (4-digit code groups).
- **Recovered digit substitution(s):** Part 1 (indicator 1753): 0-9 -> 0685914237 (fit score 243.78, margin 121.03)
- **Measured length:** `63` four-digit groups (`63` distinct), `62` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> [Generał] [Szy]lling [...] rząd rumuński o [...]enie do [Besarab][ji] oddziałów [...]ich z ciężką [...][...] pociągami pancernymi. Stanowisko Naczdow zakomunikow[...][...][...] streszcza się w [tem] że oddziały te [...]uje [się] [...]ć do Rumunji, rozbroić i intern[ować].

### English Translation (`translation.md`)

> [General] [Schi]lling [asked] the Romanian government to [admit] into [Bessarabia] [Russian] detachments with heavy [artillery and] armored trains. The Supreme Command's position communicated [to the Foreign Ministry] is summed up in [this]: that it is [advised] to [admit] those detachments into Romania, disarm them, and intern [them].

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I 4-digit Hughes telegram Ew/4 No. 5626/II (5 February 1920, with reverse Hughes tape) to the Polish Military Attaché in Bucharest reporting White Russian General Nikolay Schilling's request to Bucharest to let his retreating Novorossiya troops, heavy artillery, and armored trains cross into Bessarabia, and stating the Polish Supreme Command's recommendation that Romania admit, disarm, and intern them.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no5626`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no5626 --check`: `26/31` valued words exact (`83.9%`), `15` total holes (including `10` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no5626`: evaluated on Polish reading with English translation
- `targets/kodst1920no5626/control.py`: 5,000 random 10-digit keys (`z = 7.90`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 7.94`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Cross-checked all 63 groups against the Hughes telegraph transmission strip on p.17 (header: '+ + warszawa szt gn 592 5/2,-17 10- bucarest attache militaire polonais .= naczel dow ew /4 no 5626/ rzym 2;- z dnia 5,- lutego 1920'); 100% agreement between p.16 and p.17 — read: as typed/inked on archival sheet; checked: image, decode.
- p.18 is a separate re-encryption/adaptation dated 11/II-20 (Ew/4 No.5626/IIz dnia 11 lutego 1920) with completely different ciphertext; excluded from groups to avoid mixing/double-counting — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 15 bracketed or open hole(s) (10 unvalued/Grade-C Kod St I code spans [...] and 5 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling dispatches in `I.301.8.640` part 2 (December 1920 5-digit `rzymdwa`) and `I.301.8.652` part 2 (Jan–April 1920 4-digit radio and Hughes telegrams), verifying shared digit permutations across Riga and Budapest lanes (`0316745928` shared by `cat 6421` Part 1 and `cat 6414` Part 2; `2970841536` shared by `cat 6797` Part 2 and `cat 6804`).
- [x] clear-pages - inspected full page headers, bureau dockets (`Ew/4 No. 5626/II`), and reverse Hughes telegraph strips where present in `I_301_8_652_2.pdf`; no contemporary cleartext decipherment or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`Ew/4 No. 5626/II`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified any faint carbon, overtyped, or telegraph-strip digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `10` open-code spans.
