# kodst1920no55650: Gen. Rozwadowski (NDWP) to Polish Military Mission in Paris, 11 December 1920: 5-digit-packed Kod St I cipher telegram 55650 (Sz. No. 57334/II) on demobilization rather than disarmament of Kaunas and Wilno forces (CAW-WBH I.301.8.640/2 p. 13, catalogue 6362)

Status: read in part (`40 / 67 = 59.7%` exact cipher words deducting all open-code and Grade-C holes; `40 / 49 = 81.6%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 8.21` key-permutation and `z = 8.25` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 2, PDF p. 13 (Sz. No. 57334/II, disp. 55650)`
- **Source URL:** https://web.archive.org/web/20200703132857id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_2.pdf#page=13
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Paris, 1920-12-11)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit rzymdwa transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 40266): 0-9 -> 2416370859 (fit score 183.62, margin 196.13)
- **Measured length:** `81` five-digit groups (`81` distinct), `100` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Na tamt. nr 3 [...]/a z [...] listopada. Akcja prowadzona przez [...] co do [...]enia frontu [naszego] na Litwie i [co] do [...][en]ia w Warszaw[.] bazy dla [...] i [...]e Wiln [...] [...]a cał[...] [...]cjo[m] Naczdow[.]. Należ[y] [się] stara[ć] aby demobilizac[...] - a nie rozbro[...] - tak wojsk kowie[ńskich] [...] i wileń[...] została zarządz[on]ą dla [...] stron wojując[...] [...].

### English Translation (`translation.md`)

> In reply to your no. 3[...]/a of [...] November. The action conducted by [...] regarding the [...] of [our] front in Lithuania and [regarding] the [establish]ment in Warsaw of a base for [...] and Wilno [...] in accordance with the [intentions] of the Supreme Command. Efforts must be made so that demobilization - and not disarm[ament] - of both the Kaunas [troops] [...] and the Wilno [troops] be ordered for [both] belligerent sides [...].

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I dispatch 55650 (Sz. No. 57334/II, signed Lt. Gen. Tadeusz Rozwadowski, packed in 5-digit groups) to Polmission Paris replying to a November message regarding the Lithuanian front and Warsaw/Wilno base arrangements, instructing Paris to strive for mutual demobilization rather than disarmament of both the Kaunas (Lithuanian) and Wilno (Central Lithuanian) forces.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no55650`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no55650 --check`: `40/49` valued words exact (`81.6%`), `27` total holes (including `18` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no55650`: evaluated on Polish reading with English translation
- `targets/kodst1920no55650/control.py`: 5,000 random 10-digit keys (`z = 8.21`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 8.25`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- group 3 (line 1, col 3): '36402' — 5th digit overtyped ('2' over '3' or '3' over '2'; darker horizontal base reads as '2') — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 27 bracketed or open hole(s) (18 unvalued/Grade-C Kod St I code spans [...] and 9 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 2 and 3; verified pre-August 1920 4-digit `rzymdwa` grouping (`cat 6430, 6431, 6436, 6438`) vs. post-August 1920 5-digit-packed `rzymdwa` grouping, shared 12 October Brussels permutation `9507613842` (`cat 6383, 6384, 6385`), and shared Sevastopol permutation `3108295467` (`cat 6438` Part 2 and `cat 6379`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 57334/II`), and surrounding pages in `I_301_8_640_2.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 55650`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `18` unvalued code units.
