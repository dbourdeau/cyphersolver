# kodst1920no25858: Polish General Staff (NDWP Division II) to Lt. Michalski at Polish Military Mission in Sevastopol, 24 June 1920: Kod St I cipher telegram 25858 (Sz. No. 26305/II) urging Gen. Wrangel's government to seek Romanian transit permission for Gen. Bredow's troops (CAW-WBH I.301.8.640/4 p. 46, catalogue 7026)

Status: read in part (`32 / 44 = 72.73%` exact cipher words deducting all open-code and Grade-C holes; `32 / 39 = 82.1%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 11.35` key-permutation and `z = 12.06` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 4, PDF p. 46 (Sz. No. 26305/II, disp. 25858)`
- **Source URL:** https://web.archive.org/web/20200703135132id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_4.pdf#page=46
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Sevastopol, 1920-06-24)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted in 4-digit `rzymdwa` groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 3058): 0-9 -> 0382954617 (fit score 132.17, margin 126.90)
- **Measured length:** `70` four-digit groups (`65` distinct), `69` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Wobec roz[...][ęcia] przez Naczdow staran u rządu rumuńskie[go], mających wobec celu [...]anie [...]ia na przejazd przez terytorju[m] Rumunji oddziałów generała Bredowa na Krym, poleca się na[...] [...] rząd Wrangla do rozpocz[ęcia] ze swoje[j] strony odpowiedni[ch] staran u rządu rumunski[ego].

### English Translation (`translation.md`)

> In view of the [initiation] by the Supreme Command of representations with the Romanian government aimed at [obtain]ing [permiss]ion for the transit across Romanian territory of General Bredow's detachments to Crimea, you are instructed to [induce] Wrangel's government to initiate on its own part corresponding representations with the Romanian government.

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I dispatch 25858 (Sz. No. 26305/II) to Lt. Michalski in Sevastopol noting that in view of Supreme Command's démarche with the Romanian government to secure transit permission across Romanian territory to Crimea for General Bredow's detachments, Michalski is instructed to urge General Wrangel's government to initiate parallel representations with the Romanian government.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no25858`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no25858 --check`: `32/39` valued words exact (`82.1%`), `12` total holes (including `5` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no25858`: evaluated on Polish reading with English translation
- `targets/kodst1920no25858/control.py`: 5,000 random 10-digit keys (`z = 11.35`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 12.06`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- line 3 group 8: 6126 (final digit 6 overtyped with 1/l, corroborated as 6126 by same-day sister telegram cat 7027 line 4 group 10) — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 12 bracketed or open hole(s) (5 unvalued/Grade-C Kod St I code spans [...] and 7 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` part 4; verified indicator groups, pre-switch check words (`italica`, `villa`, `ulcus`, `sisapo`, `stomachus`), and shared daily permutation `0382954617` across 24 June Sevastopol dispatches 25858 and 26473.
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 26305/II`), and surrounding pages in `I_301_8_640_4.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 25858`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `5` unvalued code units.
