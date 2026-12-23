# kodst1920no45835: Polish General Staff (NDWP Division II) to Military Attaché in Brussels, 12 October 1920: 5-digit-packed Kod St I cipher telegram 45835 (Sz. No. 45896/II) on the Zbrucz front and operational demarcation with Gen. Pavlenko's Ukrainian forces (CAW-WBH I.301.8.640/3 p. 14, catalogue 6383)

Status: read in part (`27 / 45 = 60.0%` exact cipher words deducting all open-code and Grade-C holes; `27 / 34 = 79.4%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 8.80` key-permutation and `z = 9.34` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 3, PDF p. 14 (Sz. No. 45896/II, disp. 45835)`
- **Source URL:** https://web.archive.org/web/20200703132419id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_3.pdf#page=14
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Brussels, 1920-10-12)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit rzymdwa transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 68364): 0-9 -> 9507613842 (fit score 142.30, margin 139.60)
- **Measured length:** `63` five-digit groups (`62` distinct), `77` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Na nr [...] [...] z [...] [październik]. Linji rozgraniczające[j] między oddział[ami] polskmi a oddziałami generała Pawlen[ki] [...]. Oddziały ukraiń[ski]e są przed linjją [...] frontu wzdłuż Zbrucza. W [...]ie jest jednak [...]a [...] [...] - [...]i [jako] rozgraniczającą strefę działań [6] [.] armji a oddziałów [...]wlen[ki].

### English Translation (`translation.md`)

> In reply to no. [...] of [...] [October]. [There is no fixed] demarcation line between Polish detachments and the detachments of General Pavlen[ko]. Ukrainian detachments are ahead of the line of [our] front along the Zbrucz. In [...] however [...] is [designated] [as] demarcating the zone of operations of the [6th] Army and [Pa]vlen[ko]'s detachments.

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I dispatch 45835 (Sz. No. 45896/II, packed in 5-digit groups, sharing 12 October Brussels digit permutation 9507613842 with dispatches 45874 and 46303) to the Polish Military Attaché in Brussels explaining the demarcation arrangement between Polish troops (6th Army) and General Mykhailo Omelyanovych-Pavlenko's Ukrainian detachments positioned forward of the Polish front along the Zbrucz River.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no45835`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no45835 --check`: `27/34` valued words exact (`79.4%`), `18` total holes (including `11` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no45835`: evaluated on Polish reading with English translation
- `targets/kodst1920no45835/control.py`: 5,000 random 10-digit keys (`z = 8.80`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 9.34`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- line 2 group 9 (16641): 5th digit is overtyped (looks like 1 over h/n/l; recorded 16641) — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 18 bracketed or open hole(s) (11 unvalued/Grade-C Kod St I code spans [...] and 7 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 2 and 3; verified pre-August 1920 4-digit `rzymdwa` grouping (`cat 6430, 6431, 6436, 6438`) vs. post-August 1920 5-digit-packed `rzymdwa` grouping, shared 12 October Brussels permutation `9507613842` (`cat 6383, 6384, 6385`), and shared Sevastopol permutation `3108295467` (`cat 6438` Part 2 and `cat 6379`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 45896/II`), and surrounding pages in `I_301_8_640_3.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 45835`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `11` unvalued code units.
