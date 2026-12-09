# Round 29 Follow-up — `targets/sperling1679` (Issue #1569, System 3)

**Contributor:** Viktor Kvant (`@Precatio`, ORCID 0009-0005-3886-6007, *Tydverk*)

## Corrections & Findings
1. **Code `182 = it` (visually verified on all 3 images):** Re-examining full-res crops of `00108R L02` (`5871`), `00101R L02` (`5872`), and `00212R L08` (`5974`) confirms `182 = it` (also attested in glossed `00118L` *myckit* and `00150R` *öfrigit*, and sitting alphabetically between `180=ir` and `183=ju`). On `5871 00108R L02`, the manuscript genuinely reads `35 182 264` (`sitpp`), a 1-digit scribal slip by Sperling's clerk for `186` (`ke`) in *skepp* — now marked as an honest `hole` (`s{+ke}pp`), while `hit` (`5872`) and `profitera` (`5974`) become 100% literal `sure` decodes!
2. **Reading fixes & strict departure marking:**
   - Restored dropped `"ut"` in `uthielpas` (`5873`, literal `39 37 154 108 258 35`) and fixed typo `svărt` -> `svårt`.
   - Removed false `{+n}` on `måge` (`5873`: standard 17th-c. 1pl subjunctive *at wij ... måge uthielpas*, literal `227 138`) and stray `{+u}` on `dheruti` (`5974`: literal `86 113 39 305`, `39=u` already present in ciphertext).
   - Fixed `5973` boundary `290 222 20` (`[?simmf]`) + `62` (`at`).
   - Marked every remaining departure explicitly (`tilf{+ä}len`, `{+b}etyda`, `dhete{-a}`, `s{+ke}pp`, etc.).
3. **Wording correction:** Dropped the overclaim `"strictly alphabetical"` / `"earliest known"`. Fixing `182=it` resolves the `182/183` inversion; 8 local inversions remain in `48–332` (`91/92, 119/120, 131/132, 168/169, 209/210, 215/217, 227/228, 245/247`), documented in `key_sperling1679_v2.tsv`.

## Exact Word-per-Row Counts (100% token-sequence replay)
| Letter | Tokens | Words | Sure | Prob | Holes | Sure % |
|---|---:|---:|---:|---:|---:|---:|
| `#5871` | 188 | 67 | 65 | 0 | 2 | **97.0%** |
| `#5872` | 33 | 12 | 12 | 0 | 0 | **100.0%** |
| `#5873` | 795 | 254 | 242 | 2 | 10 | **95.3%** |
| `#5891` | 31 | 10 | 9 | 1 | 0 | 90.0% |
| `#5973` | 154 | 51 | 48 | 1 | 2 | 94.1% |
| `#5974` | 229 | 80 | 76 | 2 | 2 | **95.0%** |
| **Total** | **1,430** | **474** | **452** | **6** | **16** | **95.4%** |

## Included Source Files (missing from Zenodo v1)
- `key_sperling1679_v2.tsv` — updated table with `182=it` and per-code provenance (`glossed_10leaves` vs `bare_alphabetical_fill`).
- `sperling3_glossed_A.tsv`, `sperling3_glossed_B.tsv`, `sperling3_glossed2_A.tsv`, `sperling3_glossed2_B.tsv` — all 10 glossed leaves (including held-out `00111R`).
- `sperling3_A.tsv`, `sperling3_B.tsv`, `sperling3_D.tsv` — dual blind bare transcriptions + gold.
- `sperling3_blind_key.json` (trained excluding `00111R`), `sperling3_em_key.json` (trained on all 10 glossed leaves).
