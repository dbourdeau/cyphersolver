# kodst1920no58785: Gen. Kuliński (NDWP) to Polish Military Mission in Tallinn (Reval), 24 December 1920: 5-digit-packed Kod St I cipher telegram 58785 (Sz. No. 58946/II) requesting intelligence and Soviet press clippings on the Congress of Soviets in Moscow (CAW-WBH I.301.8.640/2 p. 79, catalogue 6373)

Status: read in part (`15 / 25 = 60.0%` exact cipher words deducting all open-code and Grade-C holes; `15 / 18 = 83.3%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 5.41` key-permutation and `z = 5.67` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 2, PDF p. 79 (Sz. No. 58946/II, disp. 58785)`
- **Source URL:** https://web.archive.org/web/20200703132857id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_2.pdf#page=79
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Tallinn, 1920-12-24)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit rzymdwa transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 63879): 0-9 -> 3156287409 (fit score 47.12, margin 48.76)
- **Measured length:** `30` five-digit groups (`30` distinct), `36` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Podać dokład[...] informacje o przebiegu [...]u sowieców w Moskw[ie]. Ze [...] [...] gazet sowiec[kich] ze [...][m] o [...]ie, powyższe [...] kurjerem.

### English Translation (`translation.md`)

> Provide detail[ed] information on the proceedings of the [Congress] of Soviets in Moscow, together with [clippings/extracts] of Soviet newspapers containing [reports] on the [Congress]; [send] the above by courier.

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I dispatch 58785 (Sz. No. 58946/II, signed Maj. Gen. Stanisław Kuliński, packed in 5-digit groups) to Militpologne Reval (Tallinn) ordering detailed intelligence on the proceedings of the All-Russian Congress of Soviets in Moscow together with relevant Soviet newspaper extracts, to be forwarded by courier.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no58785`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no58785 --check`: `15/18` valued words exact (`83.3%`), `10` total holes (including `7` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no58785`: evaluated on Polish reading with English translation
- `targets/kodst1920no58785/control.py`: 5,000 random 10-digit keys (`z = 5.41`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 5.67`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- header note: telegram number reads '58785' on the image (target prompt listed '56785') — read: as typed/inked on archival sheet; checked: image, decode.
- group 24 (57934): typed with a space as '57 934' — read: as typed/inked on archival sheet; checked: image, decode.
- group 26 (28774): 2nd digit is overtyped ('8' and '1' superimposed) — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 10 bracketed or open hole(s) (7 unvalued/Grade-C Kod St I code spans [...] and 3 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 2 and 3; verified pre-August 1920 4-digit `rzymdwa` grouping (`cat 6430, 6431, 6436, 6438`) vs. post-August 1920 5-digit-packed `rzymdwa` grouping, shared 12 October Brussels permutation `9507613842` (`cat 6383, 6384, 6385`), and shared Sevastopol permutation `3108295467` (`cat 6438` Part 2 and `cat 6379`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 58946/II`), and surrounding pages in `I_301_8_640_2.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 58785`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `7` unvalued code units.
