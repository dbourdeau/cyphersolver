# kodst1920no26332: Polish General Staff (NDWP Division II) to Polish Military Mission in Sevastopol, 27 June 1920: Kod St I cipher telegram 26332 (Sz. No. 26332/II) on policy toward Ukrainians and Galicians and repetition of garbled telegrams (CAW-WBH I.301.8.640/4 p. 52, catalogue 7028)

Status: read in part (`30 / 55 = 54.55%` exact cipher words deducting all open-code and Grade-C holes; `30 / 35 = 85.7%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 6.55` key-permutation and `z = 6.52` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 4, PDF p. 52 (Sz. No. 26332/II, disp. 26332)`
- **Source URL:** https://web.archive.org/web/20200703135132id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_4.pdf#page=52
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Sevastopol, 1920-06-27)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted in 4-digit `rzymdwa` groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 3084): 0-9 -> 6103854927 (fit score 109.82, margin 142.93)
- **Measured length:** `77` four-digit groups (`76` distinct), `76` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Na [...] [...] [...] nr [...] 0. [Co] [do] Ukraińców nie [...]ać nadal [...]ującego stanowiska przy [...]waniu [...]ości. W stosunku do Galicjan z [...]u Bała[...]wa nie [...]aż[ować] się [...]. [...] [...] [...] z 4 6 [ka] [...]na należy powtórzyć. [Tam]t. depesz nr [...] [...] nr 8 [...] nie przes[łano], należ[...].

### English Translation (`translation.md`)

> In reply to [your] [cipher] no. [...]0. [As] [for] the Ukrainians, continue not to [change] the [...] stance while [...]ing [...]. With respect to the Galicians from Bała[chowicz?]'s [...], do not commit yourself. [...] [79] [...] of 4 June [...] must be repeated. Your telegram no. [...] no. 8[...] was not [transmitted]; it must be [...].

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I dispatch 26332 (Sz. No. 26332/II) to the Polish Military Mission in Sevastopol replying to an incoming cipher, giving instructions on maintaining stance toward Ukrainians and non-involvement regarding Galicians, and requesting repetition of garbled groups from 4 June and an unreceived local telegram.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no26332`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no26332 --check`: `30/35` valued words exact (`85.7%`), `25` total holes (including `20` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no26332`: evaluated on Polish reading with English translation
- `targets/kodst1920no26332/control.py`: 5,000 random 10-digit keys (`z = 6.55`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 6.52`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- line 6 group 5 (2393): 3rd digit is obscured by an ink blotch with a handwritten '9' written directly above it — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 25 bracketed or open hole(s) (20 unvalued/Grade-C Kod St I code spans [...] and 5 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` part 4; verified indicator groups, pre-switch check words (`italica`, `villa`, `ulcus`, `sisapo`, `stomachus`), and shared daily permutation `0382954617` across 24 June Sevastopol dispatches 25858 and 26473.
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 26332/II`), and surrounding pages in `I_301_8_640_4.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 26332`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `20` unvalued code units.
