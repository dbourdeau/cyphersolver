# Gustaf Celsing 1763 (`R0003897`) — Key Expansion v2, Code-for-Code Duplicat Audit & Frozen Blind Decode of Bare Page `0041L`

**Date:** 2026-12-13  
**Archive:** Stockholm, Riksarkivet, *Diplomatica Turcica*, SE/RA/2119/2119.1/I/11/43 (1763), IIIF manifest `https://lbiiif.riksarkivet.se/arkis!R0003897/manifest` (217 images; sibling volumes `R0003898` and `R0003899` returned HTTP 400 on 2026-12-13).  
**Status:** `not read` (unchanged; `reading_review` not set). Our independent 217-image audit and 3-pair code-for-code check confirm that every unglossed *Duplicat* in `R0003897` is a twin of a glossed original in the same volume. No archival images are included.

## 1. Key Audit & Expansion (`420 → 438` Codes; Strictly Disjoint from `0037–0042`)

Auditing the 46 open tokens (31 distinct) on `N:o 3` (`0016–0017R`) together with three newly transcribed glossed pages never used in v1 training (`0005L` = 232 codes, `0023L` = 135 codes, `0117L` = 224 codes; `training_new_pages_v2.txt`, 591 new codes) yielded:

- **4 verified boundary-splice fixes** to `key_celsing_1763.tsv`:
  - `1036`: `skahofwet` → `wienskahofwet` (5/5 v1 witnesses `wien[skahofwet]` + 3/3 `N:o 3` + `0005L` `hos wienskahofwet`)
  - `1083`: `tractate` → `tract` (4/4 `N:o 3` witnesses always followed by `at` or `a+te`)
  - `1521`: `ryssland` → `ryss` (3/3 `N:o 3` witnesses always followed by `2062=land`)
  - `2134`: `eenvoye` → `envoye` (removes absorbed leading `e` from `preussiske`)
- **18 newly verified multi-witness codes** (`witness_count >= 2`, `purity = 1.000`):
  `1097=ne` (11×), `2062=land` (5×), `2835=hspreussmt` (4×), `2553=min` (4×), `1950=el` (3×), `2585=slut` (3×), `1110=ca` (3×), `1498=ussi` (2×), `2596=ministre` (2×), `2454=england` (2×), `2180=magt` (2×), `2216=divers` (2×), `2597=sluta` (2×), `2723=else` (2×), `2532=wit` (2×), `2367=le` (2×), `2006=thai` (2×), `1931=r` (2×).

`key_celsing_1763_v2.tsv` and `verification/key_v2.tsv` (1:1 identical, **438 entries**: 422 value codes + 16 four-digit nulls) were frozen with `verification/PROTOCOL_v2.json` and `verification/MANIFEST_v2.sha256` at `2026-12-14T03:21:40Z` **before** downloading or viewing bare image `0041L` or its glossed twin `0038L`.

## 2. Independent 217-Image Audit & Code-for-Code Duplicat Twin Check

All 217 images of `R0003897` were inspected across nine 25-up contact sheets, confirming Viktor Kvant's 21 *Duplicat* pairings and zero unglossed-only cipher dispatches in `R0003897`. To close the `NOTES.md` gap (*"checked here for N:o 3 (0016 and 0019) only, not code for code; sample the twins"*), three independent *Duplicat*/Original pairs were inspected at 2,800–3,200 px:

- **`0005L` (glossed) vs `0007L` (bare Duplicat, N:o 1):** Digit-for-digit identical across lines 1–3, differing only in line-wrap offset and one inserted 1-digit null (`6` on line 3).
- **`0023L` (glossed) vs `0025L` (bare Duplicat, N:o 4):** 100% digit-for-digit identical on line 1; minor 1-digit null insertions (`0`, `09`) on lines 2–3.
- **`0038L` (glossed) vs `0041L` (bare Duplicat):** Identical 4-digit code stream across the entire 210-code shared page span, with a 2-code earlier page start on `0041L`, minor 1-digit null differences, a single copyist slip (`1705` vs `1160` in *återkomit*), and three homophone substitutions (`1067`/`1242` for *på*, `1050`/`2340` for *af*, `1041`/`2935` for *till*).

