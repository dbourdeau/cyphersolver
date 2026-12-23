# kodst1920no45792: Polish General Staff (NDWP Division II) to Military Attaché in Copenhagen, 5 October 1920: 5-digit-packed Kod St I cipher telegram 45792 (Sz. No. 45494/II) on an agent delivering Bolshevik diplomatic/mission ciphers under Oddział II credential B.W. (CAW-WBH I.301.8.640/3 p. 12, catalogue 6382)

Status: read in part (`35 / 55 = 63.64%` exact cipher words deducting all open-code and Grade-C holes; `35 / 38 = 92.1%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 6.65` key-permutation and `z = 6.47` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 3, PDF p. 12 (Sz. No. 45494/II, disp. 45792)`
- **Source URL:** https://web.archive.org/web/20200703132419id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_3.pdf#page=12
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Copenhagen, 1920-10-05)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit rzymdwa transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 59422): 0-9 -> 2630871495 (fit score 136.69, margin 145.42)
- **Measured length:** `69` five-digit groups (`69` distinct), `85` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> W najbliż[...][...] dnia[ch] zgłosi się do pana pan [Fa]l[...], mający [...]yć z [...]ji bolszewickich ważne szyfry dla sztabu [...]. Wymienion[...] [...][ować] się będzie [...]em oddziału 2-go Naczdow. za nrem B. W, [...] [79] 2/2. Proszę p. [...]lkowi [...] [...] powyższego [...]. [...] nim [...]iem go nie [...].

### English Translation (`translation.md`)

> In the coming days a Mr. [Fa]l[...] will report to you, who is to [deliver] important ciphers from Bolshevik [missions] for the [General] Staff. The aforesaid will [identify] himself with a [document] of the 2nd Division of the Supreme Command bearing no. B.W. [...][79] 2/2. Please [assist] Mr. [...]lki [in] the above [...].

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I intelligence dispatch 45792 (Sz. No. 45494/II, packed in 5-digit groups) alerting the Polish Military Attaché in Copenhagen that an informant will shortly report to him to deliver important ciphers from Bolshevik missions for the General Staff, authenticating himself with an Oddział II (Second Division) Supreme Command document bearing reference B.W. [...] 2/2.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no45792`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no45792 --check`: `35/38` valued words exact (`92.1%`), `20` total holes (including `17` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no45792`: evaluated on Polish reading with English translation
- `targets/kodst1920no45792/control.py`: 5,000 random 10-digit keys (`z = 6.65`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 6.47`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- line 5 group 1 (87121): 3rd digit is an overtype of 1 (l) and 2; recorded 87121 (alternative reading 87221) — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 20 bracketed or open hole(s) (17 unvalued/Grade-C Kod St I code spans [...] and 3 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 2 and 3; verified pre-August 1920 4-digit `rzymdwa` grouping (`cat 6430, 6431, 6436, 6438`) vs. post-August 1920 5-digit-packed `rzymdwa` grouping, shared 12 October Brussels permutation `9507613842` (`cat 6383, 6384, 6385`), and shared Sevastopol permutation `3108295467` (`cat 6438` Part 2 and `cat 6379`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 45494/II`), and surrounding pages in `I_301_8_640_3.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 45792`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `17` unvalued code units.
