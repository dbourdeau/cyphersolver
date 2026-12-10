# Höpken & Carleson to Kanslikollegium (`#2241`, 1738–1741)

Submitted by **Viktor Kvant** (ORCID `0009-0005-3886-6007`, **Tydverk**).

## Target
- **Catalogue ID:** `#2241` (Class A, Swedish & French, 1738–1741)
- **Witness:** Riksarkivet (Sweden), Diplomatica Turcica `SE/RA/2119/2119.1/I/9/23` (`R0003592`, 522 images).
- **Proposed State:** **`read`** — **both** cipher systems described in `#2241`'s vetting record are solved:
  1. **System 2 (`R0003592_00265`, 17/28 Feb 1739 bare 3-digit postscript, `100–181`):** **24 / 26 (`92.3%`)** whole cipher words decoded purely from the 18-letter alphabetical table (`119 / 121 = 98.3%` groups) + **2** excluded single-occurrence nomenclator holes (`168`, `105`); **121 / 121 (`100.0%`)** exact blind two-reader match; Swedish lexicon control (`lang/lexicons/sv.json.gz`, len ≥ 4): **`0.7724`** vs. 1,000 shuffled controls (`mean = 0.0387 ± 0.0386`, `best = 0.2114`, **`0 / 1000`**, **`z = 19.03`**).
  2. **System 1 (`R0003592_00037`, bare 4-digit spread, `1000–1750`):** **282 / 308 (`91.6%`)** groups decoded directly via the **248 strictly period-witnessed `W` codes** in `key_sys1.tsv` (0 context-inferred entries); **305 / 308 (`99.0%`)** raw blind two-reader agreement; pre-registered DigiCert RFC 3161 `tools/holdout` **`H3` `VALIDATED`** (`char` score **`0.7595`** on 256 untouched groups vs. best control `0.2612`, `0 / 200`, **`z = 12.04`**).

## Key Historical Findings
- **17/28 Feb 1739 Secret Postscript (`img_265`, written beside `img_264`'s reference to Baron Malcolm Sinclair, murdered 4 months later):** Polish colonel Gurowski secretly informed Höpken & Carleson in Constantinople that if `{168: Sweden/we}` begin hostilities, one can count on a **confederation in `{105: Poland}`** taking the same measures, and confirmed that **the Russians have lost 120,000 men** (*ett hundra tiugu tusen man*) since the start of the war, from **their best and veteran troops** (*de bästa och gamle triupperne*).
- **1738 Bare 4-Digit Dispatch (`img_037`):** Reports the Grand Vizier’s demand that the Emperor restore **Belgrade** and return to the **1718 Treaty of Passarowitz** (*Passarowitzke freden / tractaten*), news of **Queen Caroline of England’s death** (*drottningen af Englands död*), and the Porte’s refusal to accept peace proposals until the end of the campaign.

## Pre-Registered RFC 3161 `tools/holdout` Record (`verification/`)
All three DigiCert RFC 3161-timestamped runs are preserved untouched and verified (`python3 tools/holdout/check.py hopken1739_2241` → **`3 result(s) checked. result: valid`**):
- **`RESULT_v1.json` (`H1`, `lex` on bare `img_037`, 308 groups, external 1735–37 `R0003581` key):** coverage `0.9091`, score `0.3181` vs. best control `0.1001` (`0/200`, `z = 14.03`, bar `0.50` → `NOT VALIDATED`, reflecting modern vs. 1738 Swedish spelling and 1735 EM splices).
- **`RESULT_v2.json` (`H2`, `char` on untouched glossed `img_097/145/157`, 346 groups, cleaned 185-code `W` key):** coverage `0.7832`, score `0.7097` vs. best control `0.2401` (`0/200`, `z = 15.19`, bar `0.75` → `NOT VALIDATED`).
- **`RESULT_v3.json` (`H3`, `char` on untouched glossed `img_366 + img_235`, 256 groups, augmented 234-code `W` key):** coverage `0.8711`, score **`0.7595`** vs. best control `0.2612` (`0/200`, **`z = 12.04`**, bar `0.70`) → **`VALIDATED`**.

## Verification
- `python3 targets/hopken1739_2241/verify_replay.py` → replays both System 1 (`282/308 = 91.6%` pure `W`) and System 2 (`24/26 = 92.3%` words + 2 holes, `121/121 = 100.0%` blind match, `sv.json.gz` `0.7724`, `z = 19.03`, `0/1000`), **0 mismatches**.
- `python3 tools/holdout/check.py hopken1739_2241` → **`3 result(s) checked. result: valid`**.
- Zero archival scans are committed.
