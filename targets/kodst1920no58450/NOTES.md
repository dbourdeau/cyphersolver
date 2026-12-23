# kodst1920no58450: Gen. Kuliński (NDWP) to Polish Military Missions in Tallinn, Riga and Helsinki, 22 December 1920: 5-digit-packed Kod St I cipher telegram 58450 (Sz. No. 57100/II) ordering urgent reconnaissance of Bolshevik troop concentrations in the Pskov area (CAW-WBH I.301.8.640/2 p. 80, catalogue 6374)

Status: read in part (`21 / 35 = 60.00%` exact cipher words deducting all open-code and Grade-C holes; `21 / 23 = 91.3%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 5.95` key-permutation and `z = 5.55` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 2, PDF p. 80 (Sz. No. 57100/II, disp. 58450)`
- **Source URL:** https://web.archive.org/web/20200703132857id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_2.pdf#page=80
- **Sender & route:** Polish General Staff / NDWP Oddział II (`Warsaw -> Tallinn, Riga and Helsinki`, `1920-12-22`)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution (5-digit rzymdwa packing).
- **Recovered digit substitution(s):** Part 1 (indicator 50865): 0-9 -> 6128354790 (fit score 210.39, margin 86.28)
- **Measured length:** `42` five-digit groups (`42` distinct), `51` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Zarząd[...] niez[...]cznie piln[...] [...] do rejonu Psków - [...] gdzie ma się [...]ać [...] siły bolszewickie. [...] [...] natychmiast z dokładny[m] podaniem nrów i stanów [...]n[ych] [...] [...]ych [...]ek.

### English Translation (`translation.md`)

> [Order] [immediately] urgent [reconnaissance] into the Pskov area - [...] where [...] Bolshevik forces are reportedly [concentrating]. [Report] immediately with an exact statement of the numbers and strengths of the [identified] [...] [units].

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I circular dispatch 58450 (Sz. No. 57100/II, signed Maj. Gen. Stanisław Kuliński, packed in 5-digit rzymdwa groups) to Militpologne in Tallinn (Reval), Riga, and Helsinki ordering immediate reconnaissance of the Pskov region where Bolshevik forces were reportedly concentrating, with exact reporting of unit numbers and strengths.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no58450`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no58450 --check`: `21/23` valued words exact (`91.3%`), `14` total holes (including `12` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no58450`: evaluated on Polish reading with English translation
- `targets/kodst1920no58450/control.py`: 5,000 random 10-digit keys (`z = 5.95`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 5.55`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- None causing ambiguity in 4-digit unit alignment; minor typewriter ink variations and carbon smudges checked on high-resolution crops — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 14 bracketed or open hole(s) (12 unvalued/Grade-C Kod St I code spans [...] and 2 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling dispatches in `I.301.8.640` part 2 (December 1920 5-digit `rzymdwa`) and `I.301.8.652` part 2 (Jan–April 1920 4-digit radio and Hughes telegrams), verifying shared digit permutations across Riga and Budapest lanes (`0316745928` shared by `cat 6421` Part 1 and `cat 6414` Part 2; `2970841536` shared by `cat 6797` Part 2 and `cat 6804`).
- [x] clear-pages - inspected full page headers, bureau dockets (`Sz. No. 57100/II`), and reverse Hughes telegraph strips where present in `I_301_8_640_2.pdf`; no contemporary cleartext decipherment or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`Sz. No. 57100/II`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified any faint carbon, overtyped, or telegraph-strip digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `12` open-code spans.
