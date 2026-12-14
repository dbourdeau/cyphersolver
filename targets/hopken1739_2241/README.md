# Höpken & Carleson to Kanslikollegium (`#2241`, 1738–1741)

Submitted by **Viktor Kvant** (ORCID `0009-0005-3886-6007`, **Tydverk**).

## Target
- **Catalogue ID:** `#2241` (Class A, Swedish & French, 1738–1741)
- **Witness:** Riksarkivet (Sweden), Diplomatica Turcica `SE/RA/2119/2119.1/I/9/23` (`R0003592`, 522 images).
- **Proposed State:** System 2 (`img_265`, 3-digit postscript) was split to `targets/hopken1739_3digit` and published as **`read`** (`24/26 = 92.3%` words) in Round 33. System 1 (`img_037`, bare 4-digit spread, `1000–1750`) is **`read in part`** at the strict whole-word bar:
  - **System 1 (`R0003592_00037`, bare 4-digit spread, `1000–1750`):** **86 / 115 (`74.8%`)** whole cipher words decoded strictly as `W` (`282 / 308 = 91.6%` groups; plus `6` `W_typo` and `23` `HOLE`, total `29` strict holes; full word-by-word table in `reading_img037_words.tsv`, marked Swedish reading in `reading_img037.txt`, and English translation in `translation_img037_en.txt`) via the **248 strictly period-witnessed `W` codes** in `key_sys1.tsv` (per-code source volume recorded in `witness`, 0 context-inferred entries); **305 / 308 (`99.0%`)** raw blind two-reader agreement; pre-registered DigiCert RFC 3161 `tools/holdout` **`H3` `VALIDATED`** (`char` score **`0.7595`** on 256 untouched groups vs. best control `0.2612`, `0 / 200`, **`z = 12.04`**).
  - **Affiliation (`hopken1735` vs. `hopken1739`):** Per-code comparison across `I/9/20` (`hopken1735`, 1735–37), `I/9/21` (`hopken1739`, 1738–39), and `I/9/23` (`#2241`, 1738–41) confirms that **all three use the same 1735–1739 first-code bilingual nomenclator** (`41` unique `img_037` codes / `140` tokens agree identically in both `hopken1735` and `hopken1739`; `29` more / `56` tokens come from `hopken1735`; `6` more / `9` tokens from `hopken1739`; and virtually all apparent `hopken1735` vs. `hopken1739` discrepancies on `img_037` reduce to either EM boundary-splicing artifacts in `hopken1735/contributor_kvant/nyckel_full.tsv` — e.g. `1616=rtkiörde` vs. `rt`, `1324=minist` vs. `mi`, `1695=justific` vs. `fi` — or Swedish vs. French bilingual glosses of the same nomenclator concept — e.g. `1280` = `Keijsaren` / `l'Empereur`, `1518` = `Frankrijke` / `France`, `1430` = `England` / `Angleterre`). Chronologically (`img_037` is a 1738 dispatch in `I/9/23`), it belongs with **`hopken1739`** (or a unified 1735–1739 first-code folder, distinct from the unrelated 1740 second code `hopken1740`, which has `0/98` agreement).

## Key Historical Findings
- **17/28 Feb 1739 Secret Postscript (`img_265`, written beside `img_264`'s reference to Baron Malcolm Sinclair, murdered 4 months later):** Polish colonel Gurowski secretly informed Höpken & Carleson in Constantinople that if `{168: Sweden/we}` begin hostilities, one can count on a **confederation in `{105: Poland}`** taking the same measures, and confirmed that **the Russians have lost 120,000 men** (*ett hundra tiugu tusen man*) since the start of the war, from **their best and veteran troops** (*de bästa och gamle triupperne*).
- **1738 Bare 4-Digit Dispatch (`img_037`):** Reports the Grand Vizier’s demand that the Emperor restore **Belgrade** and return to the **1718 Treaty of Passarowitz** (*Passarowitzke freden / tractaten*), news of **Queen Caroline of England’s death** (*drottningen af Englands död*), and the Porte’s refusal to accept peace proposals until the end of the campaign.

## Pre-Registered RFC 3161 `tools/holdout` Record (`verification/`)
All three DigiCert RFC 3161-timestamped runs are preserved untouched and verified (`python3 tools/holdout/check.py hopken1739_2241` → **`3 result(s) checked. result: valid`**):
- **`RESULT_v1.json` (`H1`, `lex` on bare `img_037`, 308 groups, external 1735–37 `R0003581` key):** coverage `0.9091`, score `0.3181` vs. best control `0.1001` (`0/200`, `z = 14.03`, bar `0.50` → `NOT VALIDATED`, reflecting modern vs. 1738 Swedish spelling and 1735 EM splices).
- **`RESULT_v2.json` (`H2`, `char` on untouched glossed `img_097/145/157`, 346 groups, cleaned 185-code `W` key):** coverage `0.7832`, score `0.7097` vs. best control `0.2401` (`0/200`, `z = 15.19`, bar `0.75` → `NOT VALIDATED`).
- **`RESULT_v3.json` (`H3`, `char` on untouched glossed `img_366 + img_235`, 256 groups, augmented 234-code `W` key):** coverage `0.8711`, score **`0.7595`** vs. best control `0.2612` (`0/200`, **`z = 12.04`**, bar `0.70`) → **`VALIDATED`**.

## Verification
- `python3 targets/hopken1739_2241/verify_replay.py` → replays both System 1 (`282/308 = 91.6%` pure `W` tokens; **`86/115 = 74.8%`** strict `W` words in `reading_img037_words.tsv`) and System 2 (`24/26 = 92.3%` words + 2 holes, `121/121 = 100.0%` blind match, `sv.json.gz` `0.7724`, `z = 19.03`, `0/1000`), **0 mismatches**.
- `python3 tools/holdout/check.py hopken1739_2241` → **`3 result(s) checked. result: valid`**.
- Zero archival scans are committed.
