# kodst1920no42451: Polish General Staff (NDWP Division II) to Military Attaché in Riga, 17 September 1920: 5-digit-packed Kod St I cipher telegram 42451 (Sz. No. 41778/II) on forwarding courier Lt. Birnbaum's packet to Capt. Bogusławski and sending four personnel (CAW-WBH I.301.8.640/7 p. 43, catalogue 6664)

Status: read in part (`24 / 48 = 50.0%` exact cipher words deducting all open-code and Grade-C holes; `24 / 31 = 77.4%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 5.67` key-permutation and `z = 5.41` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 7, PDF p. 43 (Sz. No. 41778/II, disp. 42451)`
- **Source URL:** https://web.archive.org/web/20200703134704id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_7.pdf#page=43
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Riga, 1920-09-17)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit rzymdwa transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 61929): 0-9 -> 2763045891 (fit score 97.48, margin 125.19)
- **Measured length:** `57` five-digit groups (`57` distinct), `70` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> [...]iet [...]y nr [...] [...] 4/2 niez[w]łocznie po [...] [...] od [kurjer]a porucznik[a] Birnba[...]a prze[...][ować] i wysłać [...] uzupeł resem [...] [...]sławski. O [...] [...]iu i [...]niu [...]. Zgodnie z [...][m] w dnia[ch] najbliższy[ch] przysłane będzie jeszcze [...] ludzi.

### English Translation (`translation.md`)

> Immediately upon [receipt] of [pack]et [...] no. [...] 4/2 from [courier] Lieutenant Birnba[um], re[...] and send it [...] addressed to [Captain Bogu]sławski. [Report] on [receipt] and [forwarding]. In accordance with [request], [4] more personnel will be sent in the coming days.

## 3. Cryptanalytic & Historical Notes

Companion Polish General Staff Kod St I dispatch 42451 (Sz. No. 41778/II, packed in 5-digit groups) to the Polish Military Attaché in Riga ordering that immediately upon receipt of packet no. 4/2 from courier Lieutenant Birnbaum it be forwarded to Captain Bogusławski in Reval, and noting that four additional personnel will be sent in the coming days.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no42451`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no42451 --check`: `24/31` valued words exact (`77.4%`), `24` total holes (including `17` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no42451`: evaluated on Polish reading with English translation
- `targets/kodst1920no42451/control.py`: 5,000 random 10-digit keys (`z = 5.67`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 5.41`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Line 5 group 1 (46005): second digit shows slight overstrike between '5' and '6' (micro-crop strongly favors '6') — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 24 bracketed or open hole(s) (17 unvalued/Grade-C Kod St I code spans [...] and 7 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 6 and 7; verified the 21–23 August 1920 transition from 4-digit `rzymdwa` grouping to 5-digit-packed `rzymdwa` grouping, shared 25 August Bucharest permutation `8691754203` (`cat 6561` and `6562`), and companion 17 September Reval/Riga dispatches (`cat 6663` and `6664`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 41778/II`), and surrounding pages in `I_301_8_640_7.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 42451`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `17` unvalued code units.
