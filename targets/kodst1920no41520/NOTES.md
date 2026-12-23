# kodst1920no41520: Polish General Staff (NDWP Division II) to Military Attaché in Brussels, 9 September 1920: 5-digit-packed Kod St I cipher telegram 41520 (Sz. No. 40273/II) on Ukrainian mission communiques and transit shipments via Gdańsk (CAW-WBH I.301.8.640/7 p. 9, catalogue 6648)

Status: read in part (`21 / 38 = 55.26%` exact cipher words deducting all open-code and Grade-C holes; `21 / 26 = 80.8%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 7.58` key-permutation and `z = 7.74` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 7, PDF p. 9 (Sz. No. 40273/II, disp. 41520)`
- **Source URL:** https://web.archive.org/web/20200703134704id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_7.pdf#page=9
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Brussels, 1920-09-09)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit rzymdwa transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 49756): 0-9 -> 2103956874 (fit score 95.88, margin 94.92)
- **Measured length:** `44` five-digit groups (`44` distinct), `53` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> [...] 3 września nr 1[...] komunik[...] się [...] komunikę misj ukraiń[ski]e[j] z [...] [ukraińsk]. Należy [...]. Co się [...] [...]ów wysyłanych tranzytem przez Gdańsk należ[y] [...] dal[...] wiadomości [...] do takow[go], sił, termin[u] i jak[...].

### English Translation (`translation.md`)

> [In reply to] 3 September no. 1[...], you are informed: the communique of the Ukrainian mission [...] must be [...]. As [regards] shipments sent in transit through Gdańsk, one must [gather] fur[ther] information [as] to their volume, date, and nature.

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I dispatch 41520 (Sz. No. 40273/II, packed in 5-digit groups) to the Polish Military Attaché in Brussels replying to a 3 September message concerning a Ukrainian mission communique and requesting further intelligence on quantities, dates, and nature of shipments sent in transit through Gdańsk.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no41520`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no41520 --check`: `21/26` valued words exact (`80.8%`), `17` total holes (including `12` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no41520`: evaluated on Polish reading with English translation
- `targets/kodst1920no41520/control.py`: 5,000 random 10-digit keys (`z = 7.58`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 7.74`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- L2G3 (86193): 5th digit has light/broken ribbon ink on lower-left curve, confirmed as '3' on zoomed crop — read: as typed/inked on archival sheet; checked: image, decode.
- L3G5 (06738): 2nd digit appears to be '6' with slightly faint top curve (could resemble '5' at low zoom) — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 17 bracketed or open hole(s) (12 unvalued/Grade-C Kod St I code spans [...] and 5 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 6 and 7; verified the 21–23 August 1920 transition from 4-digit `rzymdwa` grouping to 5-digit-packed `rzymdwa` grouping, shared 25 August Bucharest permutation `8691754203` (`cat 6561` and `6562`), and companion 17 September Reval/Riga dispatches (`cat 6663` and `6664`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 40273/II`), and surrounding pages in `I_301_8_640_7.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 41520`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `12` unvalued code units.
