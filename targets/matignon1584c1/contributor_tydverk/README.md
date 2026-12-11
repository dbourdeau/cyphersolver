# Maréchal de Matignon — Cipher-1 Dispatches (`matignon1584`, cat. #2838 & #2840)

**Archives:**
- **#2838:** BnF, Manuscrits, Français 15567, f. 24 recto–verso (Gallica `ark:/12148/btv1b90639282`, views 29–30; endorsed on f. 24v: *"Memoire en chifre de M. de Matignon / du X.e janvier 1584"*).
- **#2840:** BnF, Manuscrits, Français 15568, ff. 151r–152r (Gallica `ark:/12148/btv1b9063927n`, views 159–160; bare unglossed multi-page letter in Matignon's Cipher-1).

**Author / Context:** Jacques II de Goyon de Matignon, Marshal of France and Lieutenant-General of Guyenne (Bordeaux) → royal court, 1584 (French Wars of Religion under Henry III). *(Addressee correction from Round 34 review: the f. 24 clear text names "M.r de Bellieure et moy" in the third person, so the addressee is not Bellièvre; the facing address leaf points to Villeroy, attribution uncertain.)*  
**Cipher Type:** 16th-century French homophonic sign substitution cipher with vertical-slash word dividers (`SEP`) and nomenclator signs (`OVB = le roy`, `Q9/QC = que`), matching S. Tomokiyo's published reconstruction of *Matignon's Cipher-1* (`cryptiana.web.fc2.com/code/henryiii.htm`).  
**Contributor:** Viktor Kvant (Tydverk, ORCID `0009-0005-3886-6007`).

---

## 1. Pre-Registered Holdout Validation (`tools/holdout`, DigiCert RFC 3161)

Four sequential pre-registered DigiCert RFC 3161 holdouts were run across untouched pages of `#2840` (`BnF fr. 15568 ff. 151r–151v`), with all prior results kept intact in `verification/` (`python3 tools/holdout/check.py matignon1584` → **`4 result(s) checked. result: valid`**):

| Run | Untouched Passage (`#2840`) | Tokens | Coverage | Real `lex` | Best / Mean (sd) ctrl | Margin | `z` | Ctrl ≥ real | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| H1 (`RESULT_v1.json`) | `f. 151r` L01–L08 (`key_v1`) | 400 | 0.9975 | 0.5360 | 0.3551 / 0.1545 (0.0644) | +0.1809 | 5.92 | 0 / 200 | `NOT VALIDATED` |
| H2 (`RESULT_v2.json`) | `f. 151r` bot L01–L08 (`key_v2`) | 334 | 0.9641 | 0.3619 | 0.2449 / 0.1251 (0.0485) | +0.1170 | 4.88 | 0 / 200 | `NOT VALIDATED` |
| H3 (`RESULT_v3.json`) | `f. 151v` top L01–L06 (`key_v2`) | 251 | 0.9801 | 0.5813 | 0.3415 / 0.1663 (0.0567) | +0.2398 | 7.31 | 0 / 200 | `NOT VALIDATED` |
| **H4 (`RESULT_v4.json`)** | **`f. 151v` mid L01–L15 (`key_v2`)** | **612** | **0.9771** | **0.5151** | **0.2432 / 0.1153 (0.0442)** | **+0.2719** | **9.04** | **0 / 200** | **`VALIDATED`** |

`MANIFEST_v4.sha256` (`a923a448aa14200d6ed8345f165f5e166090eac9dd6d9be451a879c9eb143fc2`), DigiCert RFC 3161 stamped `2026-12-10T14:00:06Z` (`MANIFEST_v4.sha256.tsr`); `key_v2.tsv` (`1446c999...`) and `lexicon_fr_v1.txt` (`a1648d09...`) unchanged across H2–H4.

---

## 2. Whole-Word Reading Summary (`verify_replay.py`, updated 11 Dec 2026)

