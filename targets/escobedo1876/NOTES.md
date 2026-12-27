# General Mariano Escobedo to Minister of War Ignacio Mejía, San Luis Potosí, 15 April 1876 (catalogue 11474)

Status: read (5 cipher words in all: 3 read directly from the transmitted stream and 2 — *reparar* and *Tampico* — containing a letter restored from the 1-character telegraph slip; `floor_used: true`, `cipher_words: 5`, `holes: 2`).

## 1. The document

- **Archive:** AHSEDENA, Fondo Operaciones Militares, `exp. XI/481.4/10846`, f. 1 (PDF p. 3).
- **Route & Date:** Deposited in San Luis Potosí on 15 April 1876, received in Mexico City on 17 April 1876 at 4:05 PM (*por extraordinario de Apizaco á Jilotepec*), from General Mariano Escobedo to the Minister of War (Ignacio Mejía).
- **Mystery in 1876:** A clerk in the Ministry of War penciled nine decoded letters (`r a e u e u e s`, no letter over `yk`, then `t`) directly over pairs 1–8 and 10 of Run 1, then gave up. Minister Mejía endorsed the foot of the sheet in pencil: *"Abl 17/76 — El parte de la cifra esta ininteligible. Repitalo rectificando. — Mejía."*

## 2. Prior publication of the key and the 5×5 Polybius layout

The substitution table was previously published by **Roberto Narváez**, "Algunos ejemplos de criptografía militar mexicana (1860-1879)", *Historia Mexicana* 65:2 (2015), pp. 866–869 (https://www.scielo.org.mx/pdf/hm/v65n2/2448-6531-hm-65-02-00841.pdf), which solves another Escobedo telegram of 17 March 1876 in the same table. Our new contribution here is:

1. Identifying the underlying **5×5 column-major Polybius square** structure over the 25-letter Spanish alphabet (`abcdefghijlmnñopqrstuvxyz`, omitting `k` and `w`, including `ñ`) using the five coordinate letters `{x, y, k, b, z}` (where the looped letter is `b`, matching both the ink of exp. 10846 p. 3 and the facsimile in Narváez 2015);
2. Diagnosing the **lost `z`** (and merged trailing `y`) that shifted Run 1 and made the dispatch unreadable to the Ministry in 1876; and
3. Producing the full reading of this 15 April 1876 telegram (5 cipher words: *reparar*, *fortificación*, *de*, *Tampico*, *necesario*).

| Row \ Col | `x` | `b` | `y` | `z` | `k` |
|-----------|-----|-----|-----|-----|-----|
| **`x`** | `a` | `f` | `l` | `p` | `u` |
| **`y`** | `b` | `g` | `m` | `q` | `v` |
| **`k`** | `c` | `h` | `n` | `r` | `x` |
| **`b`** | `d` | `i` | `ñ` | `s` | `y` |
| **`z`** | `e` | `j` | `o` | `t` | `z` |

- **Confirmation from the 1876 Ministry clerk (9 of 9 pencil glosses):** Decoding Run 1's raw transmitted pairs 1–8 (`kz xx zx xk zx xk zx bz`) and pair 10 (`zz`) through this square produces **`r a e u e u e s`** and **`t`** — matching all **9 of 9** penciled letters written by the 1876 Ministry clerk on the original sheet (there is no pencil letter over pair 9 `yk`, so `yk = v` rests on the 5×5 square and Narváez 2015, not on a gloss).
- **Confirmation from Run 2:** Run 2 (`ky zx kx zx bz xx kz bb zy`) was transmitted without error and decodes directly to **`necesario`** (*"y por creerlo **necesario**"*).

## 3. Why the 1876 Ministry could not read Run 1

The intended plaintext of Run 1 (29 letters, 4 words) was **`reparar fortificacion de Tampico`**:

- **Intended 58-letter Polybius stream:**
  `kz zx xz xx kz xx kz xb zy kz zz bb xb bb kx xx kx bb zy ky bx zx zz xx yy xz bb kx zy`
- **What happened in transmission:** A single letter **`z`** was dropped at position 2 (inside `kz zx` = `re`, turning `k[z]zx` into `kzx...`). Because the telegraph office grouped incoming cipher letters strictly in pairs of two, every subsequent pair of Run 1 shifted left by one character (`kz. xx. zx. xk. zx. xk. zx. bz. yk. zz. ...`), turning the entire 28-pair run into gibberish (`raeueuesvt...`) and leaving the final letter `y` of `zy` (`o`) standing alone right before the clear Spanish conjunction `y` in `y por creerlo`, where the two `y`s merged (`...xz. y por creerlo`).
- **Word count:** 5 words in total are in cipher (*reparar*, *fortificación*, *de*, *Tampico*, *necesario*); two of them (*reparar* and *Tampico*) each contain one restored letter (`z` in *reparar*, trailing `y` in *Tampico*), recorded as `cipher_words: 5`, `holes: 2`, `floor_used: true`.
- **Historical cross-confirmation:** The clear closing sentence of the very same telegram reads: *"Teniente coronel Aldana está en **Tampico** y podría ayudar"* — independently confirming **`reparar fortificacion de Tampico`**.
- **Note on clear-text orthography:** Line 5–6 writes `poria ayudar` (clerk's omission of `d` in *podría*).

## Transcription doubts

Visual inspection of `exp. XI/481.4/10846`, PDF p. 3 (including a high-resolution crop of the cipher lines) was carried out by an AI vision session only (no independent human palaeographer checked the original sheet beyond the maintainer review of the looped `b` and the nine pencil letters).

- `b` (throughout R1 and R2, e.g. `bz`, `zb`, `bx`, `bb`, `bk`, `xb`, `yb`) - read: b; checked: image, decode, transcription; the sheet writes a looped lowercase `b`, matching the facsimile in Narváez (2015, pp. 866–869) (earlier draft misread this letter as `t`, corrected to `b` across all files).
- `yk` (Run 1, pair 9) - read: yk; checked: image, decode, transcription; there is no pencil letter over `yk` on the sheet (the clerk wrote nine pencil letters: `r a e u e u e s`, then `t` over `zz`).
- `poria` (clear text, line 5–6) - read: podría; checked: image, transcription (decode does not apply, the word stands in clear); ink clearly writes `po- / ria` (omitting `d`).

## Remaining gaps

- `reparar` (Run 1, word 1) and `Tampico` (Run 1, word 4) - blocker: illegible; each word contains one letter lost in 1876 telegraph transmission (dropped `z` at character 2 of Run 1 and trailing `y` absorbed into clear `y`); 3 of 5 cipher words decode without restoration and all 5 read cleanly after restoring the single dropped `z` and merged `y`.

## Escalation

- [x] siblings: Narváez (2015, pp. 866–869) solves Escobedo's 17 March 1876 telegram in the same table.
- [x] clear-pages: clear opening and closing sentences on the same leaf (*está en Tampico y podría ayudar*) confirm the decoded place name.
- [x] known-keys: matched to Narváez (2015) and verified against the 5×5 column-major Spanish Polybius square (`rows=x,y,k,b,z`, `cols=x,b,y,z,k`) and all 9 of 9 Ministry clerk pencil glosses (`r a e u e u e s`, then `t`).
- [x] print: Roberto Narváez, *Historia Mexicana* 65:2 (2015), pp. 866–869.
- [x] key-rebuild: independently reconstructed the 5×5 column-major square and diagnosed the 1-character telegraph drop of `z` (+ merged trailing `y`).
- [x] retry: deterministic replay verified via `python3 targets/escobedo1876/decode.py`.
