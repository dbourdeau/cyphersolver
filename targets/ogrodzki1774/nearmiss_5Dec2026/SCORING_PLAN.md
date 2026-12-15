# SCORING_PLAN ogrodzki1774 near-miss pass v1.0 5Dec2026

AI work (Claude Opus 5.5, packet agent), for Malcolm McBratney. No person has checked it. Nothing here is sent or posted; the main chat posts the manifest on Cyphersolver #1023 before any reader output is scored. Rules: `/home/claude/nearmiss_5Dec/RULES.md`.

## 1. Item
Ogrodzki to Psarski at Spa, 1774. AGAD Warsaw, Zbiór Popielów 84, scans 582 (= 585), 584, 587. Key: Zbiór Popielów 454 scans 22 (cover, rules), 23 (table), 24-26 (copy). Cyphersolver target `ogrodzki1774` (catalogue 434 as corrected in its NOTES), PR #1227 (filing) and PR #1244 (fraction_read fix, per-page judge figures).

## 2. Pages (the four R4 judge pages, unchanged)
| R4 label | page | packet file | template lines | scored lines |
|---|---|---|---|---|
| page A | s587R (cipher lines after the clear opening) | 01_ZbPop84_s587R.jpg | L01-L18 | L01-L18 |
| page B | s584 | 02_ZbPop84_s584.jpg | L01-L17 | L02-L17 (L01 excluded: used in the 3 Dec fit test, as in R4) |
| page C | s582L | 03_ZbPop84_s582L.jpg | L01-L27 + CW | L01-L27 (CW skipped by make_packet.py, as in R4) |
| page D | s582R (cipher lines before the clear text) | 04_ZbPop84_s582R.jpg | L01-L15 | L01-L15 |

## 3. Figure of record before this pass (R4, blind strict judge `judge_ogrodzki4`, 4 Dec 2026)
| page | groups judged | sense | share | 65 % line |
|---|---|---|---|---|
| s587R (A) | 349 | 240 | 240/349 = 68.77 % | pass |
| s584 L2-17 (B) | 352 | 218 | 218/352 = 61.93 % | FAIL |
| s582L (C) | 605 | 389 | 389/605 = 64.30 % | FAIL |
| s582R (D) | 289 | 195 | 195/289 = 67.47 % | pass |
Pooled (descriptive only, never used): 1042/1595 = 65.33 %. With the judge's 42 lenient groups removed: s587R 232/349 = 66.5 %, s582R 189/289 = 65.4 %. Filed class: not read (PR #1244). Range 61.9-68.8 %.

## 4. Frozen key (the R4 key, unchanged)
- `/home/claude/bb_ogrodzki/keySpa/key_spa_v4.tsv`
  SHA-256 `4caa8a3e5a202349d6b117d49af65a92e93d1da0a2489b97216f2e996a42d79e`, md5 `bb259bf96f98c1f46e87e61c04550999` (as in `r4/FREEZE_PREREG_R4.txt`, frozen 2026-12-03T14:59:54Z; key frozen 14:56:06Z, `keySpa/FREEZE_KEY_SPA_v4.txt` SHA-256 `b221fb225813b67920ff9770b35e831c2b8e43d20b87438912a564873e260168`).
  Byte-identical to the filed `targets/ogrodzki1774/key/key_spa_v4.tsv` in PR #1244 (git blob 340b8296 both).
- Not used: `key_spa_v5.tsv` (SHA-256 0fe84db1...; R5 Dudout cross-check, secondary only). Using v5 would change the scorer, so the R4 key stands.

