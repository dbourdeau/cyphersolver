# kodst1920no57086: Gen. Kuliński (NDWP) to Col. Matuszewski in Riga, 21 December 1920: 5-digit-packed Kod St I cipher telegram 57086 (Sz. No. 58932/II) approving his stance on replying to Joffe and reporting disarmament of Yakovlev's division (CAW-WBH I.301.8.640/2 p. 53, catalogue 6416)

Status: read in part (`42 / 73 = 57.53%` exact cipher words deducting all open-code and Grade-C holes; `42 / 43 = 97.7%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 8.24` key-permutation and `z = 8.34` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 2, PDF p. 53 (Sz. No. 58932/II, disp. 57086)`
- **Source URL:** https://web.archive.org/web/20200703132857id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_2.pdf#page=53
- **Sender & route:** Polish General Staff / NDWP Oddział II (`Warsaw -> Riga`, `1920-12-21`)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution (5-digit rzymdwa packing).
- **Recovered digit substitution(s):** Part 1 (indicator 69322): 0-9 -> 1849263705 (fit score 424.69, margin 239.09)
- **Measured length:** `81` five-digit groups (`81` distinct), `100` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Na tam, nr [...] [...] [...]38. Naczdow [...]uje stanowisko zajęte przez [...]na pułkownika wewnątrz [...]i w sprawie odpowiedzi na [...] Joff[...]. Wiln zosta[...] [...]ty. [...] 5840[...] [...] 2 podaje się że dywizja [...]w[...] w skład[z]ie 13[...] oficerów i 19[...] żołnierzy została rozbrojona, internowana i ma być [...] [...] [...] w [...] [...]. [...] część [...] [...] [...]ono, część [...][...] się jeszcze w [...] [...].

### English Translation (`translation.md`)

> In reply to your No. [...]38. The Supreme Command [approves] the stance taken by [the] Colonel inside the [delegation] regarding the reply to Joffe's [note]. Wilno [is being] [notified]. [By No.] 5840[...][/]2 it is reported that [Yako]v[lev's] division, numbering 13[6] officers and 19[46] soldiers, has been disarmed, interned, and is to be [placed in camps] in [...]. [One] part has already been [sent] [there], while part still [remains] in [...].

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I dispatch 57086 (Sz. No. 58932/II, signed Maj. Gen. Stanisław Kuliński, packed in 5-digit groups) to Col. Matuszewski in Riga endorsing Matuszewski's stance inside the Riga peace delegation concerning the reply to Soviet chief negotiator Adolf Joffe, and reporting that Yakovlev's Cossack/anti-Bolshevik division (13[6] officers and 19[46] men) has been disarmed and interned.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no57086`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no57086 --check`: `42/43` valued words exact (`97.7%`), `31` total holes (including `30` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no57086`: evaluated on Polish reading with English translation
- `targets/kodst1920no57086/control.py`: 5,000 random 10-digit keys (`z = 8.24`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 8.34`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- R3c7 (index 18, 95546): 4th digit overtyped ('4' over '6' or vice versa) — read: as typed/inked on archival sheet; checked: image, decode.
- R9c1 (index 66, 98117): 1st digit overtyped ('9' over '2' or vice versa) — read: as typed/inked on archival sheet; checked: image, decode.
- R9c4 (index 69, 12666): 1st digit overtyped ('1' over '9' or vice versa) — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 31 bracketed or open hole(s) (30 unvalued/Grade-C Kod St I code spans [...] and 1 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling dispatches in `I.301.8.640` part 2 (December 1920 5-digit `rzymdwa`) and `I.301.8.652` part 2 (Jan–April 1920 4-digit radio and Hughes telegrams), verifying shared digit permutations across Riga and Budapest lanes (`0316745928` shared by `cat 6421` Part 1 and `cat 6414` Part 2; `2970841536` shared by `cat 6797` Part 2 and `cat 6804`).
- [x] clear-pages - inspected full page headers, bureau dockets (`Sz. No. 58932/II`), and reverse Hughes telegraph strips where present in `I_301_8_640_2.pdf`; no contemporary cleartext decipherment or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`Sz. No. 58932/II`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified any faint carbon, overtyped, or telegraph-strip digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `30` open-code spans.
