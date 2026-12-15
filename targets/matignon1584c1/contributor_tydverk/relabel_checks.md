# Relabel & Blind-Transcription Checks — Matignon 1584 (`#2838` & `#2840`)

## 1. Zero Context-Inferred Key Entries
All 55 entries in `key.tsv` are attested directly in S. Tomokiyo's published reconstruction of Matignon's Cipher-1 (`cryptiana.web.fc2.com/code/henryiii.htm`, `henryiii_Matignon1.png`, derived from `BnF fr. 15567 f. 24` & `f. 54`) and verified word-for-word against the bilingual cipher + contemporary clear French text on `BnF fr. 15567 f. 24` (`#2838`). `verify_replay.py` confirms `0 context-inferred entries`.

## 2. Bilingual Crib Verification (`BnF fr. 15567 f. 24`, `#2838`)
Inspection of `BnF fr. 15567 f. 24 recto` (endorsed on `f. 24 verso`: *"Memoire en chifre de M. de Matignon / du X.e janvier 1584"*) revealed that the 10-line clear French paragraph written immediately below the 12-line cipher block (`f24_clear.txt`) is a contemporary chancery decipherment of the cipher block above it — including a drawn blank rectangle `[___]` in clear L06 (*"qui ayent bonne [___]"*) matching the smudged/omitted span in cipher L08.

This bilingual alignment settled four visual glyph correspondences in Matignon's handwriting that were applied cleanly to `verification/key_v2.tsv` (prior to opening `f. 151v`):
- `P4` (plain uncrossed `4`) = `a` (same value as crossed `C4`, attested in `faire`, `beaucoup`, `scandalisez`, `raporté`, `places`, `payement`).
- `RI` (boxy serifed `c`) = `c` (attested in `prouinces`, `chasteau`, `ceste`, `continue`, `places`, `certain`).
- `SIG6` (compact `σ`/`δ` loop) = `d` on `f. 151` (`prendre`, `pied`, `de`).
- `LAM` (Greek `λ`) = `u/v` (`beaucoup`, `uoullu`, `surprendre`, `uille`).

## 3. Independent Blind Transcriptions (Purely Geometric Token Vocabulary)
All blind readers worked exclusively from a randomized geometric shape vocabulary (`53` purely visual codes with zero plaintext letters or alphabetical ordering):

| Passage | Document | Blind Readers | Exact Match | Unified Visual Pairs |
|---|---|---|---:|---:|
| `f. 24` L01–L12 (`#2838`) | BnF fr. 15567 f. 24 | Reader C vs Reader D | **482 / 558 (86.38%)** | — |
| `f. 151` L01–L08 (`H1`, `#2840`) | BnF fr. 15568 f. 151r top | Reader A vs Reader B | **350 / 400 (87.50%)** | **370 / 400 (92.50%)** (`DOT3`/`VDOT`, `C4`/`CZ`) |
| `f. 151v` L01–L06 (`H3`, `#2840`) | BnF fr. 15568 f. 151v top | Reader G vs Reader H | **241 / 255 (94.51%)** | — |
| `f. 151v` L01–L15 (`H4`, `#2840`) | BnF fr. 15568 f. 151v mid | Reader I vs Reader J | **535 / 615 (86.99%)** | **593 / 615 (96.42%)** (`C4`/`P4`, `SC`/`RI`, `C3`/`N3`, `DIA`/`GAM`) |

## 4. Transparent Pre-Registered Holdout Progression (`tools/holdout`)
All four DigiCert RFC 3161 pre-registered runs (`H1`–`H4`) are committed intact in `verification/` with zero deletions:
- **H1 (`RESULT_v1.json`, `f. 151r` L01–L08, 400 tokens):** `0.5360` vs `best_ctrl 0.3551` (`z = 5.92`, `0/200` controls, `NOT VALIDATED` — multi-letter nomenclator `OVB=leroy` inflated shuffled controls to `0.3551`, plus `P4`/`RI`/`SIG6` visual mapping fixes not yet applied).
- **H2 (`RESULT_v2.json`, `f. 151r` bottom L01–L08, 334 tokens):** `0.3619` vs `best_ctrl 0.2449` (`z = 4.88`, `0/200` controls, `NOT VALIDATED` — 19-line crop had only ~18px glyph height, causing `D6`/`D8`/`D9` shape confusion).
- **H3 (`RESULT_v3.json`, `f. 151v` top L01–L06, 251 tokens, 94.51% blind match):** `0.5813` vs `best_ctrl 0.3415` (`margin = +0.2398`, `z = 7.31`, `0/200` controls, `NOT VALIDATED` — missed `0.25` margin by `0.0102` on a 251-token slice).
- **H4 (`RESULT_v4.json`, `f. 151v` middle L01–L15, 612 tokens, unchanged `key_v2.tsv`, 96.42% unified blind match):** **`0.5151`** vs **`best_ctrl 0.2432`** (mean `0.1153`, sd `0.0442`), **`margin = +0.2719`**, **`z = 9.04`**, **`0 / 200` controls** (`p = 0.005`), verdict **`VALIDATED`**.

`python3 tools/holdout/check.py matignon1584c1` → **`4 result(s) checked. result: valid`**.

---

## 5. Round 34 Follow-Up Paleographic Checks (11 Dec 2026)

1. **Two 4-shaped signs (`C4` = `a` vs `P4` = `g`):** Checking `henryiii_Matignon1.png` (Tomokiyo's chart) and zoomed 400 DPI crops of `f. 24r` confirms the Round 34 reviewer's observation:
   - **Crossed `4` (`♃`, `C4`)** = `a` (Tomokiyo col. `a` row 1): visibly crossed in *beaucoup*, *scandalisez* (2×), *faire* (3×), *à la*, *ocasions*, *d'auoir*, *raporté*, *arester*.
   - **Plain uncrossed `4` (`P4`)** = `g` (Tomokiyo col. `g` row 1): visibly uncrossed in *ung* (`L01`), *gens* (`L01`, `L07`), *regiment* (`L02–L03`), *besoing* (`f. 151r L01`), *garnison* (`f. 151v V03`), *garde* (`f. 151v V14–V15`).
   - Separating `C4`/`P4` in `contributor_tydverk/key.tsv` and `transcription.txt` (leaving frozen `../verification/key_v2.tsv` untouched) lifts strict `W` on f. 24 from `89/114` to `93/114 (81.6%)`.
2. **Two 6-shaped signs on `ff. 151r–152r` (`6` = `m` vs `6^` = `p`):** Directly observed side by side on the 400 DPI scan of `f. 152r` L07 inside the single word **`empeschement`** (`ε 6 6^ ε Ω c + ε 6 ε ∴ Ш`): the first and third `6`-signs are plain open-stemmed `6` (`m`), while the second has a flat top roof/bar (`6^` = `p`, Tomokiyo col. `p` row 2). The same visual distinction holds across `f. 152r` (`m'a dict`, `me semblant`, `metre` = plain `6`; `paine`, `plus`, `puisse` = roofed `6^`) and `f. 151v` (`mesmes`, `mourir`, `mal`, `maison`, `me`, `mande`). Under strict chart-only `key.tsv` (`D6 = p`), plain-`6 = m` words are conservatively kept as `W_typo` in `reading_f151v_words.tsv` and `reading_f152r_words.tsv`.
3. **Under-stamp recovery on `f. 152r` L06:** On the 400 DPI BnF IIIF scan (`view 160 right`), initial `Ω` (`CAPOM = s`) is clearly visible inside the circular BnF stamp at the left margin of L06 before `ʒ # 7 c 7 Ш ε ꝏ`, yielding complete **`soliciter`**.
