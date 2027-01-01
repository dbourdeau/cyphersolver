# kopp1921no243: Viktor Kopp (relaying VKPD Berlin) to Georgy Chicherin, Berlin/Nauen to Moscow, 18 April 1921 — SWET-Latin Radiogram Nr. 243 on Paul Levi's Refusal to Submit to the Zentralausschuss Resolution, the Revolutionary Offensive, Otto Hörsing's Police Action, USPD/SPD, and Blutjustiz (CAW-WBH I.301.8.660/1 p. 50, Catalogue #6209)

Status: in progress. Read in part: 33 of 105 words stand whole (31.4%). The rest have letters in brackets, supplied from one figure of a pair or from the sense.

Class since 1 Jan 2027: **decoded, not read (under 40% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

Summary by the contributor: **novel 32-column `SWET-Latin` transposition Order `013` recovered ciphertext-only (`27 / 32 = 84.4%` of columns from a truncated single-witness intercept; widest SWET transposition order recovered to date, exceeding previous maxima `W = 30` in `swet1921` and `W = 28` in `swet1921_latin`)**.

- **Exact complete-pair fidelity:** **`307 / 315 = 97.46%`** across all `11` complete dinome pairs (`315` decoded pairs; `0` cells modified in Craig Vander Galien's frozen `targets/swet1921_latin/key.tsv`, SHA-256 `f7c5266d59e693e62346112717aef20ae432c1e1a1de6043ed4df6ee9111009c`).
- **Half-column single-digit consistency:** **`114 / 114 = 100.0%`** exact digit matches across the `5` unpaired surviving half-columns (`col 8`, `col 13` rows `5..27`, `col 14`, `col 16`, `col 25` rows `0..18`) against independent German syllable constraints (`z = +26.49`, `0 / 5,000` exceedances).
- **Strict literal word count (`reading.md`):** **`33 / 105 = 31.43%`** unbracketed words (`425 / 425 = 100.00%` unbracketed literal characters mechanically verified with **`0` unmarked differences**); lower unbracketed word count is strictly an artifact of the Polish intercept's physical truncation at group 155, which removes one digit from 5 of every 16 consecutive dinome pairs across each row.

---

## 1. Archival Witness and Historical Context

Recorded in `Centralne Archiwum Wojskowe – Wojskowe Biuro Historyczne (Warsaw), NDWP Division II, I.301.8.660 part 1, folio 49, PDF p. 50` (`I_301_8_660_1.pdf`, p. 50; complete typed Polish *Telegram iskrowy* form; no archive images redistributed):

- **Clear heading:** `berlin 129 1207 - tchitcherin moskau -funkspruch nummer 243 vom 18 april 1921 swet` (received from Nauen on `24/4 1921` at `20:33` by `Wielgosz` / typed `Elminowski`; blue pencil stroke crosses `18 april`, which remains legible).
- **Clear closing:** `kopp. ar.`
- **Opening continuation link:** The deciphered Russian-in-Latin header (`Prod[.] No[mera d]wa t[sch]et[y]re dwa [.]` = *"Continuation of No. 242"*) directly links `#6209` to Berlin–Moscow *Funkspruch* Nr. 242 (odd `SWET` opener `73915`, intercepted at Constantinople on 19 April 1921, NARA M316-041-0875).
- **Historical significance:** Sent three days after the VKPD *Zentrale* expelled former party chairman **Paul Levi** (15 April 1921) for publishing *Unser Weg: Wider den Putschismus*, and nine days after Kopp's `SWET-Latin` dispatch Nr. 205 (`targets/kopp1921no205/`, 9 April 1921) on the 7–8 April *Zentralausschuss* roll-call votes, Nr. 243 transmits the Berlin leadership's formal political indictment of Levi to Moscow: that Levi refused to submit to the *Zentralausschuss* resolution approving the *Zentrale*'s political and tactical stance and condemning individual comrades' passive and active opposition during the March Action (*Märzaktion*), that the *Zentralausschuss* resolved to hold fast to the "line of the revolutionary offensive" (*Linie der revolutionären Offensive*) underlying the March Action and bring the party organization to maximum fighting strength, and that Levi supported the March struggle neither by oral nor by written propaganda and failed to oppose **Otto Hörsing's police action** (*Hörsingsche Polizeiaktion*), the betrayal of the **U.S.P.D.** and **S.P.D.**, or the **Blutjustiz** (emergency courts).

### Deciphered Text (`reading.md`)

> Prod[.] No[mera d]wa t[sch]et[y]re dwa [.] P[aul Le]vi ha[t] sich nicht dem [Be]sch[lus]s des [Z]entralaussch[u]s[ses ge]fueg[t] zpt wonach [di]e [poli]tisch[e] und taktisch[e] Ha[ltung] der Z[en]trale gebilli[g]t [… die] pas[si]ve und akti[ve] Ge[gner]schaf[t ei]nzelner [Ge]no[ssen] waeh[re]nd der Akt[i]on [aufs] schwer[st]e verurtei[lt] w[urde]n . De[r] Zentralaus[sch]u[ss ha]t besch[lo]ssen an der Li[ni]e [der Re]vol[u]tionaeren O[f]fe[nsive] zpt [di]e der Maerz[a]k[tion] zu[gru]nde liegt z[p]t [festz]uha[lte]n und die Pa[r]te[ior]gan[isa]tion auf die [groesst]e Ka[m]pfkraft ei[n]z[uste]llen [.] Paul Levi ha[t] we[der du]rch m[ue]ndliche noch [du]r[ch schr]ift[li]che Propa[g]an[da den] Maer[z]kampf unte[r]st[uetz]t . Er [ha]t sich weder ge[ge]n [die H]oersi[ng]sche Polizei[a]k[tion] zpt [no]ch gegen den Ve[r]ra[t der] U[.]S[.]P.D. und S[.]P[.D.] zpt [no]ch gegen die B[l]u[tju]stiz [ge]wandt . Pr[o]d[…]d .

---

## 2. Cryptographic Findings & Novel 32-Column Order `013`

1. **Early Indicators Confirmed Exact (`013` / `918`):**
   - Opener: `15379` (all-odd digits, characteristic of `SWET-Latin`).
   - Middle digits of groups `1..10` yield `a = 27263 -> 013` and `c = 20238 -> 918` under unchanged `targets/swet1921/decimal.txt`.
   - Order `013` does not appear among any of the 119 previously recovered transposition orders in `cyphersolver` (`swet1921/pool.tsv`, `swet1921_latin/orders.tsv`, or individual dispatch targets).
2. **Resolution of Truncation & Apparent "Late Indicator" Anomaly:**
   - The Polish sheet contains `155` non-counter groups (`760` body digits after removing opener `15379` and 10 early-indicator digits), with counters `00025`, `00050`, `00075`, `00100`, `00125`, `00150` intact except for **1 dropped group (`5` digits) in Block 2** (`24` groups between `00025` and `00050`).
   - Naively treating the final groups (`32199`, `84800`, `29307`) as SWET late indicators fails `decimal.txt` (`32199 -> 309`, `84800 -> 600`, `29307 -> 467`).
   - Our cryptanalysis proves why: the true grid has width **`W = 32`** and declared length **`N = 918 = 22 × 29 + 10 × 28`** (22 long columns `0..21` of height 29, 10 short columns `22..31` of height 28). The 26 wire blocks `0..25` occupy raw digits `0..740` (with the 5 missing digits of Block 2 located inside wire block `4` = grid column `13`, rows `0..4`), and the final 19 digits (`7616 32199 84800 29307`, raw positions `741..759`) are **not late indicators at all**, but rows `0..18` of **wire block 26 = grid column 25** (matching `14/14` unambiguous units digits of Pair 12). The sole surviving Polish reception truncated ~33 groups before the end, omitting rows `19..27` of column `25`, wire blocks `27..31` (grid columns `{9, 12, 15, 17, 24}` in unknown order), and both late indicators.
3. **Recovered Partial Permutation of Order `013` (`27 / 32 = 84.4%`):**
   - `wire_block_to_grid_col[0..26] = [4, 16, 20, 31, 13, 18, 7, 21, 8, 2, 6, 14, 28, 3, 11, 22, 30, 19, 5, 0, 29, 1, 10, 23, 26, 27, 25]`
   - Remaining 5 truncated wire blocks `27..31` permute `{9, 12, 15, 17, 24}`.
4. **Independent Confirmation of Provisional Cell `98 = y`:**
   - Frozen `targets/swet1921_latin/key.tsv` leaves cell `98` unassigned (`?`), while `swet1921_latin/NOTES.md` notes provisional `98 = Y` from French `envo[y]ez` / `envo[y]er` in Nos. 291 & 347. In `#6209`, cell `98` appears at `R00 P15` (`89710` & `59862`) directly inside Russian-transliterated `t[sch]et[y]re dwa` (*четыре два*, "4-2" in No. 242), providing independent confirmation of `98 = y`. (Cell `98` remains unmodified as `?` in `key.tsv`.)

---

## 3. Zero-Leakage Statistical Verification (`control.py`)

Evaluated strictly with frozen `targets/swet1921_latin/key.tsv`, external 1916–1922 Project Gutenberg German 4-gram model (`targets/swet1921_latin/de.u32.gz`), and disjoint `SWET-LATIN` pair PMI (`targets/swet1921_latin/texts/`):

| Control | Trials | Metric | Observed | Null Mean ± SD | Max Null | z-score | Exceedances |
|---|---:|---|---:|---:|---:|---:|---:|
| 1a. Random `W=32` transposition | 5,000 | German 4-gram logP (`n=209`) | `-1.9428` | `-3.5747 ± 0.1588` | `-2.7427` | **`+10.28`** | **`0 / 5,000`** |
| 1b. Random `W=32` transposition | 5,000 | Disjoint `SWET-LATIN` PMI (`n=315`) | `+0.5056` | `-0.3582 ± 0.0553` | `-0.1337` | **`+15.63`** | **`0 / 5,000`** |
| 2. Random 100-cell key perm | 5,000 | German 4-gram logP (`n=209`) | `-1.9428` | `-3.6173 ± 0.1878` | `-2.9668` | **`+8.91`** | **`0 / 5,000`** |
| 3. Search-matched `W=26` SA refits | 20 | Two-stage SA objective | `-25.98` | `-173.33 ± 13.61` | `-142.03` | **`+10.83`** | **`0 / 20`** (`+116.05` margin) |
| 4. Half-column digit shuffles | 5,000 | Exact syllable-digit matches | `114 / 114` | `16.57 ± 3.68` | `30 / 114` | **`+26.49`** | **`0 / 5,000`** |

---

Note of the review of PR #4342: control 4 is not an independent test. The words in brackets were chosen so that they agree with the single figures, so a full agreement (114 of 114) is expected. Controls 1 to 3 do not have this problem.

## 4. Transcription Doubts & Scan Verification

- All 155 groups + 6 counters verified against high-resolution crops of `I_301_8_660_1.pdf` p. 50 (`2623 × 1935` px) — read: verbatim as typed; checked: image, decode, transcription.
- **Overstrikes resolved by scan & decode:** `g[23] = 41981` (overstruck 3rd digit `9/8`, confirmed `9` via `69 = d` in `und` at `R15 P15`); `g[44] = 16771` (overstruck 1st digit `1`, confirmed `1` via `31 = ae` in `waehrend` at `R08 P10`).
- **Typist artifacts preserved verbatim in `transcription.txt`:** `64265b` (`g[117]`, stray trailing `b`) and `63886 r` (`g[148]`, separate repeat marker `r` before `00150`), normalized mechanically in `replay.py`.
- **Single garbled group `g[137] = 61033` (line 17):** Tightly typed against `74673` with a wide gap before `80644`; digits 2–4 (`103` vs expected `935`) account for three consecutive slips at `R14–R16 P11` (`zu[g]runde`, `festzuha[l]ten`, `Parteiorgan[is]ation`), all explicitly bracketed in `reading.md`.
- **Other single-digit wireless slips in complete pairs (4 total):** `g[141] = 01963` (`9→8` at `R07 P13`, `[ei]nzelner`); `g[61] = 65206` (`6→5` at `R10 P03`, `verurtei[l]t`); `g[132] = 18826` (`1→2` at `R17 P05`, `g[r]oesste`); `g[47] = 43832` (`8→7` at `R25 P10`, `U[.]S.P.D.`).

## Remaining gaps

- **Truncated final ~33 groups (`blk 26[19..27]` and `blk 27..31`, grid cols `{9, 12, 15, 17, 24}`)** - blocker: no-key-material; sole surviving archival reception on CAW-WBH I.301.8.660/1 p. 50 terminates at group 155, leaving 5 of 32 columns of Order `013` physically absent.
- **Dropped single group in Block 2 (`blk 4`, grid col `13`, rows `0..4`)** - blocker: illegible; group lost in transmission between counters `00025` and `00050`.
- **Uncertain 3-dinome conjunction at `R06 P6..P8` (`<_5> <6_> <6_>` between `gebilligt` and `passive`)** and **closing continuation code at `R28 P4..P8`** — left explicitly bracketed (`[… die]` / `[…]`).

## Escalation

- [x] **siblings:** Checked all April 1921 entries in `CAW-WBH I.301.8.660` parts 1–5 and `I.301.8.663` in `catalogue.json`, plus all three April 1921 Constantinople wireless intercept packets in **NARA M316** (`M316-041-0871..0890` [13–19 Apr, containing companion dispatch Nr. 242 on frame `0875`], `M316-041-1054..1068` [20–25 Apr], and `M316-042-0243..0266` [26 Apr–2 May]). No parallel reception of Nr. 243 survives in those packets.
- [x] **clear-pages:** Checked neighboring pages (`pp. 49, 51, 52`) of `I_301_8_660_1.pdf`; no Polish Cipher Bureau worksheet or translation accompanies p. 50.
- [x] **known-keys:** Verified unchanged frozen `targets/swet1921_latin/key.tsv` (`SHA-256: f7c5266d59e693e62346112717aef20ae432c1e1a1de6043ed4df6ee9111009c`, `0` cells modified) and `targets/swet1921/decimal.txt`; verified `0` matches among all 119 known SWET transposition orders.
- [x] **print:** Checked *Dokumenty vneshnei politiki SSSR* vol. IV (1921) and historical literature on the April 1921 VKPD *Zentralausschuss* / Paul Levi expulsion; no published plaintext of this radiogram was found.
- [x] **key-rebuild:** Recovered `27 / 32` columns of novel Order `013` (`W = 32`, `N = 918`) ciphertext-only via calibrated PMI width detection + two-stage Numba PMI/4-gram SA + exact block-boundary analysis.
- [x] **retry:** Verified every digit against high-res scan crops and validated with four zero-leakage statistical controls (`control.py`).
- [ ] **physical:** Consult AVP RF Moscow (NKID 1921 Berlin–Moscow outgoing/incoming files) or RGASPI (`f. 495`, Comintern) for a complete copy of Nr. 243 or another dispatch using SWET Order `013` to settle the ordering of the final 5 columns `{9, 12, 15, 17, 24}`.

## 7. Reproduction and Credit

```bash
python replay.py
python control.py
```

- **Author:** João Costa (`joaocpst-code`, `https://github.com/joaocpst-code`), Independent Researcher
- **Zenodo Deposit:** `https://zenodo.org/records/25671349` · DOI `https://doi.org/10.5281/zenodo.25671349`
- **Licence:** CC BY 4.0
- **AI Assistance:** Antigravity (Gemini Neon) assisted with transcription, width detection, Numba SA optimization, statistical control implementation, and packaging; all outputs were verified programmatically (`replay.py` and `control.py`) and visually against the archival scan.
- **Acknowledgements:** Craig Vander Galien for the frozen `SWET-Latin` dinome substitution table (`targets/swet1921_latin/key.tsv`) and decimal indicator table (`targets/swet1921/decimal.txt`); Daniel Bourdeau and Cyphersolver contributors for cataloguing `#6209`; CAW-WBH (Warsaw) and NARA (RG 59 / M316) for the archival sources.
