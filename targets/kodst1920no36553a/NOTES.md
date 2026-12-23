# kodst1920no36553a: Polish General Staff (NDWP Division II) to Military Attaché in Bucharest, 25 August 1920: 5-digit-packed Kod St I cipher telegram 36553a (Sz. No. 37478/II) on conditional future transit of two Ukrainian divisions in case of peace with Soviet Russia (CAW-WBH I.301.8.640/6 p. 64, catalogue 6562)

Status: read in part (`34 / 53 = 64.15%` exact cipher words deducting all open-code and Grade-C holes; `34 / 41 = 82.9%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 9.47` key-permutation and `z = 9.55` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 6, PDF p. 64 (Sz. No. 37478/II, disp. 36553a)`
- **Source URL:** https://web.archive.org/web/20200704003406id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_6.pdf#page=64
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Bucharest, 1920-08-25)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit rzymdwa transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 56129): 0-9 -> 8691754203 (fit score 130.09, margin 119.65)
- **Measured length:** `61` five-digit groups (`61` distinct), `75` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Na [...] nr [...] 97 komunikuje się: [...]ie 2 dywizji ukraiń[ch] do [...]sy obecnie jest niemoż[liwe], ze względu na [...][ienie] frontu [...]iego. [...] moż[...][m] byłoby to w tym [wypad]ku [...]by nastąpiło zawarcie pokoju z Rosj[ą] sowieccką i w tym celu [...] poczyni[ć] [...] przygotowania u rządu rumuńskiego [...].

### English Translation (`translation.md`)

> In reply to [your] no. [16]97, you are informed: [sending] 2 Ukrainian divisions to [Odes]sa is currently imposs[ible] owing to the [state] of the [...] front. This would become possible in the [event] that peace were concluded with Soviet Russia, and to that end preliminary preparations [should] be made with the Romanian government [...].

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I dispatch 36553a (Sz. No. 37478/II, sharing the 25 August Bucharest digit permutation 8691754203 with dispatch 38335) informing Bucharest that transferring two Ukrainian divisions is currently impossible because of the front situation, though it would become possible if peace were concluded with Soviet Russia, for which preliminary preparations with the Romanian government should be made.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no36553a`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no36553a --check`: `34/41` valued words exact (`82.9%`), `19` total holes (including `12` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no36553a`: evaluated on Polish reading with English translation
- `targets/kodst1920no36553a/control.py`: 5,000 random 10-digit keys (`z = 9.47`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 9.55`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Line 3 group 3 (11489): first three digits heavily overstruck (possibly '17489' or '11489' over other digits; last two '89' are clear) — read: as typed/inked on archival sheet; checked: image, decode.
- Line 6 group 2 (20149): stray typewriter letter 'n' appears right after '9' ('20149n'), excluded from the 5-digit group — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 19 bracketed or open hole(s) (12 unvalued/Grade-C Kod St I code spans [...] and 7 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 6 and 7; verified the 21–23 August 1920 transition from 4-digit `rzymdwa` grouping to 5-digit-packed `rzymdwa` grouping, shared 25 August Bucharest permutation `8691754203` (`cat 6561` and `6562`), and companion 17 September Reval/Riga dispatches (`cat 6663` and `6664`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 37478/II`), and surrounding pages in `I_301_8_640_6.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 36553a`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `12` unvalued code units.
