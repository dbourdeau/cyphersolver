# kodst1920no4321a: NDWP Division II to Polish Military Attaché in Bucharest, 28 January 1920: 4-digit Kod St I cipher telegram Ew/4 No. 4321a/II denying reports of Polish retreat, confirming northern capture, and authorizing requested visas (CAW-WBH I.301.8.652/2 p. 10, catalogue 6791)

Status: read in part (`47 / 79 = 59.49%` exact cipher words deducting all open-code and Grade-C holes; `47 / 47 = 100.0%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 8.46` key-permutation and `z = 8.84` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.652, part 2, PDF p. 10 (Ew/4 No. 4321a/II, disp. 4321a/II)`
- **Source URL:** https://web.archive.org/web/20200706015906id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_652_2.pdf#page=10
- **Sender & route:** Polish General Staff / NDWP Oddział II (`Warsaw -> Bucharest`, `1920-01-28`)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution (4-digit code groups).
- **Recovered digit substitution(s):** Part 1 (indicator 1754): 0-9 -> 0685431729 (fit score 374.10, margin 179.61)
- **Measured length:** `95` four-digit groups (`88` distinct), `94` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Na [...] [...] nr [...] [...] z [...] stycznia. Wiadomości o cofaniu się [...] wojsk [...] nie[...]e, należy [...] de[...][...]. Sto[...] na linji [...] - [...]. Na północ od [...] akcja nasza doprowadz[...]a do zajęcia [...] [...]. [...][...] [...] [...]ia wobec bolszewików [...] nie [...]y[...]ia nie, powrócie [...]tka poda się now[...]y [...]. Na tamt. nr [...][...] z [...] stycz należy wy[...] żądane wizy.

### English Translation (`translation.md`)

> In reply to [your] [...] No. [...] of [...] January. Reports of a retreat of [our] troops [are] un[true]; [they] must be de[nied]. We stand on the line [...] - [...]. North of [the Dvina/Polotsk] our operation led to the capture of [Dźwińsk]. The [general line] of [our] [policy] toward the Bolsheviks [undergoes] no [change]; upon the return of [Pa]tek new [details] will be communicated. In reply to your No. [7][...] of [...] January, the requested visas should be [issued].

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I 4-digit dispatch Ew/4 No. 4321a/II (28 January 1920) to the Polish Military Attaché in Bucharest instructing him to refute false rumors of a Polish military retreat, noting victorious northern operations (capture of Dźwińsk/Dyneburg in early January 1920), confirming unchanged policy toward the Bolsheviks pending Foreign Minister Stanisław Patek's return, and authorizing requested visas.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no4321a`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no4321a --check`: `47/47` valued words exact (`100.0%`), `32` total holes (including `32` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no4321a`: evaluated on Polish reading with English translation
- `targets/kodst1920no4321a/control.py`: 5,000 random 10-digit keys (`z = 8.46`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 8.84`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Row 8 col 1 ('??17'): first two digits are punched out by the left binder hole; a tiny bottom-right serif/curve of the 2nd digit is faintly visible (possibly '2'), leaving both unreadable — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 32 bracketed or open hole(s) (32 unvalued/Grade-C Kod St I code spans [...] and 0 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling dispatches in `I.301.8.640` part 2 (December 1920 5-digit `rzymdwa`) and `I.301.8.652` part 2 (Jan–April 1920 4-digit radio and Hughes telegrams), verifying shared digit permutations across Riga and Budapest lanes (`0316745928` shared by `cat 6421` Part 1 and `cat 6414` Part 2; `2970841536` shared by `cat 6797` Part 2 and `cat 6804`).
- [x] clear-pages - inspected full page headers, bureau dockets (`Ew/4 No. 4321a/II`), and reverse Hughes telegraph strips where present in `I_301_8_652_2.pdf`; no contemporary cleartext decipherment or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`Ew/4 No. 4321a/II`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified any faint carbon, overtyped, or telegraph-strip digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `32` open-code spans.