## 5. Decoder and scorer
- Decoder: `/home/claude/bb_ogrodzki/r4/decode.py`, SHA-256 `8afae7c59f9d802a8c47133f1d5405ffb96fea1aedf308ba66a33703ec1fd6f2` (md5 `300f519e9107d6e007aa0b746b58023b` as frozen in R4; = filed `scripts/decode.py`, blob cb739331). Rule `--dash cut` (frozen default). One run.
- Judge packet maker: `/home/claude/bb_ogrodzki/r4/make_packet.py`, SHA-256 `3824a6b0a85d2d9cc9856c77697da623acb3a0debfc46acf849ed9e67eb1f989`. Nulls removed, cut-to-nothing groups shown as ∅, no key labels, no scores. For the new pass: run a copy with only the input paths changed (combined transcription in, new judge folder out); logic unchanged.
- Judge brief: `/home/claude/judge_ogrodzki4/in/INSTRUCTIONS.txt`, SHA-256 `38325726d9da6703f54339bf5b60bc697194f47b47c3f1dc46e19fb079883702`. Used verbatim.
- Scorer: `/home/claude/judge_ogrodzki4/scripts/score.py`, SHA-256 `ee6ba70387415ff242dee54ffe5cb674c9be9c60c2969683477bc574d4dc7181` (filed copy in PR #1244 differs only in the base path line). Reads the judge's per-line `judgments.py`, asserts judged groups = groups shown per line, writes `JUDGE_page_X.tsv`, prints SENSE/n per page. R4 `judgments.py` SHA-256 `60984b63...` is the format model only.

## 6. Method used before (R4), to be repeated exactly
1. One transcription per page by the coordinator (key known to it, disclosed), frozen (`r4/FREEZE_TX_R4.txt`, 2026-12-03T15:04:29Z) before decoding.
2. Decode once with key v4.
3. `make_packet.py` writes page_A..D (order A s587R, B s584, C s582L, D s582R).
4. A fresh blind strict judge (no key, no scores, no source lookup) marks each non-null group SENSE or NOT; ∅ and [number] groups NOT unless the text reads perfectly without them.
5. `score.py`: strict share per page = SENSE / groups shown. Pass per page: >= 65 %. Never pooled.

## 7. This pass (only step 1 changes)
1. Readers, each independent and label-blind, given only `packet/` (README.txt card, TEMPLATE.txt, 4 images): **Fable, Gemini, Astra, Transkribus** (4 readers).
2. Combination rule (fixed, RULES.md): for each token, if at least 2 readers agree, that value stands; if no 2 agree, the token is a hole. A hole goes into the combined transcription as an unreadable group (written `[...]`), which the decoder cannot match (class X, empty value); make_packet.py shows it to the judge as ∅, which is NOT under the brief. Doubtful marks (`?`) are kept only where the agreeing readers carry them; marks `_x`, `^`, `½` are part of the token and must agree too.
3. Token alignment (fixed here, before any output): per page and per template line L-number. Where all readers give the same token count on a line, tokens are compared position by position. Where counts differ, each reader's line is aligned to the line of the reader whose token count is the median for that line (ties: the earlier reader in the list above), by minimum edit distance on whole tokens (unit costs for substitution, insertion, deletion); a position present in fewer than 2 readers is dropped if 2 or more readers have nothing there, else it is a hole. The combiner script is written and frozen before any reader output is opened.
4. Combined transcription frozen (md5 + sha256 + date -u) and stamped; then steps 2-5 of section 6 exactly as before, with a fresh blind strict judge who has not seen R2 or R4 output.
5. Score once. Per page: strict share and the 65 % line. The read bar (95 % of words) is reported beside it. Report the R4 figure beside the new one; neither replaces the other. Disclose that this is a further pass after R4 (and R5 secondary), and the RULES.md disclosure on Gerlach, Starhemberg and Magdeburg.

## 8. Known risks, disclosed
- The card is the fixed blind-reader card. TEMPLATE.txt adds the mark notation of the R4 transcriptions (`_a` subscript letter, `^` dash under a group, `½`) and the R4 hand note (looped σ = 8; clean round o = 0; one figure per sign seen). These are transcription conventions from PREREG_R4.md, not key information. Without them a reader would drop marks that change the decode (subscripts cut letters, dash cuts the first letter).
- Transkribus gives line text, not marks; its tokens may lack `_x`/`^`, so it will often disagree with the others on marked groups (more holes, not wrong values).
- Images 01, 03, 04 show two pages; the held-out page s587L (judged in R2) is visible beside page A. It is not in the template.