Following the Round 34 review on PR #1720:
- **Two 4-shaped signs split from Tomokiyo's chart & 400 DPI scans:** Crossed `4` (`C4`, Jupiter sign, Tomokiyo col. `a` row 1) = `a`, while plain uncrossed `4` (`P4`, Tomokiyo col. `g` row 1) = `g`. This resolves all four `a`-for-`g` emendations on f. 24 (`ung`, `gens` ×2, `regiment`) and `besoing` on f. 151r. *(Frozen `verification/key_v2.tsv` is untouched.)*
- **Word-by-word f. 24 alignment (`f24_word_alignment.tsv`):** All 114 cipher spans aligned row-by-row against the contemporary clear decipherment (`f24_clear.txt`): **93 / 114 (`81.6%`)** strict `W` key replay + **13** clear-witnessed spans = **106 / 114 (`93.0%`)** read (`8` unwitnessed holes, including 5 framing marks and the blank box `[___]` on L08).
- **Complete `f. 151v` (30 lines) and `f. 152r` (7 lines) readings + English translations** added (`transcription_f151v.txt`, `reading_f151v_words.tsv`, `reading_f151v.txt`, `translation_f151v_en.txt`; `transcription_f152r.txt`, `reading_f152r_words.tsv`, `reading_f152r.txt`, `translation_f152r_en.txt`), plus a sign-by-sign comparison against Brice Dudout's `key.tsv` and Tomokiyo's chart (`key_comparison.tsv`).

| Document | Lines | Tokens | Strict `W` (chart key) | `W_typo` | `HOLE` | Notes |
|---|---:|---:|---:|---:|---:|---|
| `#2838` (`BnF fr. 15567 f. 24` L01–L12) | 12 | 499 | **93 / 114 (81.6%)** | 9 | 12 | **106 / 114 (93.0%)** aligned with period clear text (`f24_word_alignment.tsv`) |
| `#2840` (`BnF fr. 15568 f. 151r` L01–L08) | 8 | 392 | **62 / 91 (68.1%)** | 13 | 16 | `W + W_typo = 75/91 (82.4%)` |
| `#2840` (`BnF fr. 15568 f. 151v` V01–V30) | 30 | 1,212 | **170 / 270 (63.0%)** | 47 | 53 | Built from H3/H4 blind runs + 400 DPI scans; ~18 `W_typo` are `f.151-152` plain-`6=m` / `g3=z` |
| `#2840` (`BnF fr. 15568 f. 152r` L01–L07) | 7 | 267 | **45 / 65 (69.2%)** | 6 | 14 | 400 DPI scan (`50/65 = 76.9%` with plain-`6=m` & `g3=z`, visible side by side in `empeschement` L07) |

`python3 targets/matignon1584c1/contributor_tydverk/verify_replay.py` → **`MISMATCHES: 0`** (`56` key entries, `0` context-inferred, `holdout validated count: 1`).

---

## 3. Historical Readings & Translations

### A. `#2838` — `BnF fr. 15567 f. 24` (10 January 1584: The Château du Hâ Plot & Régiment d'Oraizon)
*(Aligned with the contemporary 10-line clear French decipherment immediately below the cipher block on f. 24r, `f24_clear.txt`.)*

> **French:** *"[...] Il court ici ung bruit dont beaucoup de gens de bien se sont scandalisez qui est que l'on ueult faire bailer le regiment d'Oraizon à la Marque; les ocasions qu'on m'en ont dict sont qu'il est preuenu de faire uoleries et d'auoir uoulu faire surprendre le chasteau du Ha; ie [...] ai bien uoulu auertir ueu qu'il importe au seruice du Roy [...] fault employer dans ces prouinces que gens qui aient bon [...] acoustumee [...] pasant ceste uille a semé beaucoup de meschans bruictz contre l'honneur du Roy que l'on l'a raporté à [M. de] Belieure et moy; si i'en eusse esté euerti premier [...] ie le eusse fait areste[r]."*
>
> **English:** *"A rumour is circulating here by which many honest men have been scandalised: namely, that there is a plan to grant the Régiment d'Oraizon to La Marque. The reasons reported to me are that he stands accused of committing robberies and of having sought to seize the Château du Hâ [in Bordeaux] by surprise. I have gladly wished to warn [you], seeing that it concerns the King's service [and that] one must employ in these provinces only men who have a good [reputation...] passing through this city he has spread many wicked rumours against the King's honour, which have been reported to M. de Bellièvre and myself; had I been informed first, I would have had him arrested."*