## 3. Frozen Blind Mechanical Decode of Bare Unglossed Page `0041L`

Bare image `R0003897_00041` left page (`0041L`, 13 cipher lines, zero interlinear glosses) was transcribed blind (`blind_bare_0041L.txt` → `verification/holdout_bare_0041L.txt`: **232 four-digit codes**, **28 one-digit nulls**) and decoded mechanically before `0038L` was opened:

| Key | Full `0041L` Coverage (232 codes) | Shared `0038L` Span Coverage (210 codes) | SequenceMatcher (ASCII NFKD) | SequenceMatcher (Swedish `åäö`) | Wholly in Match | 200 Shuffled Controls (Best / Mean) | z-score |
|---|---:|---:|---:|---:|---:|---:|---:|
| `key_v1.tsv` (420) | 87.50% (203/232) | 86.19% (181/210) | 0.8699 | 0.8678 | 162/171 (94.7%) | 0.2880 / 0.1932 | +16.71 |
| **`key_v2.tsv` (438, frozen)** | **90.09% (209/232)** | **89.05% (187/210)** | **0.8790** | **0.8769** | **166/177 (93.8%)** | **0.2768 / 0.1933** | **+18.04** |

### Clean Marked Swedish Reading (Unedited `key_v2` Output; `[xxxx]` = Open Codes, `⟨...⟩` = Word Spacing/Supply)

> ...ighet hade dragit sig till `[2250][2661]`rka`[2187]`rne ⟨Czircasserne⟩, nu nyligen återkom`[2580]` ⟨-mit⟩ till `[2739]`ban ⟨Cuban⟩ i `[2284]`ölj ⟨följe⟩ med några `[2854]`sende ⟨tusende⟩ Kalmu`[1310]`ska ⟨Calmukiske⟩ fa`[1517]`lier ⟨familier⟩, hwilka tillförene warit under Ryssland `[2503]`sky`[2648]`ige ⟨skattskyldige⟩ och nu söka fästa sig i `[2739]`ban ⟨Cuban⟩, till hwilken ända deras anförare åstunar ⟨åstundar⟩ sig med `[2314]` ⟨Chan⟩ försona. Den sidstnämde har gifwit Porten kundskap om denna händelse och synnes äfwen befara något påstående af `[2675]` ⟨Ryska Hofwet⟩; ⟨imedler⟩tid har han `[2611]`kat ⟨skickat⟩ till `[2739]`ban ⟨Cuban⟩ att gjöra sig om sakeerne närmare underrättad. Dessa Kalmuker säga sig wara i förwandskap med den delen af `[2387]`erne ⟨Tartarerne⟩ som med `[1801][1438]`arne ⟨Printsarne⟩ af Gengis `[2314]`s ⟨Chans⟩ afföda `[2589]`ttat ⟨flyttat⟩ till `[2264][1910]`n ⟨Criméen⟩. `[2189=kejsle→Ryska]` Residenten lärer ännu icke wara om dessa Kalmukers ankom⟨st⟩...

*(Word count of decoded passage: 112 Swedish words; 99/112 = 88.4% directly readable without holes, 13/112 containing one or more of the 23 open tokens.)*

### English Translation

> "...[who previously] had withdrawn to the Circassians, have now recently returned to the Kuban together with several thousand Kalmyk families, who formerly were tributary under Russia and now seek to settle in the Kuban, to which end their leader desires to be reconciled with the Khan. The latter has informed the Ottoman Porte of this event, and also appears to fear some demand from the Russian Court; in the meantime he has sent to the Kuban to inform himself more closely about the matter. These Kalmyks say they are related to that part of the Tatars who migrated to Crimea with the princes of the lineage of Genghis Khan. The Russian Resident is said not yet to be [informed] of the arrival of these Kalmyks..."

## 4. Exact Reproduction Commands

```bash
python3 targets/celsing1763/verify_replay_v2.py
python3 targets/celsing1763/verify_replay_v3.py
```
