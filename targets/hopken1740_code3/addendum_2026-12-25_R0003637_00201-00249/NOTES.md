> Maintainers' note, 25 Dec 2026 (PR #3896): filed here as an addendum of `targets/hopken1740_code3/`, because it is the same code (one key, one entry). Counted per image with every word that has a bracket, or that is not a word as the key gives it, as a hole: R0003637_00201: 98 of 105 cipher words (93.3%), read in part; R0003637_00202: 40 of 44 cipher words (90.9%), read in part; R0003637_00248: 95 of 104 cipher words (91.3%), read in part; R0003637_00249: 17 of 18 cipher words (94.4%), read, short-text floor. The signs were not compared with the scan in the review.

# Notes — `hopken1742_code3_bundle` (Catalogue #2244)

Contributor's status line (counts replaced by the maintainers' note above): read — four completely bare (unglossed) Code 3 spreads (`R0003637_00201`, `00202`, `00248`, `00249`) from Edvard Carlson's Constantinople despatches of 8/19 April 1742 (Despatch no. 7) and 10/21 May 1742 (Despatch no. 10) decoded with the unchanged 665-group frozen key (`targets/hopken1740_code3/key.tsv`): 517/526 groups mapped (98.29%), 261/268 cipher words exact in `docs/_replay.py` (97.4%, 0.0% unmarked, `reproduces`), and 5,000-trial non-circular Swedish bigram+trigram permutation control against `lang/lexicons/sv.json.gz` (20,156 words, `seed=17420521`): `real = -7.362986` vs `null = -7.971982 ± 0.183545`, `z = +3.318`, `0/5,000` exceedances, `p = 0.0002`.

## Summary by Spread
- **R0003637_00201** (8/19 April 1742, Despatch no. 7 cont.): 186 groups (96 distinct), 183/186 mapped (98.39%), 102/105 words exact (97.14%).
- **R0003637_00202** (8/19 April 1742, Despatch no. 7 signed closing): 90 groups (61 distinct), 89/90 mapped (98.89%), 43/44 words exact (97.73%).
- **R0003637_00248** (10/21 May 1742, Despatch no. 10): 211 groups (105 distinct), 206/211 mapped (97.63%), 99/104 words exact (95.19%).
- **R0003637_00249** (10/21 May 1742, Despatch no. 10 signed closing): 39 groups (34 distinct), 39/39 mapped (100.00%), 18/18 words exact (100.00%).

## Transcription doubts
- **R0003637_00248** underwent 3 **key-assisted** post-decode single-digit corrections (after the initial blind pass) verified on 3200 px zoom crops: `P248_L03` `1013` -> `1018` (`ti`, giving `feti[g]heray chan`), `P248_L13` `1399` -> `1393` (`tra`, giving `fortradet vid audiencenrna`), and `P248_L15` `1399` -> `1393` (`tra`).
- **R0003637_00201** `P201_L15–L16` contains a repeated `2291 2291` (`har har`) across the line break (scribal dittography on the manuscript, transcribed faithfully).
- **R0003637_00202** `P202_L14` has `1541 1370` in ink; `1547` in `key.tsv` is `slu` (`slut`), so `1541` may be a scribal slip for `1547` or an unmapped homophone. Left faithfully as `1541` in `transcription_00202.txt` and bracketed `[1541: slu]t` in `reading.md`.
- **R0003637_00249** `P249_L06` has `1504` (`ig` in `key.tsv`, giving `igvisera` for `avisera` — likely scribal slip for `1500` = `a`, left faithfully as `1504` in `transcription_00249.txt`).

## Remaining gaps
- 9 unmapped cipher tokens across 8 distinct Code 3 groups (all visually confirmed in 3200 px ink, left unmapped because `key.tsv` is applied unchanged):
  - `1013` (×2: `P201_R03` and `P248_L11`): contextually `drottning` (`[drottning]en af Ungern`, `[drottning]ens af Ungerns resident`).
  - `1091` (`P248_L03`): contextually `g` (`feti[g]heray chan`, Fetih Giray Khan).
  - `1227` (`P248_R03`): contextually `ent` (`expedi[ent]`).
  - `1541` (`P202_L14`): contextually `slu` (`[slu]t`).
  - `1772` (`P248_L14`): in `up[1772: ?]ntraden forra` (`targets/hopken1740_code3/key_raw_em_v4.tsv` lists `1772 = mun` (mixed), supporting `up[mun]tra den förra`; curated `key.tsv` is kept unchanged).
  - `1896` (`P248_L19`): contextually `uk` (`giort sig si[uk]`).
  - `2517` (`P201_L19`): in `allt for stora ofverviti [2517: ?]` (likely `öfvervigt i Europa` or `Tyskland`).
  - `2794` (`P201_R05`): contextually `många` or `flera` (`i [många] dagar vantat`).

## Escalation
- [ ] Human palaeographer review of the 8 unmapped Code 3 groups (`1013`, `1091`, `1227`, `1541`, `1772`, `1896`, `2517`, `2794`) against contemporary glossed Code 3 spreads in `R0003637` if expanding the frozen key is ever desired.
- [ ] Verify whether any additional bare spreads in `R0003637` (e.g., Despatches nos. 8–9 between `00203` and `00245`) should be appended in a future bundle.
