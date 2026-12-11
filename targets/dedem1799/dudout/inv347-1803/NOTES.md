# dedem1799 / inv. 347: the same Constantinople code still in use in 1803 (Brice Dudout, 9 Dec 2026)

Status: **already solved in archive**. Every 1803 dispatch tested here has its contemporary Foreign Ministry decipherment in the same file. What is new is the cipher itself (lead 7051, issue #1519): Van Dedem's Croiset-style marked code of 1798-1800 (`key_constantinople_1799.tsv`) was still in use at Constantinople in July 1803, with additions. A 1803 extension of the table (`key/TABLE-V2-1803.tsv`) was rebuilt from two cipher/clear pairs. It passed a pre-registered blind test on a third dispatch.

Work by AI agents (Claude Opus) run by Brice Dudout, 9 Dec 2026. Text only: no image, crop or derivative. The Nationaal Archief scans carry no stated licence and are treated as private; shelfmarks and scan numbers are enough to find every leaf. Working files are in French, as frozen; hashes and RFC 3161 DigiCert tokens are in `validation/`.

## 1. Source
NL-HaNA **2.01.08** (*Ministerie van Buitenlandse Zaken, 1796-1810*), **inv. 347**: Van Dedem van de Gelder, Batavian ambassador at Constantinople, to the Secretary of State M. van der Goes, 1802-1807 (653 scans). The file is photographed in a pile, newest first. Each cipher dispatch has its Ministry decipherment ("N° xx Constantinopolen …", docket "Ent. … 1803") on a leaf lying under it.

| No. | Date (Belgrade near Constantinople) | Cipher (scans) | Contemporary decipherment (scans) | Used here |
|---|---|---|---|---|
| 26 | 9 July 1803 | 0050 R, 0051 L, end on 0053 R | 0051 R, 0052 L+R | training: 353 groups (0050-0051) |
| 29 (Duplicaat) | 14 July 1803 | 0042 R, 0043 L (427 groups) | 0043 R, continued on 0044 | **blind test** |
| 30 | 19 July 1803 | 0036 R, 0037 L (172 groups) | 0037 R | training (after a failed first test, §3) |
| 31 | 25 July 1803 | 0033 R, 0034 | 0031-0032 | not used |
| 2 secret (+ Duplicaat) | 12/14 Mar. 1803 | 0094 R, 0095 L; 0130 | 0093-0095 | not used |
| 14 (+ Duplicaat) | 25 Mar. 1803 | 0117-0124; 0096, 0101-0108 | 0096-0116 | not used |
| 40 | 25 Nov. 1802 | 0193, 0194 L | 0192-0194 | not used |

No cipher was found in 1804-1807 (scans 0214-0653). The "Copie" enclosures of No. 14 addressed to Paris (scans 0107-0108, 0123-0124) use 4-digit groups (up to about 2045), so they are another code. **No 1802-1803 dispatch in this code lacks its contemporary decipherment** (visual sweep of all 653 scans). Scan 0053 R, the last cipher page before a signature, is the end of No. 26: it opens `738" 800"` = *den Engelschen*, which follows on from the last word of 0051 L (*tusschen*).

## 2. Transcriptions
- `transcriptions/CHIFFRE-N30.txt`, `CHIFFRE-N29.txt`: blind (fresh agent, no table, no clear). For No. 29, the right half of scan 0043 (the decipherment) was never opened.
- `transcriptions/CHIFFRE-N26.txt`: not blind (training), no table consulted.
- The same mark notation is used as in `R1895_transcription.txt`: `~`, `+` (written as `x` in the key), `=`, `"`, unmarked, and `|` for the long dash.
- Doubts are listed group by group in the `NOTES-CHIFFRE-*.md` files.
- `contemporary/CLAIR-N26.txt`, `CLAIR-N29.txt`, `CLAIR-N30.txt`: diplomatic transcriptions of the Ministry decipherments. `CLAIR-N29.txt` covers scan 0043 R only, 26 lines ending mid-sentence. Its continuation is on scan 0044, which was not fetched in high resolution.

## 3. Tests (single runs, frozen and timestamped)
1. **PREREG-347** (`validation/PREREG-347.md`): the unchanged 1799 key (HIGH+PROB) was applied to No. 30. Result: coverage 0.587, 23 runs, S = **0.696**, control max 0.207, **FAIL** against the bar (S ≥ 0.85 and ≥ controls + 0.30).
   - A post hoc reading (`POSTHOC-347.txt`) recovered 16 of the 23 runs, including a run of 60 letters.
   - The 7 misses come from two sources: long word codes spelled differently by the 1803 copyist (`52`, `920"`), and a few codes that do not fit (`387~`, `412`).
2. **Key v2** (`key/`): No. 30 and the first 353 groups of No. 26 were aligned to their decipherments, with a DP draft (`aligne.py`, `ALIGN-*.tsv`) followed by a reading by hand.
   - This gave 42 + 96 values (`APPRENTISSAGE-N30.tsv`, `APPRENTISSAGE-N26.tsv`; HIGH/PROB, each with its context). They fill gaps in the series and confirm 6 PROB values of 1799.
   - The long word codes take their 1803 forms (`52` = *de Ottomanische Porte*, `920"` = *het Ottomanisch ministerie*, `580"` = *Ottomanisch ryk*).
   - `387~` and `412` were dropped.
   - New values fall in their mark's alphabetical range (`=` A-E, `~` C/D-N, `x` L-Z, `"` S-Z plus titles). This independently supports the identity of the code.
   - Erratum: PREREG-347b says "44 values" for No. 30; the frozen file holds 42.
3. **PREREG-347b** (`validation/PREREG-347b.md`, frozen 08:59:15 GMT): key v2, applied to the blind No. 29.
   - New comparison rule, fixed before the run, for the copyist's spelling: j/y→i, v→u, z→s, ph→f, ck→k, c→s/k, dt→t, doubled letters single.
   - The framing rule strips `<begin>`/`<end>` controls and their nulls.
   - **Amendment A1** (`PREREG-347b-A1.md`, 09:01:33 GMT, before the run): the decipherment available in high resolution ends mid-sentence. The cipher was therefore cut mechanically at k = ⌊0.9 × 863 / 3.156⌋ = 246 groups. The figure 3.156 is the letters-per-group ratio of No. 30. No table or alignment was used for the cut.
   - Result (`RESULTAT-347b.txt`, 09:02:03 GMT): 246 groups, coverage 0.626, 35 runs, S = **0.886**, controls (200 permutations) max 0.318, mean 0.109. **PASS** (bar: 0.85 and controls + 0.30).
   - Post hoc (`POSTHOC-347b.txt`): 31/35 runs are found, e.g. *engelschen voor hebbende op nieuws Egypte*, *de Porte ten gevolge van het door hun met*, *[s]maakelyk te maaken, en alzo*, *den Engelschen zich altoos van dat ge[west]*, *de Porte daaromtrent te*, *twee en twintig dagen*, *conferentie met*.
   - The 4 misses are short runs around codes still uncertain or unvalued (e.g. `781"` *Zijn Hoogheid* where the decipherment has *door derzelver*; `6~`).

## 4. Open
- The end of No. 26 (scan 0053 R) and Nos. 2, 14, 31 and 40 are untested; they all have their decipherments.
- Remaining doubtful marks and digits (No. 26: `183"`, `464~/467~`, `356~/386~`, `232x`, `620x/=`, `425"`, `62"`, `270"/~`; No. 29: `836=` vs `8 | 36=`, `808x/=`) are kept as first read (rule fixed before the run).
- 1803 `<begin>`: none of the 1799 begin controls appears among the first groups of Nos. 26 and 29 (`880x 888x 961x 40" 334x 301x`; `122x 880x 448x 334x`). The 1803 begin control is unknown.

## Files
Working paths in the frozen hash lists are relative to the working folder. They map to this folder as follows: `chiffre/` → `transcriptions/`, `clair/` → `contemporary/`, `table/v2/` → `key/`, `validation/` → `validation/`. Files are byte-identical; check with `shasum -a 256 -c` after remapping.
