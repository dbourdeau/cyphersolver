# kodst1920no8541: NDWP Cipher Bureau to Polish Military Plenipotentiary in Constantinople, 24 February 1920: 4-digit Kod St I cipher telegram No. 8541/Szyfr restricting dispatches for the General personally and reprimanding breaches of elementary encipherment rules (CAW-WBH I.301.8.652/2 pp. 59-60, catalogue 6803)

Status: read in part (`23 / 53 = 43.40%` exact cipher words deducting all open-code and Grade-C holes; `23 / 30 = 76.7%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 6.29` key-permutation and `z = 6.47` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.652, part 2, PDF pp. 59-60 (No. 8541/Szyfr, disp. 8541/Szyfr)`
- **Source URL:** https://web.archive.org/web/20200706015906id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_652_2.pdf#page=59
- **Sender & route:** Polish General Staff / NDWP Oddział II (`Warsaw -> Constantinople`, `1920-02-24`)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution (4-digit code groups).
- **Recovered digit substitution(s):** Part 1 (indicator 2024): 0-9 -> 2830671549 (fit score 242.54, margin 95.93)
- **Measured length:** `69` four-digit groups (`67` distinct), `68` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Depesz[a] nr [...]15 i następn[e] z [...]em generała [...][...][...][...][...]e tylko dla nie[go]. W telegramach szyfrowanych z Konstantynopol[a] [...][...] i [...][...]ie [...][...]n[...][...] i [...]i. Powtarz[a] się z naciskiem [...][...][...][...][sze]go [...]ania naj[...]iej[szy][ch] [...] szyfrowania.

### English Translation (`translation.md`)

> Telegram No. [...]15 and subsequent ones bearing the General's [name/address] [are intended] strictly for [him] alone. In cipher telegrams from Constantinople [errors/irregularities repeatedly occur] [...]. The necessity of [strictest observance] of the most [elementary] [rules] of encipherment is emphatically reiterated.

## 3. Cryptanalytic & Historical Notes

Polish General Staff Cipher Bureau 4-digit Kod St I telegram No. 8541/Szyfr (24 February 1920) to the Polish Military Plenipotentiary in Constantinople stipulating that telegrams addressed for the General (Gen. Aleksander Karnicki) are strictly personal to him, and delivering an emphatic cryptographic reprimand over repeated violations of elementary encipherment rules in cipher dispatches from Constantinople.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no8541`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no8541 --check`: `23/30` valued words exact (`76.7%`), `30` total holes (including `23` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no8541`: evaluated on Polish reading with English translation
- `targets/kodst1920no8541/control.py`: 5,000 random 10-digit keys (`z = 6.29`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 6.47`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Group 10 ('91100', typed '911oo') is 5 digits on both p.59 typed sheet and p.60 Hughes strip; preserved verbatim — read: as typed/inked on archival sheet; checked: image, decode.
- p.60 Hughes strip preamble: 'fr warszawa szt gen 3407-93-24/2-19-20- plenipotentiaire militaire polonais constantinople .= .= nacz dow no 8541/ szyfr z dnia 24- lutego 1920-' — read: as typed/inked on archival sheet; checked: image, decode.
- Minor Hughes ribbon faintness on p.60 makes several '8' digits resemble '3' (e.g., 3438 vs 3433, 5168 vs 5163, 5085 vs 5035, 7961 vs 7931); p.59 typed sheet is clear and authoritative — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 30 bracketed or open hole(s) (23 unvalued/Grade-C Kod St I code spans [...] and 7 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling dispatches in `I.301.8.640` part 2 (December 1920 5-digit `rzymdwa`) and `I.301.8.652` part 2 (Jan–April 1920 4-digit radio and Hughes telegrams), verifying shared digit permutations across Riga and Budapest lanes (`0316745928` shared by `cat 6421` Part 1 and `cat 6414` Part 2; `2970841536` shared by `cat 6797` Part 2 and `cat 6804`).
- [x] clear-pages - inspected full page headers, bureau dockets (`No. 8541/Szyfr`), and reverse Hughes telegraph strips where present in `I_301_8_652_2.pdf`; no contemporary cleartext decipherment or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`No. 8541/Szyfr`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified any faint carbon, overtyped, or telegraph-strip digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `23` open-code spans.
