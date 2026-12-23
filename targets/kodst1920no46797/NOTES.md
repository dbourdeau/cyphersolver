# kodst1920no46797: Polish General Staff (NDWP Division II) to Military Attaché in Bucharest, 13 October 1920: 5-digit-packed Kod St I cipher telegram 46797 (Sz. No. 46926/II) on shifting Russian detachments to cooperate with Ukrainian forces under agreement with Gen. Makhrov and completing dispatch of Gen. Bredov's corps (CAW-WBH I.301.8.640/3 p. 63, catalogue 6404)

Status: read in part (`45 / 67 = 67.16%` exact cipher words deducting all open-code and Grade-C holes; `45 / 52 = 86.5%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 10.71` key-permutation and `z = 11.39` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 3, PDF p. 63 (Sz. No. 46926/II, disp. 46797)`
- **Source URL:** https://web.archive.org/web/20200703132419id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_3.pdf#page=63
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Bucharest, 1920-10-13)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit rzymdwa transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 56732): 0-9 -> 2491576803 (fit score 179.70, margin 217.81)
- **Measured length:** `88` five-digit groups (`88` distinct), `108` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Na tamt. nr 2097 [...] [9] października: oddziały rosyjskie zostaną w najbliższy[m] [czas]ie [...]ięte na [...] [...] [naszego] frontu dla współdziałania z Ukraińcami. [...] się [...] drogą porozumienia [...]ów z [generał]em Mach[em]em i [...] Gorłow[m]. N nasze [...] obecnie, oraz w przyszłości w ich może [...][ć] o ile porozumiee się z [...] i [...]. Wysyłka Bredowców oraz ich materia[...] ukończona. Pociąg 14. nie [...] [...]e.

### English Translation (`translation.md`)

> In reply to your no. 2097 [of] [9] October: the Russian detachments will in the very near [future] be [shifted] to the [southern sector] of [our] front for cooperation with the Ukrainians. [This is taking place] by way of agreement of the [...] with [General] Makh[rov] and [...] Gorlov. [...] at present and in the future [...] provided agreement is reached with [...] and [...]. The dispatch of Bredov's troops and their materiel is completed. Train 14 [...] not [...].

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I dispatch 46797 (Sz. No. 46926/II, packed in 5-digit groups) to the Polish Military Attaché in Bucharest advising that Russian detachments in Poland will shortly be shifted to cooperate with Ukrainian forces by agreement with General Makhrov and Gorlov, and reporting that the dispatch/evacuation of General Nikolai Bredov's White Russian troops (Bredowcy) and their materiel has been completed.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no46797`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no46797 --check`: `45/52` valued words exact (`86.5%`), `22` total holes (including `15` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no46797`: evaluated on Polish reading with English translation
- `targets/kodst1920no46797/control.py`: 5,000 random 10-digit keys (`z = 10.71`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 11.39`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Group 13 (row 2, col 8): 25487 — first digit '2' appears overtyped over '3' (or vice versa); heavy '2' with bottom horizontal bar dominates, confirmed via 3x magnified contrast crop — read: as typed/inked on archival sheet; checked: image, decode.
- All 88 five-digit groups present; archival sheet annotation reads '87-69' (likely excluding leading indicator group) — read: as typed/inked on archival sheet; checked: image, decode.
- Lowercase typewriter 'o' normalized to '0' and 'l' to '1' throughout — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 22 bracketed or open hole(s) (15 unvalued/Grade-C Kod St I code spans [...] and 7 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 2 and 3; verified pre-August 1920 4-digit `rzymdwa` grouping (`cat 6430, 6431, 6436, 6438`) vs. post-August 1920 5-digit-packed `rzymdwa` grouping, shared 12 October Brussels permutation `9507613842` (`cat 6383, 6384, 6385`), and shared Sevastopol permutation `3108295467` (`cat 6438` Part 2 and `cat 6379`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 46926/II`), and surrounding pages in `I_301_8_640_3.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 46797`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `15` unvalued code units.
