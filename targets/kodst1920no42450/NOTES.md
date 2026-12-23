# kodst1920no42450: Polish General Staff (NDWP Division II) to Capt. Bogusławski in Tallinn, 17 September 1920: 5-digit-packed Kod St I cipher telegram 42450 (Sz. No. 41777/II) on a packet containing one million rubles sent via Maj. Myszkowski in Riga (CAW-WBH I.301.8.640/7 p. 42, catalogue 6663)

Status: read in part (`38 / 59 = 64.41%` exact cipher words deducting all open-code and Grade-C holes; `38 / 39 = 97.4%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 7.45` key-permutation and `z = 7.63` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 7, PDF p. 42 (Sz. No. 41777/II, disp. 42450)`
- **Source URL:** https://web.archive.org/web/20200703134704id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_7.pdf#page=42
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Tallinn, 1920-09-17)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit rzymdwa transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 63282): 0-9 -> 5238910467 (fit score 159.04, margin 159.25)
- **Measured length:** `70` five-digit groups (`70` distinct), `86` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Dnia 15 września został wysłany do [...]a My[...]owwski w [Ryga] [...] [...]iet zawierający [...]en miljon rubli dla [...]i Rewl. W sprawie przetransportowania [...]ie[...] do [...]la proszę skomunikować się z [...]em [...] [...]. Depesze nr 58, [...] [...] [...] i [...] otrzym[...], [...] depesz [...] i ludzi z Naczdow [...]ować.

### English Translation (`translation.md`)

> On 15 September a [pack]et containing [one] million rubles for the Reval [post] was sent to [Major] My[szk]owski in [Riga]. Regarding the transport of the [pack]et to [Rev]al, please communicate with [Major] [Myszkowski]. Telegrams nos. 58, [...], and [64] were receiv[ed]; [...] telegrams [...] and personnel from Supreme Command.

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I dispatch 42450 (Sz. No. 41777/II, packed in 5-digit groups) to Captain Bogusławski in Reval (Tallinn) advising that on 15 September a packet containing one million rubles for the Reval post was dispatched to Major Myszkowski in Riga, instructing Bogusławski to coordinate onward transport to Reval with Major Myszkowski, and confirming receipt of telegrams 58-64.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no42450`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no42450 --check`: `38/39` valued words exact (`97.4%`), `21` total holes (including `20` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no42450`: evaluated on Polish reading with English translation
- `targets/kodst1920no42450/control.py`: 5,000 random 10-digit keys (`z = 7.45`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 7.63`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Line 6 (between 29828 and 94554): heavily overstruck/cancelled 5-digit group ending with 'x', excluded from active cipher groups — read: as typed/inked on archival sheet; checked: image, decode.
- Line 7 group 6 (27461): first two digits overstruck ('2' over '7'/'2' and '7' over '4'); could be 24461 or 74461 — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 21 bracketed or open hole(s) (20 unvalued/Grade-C Kod St I code spans [...] and 1 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 6 and 7; verified the 21–23 August 1920 transition from 4-digit `rzymdwa` grouping to 5-digit-packed `rzymdwa` grouping, shared 25 August Bucharest permutation `8691754203` (`cat 6561` and `6562`), and companion 17 September Reval/Riga dispatches (`cat 6663` and `6664`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 41777/II`), and surrounding pages in `I_301_8_640_7.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 42450`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `20` unvalued code units.
