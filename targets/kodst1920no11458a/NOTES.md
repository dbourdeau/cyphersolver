# kodst1920no11458a: NDWP Division II to Polish Military Attaché in Budapest, 19 March 1920: 4-digit Kod St I Hughes telegram Ew/3 No. 11458a/II requesting urgent verification of Vienna reports on István Friedrich, a 17 March coup plot, and Col. Lehár's two Hungarian divisions (CAW-WBH I.301.8.652/2 p. 136, catalogue 6840)

Status: read in part (`47 / 87 = 54.02%` exact cipher words deducting all open-code and Grade-C holes; `47 / 49 = 95.9%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 5.33` key-permutation and `z = 6.09` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.652, part 2, PDF p. 136 (Ew/3 No. 11458a/II, disp. 11458a/II)`
- **Source URL:** https://web.archive.org/web/20200706015906id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_652_2.pdf#page=136
- **Sender & route:** Polish General Staff / NDWP Oddział II (`Warsaw -> Budapest`, `1920-03-19`)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution (4-digit code groups).
- **Recovered digit substitution(s):** Part 1 (indicator 3587): 0-9 -> 6120493785 (fit score 433.05, margin 234.38)
- **Measured length:** `118` four-digit groups (`105` distinct), `117` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Według depeszy [...] [...] w [...] [...] [...]ał [...] Frie[...]rich 13 marca Friedrich 13 marca w [...] [...] z [...]mi [...] i [...] i co[...] i [...][...][ch] celem przeprowadzenia w [...] [...]i. [...][...] stanu planow[...] na 17-go mar [...] [...][...]ą [...]ha[...] ma być gotowe 2 dywizje węgierski do w[...]enia do [...] [...]. Na [...][...]r[...][...][j] [...] być [...]y i [...]ty [...] Czech[...]. Sprawdz[...] i natychmiast donieść.

### English Translation (`translation.md`)

> According to a telegram from [our representative] in [Vienna], [Minister] Friedrich [conferred] on 13 March (Friedrich 13 March) in [...] with [...] in order to carry out a [restoration/action] in [...]. A [coup] d'état planned for 17 March; [under the command of] [Le]ha[r], 2 Hungarian divisions are reportedly ready to [march] into [Austria]. In [...] [disturbances/strikes] [against] the Czech[s] are to take place. Verify and report immediately.

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I 4-digit Hughes telegram Ew/3 No. 11458a/II (19 March 1920) to the Polish Military Attaché in Budapest citing a Vienna intelligence report that former Hungarian premier István Friedrich (repeated by encipherment dittography) met on 13 March regarding a coup planned for 17 March with two Hungarian divisions under Col. Baron Anton Lehár standing ready and actions directed against Czechoslovakia, ordering immediate verification.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no11458a`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no11458a --check`: `47/49` valued words exact (`95.9%`), `40` total holes (including `38` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no11458a`: evaluated on Polish reading with English translation
- `targets/kodst1920no11458a/control.py`: 5,000 random 10-digit keys (`z = 5.33`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 6.09`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Attached Hughes tape strip (starts '.+ warszawa szt gn 2939:-19/3,-10-50- ... 11458 a / rzym 2,- z dnia 19 marca 1920 stop') covers only up to group 78 (1025 0441); ciphertext transcribed once (not double-counted) — read: as typed/inked on archival sheet; checked: image, decode.
- Hughes tape strip worn-type artifacts: 0798 appears like '0793' (row 3 col 4), 2278 like '2273', 8496 like '8495', 8646 like '3646', 8745 like '3745', 0328 like '0323'; typed sheet is sharp and unambiguous for all of these — read: as typed/inked on archival sheet; checked: image, decode.
- Row 10 col 3 ('8[struck]114'): clerk overtyped/struck out a typo digit (looks like '4'/'z') immediately after '8', leaving '8114' — read: as typed/inked on archival sheet; checked: image, decode.
- Row 11 col 1 ('8?55'): binder punch hole completely removes the 2nd digit; not recoverable from the tape strip (which ends at 0441). Marked '?' — read: as typed/inked on archival sheet; checked: image, decode.
- Normalized typewriter lowercase 'o' -> '0' throughout — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 40 bracketed or open hole(s) (38 unvalued/Grade-C Kod St I code spans [...] and 2 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling dispatches in `I.301.8.640` part 2 (December 1920 5-digit `rzymdwa`) and `I.301.8.652` part 2 (Jan–April 1920 4-digit radio and Hughes telegrams), verifying shared digit permutations across Riga and Budapest lanes (`0316745928` shared by `cat 6421` Part 1 and `cat 6414` Part 2; `2970841536` shared by `cat 6797` Part 2 and `cat 6804`).
- [x] clear-pages - inspected full page headers, bureau dockets (`Ew/3 No. 11458a/II`), and reverse Hughes telegraph strips where present in `I_301_8_652_2.pdf`; no contemporary cleartext decipherment or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`Ew/3 No. 11458a/II`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified any faint carbon, overtyped, or telegraph-strip digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `38` open-code spans.
