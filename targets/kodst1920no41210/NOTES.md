# kodst1920no41210: Polish General Staff (NDWP Division II) to Gen. Borowski in Gdańsk, 11 September 1920: 5-digit-packed Kod St I operational communique 41210 (Sz. No. 40296/II) on repulsing Bolshevik attacks on the Bug and a Cossack regiment defecting to Polish lines (CAW-WBH I.301.8.640/7 p. 11, catalogue 6650)

Status: read in part (`23 / 36 = 63.89%` exact cipher words deducting all open-code and Grade-C holes; `23 / 24 = 95.8%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 8.88` key-permutation and `z = 9.11` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 7, PDF p. 11 (Sz. No. 40296/II, disp. 41210)`
- **Source URL:** https://web.archive.org/web/20200703134704id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_7.pdf#page=11
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Gdańsk, 1920-09-11)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit rzymdwa transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 50432): 0-9 -> 7459280316 (fit score 54.53, margin 57.28)
- **Measured length:** `41` five-digit groups (`41` distinct), `50` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Na południu [...] lokaln[...] kontr[...]akcjji osiąg[n]ę[...]my [...] i zdobyli [...]. Ataki bolszewik[...] na Bugu odparto. Pułk kozaków [...]skich [...]ed[...] na naszą stronę. Na północy zajęliśmy [...] [...].

### English Translation (`translation.md`)

> In the south, [in] local counteraction we achieved [successes] and captured [...]. Bolshevik attacks on the Bug were repulsed. A regiment of [...] Cossacks [crossed over] to our side. In the north we occupied [...].

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I operational communique 41210 (Sz. No. 40296/II, packed in 5-digit groups) to General Borowski in Gdańsk reporting local counteraction gains and captures in the south, repulsion of Bolshevik attacks on the Bug River, the defection of a Cossack regiment over to the Polish side, and territorial captures in the north.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no41210`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no41210 --check`: `23/24` valued words exact (`95.8%`), `13` total holes (including `12` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no41210`: evaluated on Polish reading with English translation
- `targets/kodst1920no41210/control.py`: 5,000 random 10-digit keys (`z = 8.88`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 9.11`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- L1G3 (370?2): 4th digit physically punched/blackened out — read: as typed/inked on archival sheet; checked: image, decode.
- L1G5 (52?89): 3rd digit physically punched/blackened out — read: as typed/inked on archival sheet; checked: image, decode.
- L2G2 (?6663): 1st digit physically punched/blackened out — read: as typed/inked on archival sheet; checked: image, decode.
- L2G6 (?7077): 1st digit physically punched/blackened out (paper tear/hole) — read: as typed/inked on archival sheet; checked: image, decode.
- L3G6 (?9100): 1st digit physically punched/blackened out (paper tear/hole) — read: as typed/inked on archival sheet; checked: image, decode.
- L4G1 (98897): small dark blot on right side of 4th digit, readable as '9' — read: as typed/inked on archival sheet; checked: image, decode.
- L4G7 (1042?): 5th digit physically punched/blackened out — read: as typed/inked on archival sheet; checked: image, decode.
- L5G1 (36713): small dark blot above 5th digit, readable as '3' — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 13 bracketed or open hole(s) (12 unvalued/Grade-C Kod St I code spans [...] and 1 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 6 and 7; verified the 21–23 August 1920 transition from 4-digit `rzymdwa` grouping to 5-digit-packed `rzymdwa` grouping, shared 25 August Bucharest permutation `8691754203` (`cat 6561` and `6562`), and companion 17 September Reval/Riga dispatches (`cat 6663` and `6664`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 40296/II`), and surrounding pages in `I_301_8_640_7.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 41210`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `12` unvalued code units.
