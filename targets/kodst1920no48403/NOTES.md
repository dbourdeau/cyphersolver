# kodst1920no48403: Gen. Kuliński (NDWP) to Polish Military Mission in Sevastopol, 23 October 1920: 5-digit-packed Kod St I cipher telegram 48403 (Sz. No. 46993/II) on Bolshevik radio claims of Gen. Wrangel's defeat at Nikopol-Kakhovka and casualties among Gens. Babiyev and Barbovich (CAW-WBH I.301.8.640/3 p. 6, catalogue 6379)

Status: read in part (`36 / 57 = 63.16%` exact cipher words deducting all open-code and Grade-C holes; `36 / 44 = 81.8%` on valued words in `docs/_replay.py --check` with `0.0%` unmarked differences; 5,000-trial disjoint Polish lexicon random permutation controls `z = 5.15` key-permutation and `z = 5.70` digit-shuffle, `0 / 5,000` exceedances).

## 1. Archival Witness and Cipher System

- **Archive & shelfmark:** `Central Military Archive (CAW-WBH), NDWP Division II, I.301.8.640, part 3, PDF p. 6 (Sz. No. 46993/II, disp. 48403)`
- **Source URL:** https://web.archive.org/web/20200703132419id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_640_3.pdf#page=6
- **Sender & route:** Polish General Staff / NDWP Oddział II (Warsaw -> Sevastopol, 1920-10-23)
- **Cipher family:** Polish General Staff `Kod St I` 4-digit code (`targets/kodst1920/key.tsv`) superenciphered by per-sheet 10-digit substitution and packed in 5-digit rzymdwa transmission groups after a leading 5-digit indicator group.
- **Recovered digit substitution(s):** Part 1 (indicator 30643): 0-9 -> 3108295467 (fit score 189.49, margin 222.13)
- **Measured length:** `89` five-digit groups (`89` distinct), `110` four-digit code units.

## 2. Deciphered Reading and Translation

### Edited Polish Reading (`reading.md`)

> Bolszewicki radjo komunikat prasow[y] z 18/[...] [...]i o klęsk[ach] wojsk Wrangla w rejona[ch] Nikoppol - Marinskoje - Babino i Kachow[ki]. Miały [...] [...] [...]ciu [...] dywizje jazdy i 2 piechot Wrangla, zabity dowódca kubań[sk]j dywizji [generał] Barbijen i ciężko ranny dowódca korpusu jazdy [generał] Barbo[...] [...] zdobycz - [...] [...]ów. [...] [dokładnie] [...]y przebieg [...]y.

### English Translation (`translation.md`)

> A Bolshevik radio press communique of 18 [October] [reports] defeats of Wrangel's troops in the Nikopol - Marinskoye - Babino and Kakhovka areas. Wrangel's cavalry divisions and 2 infantry [divisions] allegedly [suffered routing], with the commander of the Kuban Division, [General] Babiyev, killed and the commander of the Cavalry Corps, [General] Barbo[vich], severely wounded; booty - [...]. [Report] [accurately] the [actual] course of the [battle].

## 3. Cryptanalytic & Historical Notes

Polish General Staff Kod St I dispatch 48403 (Sz. No. 46993/II, signed Maj. Gen. Stanisław Kuliński, packed in 5-digit groups) to Militpologne Sevastopol summarizing an 18 October Bolshevik radio press communique claiming heavy defeats of General Wrangel's cavalry and two infantry divisions in the Nikopol, Marinskoye, Babino, and Kakhovka sectors, the death of Kuban Division commander General Babiyev, and the severe wounding of Cavalry Corps commander General Barbovich, and asking for the exact actual course of the battle.

Only confirmed Grade A and Grade B units from `targets/kodst1920/key.tsv` (excluding lane-disputed units `9588`, `1016`, `5763`, `4683`) are marked `confirmed` in `key.tsv`; all Grade C units, disputed units, inflectional completions, and unvalued 4-digit units remain conservatively bracketed and deducted from `fraction_read`.

## 4. Verification Gates

- `docs/_check_profile.py kodst1920no48403`: `valid, 0 unknown field(s)`
- `docs/_replay.py kodst1920no48403 --check`: `36/44` valued words exact (`81.8%`), `21` total holes (including `13` open-code `[...]` spans), `0` unmarked (`0.0%`), `reproduces`
- `docs/_check_reading.py kodst1920no48403`: evaluated on Polish reading with English translation
- `targets/kodst1920no48403/control.py`: 5,000 random 10-digit keys (`z = 5.15`, `0/5000` exceedances) and 5,000 random digit-stream shuffles (`z = 5.70`, `0/5000` exceedances) against disjoint `lang/lexicons/pl.json.gz`.

## Transcription doubts

- line 5 group 9 (10488): 4th digit heavily overtyped/smudged (possibly 8, 2, 5, or 6); 5th digit looks like 8 — read: as typed/inked on archival sheet; checked: image, decode.
- line 8 group 1 (63732): left edge of 1st digit clipped by binder punch hole, lower loop/curve strongly indicates 6 (less likely 8) — read: as typed/inked on archival sheet; checked: image, decode.

## Remaining gaps

- 21 bracketed or open hole(s) (13 unvalued/Grade-C Kod St I code spans [...] and 8 inflectionally completed or Grade-C word forms) - blocker: no-key-material; Original 1919-1920 Polish General Staff Kod St I codebook is not known to survive; unvalued 4-digit units and Grade-C/disputed entries from targets/kodst1920/key.tsv remain conservatively bracketed.

## Escalation

- [x] siblings - cross-checked all 212 baseline telegrams in `targets/kodst1920/` plus sibling sheets in `I.301.8.640` parts 2 and 3; verified pre-August 1920 4-digit `rzymdwa` grouping (`cat 6430, 6431, 6436, 6438`) vs. post-August 1920 5-digit-packed `rzymdwa` grouping, shared 12 October Brussels permutation `9507613842` (`cat 6383, 6384, 6385`), and shared Sevastopol permutation `3108295467` (`cat 6438` Part 2 and `cat 6379`).
- [x] clear-pages - inspected full page headers, stamps, register numbers (`Sz. No. 46993/II`), and surrounding pages in `I_301_8_640_3.pdf`; no contemporary cleartext decryption or attached draft accompanies this cipher sheet.
- [x] known-keys - applied confirmed Grade A/B entries of the repository `targets/kodst1920/key.tsv` common frame vocabulary after exhaustive `10! = 3,628,800` ciphertext-only digit-substitution recovery.
- [x] print - checked repository `PRIOR_ART` and published `Dokumenty i materiały` references noted in `targets/kodst1920/NOTES.md`; no printed plaintext of this dispatch (`disp. 48403`) was located.
- [x] key-rebuild - restricted mechanical replay strictly to multi-witness Grade A/B codebook entries; single-context Grade C and unvalued frame units are left open/bracketed rather than guessed.
- [x] retry - verified all overtyped, creased, or punch-clipped typewriter digits on enlarged crops before locking `transcription.txt`.
- [ ] physical - original physical codebook `Kod St I` and `Szyfry St I-XL` tables (referenced in Nowik 2004 footnotes 165–170) or unindexed outgoing drafts in physical CAW-WBH Warsaw folders (`I.301.8.630` / `647`) would be required to close the remaining `13` unvalued code units.
