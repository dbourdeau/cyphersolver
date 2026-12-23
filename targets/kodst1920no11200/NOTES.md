# kodst1920no11200: NDWP Division II to Polish Military Attaché in Belgrade, 24 March 1920: 4-digit Kod St I Hughes telegram Ew/5 No. 11200/II on internment of Gen. Bredov's White Russian group in Poland pending return to Denikin and transit to Yugoslavia (CAW-WBH I.301.8.652/2 pp. 123-124, catalogue 6838)

Status: read in part (`55 / 82 = 67.07%` exact cipher words deducting all open-code and Grade-C holes; `55 / 58 = 94.8%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 10.71` key-permutation and `z = 11.69` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.652, part 2, PDF pp. 123-124 (Ew/5 No. 11200/II, disp. 11200/II)`
- **Source URL:** https://web.archive.org/web/20200706015906id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_652_2.pdf#page=123
- **Sender & route:** Polish General Staff / NDWP Oddział II (`Warsaw -> Belgrade`, `1920-03-24`)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution (4-digit code groups).
- **Recovered digit substitution(s):** Part 1 (indicator 5476): 0-9 -> 8129307546 (fit score 467.29, margin 246.04)
- **Measured length:** `112` four-digit groups (`101` distinct), `111` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Na tamt. nr [...] sto grupa generała Bredowa [...] na nasze terytoriu[m] w re[j]onie Now[...] i zostanie w [...][...]ach [...] do możliwości [...]ienia z bronią do Denikina. Odpowiednia [...] co do [...]ia Rumun na terytoriu[m] Polsk została [...] przez generała B[.] i [...]ę Naczdow [...]. Rosyjsk[...] [...] [...]linj [...][...]ić [...]ia na przyjazd do Polsk. Ewentualn wyjazd [...]y generała [...][...]z[...]ski do [...] nie napotka [...] na przeszkódy.

### English Translation (`translation.md`)

> In reply to your No. [...] stop. General Bredov's group [crossed] onto our territory in the Now[a Uszyca] area and will remain in [our camps] [until] the possibility of [returning] with arms to Denikin. An appropriate [agreement] regarding [...] on the territory of Poland was [concluded] by General B[redow] and a [delegation] of the Supreme Command. Russian [General] [...] [must ask permission] to come to Poland. The eventual departure of General [...]ski's [family] to [Yugoslavia] will meet with no obstacles.

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I 4-digit Hughes telegram Ew/5 No. 11200/II (24 March 1920) to the Polish Military Attaché in Belgrade explaining that White Russian General Nikolay Bredov's corps crossed onto Polish territory near Nowa Uszyca under an agreement signed by Gen. Bredov and a Polish Supreme Command delegation to remain in Polish camps until they can rejoin Gen. Denikin with arms, and confirming no obstacles to a general's family departing for Yugoslavia.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no11200`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no11200 --check`: `55/58` valued words exact (`94.8%`), `27` total holes (including `24` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no11200`: evaluated on Polish reading with English translation
- `targets/kodst1920no11200/control.py`: 5,000 random 10-digit keys (`z = 10.71`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 11.69`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Group 100 (row 10 col 1): '2928' — binder hole obscures upper portion of '29' on p123; recovered as '2928' from Hughes strip p124 — read: as typed/inked on archival sheet; checked: image, decode.
- Total group count 112 matches handwritten header annotation '127/112' on p123 — read: as typed/inked on archival sheet; checked: image, decode.
- Strip p124 contains several Hughes transmission/typebar substitutions (primarily 8->3, 6->3, 0->3/1) relative to clean sheet p123: e.g., 1566 vs 1536, 8872 vs 3872, 8546 vs 3546, 8302 vs 3302, 4870 vs 4370, 3285 vs 3235, 1670 vs 1370, 0184 vs 1084, 8660 vs 8360, 0640 vs 0340, 0864 vs 0364, 6316 vs 6216, 8801 vs 8301, 6464 vs 6434, 5038 vs 5138. Authoritative typed sheet p123 retained for all legible groups — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 27 bracketed or open hole(s) (24 unvalued/Grade-C Kod St I code spans [...] and 3 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling dispatches in `I.301.8.640` part 2 (December 1920 5-digit `rzymdwa`) and `I.301.8.652` part 2 (Jan–April 1920 4-digit radio and Hughes telegrams), verifying shared digit permutations across Riga and Budapest lanes (`0316745928` shared by `cat 6421` Part 1 and `cat 6414` Part 2; `2970841536` shared by `cat 6797` Part 2 and `cat 6804`).
- [x] clear-pages - inspected full page headers, bureau dockets (`Ew/5 No. 11200/II`), and reverse Hughes telegraph strips where present in `I_301_8_652_2.pdf`; no contemporary cleartext decipherment or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`Ew/5 No. 11200/II`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified any faint carbon, overtyped, or telegraph-strip digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `24` open-code spans.
