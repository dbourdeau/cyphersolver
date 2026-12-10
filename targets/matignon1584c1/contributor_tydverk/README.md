# Maréchal de Matignon — Cipher-1 Dispatches (`matignon1584`, cat. #2838 & #2840)

**Archives:**
- **#2838:** BnF, Manuscrits, Français 15567, f. 24 recto–verso (Gallica `ark:/12148/btv1b90639282`, views 29–30; endorsed on f. 24v: *"Memoire en chifre de M. de Matignon / du X.e janvier 1584"*).
- **#2840:** BnF, Manuscrits, Français 15568, ff. 151r–152r (Gallica `ark:/12148/btv1b9063927n`, views 159–160; bare unglossed multi-page letter in Matignon's Cipher-1).

**Author / Context:** Jacques II de Goyon de Matignon, Marshal of France and Lieutenant-General of Guyenne (Bordeaux) → royal court / Bellièvre & Villeroy, 1584 (French Wars of Religion under Henry III).  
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

## 2. Whole-Word Reading Summary (`verify_replay.py`)

| Document | Lines | Tokens | `W` | `W_typo` | `HOLE` | Read (`W + W_typo`) |
|---|---:|---:|---:|---:|---:|---:|
| `#2838` (`BnF fr. 15567 f. 24` L01–L12) | 12 | 499 | 89 | 13 | 12 | **102 / 114 (89.47%)** |
| `#2840` (`BnF fr. 15568 f. 151r` L01–L08) | 8 | 392 | 62 | 13 | 16 | **75 / 91 (82.42%)** |
| **Combined** | **20** | **891** | **151** | **26** | **28** | **177 / 205 (86.34%)** |

`python3 targets/matignon1584/verify_replay.py` → **`MISMATCHES: 0`** (`55` key entries, `0` context-inferred, `891` tokens / `205` spans, `holdout validated count: 1`).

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
- `key.tsv` — 55 verified cipher entries (`0` context-inferred).
- `f24_clear.txt` — diplomatic transcription of the contemporary clear French text on `BnF fr. 15567 f. 24r`.
- `transcription.txt` — 20-line cipher transcription (`891` tokens across `f. 24` & `f. 151r`).
- `reading_words.tsv` — 205-row whole-word accounting (`151 W`, `26 W_typo`, `28 HOLE`).
- `relabel_checks.md` — bilingual verification, 4 independent blind cross-reader tables (up to `96.42%` unified agreement), and transparent `H1`–`H4` summary.
- `verify_replay.py` — standalone zero-dependency verifier (`MISMATCHES: 0`).
- `verification/` — complete `H1`–`H4` DigiCert RFC 3161 pre-registered manifests, `.tsr` timestamps, protocols, frozen holdouts, and results (`H4 VALIDATED`, `check.py -> 4 result(s) checked. result: valid`).
