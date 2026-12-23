# kodst1920no22834: Polish General Staff (NDWP Division II) to Military Attaché in Vienna, 4 June 1920: 4-digit Kod St I cipher telegram 22834 (Sz. No. 22660/II) refuting press stories of Polish defeats and ordering paraphrase of encrypted communiques to protect cipher security (CAW-WBH I.301.8.640/3 p. 100, catalogue 6430)

Status: read in part (`23 / 43 = 53.49%` exact cipher words deducting all open-code and Grade-C holes; `23 / 31 = 74.2%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 5.57` key-permutation and `z = 5.93` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 3, PDF p. 100 (Sz. No. 22660/II, disp. 22834)`
- **Source URL:** https://web.archive.org/web/20200703132419id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_3.pdf#page=100
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Vienna, 1920-06-04)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted directly in 4-digit rzymdwa groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 4132): 0-9 -> 2734598061 (fit score 142.64, margin 147.93)
- **Measured length:** `75` four-digit groups (`71` distinct), `74` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Na [...]t. 138/[...] z 1 6. Wiadomości w [tamt][j][szych] gazeta[ch] o klęsk[ch] polsk[ch] są nie[prawdziw]e [...] z komunikatów szyfrowanych Naczdow [.] [...] korzysta[ć] w celu informowania tamt. gaze[t], [...] [n] [...] w [...]e treści [...] [...] w [...]ach, by [...] kompromit[...] szyfru.

### English Translation (`translation.md`)

> In reply to [your] 138/[t] of 1 June. Reports in [local] newspapers of Polish defeats are un[true]; [...] encrypted communiques of the Supreme Command [may] be used for the purpose of informing local newspaper[s], [presenting them] in [paraphrased] wording [...] so as [not] to compromis[e] the cipher.

## 3. Cryptanalytic & Historical Notes

Polish General Staff 4-digit Kod St I dispatch 22834 (Sz. No. 22660/II) to the Polish Military Attaché in Vienna stating that reports in local newspapers of Polish defeats are false, and authorizing use of encrypted Supreme Command communiques to brief the Vienna press provided their wording is paraphrased so as not to compromise the cipher.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no22834`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no22834 --check`: `23/31` valued words exact (`74.2%`), `20` total holes (including `12` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no22834`: evaluated on Polish reading with English translation
- `targets/kodst1920no22834/control.py`: 5,000 random 10-digit keys (`z = 5.57`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 5.93`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- ??40 (line 4, group 1): first digit is punched out by binder hole and second digit is partially obscured by folded paper chad (residual curved lower stroke visible; possibly 6, 5, 3, or 8) — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 20 bracketed or open hole(s) (12 unvalued/Grade-C Kod St I code spans [...] and 8 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 2 and 3; verified pre-August 1920 4-digit `rzymdwa` grouping (`cat 6430, 6431, 6436, 6438`) vs. post-August 1920 5-digit-packed `rzymdwa` grouping, shared 12 October Brussels permutation `9507613842` (`cat 6383, 6384, 6385`), and shared Sevastopol permutation `3108295467` (`cat 6438` Part 2 and `cat 6379`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 22660/II`), and surrounding pages in `I_301_8_640_3.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 22834`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `12` unvalued code units.
