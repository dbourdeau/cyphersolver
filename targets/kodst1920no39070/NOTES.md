# kodst1920no39070: Gen. Rozwadowski (NDWP) to Military Attachés in Helsinki, Riga and Tallinn, 31 August 1920: 5-digit-packed Kod St I circular 39070 (Sz. No. 38938/II) on fighting Budyonny, Soviet mobilization to age 50, and isolation of the delegation (CAW-WBH I.301.8.640/6 p. 103, catalogue 6574)

Status: read in part (`42 / 70 = 60.0%` exact cipher words deducting all open-code and Grade-C holes; `42 / 45 = 93.3%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 6.44` key-permutation and `z = 6.59` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 6, PDF p. 103 (Sz. No. 38938/II, disp. 39070)`
- **Source URL:** https://web.archive.org/web/20200704003406id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_6.pdf#page=103
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Helsinki, Riga and Tallinn, 1920-08-31)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit rzymdwa transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 50932): 0-9 -> 5139206748 (fit score 106.45, margin 144.29)
- **Measured length:** `78` five-digit groups (`78` distinct), `96` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Na północy [...] [...][...]my [...]. W centr[...] [...], w [...]jonie [...][ia] [...] Budiennego. [...]k [...] w toku. Sowiecy ogłosi[...]y mobilizacje [...]ą od [...] do 50 lat. [...] delegacja w [...]u jest internowana gdyż [...] [...]a[...]enia poza ob[...] [...]czy i [...] się [je]j porozumienie radjo z Warszaw[ą]. Donieść o [...]ych stosunk[...] w bolszewick[...]i.

### English Translation (`translation.md`)

> In the north [...]. In the centre [...], in the area of [...] Budyonny's [cavalry]. [Counterattac]k [...] in progress. The Soviets proclaimed [...] mobilization from [...] up to 50 years of age. The [...] delegation in [...] is interned because [...] beyond the [bounds] [...] and its radio communication with Warsaw [...]. Report on [internal] conditions in Bolshevik [Russia].

## 3. Cryptanalytic & Historical Notes

Polish General Staff circular Kod St I dispatch 39070 (Sz. No. 38938/II, signed Lt. Gen. Tadeusz Rozwadowski, packed in 5-digit groups) to Helsinki, Riga, and Capt. Bogusławski in Reval reporting fighting in the area of Budyonny's cavalry, Soviet mobilization up to age 50, internment/isolation of the delegation over unauthorized conduct and radio contact with Warsaw, and requesting intelligence on conditions inside Bolshevik Russia.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no39070`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no39070 --check`: `42/45` valued words exact (`93.3%`), `28` total holes (including `25` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no39070`: evaluated on Polish reading with English translation
- `targets/kodst1920no39070/control.py`: 5,000 random 10-digit keys (`z = 6.44`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 6.59`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- L1 G4 (6142?): 5th digit completely obliterated by black ink blot/hole — read: as typed/inked on archival sheet; checked: image, decode.
- L1 G5 (0?878): 2nd digit completely obliterated by black ink blot/hole — read: as typed/inked on archival sheet; checked: image, decode.
- L6 G3 (591?7): 4th digit completely obliterated by hole/tear/dark spot — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 28 bracketed or open hole(s) (25 unvalued/Grade-C Kod St I code spans [...] and 3 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 6 and 7; verified the 21–23 August 1920 transition from 4-digit `rzymdwa` grouping to 5-digit-packed `rzymdwa` grouping, shared 25 August Bucharest permutation `8691754203` (`cat 6561` and `6562`), and companion 17 September Reval/Riga dispatches (`cat 6663` and `6664`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 38938/II`), and surrounding pages in `I_301_8_640_6.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 39070`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `25` unvalued code units.
