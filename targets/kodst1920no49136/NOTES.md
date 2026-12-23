# kodst1920no49136: Polish General Staff (NDWP Division II) to Maj. Morstin in Paris, 26 October 1920: 5-digit-packed Kod St I cipher telegram 49136 (Sz. No. 49157/II) on reports of troop withdrawal from Gdańsk and Polish readiness to guarantee order in the city and port (CAW-WBH I.301.8.640/3 p. 73, catalogue 6440)

Status: read in part (`46 / 74 = 62.16%` exact cipher words deducting all open-code and Grade-C holes; `46 / 51 = 90.2%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 8.98` key-permutation and `z = 9.70` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 3, PDF p. 73 (Sz. No. 49157/II, disp. 49136)`
- **Source URL:** https://web.archive.org/web/20200703132419id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_3.pdf#page=73
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Paris, 1920-10-26)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit rzymdwa transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 40749): 0-9 -> 6709254813 (fit score 126.31, margin 180.04)
- **Measured length:** `77` five-digit groups (`77` distinct), `95` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Należy [donieść] [...] [...]i i jakie ma podstawy wiadomość o [tem] że [...][om] [...]y na wycofaniu wojsk z Gdańska. Proszę potwierdzać [...] że możemy w każd[e]j chwili [...] do dyspozycji [...] [...]tów [...] [...]y do zapewnienia [zupełn]ego [...]ku w mie[...]e i [...]y Gdańska. [...] do [...] [...]enia powyższego [...] tem [...] [...] stosunki pod tym [...] są dla nas [...] [...] nie [...]e.

### English Translation (`translation.md`)

> Please [report] [from where] and on what basis comes the report [that] [...] on the withdrawal of troops from Gdańsk. Please confirm [...] that we can at any moment [place] at disposal [...] to ensure [complet]e [order] in the ci[ty] and [port] of Gdańsk. [...] relations in this [respect] are for us [...].

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I dispatch 49136 (Sz. No. 49157/II, packed in 5-digit groups) to Major Morstin at Polmission Paris asking for the source and basis of reports regarding withdrawal of troops from Gdańsk, and instructing him to confirm that Poland can at any moment place forces at disposal to ensure complete order in the city and port of Gdańsk.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no49136`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no49136 --check`: `46/51` valued words exact (`90.2%`), `28` total holes (including `23` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no49136`: evaluated on Polish reading with English translation
- `targets/kodst1920no49136/control.py`: 5,000 random 10-digit keys (`z = 8.98`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 9.70`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Line 9 group 7 '2965?': 5th digit is heavily overtyped (looks like 0, 4, or 6 over another digit) — read: as typed/inked on archival sheet; checked: image, decode.
- Handwritten pencil note reads '76-59', whereas visual count including the leading group is 77 — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 28 bracketed or open hole(s) (23 unvalued/Grade-C Kod St I code spans [...] and 5 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 2 and 3; verified pre-August 1920 4-digit `rzymdwa` grouping (`cat 6430, 6431, 6436, 6438`) vs. post-August 1920 5-digit-packed `rzymdwa` grouping, shared 12 October Brussels permutation `9507613842` (`cat 6383, 6384, 6385`), and shared Sevastopol permutation `3108295467` (`cat 6438` Part 2 and `cat 6379`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 49157/II`), and surrounding pages in `I_301_8_640_3.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 49136`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `23` unvalued code units.
