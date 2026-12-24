Status: read in part (12/17 exact literal words, 17/17 fully read via frozen `targets/swet1921` Order `090b` + 100-entry dinome table; 4 bracketed letters from 1 dropped 5-digit group `g3` + 1 dinome slip; `docs/_replay.py --check` 0.0% unmarked diff; 5,000-trial control `z = 6.99`, `0/5,000`).

# SWET Radiogram 272 — Viktor Kopp to Georgy Chicherin (21 April 1921, Cat. #6457)

## Summary

- **Catalogue ID:** `#6457`
- **Shelfmark:** CAW-WBH I.301.8.660 part 4, PDF p. 1 (penned folio 420, Toruń permanent radio station, log 3193, intercepted 24 April 1921 at 11:15).
- **System:** SWET 1921 — 100-entry Russian dinome substitution table (`key.tsv`) followed by irregular columnar transposition of width 22 (`order 090b`, `fill = 1`).
- **Indicator verification:**
  - Late indicator groups (`26024 80710`, groups -3 and -2 of body): `26`=`1`, `02`=`4`, `4`=`4` → **length `144` digits** (72 dinomes); `80`=`0`, `71`=`9`, `0`=`0` → **order `090`**.
  - Early indicator digits (3rd digit of body groups 1–10): the raw intercept has 24 groups before the 25-group counter `00025` and 140 unwrapped digits instead of 144, proving exactly one 5-digit group was dropped during transmission. Inserting `?????` at body position 3 (between `90711` and `60064`) restores the 25-group count before `00025`, restores the unwrapped length to 145 (`fill = 1` → `144`), and shifts the early indicator digits (`3, 7, ?, 0, 0` and `0, 6, 2, 2, 4`) to match **both** `090` (with missing 3rd digit `2`, since `20`=`9`) and `144` (`06`=`1`, `22`=`4`, `4`=`4`).
- **Reading:** 12 of 17 cipher words (70.6%) are 100% literal from the scan; 4 bracketed letters (`вы[с]ылаемые`, `ско[ль]ко`, `приходи[т]ся`, `[т]ысяч`) fall in the four payload digits of the single dropped group `g3`, and 1 dinome (`07 -> л` in `лми` for `[ва]ми`) reflects a radio/clerk digit slip.
- **Null control:** `control.py` runs 5,000 random permutations of the 22-column order using the frozen `targets/swet1921` pair-bigram log-likelihood (`z = 6.99`, `0/5000` exceedances, `p = 0.0002`).

## Transcription doubts
- **Dropped group `g3` (`?????` between `90711` and `60064`):** Raw Toruń intercept has only 24 groups before the 25-group counter `00025` and 140 unwrapped digits vs. indicator length `144`. Inserting `?????` at position 3 restores `25` groups, restores `144` digits (`fill = 1`), aligns both early and late indicators to `090` / `144`, and matches all 4 partner digits (`2,2,4,4` from `g15=22440`) 4/4.
- **Dinome slip (`07 -> л` in `лми` for `[ва]ми`):** Single digit/radio reception slip in one dinome, marked in brackets in `reading_ru.md`.

## Remaining gaps
- **Four payload digits of dropped group `g3` (`needs-physical-access`):** Produces 4 bracketed letters (`вы[с]ылаемые`, `ско[ль]ко`, `приходи[т]ся`, `[т]ысяч`), each uniquely constrained by Russian morphology and matching its partner digit 4/4.

## Escalation
- [x] Checked `dbourdeau/cyphersolver` `catalogue.json`, `targets/swet1921/catalogue.tsv`, PRs, and issues (absent; 0 collisions).
- [x] Verified against frozen `targets/swet1921/key.tsv` and `wires.json` Order `090b` with zero refitting (`docs/_replay.py --check`: `68/68` exact mapped dinomes, `0.0%` unmarked diff).
- [x] Executed 5,000-trial permutation control (`control.py`: `z = 6.99`, `0/5000`, `p = 0.0002`).
- [ ] Check un-digitized Polish Oddział II duplicate station logs (Warsaw/Poznań) or AVP RF Moscow copies for the single dropped group `g3`.
