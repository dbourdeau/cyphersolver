# Overhead-Dot Diacritics Checked on High-Resolution IIIF Crops (`Trotti 22`, `cc. 6v–7v`)

**IIIF Manifest:** `https://digitallibrary.unicatt.it/veneranda/data/public/manifests/0b/02/da/82/80/49/7f/41/0b02da8280497f41.json`  
- `fol. 6v` = Canvas 24  
- `fol. 7r` = Canvas 25  
- `fol. 7v` = Canvas 26  

**Zoom crops inspected:**  
- **4x zoom crops** covering **Letter 2** (`fol. 7r` ll. 33–45 and `fol. 7v` ll. 1–11, 14–23) and the opening of **Letter 1** (`fol. 6v` ll. 1–2): `c6v_head_L1_2`, `c7r_head_L33_37`, `c7r_L38_42`, `c7r_L43_45`, `c7v_L01_06`, `c7v_L07_11`, `c7v_L14_23`.  
- **3x IIIF horizontal strips** covering the remainder of Letter 1 (`fol. 6v` ll. 3–45, `fol. 7r` ll. 1–27) and `fol. 7v` ll. 12–13.

**Column definitions:**  
- **Line:** Manuscript folio and line number matching `targets/biglia1565/transcription.txt` (`7r33`–`7r45`, `7v01`–`7v23` for Letter 2; `6v01`–`6v45`, `7r01`–`7r27` for Letter 1).  
- **Tok #:** 1-based token index on that line after splitting on `00` word separators (preserving `3'0`/`4'0` before `000`).  
- **Digit col:** 1-based character offset of the token's first digit on the undotted digit string of that line.  
- **Notation:** `'` immediately after a digit indicates a visible black ink dot above that digit.

---

## 1. Key Dotted Places in Letter 2 (`fol. 7r` ll. 33–45, `fol. 7v` ll. 1–23) — Checked at 4x Zoom

### A. `2'1` = Imperatore / S.M. (5 occurrences — all 5 carry an overhead dot on `2`, distinguishing them from undotted `21 = se`)

| Line | Tok # | Digit col | Transcribed | Reading | Context |
|---|---:|---:|---|---|---|
| `7r43` | 7 | 29 | `2'1` | **Imperatore** | `che [2'1] restò ben sodisfatto di [11/1'1]` |
| `7v02` | 4 | 18 | `2'1` | **Imperatore** | `rendo al [2'1] la elettione delli quattro mila fanti` |
| `7v14` | 6 | 36 | `2'1` | **Imperatore** | `affetione et devotione che [2'1] porta a [1'1]` |
| `7v16` | 2 | 5 | `2'1` | **Imperatore** | `che [2'1] si moveva con bon animo` |
| `7v20` | 5 | 27 | `2'1` | **Imperatore** | `dissero che [2'1] mai sarà per consentire` |

### B. `1'1` = N.S. / Sua Santità / Papa (11 dotted occurrences + 2 line-end `11` on `7r43` & `7v10`)

| Line | Tok # | Digit col | Transcribed | Reading | Notes |
|---|---:|---:|---|---|---|
| `7r34` | 4 | 13 | `1'1` | **N.S.** | Clear dot above first `1` |
| `7r36` | 12 | 65 | `1'1` | **N.S.** | Line-end `1'1` |
| `7r40` | 12 | 66 | `1'1` | **N.S.** | Line-end `1'1` |
| `7r43` | 12 | 58 | `1'1` | **N.S.** | Line-end; dot clearly visible above first `1` on 4x crop `c7r_L43_45` (omitted `'` in initial `letter2_transcription.txt`) |
| `7v03` | 6 | 35 | `1'1` | **N.S.** | Clear dot above first `1` |
| `7v05` | 2 | 6 | `1'1` | **N.S.** | Clear dot above first `1` |
| `7v06` | 8 | 43 | `1'1` | **N.S.** | Clear dot above first `1` (Dudout notes: *"1er 1 noirci"*) |
| `7v06` | 13 | 68 | `1'1` | **N.S.** | Line-end `1'1` |
| `7v10` | 12 | 65 | `11'` | **N.S.** | Line-end; dot clearly visible above second `1` on 4x crop `c7v_L07_11` (omitted `'` in initial `letter2_transcription.txt`) |
| `7v14` | 9 | 50 | `1'1` | **N.S.** | Clear dot above first `1` |
| `7v17` | 9 | 42 | `1'1` | **N.S.** | Clear dot above first `1` |
| `7v21` | 8 | 40 | `1'1` | **N.S.** | Clear dot above first `1` |
| `7v22` | 6 | 36 | `1'1` | **N.S.** | Followed by `001886` (terminal consonant nulls) |