### B. `#2840` — `BnF fr. 15568 f. 151r–151v` (1584: Garrison Seizures, Puymirol & League Activity in Guyenne)
> **French (`f. 151r` L01–L08):** *"[...] il est besoing [qu'il] plaise au Roy le considere[r] [...] que l'on faict à la reyne [...] et autres [...] tiennent le chasteau [...] y ou tient des [...] et au pres lieu [...] fort de [...] le tendent [...] et à leur ligue que prendre pied en ceste prouince de sorte [...] ay de certain [...] si l'on continue à les prendre en payement et [...] le Roy ne se resoult d'auoir promptement il n'y aura [...] où ilz ne surprennent des places, car ilz ne taschent..."*
>
> **English (`f. 151r` L01–L08):** *"...it is necessary [that it] please the King to consider [...] what is being done to the Queen [...] and others [...] hold the castle [...] where [they] hold [...] and near the place [...] fort of [...] and for their League to gain a foothold in this province, so that [...] I know for certain [...] if one continues to accept them in payment and [...] the King does not resolve to obtain [funds/forces] promptly, there will be no [place] where they do not seize strongholds by surprise, for they strive..."*

Additional untouched passages verified in `H3` (`f. 151v` L01–L06) and `H4` (`f. 151v` mid L01–L15) report on *"la rediction d'icelles sur l'instance [que M.] de Belieure feict au Roy"* (*"the surrender of those [places] at the instance M. de Bellièvre made to the King"*), *"la guarnison de Puymirol"* (the Huguenot garrison of Puymirol in Agenais), *"dont le Roy uouloict [que] iustice fust faicte"* (*"of which the King wished justice to be done"*), and *"ce prince a tousiours ... si l'on entreprent chose [qui] lui desplaise, toutesfoys ... il seroict mal suyuy"* (*"this prince has always ... if one undertakes anything displeasing to him, nevertheless ... he would be poorly followed"*).

---

## 4. Files
- `key.tsv` — 56 verified `chart_bilingual` cipher entries (`0` context-inferred; `C4=a`, `P4=g`, `R2=r`).
- `key_comparison.tsv` — sign-by-sign comparison of Tomokiyo's chart, Brice Dudout's `targets/matignon1584c1/key.tsv`, and `contributor_tydverk/key.tsv` / `verification/key_v2.tsv`.
- `f24_clear.txt` — diplomatic transcription of the contemporary clear French text on `BnF fr. 15567 f. 24r`.
- `f24_word_alignment.tsv` & `reading_f24_aligned.txt` — 114-row word-by-word alignment of f. 24 cipher words against `f24_clear.txt` (**106/114 = 93.0%** read).
- `transcription.txt` & `reading_words.tsv` — 20-line cipher transcription (`891` tokens) and 205-row whole-word accounting across `f. 24` & `f. 151r`.
- `transcription_f151v.txt`, `decryption_f151v.txt`, `reading_f151v_words.tsv`, `reading_f151v.txt`, `translation_f151v_en.txt` — full 30-line `f. 151v` transcription, literal replay, word table, marked reading, and English translation.
- `transcription_f152r.txt`, `decryption_f152r.txt`, `reading_f152r_words.tsv`, `reading_f152r.txt`, `translation_f152r_en.txt` — full 7-line `f. 152r` transcription, literal replay, word table, marked reading, and English translation.
- `relabel_checks.md` — bilingual verification, `C4`/`P4` and `6`/`6^` paleographic checks, 4 independent blind cross-reader tables, and transparent `H1`–`H4` summary.
- `verify_replay.py` — standalone zero-dependency verifier across all four leaves + f. 24 alignment (`MISMATCHES: 0`).
- `../verification/` — complete `H1`–`H4` DigiCert RFC 3161 pre-registered manifests, `.tsr` timestamps, protocols, frozen holdouts, and results (`H4 VALIDATED`, `check.py -> 4 result(s) checked. result: valid`).
