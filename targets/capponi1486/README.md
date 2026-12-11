# Piero Capponi to Lorenzo de' Medici, 22 June 1486 (`capponi1486`, cat. #2554)

**Archive:** Archivio di Stato di Firenze (ASF), Mediceo avanti il Principato (MAP), filza 43, doc. 8 (`pos_030`–`pos_033`, bare unglossed cipher), with contemporary Medici chancery interlinear glosses on sister letters doc. 6 (`pos_024`–`pos_026`, 7 June 1486) and doc. 13 (`pos_048`–`pos_049`, 1486).  
**Author / Recipient:** Piero Capponi (Florentine war commissioner) → Lorenzo de' Medici (*il Magnifico*), during the Barons' War (June 1486).  
**Cipher Type:** 15th-century Florentine homophonic sign substitution cipher with symmetric 2-stroke letter digraphs (`S_TO = m`, `S_OP = h`, `S_GE = g`, `S_ZZ = z`), twin-stroke `u = ll`, and nomenclator signs (`S_DEL = pace`, `S_CIR = papa`, `S_DEG = uirginio`).  
**Contributor:** Viktor Kvant (Tydverk, ORCID `0009-0005-3886-6007`).

---

## 1. Pre-Registered Holdout Validation (`tools/holdout`)

The 30-entry key (`verification/key_v1.tsv`) was extracted **strictly from the contemporary interlinear glosses of sister letters doc 6 and doc 13** (0 context-inferred entries; bare doc 8 was never decoded prior to freeze). Untouched bare page `pos_031` L01–L06 (`411` tokens, blindly transcribed by two isolated readers with `369/420 = 87.86%` exact agreement and `390/420 = 92.86%` after unifying open/closed `e`-crescents) was frozen in `verification/MANIFEST_v1.sha256` (`6fe082e31f342e542a0f298ce1d8a4110df0627ed9be15a1ee081c7648113140`), stamped via DigiCert RFC 3161 (`2026-12-10T13:05:34Z`), committed (`35fa510f75`), and measured against `verification/lexicon_it_v1.txt` (`89,239` 15th-c. folded Italian words):

| Holdout | Passage | Tokens | Coverage | Real `lex` score | Controls best / mean (sd) | Margin | `z` | Controls ≥ real | Verdict |
|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| **H1** (`RESULT_v1.json`) | `pos_031` L01–L06 (bare doc 8) | 411 | 0.9927 | **0.6505** | 0.2720 / 0.1090 (0.0511) | **+0.3785** | **10.60** | **0 / 200** (`p = 0.005`) | **`VALIDATED`** |

`python3 tools/holdout/check.py capponi1486` → **`1 result(s) checked. result: valid`**.

---

## 2. Whole-Word Reading Summary (`verify_replay.py`)

Using the 34-entry strictly period-witnessed `key.tsv` (`0 context-inferred entries`: 32 gloss-attested entries from `doc 6` & `doc 13`, plus `S_TRI = e` and `q_n = n` directly witnessed on **Gabbrielli key 21**, ASF Dieci di Balìa vol. 1, Ilardi reel 58 frame `58-25`, Yale Dataverse `doi:10.60600/YU/XKVOWE`, CC0 — originally identified by Malcolm McBratney), we read two continuous bare `doc 8` passages (`13` lines, `892` tokens):

| Passage | Lines | Tokens | Strict `W` | `W_typo` | `HOLE` | Strict `W` Share |
|---|---:|---:|---:|---:|---:|---:|
| `pos_031` (p. 2 top: H1 L01–L06 + L07–L08) | 8 | 544 | **100** | 7 | 12 | **100 / 119 (84.0%)** |
| `pos_030` (p. 1 middle: L04–L08) | 5 | 348 | **48** | 1 | 11 | **48 / 60 (80.0%)** |
| **Combined** | **13** | **892** | **148** | **8** | **23** | **148 / 179 (82.7%)** |

