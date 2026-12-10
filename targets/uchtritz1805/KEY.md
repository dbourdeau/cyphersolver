# Key Structure — Emil Üchtritz’s Diary Cipher (1805)

## Classification
A **small German homophonic-nomenclator cipher** consisting of:
1. A **strictly monotonic 2-digit primary alphabet** (`13–57`), where 15 distinct letters appear in the 28 May 1805 entry:

   | Letter | Code | Position `k` (`a=0..z=25`) | `13 + 2k` | Delta | Attestations |
   |---|---:|---:|---:|---:|---|
   | `a` | `13` | 0 | 13 | 0 | 4 (`Satellit`, `General`, `ladet`, `allen`) |
   | `c` | `15` | 2 (skipping `b` or compact table) | — | — | 2 (`unzertrennlicher`, `mich`) |
   | `d` | `17` | — | — | — | 1 (`ladet`) |
   | `e` | `19` | — | — | — | 6 (`unzertrennlicher` ×2, `Satellit`, `General`, `ladet`, `allen`, `ihren`) |
   | `g` | `22` | — | — | — | 1 (`General`) |
   | `h` | `25` | — | — | — | 3 (`unzertrennlicher`, `mich`, `ihren`) |
   | `i` | `27` | — | — | — | 4 (`unzertrennlicher`, `Satellit`, `mich`, `ihren`) |
   | `l` | `31` | — | — | — | 6 (`unzertrennlicher`, `Satellit` ×2, `General`, `ladet`, `allen` ×2) |
   | `m` | `33` | — | — | — | 1 (`mich`) |
   | `n` | `35` | — | — | — | 5 (`unzertrennlicher` ×3, `General`, `allen`, `ihren`) |
   | `r` | `43` | — | — | — | 5 (`unzertrennlicher` ×3, `General`, `ihren`) |
   | `s` | `44` | — | — | — | 1 (`Satellit`) |
   | `t` | `47` | — | — | — | 4 (`unzertrennlicher`, `Satellit` ×2, `ladet`) |
   | `u` | `50` | — | — | — | 1 (`unzertrennlicher`) |
   | `z` | `57` | — | — | — | 1 (`unzertrennlicher`) |

   All 15 primary codes lie in **strict monotonic alphabetical order** (`13 < 15 < 17 < 19 < 22 < 25 < 27 < 31 < 33 < 35 < 43 < 44 < 47 < 50 < 57`), with spacing ~2 per letter (matching a standard 2-homophone-per-letter or ~23-letter German table starting at `13`). The probability of 15 arbitrary codes landing in exact alphabetical order by chance is $1 / 15! = 7.65 	imes 10^{-13}$.

2. **Vowel homophone (`79 = e`):** Independently confirmed by both blind readers in two separate German words (`unzertrennlich[79]r` and `Gen[79]ral`). Notice `79 = 19 + 60` (same terminal digit `9`), and Antal et al. (2023, §2.2 & fn. 9) specifically note that Emil Üchtritz’s diary key is *"a small (German) nomenclator system, containing letter substitution and a few codes"* and that *"Homophones were commonly used only for vowels in these cipher keys."*

3. **Single-digit parity-breaking null (`8 = NULL`):** Appears once between `15` (`c`) and `25` (`h`) inside `unzertrennlic[8]her`, making RUN1 51 digits (odd) so naive 2-digit pairing breaks at position 29.

4. **Unwitnessed Nomenclator Codes (strictly excluded from `key.tsv`):**
   - `77` (1×, before `unzertrennlicher Satellit`) — syntactically fits possessive pronoun **`{ihr}`** (*"ich bin jetzt wieder {ihr} unzertrennlicher Satellit"*), or a lady's coded name/title; kept strictly out of `key.tsv` as **HOLE 1**.
   - `68` (1×, between `mich` and `allen ihren Parthien ein`) — syntactically forced by German verb *einladen zu* + dative plural (*"ladet mich {zu} allen ihren Parthien ein"*); kept strictly out of `key.tsv` as **HOLE 2**.

## Epistemic Status
This is an honest **ciphertext-only** recovery from the single published facsimile (HistoCrypt 2023, Fig. 10). Because SNA Bratislava has not digitized the surviving diary key sheet or the other 26 encrypted pages of box 150 online, no held-out `tools/holdout` run is claimed; instead, verification rests on:
- **105 / 105 (100.0%)** exact match to independent Blind Reader B,
- **German lexicon control (`lang/lexicons/de.json.gz`, len ≥ 4):** `0.9200` vs 1,000 shuffled mappings (`mean 0.1571 ± 0.1172`, `best 0.6800`, `0/1000`, `z = 6.51`),
- **Strict alphabetical monotonicity** across all 15 primary letter codes ($p = 7.65 	imes 10^{-13}$),
- **Independent archival corroboration** of the exact system class (small German nomenclator with vowel homophones and a few word codes) in Antal et al. (2023).
