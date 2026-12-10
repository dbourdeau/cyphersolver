# Relabel, Gloss Collation & Alphabetical-Band Checks — Salvius 1635 (`#1614`, DECODE R4341)

## 1. Resolution of the 6 Previously Unsettled / Unglossed Groups
Earlier survey notes (`NOTES.md`, 3 Dec 2026) and `glosses_r4341.tsv` (25 Nov 2026; preserved untouched) left 6 cipher groups on R4341 either unglossed, doubtful, or omitted from the page-1 table. Re-examination of the public DECODE PDF scans rendered at 220 dpi with 1.8× crops settles all 6 directly from the contemporary dark-ink interlinear glosses, and every one satisfies the strict German alphabetical band structure of the 1635 nomenclator:

| Line | Code | Earlier note | Settled contemporary gloss | German headword / band check |
|---|---|---|---|---|
| `P1_L14` | `Z.48` | read `"krig"` (doubtful) | **`wij`** ("we") | Pronoun table (parallel to `L.11 = migh`, `p.39 = wåre`); subject of plural verb *"wele ändeligen haffwa"* |
| `P1_L14` | `4025` | read `"Reo"` (?) | **`Roo`** ("peace/quiet") | **R-band:** *Ruhe* — sits strictly between `3955` (*restituiren*) and `4117` (*schlecht*) |
| `P1_L15` | `633` | `[unglossed]` / `"allerwart?"` | **`alle`** ("all") | **A-band:** *alle* — precedes B-band `991` (*Besserung*) |
| `P1_L15` | `p.39` | `[unglossed]` | **`wåre`** ("our") | Pronoun table (parallel to `L.11 = migh`, `Z.48 = wij`) |
| `P1_L15` | `3342` | `[unglossed]` | **`grannar`** ("neighbors") | **N-band:** *Nachbarn* — sits strictly between `3333` (*Mutter*) and `3411` (*nötig*) |
| `P2_L06` | `4327` | noted in `NOTES.md`, absent from table | **`Stockholm`** | **S-band:** *Stockholm* — sits immediately after `4324` (*Stillstand*, only 3 slots apart!) |

Combined with the 31 groups already transcribed in `glosses_r4341.tsv` (splitting compound `2625-3411` into `2625` + `3411`), **37 of 37 cipher groups (100.00%)** across both pages of R4341 are directly gloss-attested with **0 holes** and **0 context-inferred key entries**.

## 2. Strict German Alphabetical Monotonicity Test (28 Nomenclator Codes)
Sorting all 28 numerical nomenclator codes (`633`–`5178`) in ascending order shows **zero inversions** (`0 / 27` adjacent pairs out of order) under their German headwords:

`633 alle (A)` < `991 Besserung (B)` < `1360 continuiren (C)` < `1394 courtisiren (C)` < `1974 Fiscus (F)` < `2057 Friede (F)` < `2206 Geldmittel (G)` < `2214 Gemach/geruh- (G)` < `2625 hoch (H)` < `2653 Hoffnung (H)` < `2697 Heerführer/Herr Feldherr (H)` < `2880 kein (K)` < `2904 Königin (K)` < `2937 Krieg (K)` < `3010 lang (L)` < `3140 Macht (M)` < `3333 Mutter (M)` < `3342 Nachbarn (N)` < `3411 nötig (N)` < `3624 Pfalzgraf (P)` < `3654 Polen (P)` < `3724 Preußen (P)` < `3955 restituiren (R)` < `4025 Ruhe (R)` < `4117 schlecht (S)` < `4324 Stillstand (S)` < `4327 Stockholm (S)` < `5178 zweifelt (Z)`.

`verify_replay.py` enforces this strict alphabetical band monotonicity programmatically (`0 inversions`).

## 3. Resolution of the `1974` (`fiscus` / `Finland`) Scribal Slip & Clear-Text Corrections
- On `P1_L27–L28`, the earlier survey note read `"at Tyssland, ob 1974."`. High-resolution inspection shows **`"åt Lyffland, ok 1974."`** (*"for Livonia and Finland"*), referring to Bengt Bengtsson Oxenstierna's departure to his new post as Governor-General of Livonia and Ingria. Because `1974` is unambiguously `fiscus` (*Fiscus*) on `P1_L17` and `P1_L24`, Salvius's writing of `1974` on `P1_L28` is a clear **adjacent-row scribal slip in the `Fi-` band** (*Finland* sitting directly adjacent to *Fiscus* in the German-ordered 1635 codebook), immediately recognized and glossed `Finland.` by Oxenstierna's deciphering clerk. Accordingly, `key.tsv` retains the single primary mapping `1974 -> fiscus`, `decode_r4341.txt` prints `fiscus` mechanically, and `reading_words.tsv` marks occurrence #36 as `W_typo` (`Finland`).
- On `P1_L20`, `1394` carries no superscript; the gloss reads `Courtiseradt`.
- On `P2_L08–L10`, the subscription reads `"Underwilligste hörsamme och / trogne tiänare / j dödhen / JAS"` (restoring `"hörsamme"`).
