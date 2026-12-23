# kodst1920no26473: Polish General Staff (NDWP Division II) to Lt. Michalski at Polish Military Mission in Sevastopol, 24 June 1920: Kod St I cipher telegram 26473 (Sz. No. 26306/II) on liaison channels and Bolshevik troop transfers to the Crimean and Polish fronts (CAW-WBH I.301.8.640/4 p. 47, catalogue 7027)

Status: read in part (`26 / 48 = 54.17%` exact cipher words deducting all open-code and Grade-C holes; `26 / 34 = 76.5%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 7.40` key-permutation and `z = 7.30` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 4, PDF p. 47 (Sz. No. 26306/II, disp. 26473)`
- **Source URL:** https://web.archive.org/web/20200703135132id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_4.pdf#page=47
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Sevastopol, 1920-06-24)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted in 4-digit `rzymdwa` groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 3075): 0-9 -> 0382954617 (fit score 120.08, margin 124.65)
- **Measured length:** `69` four-digit groups (`68` distinct), `68` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> [...] 19 6 nr [...] [...]. Wysłanie [...]u do [...] [...] nie wsk[az] an[e]. [Łączność] przez [...] wystar[...]jąca. Wiadomości [co] [do] przerzuc[an]ia sił bolszewickich na front krymski [...] podawan[e]. Wobec ro[...]e pil[...] działan bolszewicy [...]ki[ch] na front polsk[im] prze[...][en]ia stąd nie [...]e.

### English Translation (`translation.md`)

> [Reply to] 19 June no. [...]. Sending a [...] to [...] is inadvisable. [Liaison] via [...] is sufficient. Intelligence [regarding] the transfer of Bolshevik forces to the Crimean front [is being] provided. In view of [...] urgent Bolshevik [...] operations on the Polish front, transfers from here are not [...].

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I dispatch 26473 (Sz. No. 26306/II, sharing the 24 June Sevastopol digit permutation 0382954617 with dispatch 25858) to Lt. Michalski in Sevastopol replying to a 19 June message, advising that sending an emissary/detachment is inadvisable because existing liaison suffices, confirming ongoing transmission of intelligence on Bolshevik troop transfers to the Crimean front, and noting developments in Bolshevik operations on the Polish front.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no26473`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no26473 --check`: `26/34` valued words exact (`76.5%`), `22` total holes (including `14` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no26473`: evaluated on Polish reading with English translation
- `targets/kodst1920no26473/control.py`: 5,000 random 10-digit keys (`z = 7.40`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 7.30`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- line 5 group 10: 8842 (first 8 crossed by paper crease/scratch; clearly 8842, matching line 3 group 5) — read: as typed/inked on archival sheet; checked: image, decode.
- line 6 group 10: 0276 (7 crossed by paper crease/scratch; clearly 0276) — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 22 bracketed or open hole(s) (14 unvalued/Grade-C Kod St I code spans [...] and 8 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` part 4; verified indicator groups, pre-switch check words (`italica`, `villa`, `ulcus`, `sisapo`, `stomachus`), and shared daily permutation `0382954617` across 24 June Sevastopol dispatches 25858 and 26473.
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 26306/II`), and surrounding pages in `I_301_8_640_4.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 26473`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `14` unvalued code units.