### C. `6'9` = *que* (4 occurrences in Letter 2 — proves date `5 December 1565`)

| Line | Tok # | Digit col | Transcribed | Reading | Context |
|---|---:|---:|---|---|---|
| `7v09` | 4 | 16 | `6'937` | **quello** | `più di [6'937] che io certifico V.S.` (resolves Dudout `‹…›`) |
| `7v09` | 12 | 56 | `6356'9` | **dunque** | `non ci è [6356'9] da dubitare` (corrects Dudout `fundo`) |
| `7v23` | 4 | 17 | `1456'9` | **cinque** | `di Vienna alli [1456'9] di decembre` |
| `7v23` | 9 | 52 | `1456'9` | **cinque** | `del sesanta [1456'9]` |

### D. Other Key Dotted Sinonimi in Letter 2 (`3'0/30'` = *questo*, `4'0/40'` = *quel/quello*, `8'7` = *connubio*, `4'5` = *V.S.*)

| Line | Tok # | Digit col | Transcribed | Reading |
|---|---:|---:|---|---|
| `7r33` | 4 | 22 | `4'5` | **V.S.** |
| `7r35` | 7 | 34 | `4'0` | **quel** |
| `7r37` | 1 | 1 | `30'` | **questo** |
| `7r37` | 3 | 8 | `40'` | **quel** |
| `7r38` | 3 | 16 | `3'0` | **questo** (resolves Dudout `‹…›` where `3'000` was read as `8000`) |
| `7r38` | 5 | 23 | `4'0` | **quel** |
| `7r39` | 9 | 41 | `4'5` | **V.S.** |
| `7r40` | 8 | 43 | `3'0` | **questo** |
| `7r41` | 8 | 46 | `40'` | **quel** |
| `7r43` | 2 | 6 | `8'7` | **connubio** |
| `7r44` | 3 | 8 | `30'` | **questo** |
| `7v05` | 8 | 41 | `4'0` | **quel** |
| `7v09` | 8 | 41 | `4'5` | **V.S.** |
| `7v10` | 6 | 28 | `40'` | **quel** |
| `7v15` | 10 | 54 | `8'7` | **connubio** |
| `7v17` | 6 | 31 | `40'` | **quel** |
| `7v18` | 8 | 39 | `40'` | **quel** |

*(In addition, `9'7` = che/chi, `4'9` = non, `5'9` = qua, `1'9` = per, `9'9`, `8'9`, etc. account for the remaining dotted tokens; Letter 2 has 90 dotted tokens total in `letter2_transcription.txt`.)*

---

## 2. Opening of Letter 1 (`fol. 6v` ll. 1–2, Checked at 4x Zoom; Remainder on 3x IIIF Strips)

| Line | Tok # | Digit col | Transcribed | Reading | Zoom |
|---|---:|---:|---|---|---|
| `6v01` | 5 | 27 | `2'1` | **Imperatore** (*audienza dall'Imperatore*) | 4x (`c6v_head_L1_2`) |
| `6v01` | 12 | 74 | `1'1` | **N.S.** (*commissione da N.S.*) | 4x (`c6v_head_L1_2`) |
| `6v02` | 9 | 55 | `1'1` | **N.S.** (*iscusando N.S.*) | 4x (`c6v_head_L1_2`) |

Additional `2'1` / `1'1` occurrences transcribed on 3x IIIF strips in Letter 1 (not yet re-checked on 4x crops):
- `2'1`: `6v05` (tok 5, col 30), `6v07` (tok 6, col 31), `6v32` (tok 10, col 63), `6v38` (tok 3, col 16), `6v41` (tok 5, col 20), `6v44` (tok 8, col 46), `7r02` (tok 3, col 15), `7r05` (tok 4, col 19), `7r06` (tok 12, col 53), `7r12` (tok 8, col 56), `7r14` (tok 5, col 24), `7r16` (tok 6, col 32), `7r17` (tok 7, col 40).
- `1'1`: `6v06` (tok 9, col 52), `6v10` (tok 11, col 70), `6v39` (tok 9, col 51), `7r07` (tok 4, col 14), `7r09` (tok 2, col 5), `7r11` (tok 7, col 47), `7r17` (tok 3, col 15), `7r17` (tok 8, col 44).
- `6934` (`quelli`): `6v21` (tok 4, col 21 — transcribed without dot mark on the 3x strip; should be checked at 4x zoom).
