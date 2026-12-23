# kodst1920no33650: Chief of General Staff Rozwadowski to Capt. Bogusławski in Reval (Tallinn), 6 August 1920: Kod St I cipher telegram 33650 (Sz. No. 34181/II, signed Witek) on operational plans, personnel cooperation, and expected arrival in Reval between 14 and 18 August (CAW-WBH I.301.8.640/5 p. 100, catalogue 6506)

Status: read in part (`27 / 44 = 61.36%` exact cipher words deducting all open-code and Grade-C holes; `27 / 30 = 90.0%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 5.64` key-permutation and `z = 5.55` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 5, PDF p. 100 (Sz. No. 34181/II, disp. 33650)`
- **Source URL:** https://web.archive.org/web/20200703185506id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_5.pdf#page=100
- **Sender & route:** Gen. Tadeusz Rozwadowski (Chief of General Staff, NDWP) (Warsaw -> Tallinn, 1920-08-06)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted in 4-digit `rzymdwa` groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (6382): 0-9 -> 4237081596 (fit score 86.05, margin 100.98)
- **Measured length:** `64` four-digit groups (`63` distinct), `63` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> O[...]any przez nas plan [...]y. [...]e przy[ciąg]ę. Pracy ludzi [...] [...] porozumieewać się z [...] w [...]ę, [...] [ować] nie możemy. Z [...]ją należy współ[...]ać nadal i [...]. [...] w Rew[lu] między 14 a 18 [...] [...]. Witek.

### English Translation (`translation.md`)

> The plan [...]ed by us [...]. I will bring/attract [...]. Regarding the work of the people [...] to communicate with [...] in [...], we cannot [...]. With [...] one must continue to cooper[ate] and [...]. [I will be] in Rev[al] between 14 and 18 [August]. Witek.

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I dispatch 33650 (Sz. No. 34181/II) signed in cipher 'Witek' and transmitted over Gen. Rozwadowski's signature to Capt. Bogusławski in Reval (Tallinn) discussing operational plans, inability to communicate directly with one party, continued cooperation with another, and planned presence in Reval between 14 and 18 August.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no33650`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no33650 --check`: `27/30` valued words exact (`90.0%`), `17` total holes (including `14` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no33650`: evaluated on Polish reading with English translation
- `targets/kodst1920no33650/control.py`: 5,000 random 10-digit keys (`z = 5.64`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 5.55`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Line 2, group 2 (0491): 4th digit is a heavy strikeover — appears to be uppercase 'I' (used for 1) struck over a rounded digit ('6', '5', or '0'); transcribed as 0491 — read: as typed/inked on archival sheet; checked: image, decode.
- Line 5, group 7 (8643): typed as 'n8643' with a stray lowercase 'n' immediately preceding 8643 (omitted from numeric group) — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 17 bracketed or open hole(s) (14 unvalued/Grade-C Kod St I code spans [...] and 3 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` part 5; for circular telegram 32665 (`cat=6498`), verified both Riga copies on PDF pp. 81–82 and distinguished the separate Gdańsk re-encipherment on p. 83.
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 34181/II`), and surrounding pages in `I.301.8.640_5.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 33650`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped or faint typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `14` unvalued code units.
