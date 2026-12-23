# kodst1920no32665: Polish General Staff (NDWP Division II) to Maj. Myszkowski in Riga, 30 July 1920: Kod St I circular operational communique 32665 (Sz. No. 32548/II) on southern counteraction, northern fighting, prisoners and machine guns taken, with Riga cipher addendum (CAW-WBH I.301.8.640/5 pp. 81-82, catalogue 6498)

Status: read in part (`27 / 48 = 56.25%` exact cipher words deducting all open-code and Grade-C holes; `27 / 32 = 84.4%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 7.36` key-permutation and `z = 7.66` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 5, PDF pp. 81-82 (Sz. No. 32548/II, disp. 32665)`
- **Source URL:** https://web.archive.org/web/20200703185506id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_5.pdf#page=81
- **Sender & route:** Polish General Staff (NDWP Oddział II) (Warsaw -> Riga, 1920-07-30)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and transmitted in 4-digit `rzymdwa` groups after a leading 4-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (1198): 0-9 -> 5680491732 (fit score 55.58, margin 80.35)
- **Measured length:** `67` four-digit groups (`65` distinct), `66` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Na południu oddziały nasze przeszły do kontrakcji [...] na [...]. Na północy [...] zajął [...] [...] i atak[uje] w kierunku na [...]. W centrum na [...] [...] od[...][ia][...]liśmy 3 [...] piechot[y] sowiec[kiej]. [...]ęto [...] jeńców i [...] kulomiotów. Gra[...]jemy [...]u [szyfr].

### English Translation (`translation.md`)

> In the south our detachments passed to counteraction [...] toward [...]. In the north [...] occupied [...] and is attack[ing] in the direction of [...]. In the centre at [...] we repulsed 3 [...] of Soviet infantry. [...] prisoners and [...] machine guns were taken. We [...] [cipher].

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I operational communique 32665 (Sz. No. 32548/II) to Military Attaché Maj. Myszkowski in Riga (57 common circular groups on pp. 81-82 plus 9-group Riga addendum on p. 81 under the same digit permutation) reporting Polish counteraction in the south, enemy advances in the north, repulsion of 3 Soviet infantry units in the centre with prisoners and machine guns captured, and a cipher addendum for Riga.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no32665`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no32665 --check`: `27/32` valued words exact (`84.4%`), `21` total holes (including `16` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no32665`: evaluated on Polish reading with English translation
- `targets/kodst1920no32665/control.py`: 5,000 random 10-digit keys (`z = 7.36`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 7.66`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- Group 1 (line 1, pos 1): p081 (Riga copy) reads '1198', whereas p082 (Kopja) reads '1190'. Transcribed as '1198' from the primary Riga page (p081) — read: as typed/inked on archival sheet; checked: image, decode.
- Group 46 (line 5, pos 2): '4982' has a slightly lighter leading '4' on p081, confirmed clearly as '4982' on p082 — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 21 bracketed or open hole(s) (16 unvalued/Grade-C Kod St I code spans [...] and 5 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` part 5; for circular telegram 32665 (`cat=6498`), verified both Riga copies on PDF pp. 81–82 and distinguished the separate Gdańsk re-encipherment on p. 83.
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 32548/II`), and surrounding pages in `I.301.8.640_5.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 32665`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped or faint typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `16` unvalued code units.
