# kodst1920no11963: Gen. Stanisław Haller (NDWP) to Gen. Karnicki via Constantinople, 22 March 1920: two-part 4-digit Kod St I radio-telegram Ew/5 No. 11963/II instructing how to inform Gen. Denikin of the agreement sheltering Gen. Bredov's group in Poland (CAW-WBH I.301.8.652/2 p. 139, catalogue 6842)

Status: read in part (`53 / 83 = 63.86%` exact cipher words deducting all open-code and Grade-C holes; `53 / 61 = 86.9%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 11.27` key-permutation and `z = 11.07` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.652, part 2, PDF p. 139 (Ew/5 No. 11963/II, disp. 11963/II)`
- **Source URL:** https://web.archive.org/web/20200706015906id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_652_2.pdf#page=139
- **Sender & route:** Polish General Staff / NDWP Oddział II (`Warsaw -> Constantinople`, `1920-03-22`)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution (4-digit code groups).
- **Recovered digit substitution(s):** Part 1 (indicator 3079): 0-9 -> 5894203671 (fit score 377.33, margin 195.24); Part 2 (switch 2222): 0-9 -> 3170289546 (fit score 214.98, margin 101.02)
- **Measured length:** `143` four-digit groups (`139` distinct), `141` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Na depeszę [...][6][...], grupa generała Bredowa [...] na nasze terytorrju[m] w re[j]onie [...]j [...] i zostanie w [...][...]ach aż do możliwości [...]ienia z bronią do Denikina. De[n][ki]nowi zakomunikować powyższe w [...]e [form]ie, [...]kreślając [...]y charakter stosunku wojsk polsk[ie]go do Rumun[...] ci[...]ga. Bredowa która [...]ana przez bolszewików, [...]la[...] się [...][...]ia. Odpowiednia [...] [...] do [...]ia na terytorju[m] Polsk[i] grupy [...] została [...]a przez generała B[.] i [delegac][je] Naczdow.

### English Translation (`translation.md`)

> In reply to telegram [...][6][...], General Bredov's group [crossed] onto our territory in the [Nowa Uszyca] area and will remain in [our camps] until the possibility of [returning] with arms to Denikin. Communicate the above to De[ni][ki]n in [proper] [form], [under]lining the [friendly] character of the Polish Army's attitude, in contrast to the Romanian [...] [Null: ci...ga] [toward the group of] Bredov, which, [pressed] by the Bolsheviks, found itself [without shelter]. An appropriate [agreement] [as] to the [stay] of the group on Polish territory was [signed] by General B[redow] and a [delegation] of the Supreme Command.

## 3. Cryptanalytic & Historical Notes

Two-part Polish General Staff Kod St I 4-digit radio-telegram Ew/5 No. 11963/II (22 March 1920, signed Acting Chief of General Staff Gen. Stanisław Haller, with internal key switch 2222; companion dispatch to cat 6838) sent via Constantinople to Lt. Gen. Aleksander Karnicki, instructing him to notify Gen. Anton Denikin that Poland sheltered Gen. Nikolay Bredov's hard-pressed troops near Nowa Uszyca under a bilateral agreement until they can return with arms to Denikin.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no11963`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no11963 --check`: `53/61` valued words exact (`86.9%`), `30` total holes (including `22` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no11963`: evaluated on Polish reading with English translation
- `targets/kodst1920no11963/control.py`: 5,000 random 10-digit keys (`z = 11.27`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 11.07`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- No Hughes tape strip attached on this page (radio-telegraph dispatch) — read: as typed/inked on archival sheet; checked: image, decode.
- Row 5 col 11 printed as '8559b' and row 12 col 10 printed as '7158b'; trailing lowercase 'b' suffix omitted from 4-digit group array — read: as typed/inked on archival sheet; checked: image, decode.
- Row 9 col 1 ('4?88'): binder punch hole completely removes the 2nd digit (and slightly nicks the left edge of the 3rd digit '8'); marked '?' — read: as typed/inked on archival sheet; checked: image, decode.
- Internal 4-of-a-kind switch marker '2222' preserved at row 9 col 3 (group #91) — read: as typed/inked on archival sheet; checked: image, decode.
- Normalized typewriter lowercase 'o' -> '0' throughout — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 30 bracketed or open hole(s) (22 unvalued/Grade-C Kod St I code spans [...] and 8 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling dispatches in `I.301.8.640` part 2 (December 1920 5-digit `rzymdwa`) and `I.301.8.652` part 2 (Jan–April 1920 4-digit radio and Hughes telegrams), verifying shared digit permutations across Riga and Budapest lanes (`0316745928` shared by `cat 6421` Part 1 and `cat 6414` Part 2; `2970841536` shared by `cat 6797` Part 2 and `cat 6804`).
- [x] clear-pages - inspected full page headers, bureau dockets (`Ew/5 No. 11963/II`), and reverse Hughes telegraph strips where present in `I_301_8_652_2.pdf`; no contemporary cleartext decipherment or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`Ew/5 No. 11963/II`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified any faint carbon, overtyped, or telegraph-strip digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `22` open-code spans.
