# kodst1920no39095: Polish General Staff (NDWP Division II) to Military Attaché in Bucharest, 2 September 1920: two-key 5-digit-packed Kod St I cipher telegram 39095 (Sz. No. 38955/II) on Romanian transit for Hungarian personnel and Gen. Pavlenko's Ukrainian corps (CAW-WBH I.301.8.640/6 p. 107, catalogue 6575)

Status: read in part (`61 / 92 = 66.3%` exact cipher words deducting all open-code and Grade-C holes; `61 / 69 = 88.4%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 10.02` key-permutation and `z = 10.01` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 6, PDF p. 107 (Sz. No. 38955/II, disp. 39095)`
- **Source URL:** https://web.archive.org/web/20200704003406id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_6.pdf#page=107
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Bucharest, 1920-09-02)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit rzymdwa transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 56489): 0-9 -> 5730498612 (fit score 112.60, margin 107.03), Part 2 (switch 77777): 0-9 -> 1608742395 (fit score 141.73, margin 152.74)
- **Measured length:** `113` five-digit groups (`113` distinct), `138` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> W sprawie przejazdu [...]ników węgierskich do Polsk[...]i donieść [jak] najprędze[j] [...] a) [...]ą [...]ę [...]ą [...]ze rumuńskie dla przejazdu [...]ikow. b [pole] w [...]iej siły. c) czy [...] z bronią. tos. [...]i donie[...] czy władze rumuńskie zgodz[ił]yby się na przejazd korpusu Pawlenki celem [...][...]ienia go lub [...]ienia koleją przez Rumunj[ę] w [...]ę Odesy. a) [...]ą drogą, b [...] w który[m] miejscu mógłby przej[...] Dniestr w kierunku na [...]ę. Obie sprawy [...][ować] [jako] [...] [...].

### English Translation (`translation.md`)

> Regarding the transit of Hungarian [volunteers/railwaymen] to Poland, report [as] soon as possible: (a) [what stance] the Romanian [authorities] take toward the transit of [...]; (b) [...] in [what] strength; (c) whether [armed] with weapons. [Check: tos.] [Ascertain] and report whether the Romanian authorities would consent to the transit of Pavlenko's corps in order to [...] it or [move] it by rail across Romania in the [direction] of Odessa: (a) by [what] route; (b) at whi[ch] point it could cross the Dniester toward [...]. [Treat] both matters [as] [strictly confidential].

## 3. Cryptanalytic & Historical Notes

Two-part 5-digit-packed Kod St I dispatch 39095 (Sz. No. 38955/II, switching digit permutation after check word tos) to the Polish Military Attaché in Bucharest asking urgently about Romanian terms, strength limits, and weapons rules for Hungarian volunteers/personnel transiting to Poland, and whether Romanian authorities would allow General Mykhailo Omelyanovych-Pavlenko's Ukrainian corps to transit by rail across Romania toward Odessa and cross the Dniester.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no39095`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no39095 --check`: `61/69` valued words exact (`88.4%`), `31` total holes (including `23` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no39095`: evaluated on Polish reading with English translation
- `targets/kodst1920no39095/control.py`: 5,000 random 10-digit keys (`z = 10.02`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 10.01`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- L2 G6 (46871): 5th digit overstruck — heavy '1' (lowercase 'l') typed over lighter '0' (lowercase 'o') — read: as typed/inked on archival sheet; checked: image, decode.
- L3 G6 (64047): 4th digit overstruck — heavy '4' typed over '1'/'7' (ambiguous secondary stroke) — read: as typed/inked on archival sheet; checked: image, decode.
- L6 G7 (78506): 2nd digit overstruck — '8' typed over '1' (lowercase 'l' serif visible) — read: as typed/inked on archival sheet; checked: image, decode.
- L11 G3 (11909): 5th digit has slight overstrike/smudge; reads most clearly as '9' — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 31 bracketed or open hole(s) (23 unvalued/Grade-C Kod St I code spans [...] and 7 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 6 and 7; verified the 21–23 August 1920 transition from 4-digit `rzymdwa` grouping to 5-digit-packed `rzymdwa` grouping, shared 25 August Bucharest permutation `8691754203` (`cat 6561` and `6562`), and companion 17 September Reval/Riga dispatches (`cat 6663` and `6664`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 38955/II`), and surrounding pages in `I_301_8_640_6.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 39095`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `23` unvalued code units.
