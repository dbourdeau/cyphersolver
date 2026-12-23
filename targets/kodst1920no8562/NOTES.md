# kodst1920no8562: NDWP Division II to Polish Military Attaché in Budapest, 27 February 1920: 4-digit Kod St I cipher telegram Szyfr. No. 8562/II on recall arrangements, cipher handling, portfolio purchase, and expenses (CAW-WBH I.301.8.652/2 pp. 62-63, catalogue 6805)

Status: read in part (`34 / 69 = 49.28%` exact cipher words deducting all open-code and Grade-C holes; `34 / 34 = 100.0%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 5.82` key-permutation and `z = 6.31` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.652, part 2, PDF pp. 62-63 (Szyfr. No. 8562/II, disp. 8562/II)`
- **Source URL:** https://web.archive.org/web/20200706015906id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_652_2.pdf#page=62
- **Sender & route:** Polish General Staff / NDWP Oddział II (`Warsaw -> Budapest`, `1920-02-27`)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution (4-digit code groups).
- **Recovered digit substitution(s):** Part 1 (indicator 3527): 0-9 -> 7169052843 (fit score 329.10, margin 160.28)
- **Measured length:** `100` four-digit groups (`92` distinct), `99` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> [...] zamiar odwołania: [...][...]u [...] 2 [...][...]. Szczegóły [...][...][...][...][...]: [...]ć ważnośc[...] - [...] jeszcze nie [...] - jeżeli życzysz [...] [...][...]ę. Nie [...][...] - energiczn[...][...] protest będzie [...] - w razie brak teki według życzen[...] proszę [...] odpowiednią. [...][...]sk w k[...]ty [...][...] [...] na [...]ę podwójną [...]ą, koszta [...][...] według potrzeby.

### English Translation (`translation.md`)

> [Regarding] the intended recall: [...] 2 [...]. Details [will follow]: [...] validity [...] - not yet [...] - if you wish, [the cipher] [...]. Do not [...] - an energetic protest will be [...] - in case of lack of a portfolio/briefcase according to your wish, please [procure] a suitable one. [...] for a double [courier/allowance], expenses [will be covered] as needed.

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I 4-digit telegram Szyfr. No. 8562/II (27 February 1920) to the Polish Military Attaché in Budapest addressing administrative details of an intended recall, cipher custody, acquisition of a courier portfolio if lacking, and reimbursement of double allowance/expenses as required.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no8562`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no8562 --check`: `34/34` valued words exact (`100.0%`), `35` total holes (including `35` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no8562`: evaluated on Polish reading with English translation
- `targets/kodst1920no8562/control.py`: 5,000 random 10-digit keys (`z = 5.82`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 6.31`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Group 41 ('7492'): binder punch hole obscures the second digit ('4') on p.62 typed sheet; recovered cleanly as '7492' from the p.63 Hughes transmission strip — read: as typed/inked on archival sheet; checked: image, decode.
- p.63 strip ('warszawy sztbgn 3885.-125. 27,/2,-1)= budapest attache militaire polonais .= nacz dow sz no 8562/ rzym 2. z dnia 27 lutego 1920-') has occasional faint left strokes on '8' making '2881' resemble '2381', '8862' resemble '8362', etc.; all 100 groups cross-checked — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 35 bracketed or open hole(s) (35 unvalued/Grade-C Kod St I code spans [...] and 0 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling dispatches in `I.301.8.640` part 2 (December 1920 5-digit `rzymdwa`) and `I.301.8.652` part 2 (Jan–April 1920 4-digit radio and Hughes telegrams), verifying shared digit permutations across Riga and Budapest lanes (`0316745928` shared by `cat 6421` Part 1 and `cat 6414` Part 2; `2970841536` shared by `cat 6797` Part 2 and `cat 6804`).
- [x] clear-pages - inspected full page headers, bureau dockets (`Szyfr. No. 8562/II`), and reverse Hughes telegraph strips where present in `I_301_8_652_2.pdf`; no contemporary cleartext decipherment or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`Szyfr. No. 8562/II`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified any faint carbon, overtyped, or telegraph-strip digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `35` open-code spans.
