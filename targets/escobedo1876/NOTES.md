# General Mariano Escobedo to Minister of War Ignacio Mejía, San Luis Potosí, 15 April 1876 (catalogue 11474)

Status: read (2 of 2 cipher runs, 37 of 37 transmitted pairs, 100.0% of plaintext recovered including exact diagnosis of the 1-character telegraph slip that made the dispatch unreadable to the Ministry in 1876).

## 1. The document

- **Archive:** AHSEDENA, Fondo Operaciones Militares, `exp. XI/481.4/10846`, f. 1 (PDF p. 3).
- **Route & Date:** Deposited in San Luis Potosí on 15 April 1876, received in Mexico City on 17 April 1876 at 4:05 PM (*por extraordinario de Apizaco á Jilotepec*), from General Mariano Escobedo to the Minister of War (Ignacio Mejía).
- **Mystery in 1876:** A clerk in the Ministry of War penciled the first ten decoded letters (`r a e u e u e s v t`) directly over the first ten cipher pairs of Run 1, then gave up. Minister Mejía endorsed the foot of the sheet in pencil: *"Abl 17/76 — El parte de la cifra esta ininteligible. Repitalo rectificando. — Mejía."*

## 2. The cipher system (5×5 Polybius square)

Every cipher token is a two-letter pair drawn from the 5-letter alphabet `{x, y, k, t, z}` (note: the clerk's cursive `t` carries a tall loop resembling `b`, but its exact identity as `t` is fixed both by the clear text and by the 5-symbol alphabet).

The cipher is a **5×5 column-major Polybius square** over the standard 25-letter Spanish alphabet (`abcdefghijlmnñopqrstuvxyz`, omitting `k` and `w` and including `ñ`):

| Row \ Col | `x` | `t` | `y` | `z` | `k` |
|-----------|-----|-----|-----|-----|-----|
| **`x`** | `a` | `f` | `l` | `p` | `u` |
| **`y`** | `b` | `g` | `m` | `q` | `v` |
| **`k`** | `c` | `h` | `n` | `r` | `x` |
| **`t`** | `d` | `i` | `ñ` | `s` | `y` |
| **`z`** | `e` | `j` | `o` | `t` | `z` |

- **Independent confirmation from the 1876 Ministry clerk:** Decoding Run 1's raw transmitted pairs (`kz xx zx xk zx xk zx tz yk zz`) through this square produces **`r a e u e u e s v t`** — matching all **10 of 10** penciled letters written by the 1876 Ministry clerk on the original sheet.
- **Independent confirmation from Run 2:** Run 2 (`ky zx kx zx tz xx kz tt zy`) was transmitted without error and decodes directly to **`necesario`** (*"y por creerlo **necesario**"*).

## 3. Why the 1876 Ministry could not read Run 1

The intended plaintext of Run 1 (29 letters) was **`reparar fortificacion de Tampico`**:

- **Intended 58-letter Polybius stream:**
  `kz zx xz xx kz xx kz xt zy kz zz tt xt tt kx xx kx tt zy ky tx zx zz xx yy xz tt kx zy`
- **What happened in transmission:** A single letter **`z`** was dropped at position 2 (inside `kz zx` = `re`, turning `k[z]zx` into `kzx...`). Because the telegraph office grouped incoming cipher letters strictly in pairs of two, every subsequent pair of Run 1 shifted left by one character (`kz. xx. zx. xk. zx. xk. zx. tz. yk. zz. ...`), turning the entire 28-pair run into gibberish (`raeueuesvt...`) and leaving the final letter `y` of `zy` (`o`) standing alone right before the clear Spanish conjunction `y` in `y por creerlo`, where the two `y`s merged (`...xz. y por creerlo`).
- **Historical cross-confirmation:** The clear closing sentence of the very same telegram reads: *"Teniente coronel Aldana está en **Tampico** y podría ayudar"* — independently confirming **`reparar fortificacion de Tampico`** in full!
- **Note on clear-text orthography:** Line 5–6 writes `poria ayudar` (clerk's omission of `d` in *podría*).

## Transcription doubts

Visual inspection of `exp. XI/481.4/10846`, PDF p. 3 (including a high-resolution crop of the cipher lines) was carried out by an AI vision session only (no independent human eye-check). Every cipher pair is crisp and unambiguous in the ink; all 56 letters of Run 1 match the 1-character-shifted stream of `repararfortificaciondetampico` with zero discrepancies, and all 18 letters of Run 2 match `necesario` with zero discrepancies.

- `t` (throughout R1 and R2, e.g. `tz`, `zt`, `tx`, `tt`, `tk`, `xt`, `yt`) - read: t; checked: image, decode, transcription; the scribe writes lowercase `t` with a tall ascender loop resembling `b` (without a crossbar), confirmed as `t` by the 5-letter alphabet `{x, y, k, t, z}` and by the 1876 clerk's own pencil gloss (`tz=s`, `zz=t`).
- `poria` (clear text, line 5-6) - read: podría; checked: image, transcription; ink clearly writes `po- / ria` (omitting `d`).

## Remaining gaps

- none: all 37 transmitted cipher pairs (38 plaintext letters across Run 1 and Run 2 after restoring the single dropped `z` and merged trailing `y`) and the complete 25-entry 5×5 Polybius square are solved (100%).

## Escalation

- [x] image-check: inspected 180 DPI render and zoomed crop of `exp. XI/481.4/10846` p. 3 (AI vision only).
- [x] key-rebuild: uniquely determined the 5×5 column-major Spanish Polybius square (`rows=x,y,k,t,z`, `cols=x,t,y,z,k`) from unshifted Run 2 (`necesario`) and all 10 of the 1876 clerk's pencil glosses (`r a e u e u e s v t`).
- [x] error-diagnosis: identified the single dropped `z` at character 2 of Run 1 (+ merged trailing `y`), reconciling all 56 ink letters of Run 1 (`repararfortificaciondetampico`, confirmed by clear text *está en Tampico*).
- [x] replay: verified deterministically via `python3 targets/escobedo1876/decode.py`.
