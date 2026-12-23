# kodst1920no48763: Lt. Col. Matuszewski (NDWP Division II) to Military Attaché in Paris, 18 October 1920: 5-digit-packed Kod St I cipher telegram 48763 (Sz. No. 46974/II) on arms deliveries before the 2 November armistice deadline, transit via Romania, and immediate weapons aid to Ukrainian forces (CAW-WBH I.301.8.640/3 p. 76, catalogue 6441)

Status: read in part (`46 / 78 = 58.97%` exact cipher words deducting all open-code and Grade-C holes; `46 / 53 = 86.8%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 9.40` key-permutation and `z = 9.40` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 3, PDF p. 76 (Sz. No. 46974/II, disp. 48763)`
- **Source URL:** https://web.archive.org/web/20200703132419id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_3.pdf#page=76
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Paris, 1920-10-18)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit rzymdwa transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 64537): 0-9 -> 9530614278 (fit score 212.68, margin 251.26)
- **Measured length:** `91` five-digit groups (`91` distinct), `112` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Na nr [...] [...] p. [...] dla armji [...][lu]ry pożądane. [...] że może [...] do nie[go] oficjalnie do dnia 2 listopada, [...] tylko przez Rumunj. [...] by za[...]ono [wydanie] te[j] broni [...] [...], [...] by część [...]o udzielić jej Ukraiń[...] natychmiast z [...] [...]ów z tym [iż] zostało [...] [...] to przez [pro] zwróce. Należy sprawę w [...] [...] [...] nie [...]jąc [...] że oficjal[nych] [...] bez [...]niego porozumienia z Warszaw.

### English Translation (`translation.md`)

> In reply to no. [...]: [...] for the army are desirable. [Note] that [deliveries] may [proceed] officially up to 2 November, [thereafter] only through Romania. [Endeavor] so that [release] of these weapons be [expedited], [...] so as to grant part of them to the Ukrain[ians] immediately from [...] stocks on condition [that] it be replaced by [...]. Handle the matter [...] without making official [commitments] without [prior] agreement with Warsaw.

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I dispatch 48763 (Sz. No. 46974/II, signed Lt. Col. Ignacy Matuszewski, packed in 5-digit groups) to the Polish Military Attaché in Paris noting desired material for the army, distinguishing official deliveries permissible up to 2 November (effective date of the Riga ceasefire) from subsequent transit exclusively via Romania, proposing that part of the released arms be granted immediately to Ukrainian forces on a replacement basis, and barring official commitments without prior agreement with Warsaw.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no48763`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no48763 --check`: `46/53` valued words exact (`86.8%`), `32` total holes (including `25` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no48763`: evaluated on Polish reading with English translation
- `targets/kodst1920no48763/control.py`: 5,000 random 10-digit keys (`z = 9.40`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 9.40`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Line 5 group 8 '86840': faint erased '0' ghost appears immediately after the group in a purple smudge — read: as typed/inked on archival sheet; checked: image, decode.
- Handwritten pencil note reads '90-70', whereas visual count including the leading group is 91 — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 32 bracketed or open hole(s) (25 unvalued/Grade-C Kod St I code spans [...] and 7 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 2 and 3; verified pre-August 1920 4-digit `rzymdwa` grouping (`cat 6430, 6431, 6436, 6438`) vs. post-August 1920 5-digit-packed `rzymdwa` grouping, shared 12 October Brussels permutation `9507613842` (`cat 6383, 6384, 6385`), and shared Sevastopol permutation `3108295467` (`cat 6438` Part 2 and `cat 6379`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 46974/II`), and surrounding pages in `I_301_8_640_3.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 48763`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `25` unvalued code units.
