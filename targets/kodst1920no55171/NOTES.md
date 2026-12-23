# kodst1920no55171: Gen. Kuliński (NDWP) to Col. Matuszewski in Riga, 6 December 1920: 5-digit-packed Kod St I cipher telegram 55171 (Sz. No. 55180/II) on 6th Army withdrawal from the neutral zone, division liaison officers, and Minsk commission staffing (CAW-WBH I.301.8.640/2 p. 63, catalogue 6424)

Status: read in part (`60 / 107 = 56.07%` exact cipher words deducting all open-code and Grade-C holes; `60 / 69 = 87.0%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 10.64` key-permutation and `z = 11.28` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 2, PDF p. 63 (Sz. No. 55180/II, disp. 55171)`
- **Source URL:** https://web.archive.org/web/20200703132857id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_2.pdf#page=63
- **Sender & route:** Polish General Staff / NDWP Oddział II (`Warsaw -> Riga`, `1920-12-06`)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution (5-digit rzymdwa packing).
- **Recovered digit substitution(s):** Part 1 (indicator 69422): 0-9 -> 2876139540 (fit score 646.73, margin 356.94)
- **Measured length:** `123` five-digit groups (`123` distinct), `152` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Oddziały [...] armj dnia 3 [...] o godzinie 24 [...] były wycofane z pasa neutraln[go]. Na [...] nr 26[...]/25. W razie [...]enia sprawy oficerów łącznik[...][ch] należy po [...]em [...][...][m] [...]ze zgodzić się na pozostawi[...] łącznikow[ych] przy dywizja[ch] gdyż [...][...][...] takowy[ch] jest pożądane. Skład siłowy [...]i mińskiej [...][...]y instrukcją i zmiania na tako[...][j] [...]łaby now[j] [...]j porozumie[...]wczej, [...] po[...][...] [...][...] tylko ze względów finansow[ych] [...][...]ie [...] również się zgodzić. Na depeszę ów [...][...][...][...] odpowiedzi[...]o nrem [...][...][...]/2 z dnia 2 grudnia.

### English Translation (`translation.md`)

> Units of the [6th] Army had [already] been withdrawn from the neutral strip on 3 [December] at 24:00 hours. In reply to [your] No. 26[...]/25. If the issue of liaison officers is [raised], after [initial] [resistance] one should agree to leaving liaison [officers] with the divisions, since [retaining] them is desirable. The staffing composition of the Minsk [commission] is [governed] by instructions and changing it would [require] a new conciliation [commission]; [...] if only for financial reasons one should [...] also agree. That telegram [...][94][...] was answered by No. [...][12][...]/2 of 2 December.

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I dispatch 55171 (Sz. No. 55180/II, signed Maj. Gen. Stanisław Kuliński, packed in 5-digit groups) to Col. Matuszewski in Riga confirming that 6th Army troops withdrew from the neutral strip on 3 December at midnight, instructing him to concede after initial resistance to retaining division-level liaison officers, and explaining institutional and financial reasons regarding the Minsk conciliation commission's composition.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no55171`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no55171 --check`: `60/69` valued words exact (`87.0%`), `47` total holes (including `38` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no55171`: evaluated on Polish reading with English translation
- `targets/kodst1920no55171/control.py`: 5,000 random 10-digit keys (`z = 10.64`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 11.28`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Row 2 col 5 (98136): digit 3 ('1') is heavily overtyped over a lighter digit (possibly '3' or '8') — read: as typed/inked on archival sheet; checked: image, decode.
- Row 2 col 8 (06038): digit 2 ('6') is heavily overtyped over a lighter digit (possibly '5' or '0') — read: as typed/inked on archival sheet; checked: image, decode.
- Row 8 col 4 (43663): digit 1 ('4') is heavily overtyped over a smudged digit (could be '4', '2', or '8') — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 47 bracketed or open hole(s) (38 unvalued/Grade-C Kod St I code spans [...] and 9 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling dispatches in `I.301.8.640` part 2 (December 1920 5-digit `rzymdwa`) and `I.301.8.652` part 2 (Jan–April 1920 4-digit radio and Hughes telegrams), verifying shared digit permutations across Riga and Budapest lanes (`0316745928` shared by `cat 6421` Part 1 and `cat 6414` Part 2; `2970841536` shared by `cat 6797` Part 2 and `cat 6804`).
- [x] clear-pages - inspected full page headers, bureau dockets (`Sz. No. 55180/II`), and reverse Hughes telegraph strips where present in `I_301_8_640_2.pdf`; no contemporary cleartext decipherment or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`Sz. No. 55180/II`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified any faint carbon, overtyped, or telegraph-strip digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `38` open-code spans.