`python3 targets/capponi1486/verify_replay.py` → **`MISMATCHES: 0`** (34 strictly period-witnessed key entries, 0 context-inferred; 31 aligned gloss segments in `gloss_evidence.tsv` + 892 tokens across 179 spans in `reading_words.tsv`).

---

## 3. Historical Reading & Translation (Bare Doc 8, 22 June 1486)

### Passage A — `pos_030` L04–L08 (Peace Negotiations, Famine, and Plea for Funds)
> **Italian:** `[...] questo o la pace non riesca [...] molte dificulta perche uoi non ci mandate danari [...] qua per el populo il uino [...] con dificulta ma ui pane ci e una carestia mirabile altrimenti [...] papa [...] perche questi [...] papa [...] pero [...] se uoi amate questa impresa per uostra fede fata [...] di danari [...] per uia`
>
> **English:** *"...[lest] this or the peace fail [...] many difficulties, because you do not send us money [...] here for the people; the wine [...] with difficulty, and of bread there is an extraordinary dearth; otherwise [...] the Pope [...] because these [...] the Pope [...] therefore [...] if you love this enterprise, by your faith make [provision] of money [...] by way [of]..."*

### Passage B — `pos_031` L01–L08 (Barons' War Order of Battle & Strategic Warning)
> **Italian:** `[...] apoi non l'ho mandata ma facte questo contanti fa pace lui [...] menare [...] seco Virginio et Virginio ei uorete [...] cinquesento prouigeonati [...] da Milano [...] duca; lui [...] uorete mandare Virginio con quindeci squadre margio che [...] per non diminuire lo [...], uorete uoi lacesi uenire a Pitigliano e quaranta huomini darme ui restono di Piombino et Marcianesche [...] le genti di Faenza [...] la squadra d'Anibale et la squadra di Giouanfrancesco dalla Mirandola. Di questo io lo [...] che a ogni modo uoi [...] per che crediate se noi non facamo molto grossi quasi a dire [...] et ogni sareate uscire di questa spesa et pericolo; pure uoi entendete piu di me, pigli[ate...]`
>
> **English:** *"...afterwards I have not sent it, but having done this with cash he makes peace [...] to bring with him Virginio [Orsini], and Virginio he [...] you will want [...] five hundred paid infantry [...] from Milan [...] Duke; you will want to send Virginio with fifteen squadrons [...] so as not to diminish the [army], you will want to have [them] come to Pitigliano [Niccolò Orsini], and forty men-at-arms remain to you from Piombino [Jacopo IV Appiani] and the Marcianesche [Ranuccio da Marciano's troops], [and] the men of Faenza, [and] the squadron of Annibale [Bentivoglio], and the squadron of Giovanfrancesco dalla Mirandola. Of this I [...] that by all means you [...] so that you may believe: if we do not make [ourselves] very strong, almost to say [...] you would be [able] to get out of this expense and danger; yet you understand better than I, take [the decision...]"*

---

## 4. Files
- `key.tsv` — 32 purely gloss-attested cipher mappings (`0` context-inferred entries).
- `gloss_evidence.tsv` — 31 aligned gloss segments from `doc 6` & `doc 13`.
- `transcription.txt` — 13-line eye-verified cipher transcription (`892` tokens).
- `reading_words.tsv` — 179-row whole-word accounting (`W` / `W_typo` / `HOLE`).
- `relabel_checks.md` — blind cross-reader stats (`390/420 = 92.86%` on `pos_031`, `429/500 = 85.80%` on `pos_030`) and structural key analysis.
- `verify_replay.py` — standalone zero-dependency verifier (`MISMATCHES: 0`).
- `verification/` — DigiCert RFC 3161 frozen pre-registered holdout `H1` (`MANIFEST_v1.sha256`, `.tsr`, `PROTOCOL_v1.json`, `key_v1.tsv`, `holdout_v1.txt`, `lexicon_it_v1.txt`, `RESULT_v1.json`).
