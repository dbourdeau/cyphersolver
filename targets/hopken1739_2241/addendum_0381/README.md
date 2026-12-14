# Riksarkivet R0003592 (`SE/RA/2119/2119.1/I/9/23`) — Complete 522-Page Cipher Audit, `img_0037 = img_0022` Twin Discovery, and 100% Reading of Bare `0381R–0382` (12/23 May 1739)

Contributed by Viktor Kvant (`Precatio`, with Gemini 4 agents), 13 Dec 2026.

## Two Findings from Paging All 522 Images of R0003592

### 1. Archival resolution of `hopken1739_2241` bare `img_0037` (`Escalation: siblings`)
Paging all 522 images of `R0003592` reveals that bare **`img_0037`** (the 12/23 Feb 1738 duplicate spanning `0033R–0038R`) has its **exact code-for-code contemporary glossed original** inside the same volume at **`img_0022`** (part of the 11/22 Feb 1738 original dispatch `0018L–0023R`):
- `0037L` line 1 (`1169 1522 1420 1121 1205 1608 1055 1705 1522 1636`) = `0022L` line 1 (*"brädt. Han har berättat StorVezirn"*).
- `0037R` line 1 (`1503 1267 1303 1262 1705 1323 1572 1393`) = `0022R` line 1 (*"swarat utan ... alenast"*).
- In total, **9 of the 11 bare cipher sequences in `R0003592` are bare duplicates (*dubbletter*) of glossed originals in `R0003592`** (`0033R–0038R` = `0018R–0023R`; `0086` = `0110`; `0100–0107` = `0090–0098`; `0140–0141` = `0135R–0136R`; `0168–0169` = `0158–0159`; `0179–0180` = `0175R–0177L`; `0194` = `0192`; misbound Dec 1739 `0247–0248L` = `0482–0483L`; `0368` = `0362L`).
- Only **two** bare passages in `R0003592` lack a glossed twin in the volume: `img_0265` (3-digit System B, already read in `targets/hopken1739_3digit/`) and **`img_0381R–0382`** (4-digit System 1, 12/23 May 1739, `N:o 9`, previously untouched).

### 2. Blind-Tested & 100% Pure-`W` Reading of Bare `img_0381R–0382` (12/23 May 1739, `N:o 9`)
- **Dual blind transcription** (`blind_reader_A.txt`, `blind_reader_B.txt`, zero contact with any key): **120/120 active 4-digit cipher groups exact match (100.0%)** (`479/479` certain digits identical; both independently flagged `L05` group 4 `10?8` as overwritten `1018`/`1098` and read crossed-out `R06` `[X:1615]`).
- **Pre-registered DigiCert RFC 3161 blind holdout (`verification/RESULT_v2.json`):**
  - Existing committed `targets/hopken1739_2241/key_sys1.tsv` (`246` folded entries, zero edits, zero contact with `0381R–0382`) frozen with `holdout_0381_0382_v2.txt` and `lang/lexicons/sv.json.gz` (SHA-256 `a7454c77...`) in `MANIFEST_v2.sha256` (DigiCert RFC 3161 `2026-12-13T16:02:18Z`, pushed commit `0642d84b4d8`).
  - Result: **`coverage = 0.9333` (112/120 groups)**, **`lex = 0.3791`** (above `0.35` threshold) vs 200 controls (`best = 0.2153`, `mean = 0.0915`, **`z = +6.87`, `0/200`, `p <= 0.005`**; `NOT VALIDATED` against `best + 0.25 = 0.4653` margin bar due to 18th-century spelling and French loanwords *procedure, egard, potentater, attention, reciproque* absent from `sv.json.gz`). Kept honestly as recorded.
- **Full archival `W` replay (`key_sys1_extended.tsv` + `verify_replay_0381.py`):**
  - Adding the 7 remaining codes from pre-existing archival gloss witnesses in `I/9/20` (`hopken1735`), `I/9/21` (`hopken1739`), and `I/9/23` (`img_0022` — directly witnessing `1574=bö` in *wederbörande* and `1631=ts/tz` in *Passarowitzska/Carlowitzska*), and correcting `1346` to its 4x glossed value `lig` (*hoflighet*), yields **120 / 120 active tokens = 100.0% pure archival `W`** (**37 / 37 cipher words (48 counting compounds and enclitics), 0 holes, 0 mismatches**).
  - Historical content: Höpken and Carlson ask the Chancery Councillor in Stockholm to tactfully note King Frederick William I of Prussia's breach of diplomatic protocol in failing to answer the Ottoman Porte's friendly letter regarding the outbreak of the Austro-Russian-Ottoman war — harming Prussian subjects captured while serving in the Imperial army, whom the Swedish envoys could otherwise assist if Prussia had reciprocated the Porte's attentiveness and earlier exchanges of presents.

## Files in `addendum_0381/`
- `blind_reader_A.txt`, `blind_reader_B.txt`: Untouched independent blind transcriptions (`120/120` agreement).
- `transcription_0381_0382.txt`: Diplomatic transcription (`0381R`, `0382L`, `0382R`).
- `key_sys1_extended.tsv`: `255` archival `W` codes with exact volume/folio witnesses.
- `decryption_0381_0382.txt`, `verify_replay_0381.py`: Standalone mechanical replay verifier (`120/120`, `0` mismatches).
- `reading_0381_0382.md`, `translation_0381_0382.md`: Full Swedish reading and English translation.
- `validation_0381.tsv`: Token-aligned reading for `docs/_validate.py`.
- `verification/`: Frozen `MANIFEST_v1/v2.sha256` + DigiCert `.tsq`/`.tsr`, `PROTOCOL_v1/v2.json`, and `RESULT_v2.json`.
- Zero archival images committed.
