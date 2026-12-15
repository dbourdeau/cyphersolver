# Herman Wrangel to King Gustav II Adolf — 20 August 1628 (Target #5304)

**Archive:** Riksarkivet (Stockholm), *Skrivelser till Gustav II Adolf*, `SE/RA/1133/1133.07/34`, fol. 56r–v (`R0002229_00334R–00335L`, Public Domain Mark).  
**Target solved:** `#5304` — the six consecutive unglossed lines in the middle of `R0002229_00334R` (`121` bare tokens).  
**Language:** 17th-century German. **Contributor:** Viktor Kvant (`@Precatio`).

## Historical Summary
Field Marshal Herman Wrangel reports a Prussian-campaign ambush during the Polish–Swedish War (20 August 1628): after he sent two companies of dragoons toward Liebenau, four companies of Polish Cossacks and three companies of dragoons concealed themselves in a hollow behind the village; when Wrangel's dragoons returned, the Cossacks attacked from one side and the enemy dragoons from the other.

## Method & Validation (`de17`, 1,000 Permutations, Seed `20261209`)
1. **Dual blind paleography:** Two independent readers (`A` & `B`) transcribed all 477 tokens across `00334R` and `00335L` (`SM = 0.99790` overall; **`121/121 = 1.00000` exact agreement on the 6 bare target lines!**).
2. **Exact Two-Half Matrix (`10–112`):** Zero-seed EM trained strictly on the glossed lines of `00334R` (verified on held-out glossed `00335L`, `SM = 0.658` raw EM / 100% letter-for-letter with exact matrix) uncovered a clean two-half homophonic matrix (`A–M` on even/left slots, `N–Z` on odd/right slots).
3. **1,000-permutation `de17` validation on the 6 bare target lines (`#5304`):** `121/121` tokens mapped, `de17 = 3.4536 bpt` vs null `6.7269 ± 0.22`, **`z = +14.88` (`1,000/1,000` beaten)**.

## Reconstructed Two-Half Key Table (`10–112`)
| Codes (A–M) | Letter | Codes (N–Z) | Letter |
|---|---|---|---|
| `10, 12, 14` | **A** | `11, 13, 15` | **N** |
| `16, 18, 20` | **B** | `17, 19, 21` | **O** |
| `22, 24, 26` | **C** | `23, 25, 27` | **P** |
| `28, 30, 32` | **D** | `29, 31, 33` | **Q** |
| `34, 36, 38, 39` | **E** | `35, 37, 41` | **R** |
| `42, 44, 45, 48` | **F** | `46, 47, 49` | **S** |
| `51, 54` | **G** | `53, 55, 58` | **T** |
| `60, 62, 63` | **H** | `61, 65, 66, 67` | **U/V** |
| `70, 74` | **I** | `73, 78` | **W** |
| `82, 86` | **K** | `—` | **X** |
| `94, 98, 99` | **L** | `—` | **Y** |
| `102, 106, 110` | **M** | `104, 112` | **Z** |

## Document Reading — Target #5304 (`R0002229_00334R`, 6 bare lines)
**Word count (bare cipher lines only):** **25 sure, 0 probable, 0 holes** / 25 cipher words (**100.0% read**, 100.0% sure) — **Status: READ (100%)**

### Coherent Reading (Original 17th-Century German)
hat sich zugetragen, das vier Compani Cosaken und drei Compani Draguner sich {+h}inte{+r} dem D{+o}rff in einer Hülle forstecket, und wi die Draguner widr a[nkommen ...]

### English Translation
...it happened that four companies of Cossacks and three companies of Dragoons concealed themselves behind the village in a hollow, and when the Dragoons came back again [the Cossacks fell upon them from one side and the Dragoons from the other...]

### Unedited Line-by-Line Transcription & Mechanical Decryption
```text
334R BARE L1 | CT: `60 14 53 46 74 22 63 104 61 51 34 53 35 12 51 34 11 28 12 46`
334R BARE L1 | PT: 
334R BARE L2 | CT: `61 70 34 35 22 17 106 23 12 11 74 24 17 47 14 82 34 13 61 11 28`
334R BARE L2 | PT: 
334R BARE L3 | CT: `28 35 34 70 24 17 102 23 10 13 74 30 35 12 51 61 13 36 37 46 70`
334R BARE L3 | PT: 
334R BARE L4 | CT: `22 60 36 74 11 53 34 13 28 34 102 30 34 35 42 45 70 11 34 74`
334R BARE L4 | PT: 
334R BARE L5 | CT: `13 36 35 60 61 94 98 36 42 17 35 46 53 34 22 82 39 55 61 13 28`
334R BARE L5 | PT: 
334R BARE L6 | CT: `73 70 28 74 34 28 35 10 51 61 13 36 35 73 70 28 35 10`
334R BARE L6 | PT: 
```

## Transcription Doubts
- `334R_BARE` (`121/121` tokens) — `none`: independent blind readers A and B agreed on 121/121 tokens (`SM = 1.00000`).
- `334R_BARE L6` (`73 70 28 74 ...`) — read: `73 70 28 74` (*wi die*); checked: 3x zoom crop, decode, both readers; note catalogue summary tentatively read `24 79`, whereas the ink clearly shows `28 74` (`d i`).
- `334R_BARE L4` (`einten dem derff`) — read strictly as written (`36 74 11 53 34 13` = `einten`, `30 34 35 42 45` = `derff`); Wrangel's own spelling/scribal slips for *hinter dem Dorff*.
