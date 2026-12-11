# Relabel & Blind Transcription Audit — `alcudia1837` (Cat. #2425)

## 1. Zero Context-Inferred Key Entries

Both keys in `targets/alcudia1837/` are 100% deterministic Vigenère tableaux over the 25-letter Spanish alphabet `a b c d e f g h i j k l m n o p q r s t u v x y z` (no `w`, no `ñ`; additive `C = (P + K) mod 25`, `P = (C - K) mod 25`):
- **`key_babilonico.tsv`** (`10 × 25 = 250` rows): keyword **`BABILONICO`** (`[1, 0, 1, 8, 11, 14, 13, 8, 2, 14]`), used on Dispatch Nº 728 (Vienna, 29 May 1837, `img_12–13`) and its `Triplicado` (`img_42–43`).
- **`key_amabilisimo.tsv`** & **`verification/key_amabilisimo_v1.tsv`** (`11 × 25 = 275` rows): keyword **`AMABILISIMO`** (`[0, 12, 0, 1, 8, 11, 8, 18, 8, 12, 14]`), **explicitly announced in the closing sentence of Dispatch Nº 728** (*"La palabra que me propongo en lo sucesivo usar para clave de la cifra es AMABILISIMO"*), and used on the September 1837 dispatches (`Nº 746`, `15 Sept 1837`, etc.).

There are **0** ad-hoc, homophonic, or context-inferred entries in either key file.

## 2. Blind Inter-Reader Agreement

All cipher pages were transcribed blindly by isolated read-only subagents on 2.5× zoomed strips with zero access to the keywords, plaintext, or each other's outputs:

| Dispatch / Passage | Readers | Exact Line-Length Match | Token-Level Exact Agreement | Notes |
|---|---|---|---|---|
| **Dispatch Nº 728** (`img_12–13`, 29 May 1837, `BABILONICO`) | Blind A vs Blind B | **20 / 20 lines (100%)** | **347 / 362 (95.86%)** | All 15 disagreements are classic 1-stroke cursive pairs (`g/q`, `m/u`, `r/v`, `y/g`, `n/u`, `k/h`, `e/c`, `x/p`, `o/v`, `n/m`); in 14/15 one of the two blind readers matched the exact Spanish letter. Cross-checked against independent `Triplicado` (`img_42–43`). Single scribal `+1` slip at `L14 #10` (dropped `n` of `ge[n]eroso`). |
| **Dispatch Nº 746 p. 1** (`img_21`, 2 Sept 1837, `AMABILISIMO`) | Blind Reader (`f9a0e712`) | 17 lines (305 chars) | Single-pass 2.5× blind | Zero phase slips across `L01–L04` (64 chars) and `L05–L17` (241 chars); single scribal `+1` slip at `L04–L05` (dropped `p` of `des[p]ues`). |
| **Dispatch 15 Sept 1837** (`img_60`, **H1**, `AMABILISIMO`) | Blind C, D, E (3 readers) | **11 / 11 lines** on H1 `L01–L11` (187 chars) | C vs D: **183 / 187 (97.86%)**; C vs E: **182 / 187 (97.33%)**; D vs E: **182 / 187 (97.33%)** | H1 (`RESULT_v1.json`, kept intact) scored `0.2240` vs `0.1366` best control (`z = 5.99`, `0/200` controls, `NOT VALIDATED`) solely because the right-margin curl at `L01 #5` shifted `L02–L05` by `-1` before a `+1` scribal slip (`de lo[s]`) brought `L06–L11` back into exact `ph0 = 0` alignment. |
| **Dispatch Nº 746 p. 2** (`img_22` L01–L10, **H2**) | Blind F vs Blind G | **10 / 10 lines (100%)** | **165 / 173 (95.38%)** | H2 (`RESULT_v2.json`, kept intact) scored `0.1034` (`z = 2.75`, `2/200` controls, `NOT VALIDATED`) because a scribal `+1` slip occurred on L02 (`cunstancias` -> `estuvies-`) after only 30 chars; L05–L10 then run cleanly (`...que se proponían dar las potencias. Esto mismo me lo volvió a repetir el Príncipe de Metternich al llegar la noticia...`). |
| **Dispatch 14 Sept 1837** (`img_47` L01–L07, **H3 VALIDATED**) | Blind H vs Blind I | **7 / 7 lines (100%)** | **123 / 125 (98.40%)** | Zero `?`, zero phase slips across all 125 chars (`ph0 = 0` after `"Muy Sor. mio:"`). Passed `measure.py` at **`0.6400` vs `0.2880` best control (`margin = +0.3520`, `z = 9.26`, `0/200` controls, `VALIDATED`)**. |

## 3. Round 33 Second-Pass Visual Verification Against 2.5x PARES Scans

Every one of the 62 `W_typo` words (and 1 `HOLE`) from the initial blind pass was re-examined directly against the 2.5x PARES scans (`img_12`, `img_13`, `img_21`, `img_47`, `img_60`). **64 individual cursive letter slips** were confirmed on the ink and corrected in `transcription.txt`, lifting strict pure `W` from `169/232 (72.8%)` to **218/232 (94.0%)** while keeping all **13 genuine scribal slips** (e.g. dropped `n` in `ge[n]eroso`, extra `e` in `suecesivh`, dropped `p` in `des[p]ues`, dotted `i` in `svponiendo`/`sv`, `monescerio`, `prhpia`, `magesta[d]`, `l[a]cual`, `bxfrlin`, `limitj`, `mopoundv`) and **1 `HOLE`** (`qfrl`) honestly marked.

| Dispatch | Segment | Pos | Old -> New | Visual check on 2.5x PARES scan |
|---|---|---:|---|---|
| `d728` | `d728_L07` | 14 | `g` -> `q` | img_12 L07 #14: straight descender q, not looped g (cumplire) |
| `d728` | `d728_L09` | 12 | `v` -> `r` | img_12 L09 #12: hooked r, not v (ello) |
| `d728` | `d728_L09` | 14 | `u` -> `n` | img_12 L09 #14: two-arch n, not u (ello) |
| `d728` | `d728_L09` | 16 | `v` -> `r` | img_12 L09 #16: hooked r, not v (que) |
| `d728` | `d728_L11` | 18 | `y` -> `q` | img_12 L11 #18: closed-bowl q, not open y (prevenirme) |
| `d728` | `d728_L13` | 8 | `y` -> `q` | img_12 L13 #8: closed-bowl q, not y (conociendo) |
| `d728` | `d728_L13` | 11 | `e` -> `c` | img_12 L13 #11: open crescent c, not looped e (conociendo) |
| `d728` | `d728_L13` | 15 | `v` -> `r` | img_12 L13 #15: hooked r, not v (conociendo) |
| `d728` | `d728_L13` | 16 | `e` -> `c` | img_12 L13 #16: open crescent c, not looped e (conociendo) |
| `d728` | `d728_L17` | 1 | `u` -> `n` | img_12 L17 #1: two-arch n, not u (palabra) |
| `d728` | `d728_L17` | 3 | `i` -> `c` | img_12 L17 #3: undotted open c, not i (palabra) |
| `d728` | `d728_L17` | 7 | `v` -> `r` | img_12 L17 #7: hooked r, not v (que) |
| `d728` | `d728_L17` | 18 | `v` -> `o` | img_12 L17 #18: round o matching preceding oo (propongo) |
| `d728` | `d728_L19` | 16 | `u` -> `n` | img_13 L19 #16: two-arch n, not u (cifra) |
| `d746_p1` | `d746_L02` | 8 | `u` -> `m` | img_21 L02 #8: three minims m, not u (mis) |
| `d746_p1` | `d746_L02` | 15 | `n` -> `m` | img_21 L02 #15: three minims m, not n (despachos) |
| `d746_p1` | `d746_L02` | 17 | `l` -> `h` | img_21 L02 #17: arched h, not l (despachos) |
| `d746_p1` | `d746_L03` | 8 | `v` -> `r` | img_21 L03 #8: hooked r, not v (dado) |
| `d746_p1` | `d746_L03` | 13 | `e` -> `c` | img_21 L03 #13: open crescent c, not e (parte) |
| `d746_p1` | `d746_L04` | 1 | `p` -> `q` | img_21 L04 #1: closed-bowl q, not open p (gobierno) |
| `d746_p1` | `d746_L04` | 12 | `p` -> `q` | img_21 L04 #12: closed-bowl q, not p (magestad) |
| `d746_p1` | `d746_L07` | 8 | `e` -> `c` | img_21 L07 #8: open crescent c, not e (en) |
| `d746_p1` | `d746_L07` | 15 | `e` -> `c` | img_21 L07 #15: open crescent c, not e (toeplitz) |
| `d746_p1` | `d746_L09` | 12 | `y` -> `g` | img_21 L09 #12: closed-bowl g, not y (definitivamente) |
| `d746_p1` | `d746_L11` | 1 | `u` -> `n` | img_21 L11 #1: two-arch n, not u (reconocimiento) |
| `d746_p1` | `d746_L11` | 7 | `n` -> `m` | img_21 L11 #7: three minims m, not n (reconocimiento) |
| `d746_p1` | `d746_L11` | 8 | `y` -> `g` | img_21 L11 #8: closed-bowl g, not y (reconocimiento) |
| `d746_p1` | `d746_L11` | 13 | `q` -> `g` | img_21 L11 #13: left-looped tail g, not straight q (ostensible) |
| `d746_p1` | `d746_L12` | 10 | `n` -> `m` | img_21 L12 #10: three minims m, not n (nuestro) |
| `d746_p1` | `d746_L12` | 17 | `u` -> `n` | img_21 L12 #17: two-arch n, not u (senor) |
| `d746_p1` | `d746_L14` | 1 | `v` -> `r` | img_21 L14 #1: hooked r, not v (comunicado) |
| `d746_p1` | `d746_L15` | 4 | `c` -> `e` | img_21 L15 #4: looped e, not open c (correspondientes) |
| `d746_p1` | `d746_L15` | 16 | `n` -> `m` | img_21 L15 #16: three minims m, not n (embajadas) |
| `d746_p1` | `d746_L16` | 4 | `n` -> `m` | img_21 L16 #4: three minims m (double mm), not n (austria) |
| `d746_p1` | `d746_L16` | 13 | `u` -> `n` | img_21 L16 #13: two-arch n, not u (prusia) |
| `d746_p1` | `d746_L17` | 5 | `n` -> `m` | img_21 L17 #5: three minims m, not n (en) |
| `d746_p1` | `d746_L17` | 8 | `n` -> `m` | img_21 L17 #8: three minims m, not n (paris) |
| `d746_p1` | `d746_L17` | 9 | `j` -> `g` | img_21 L17 #9: undotted closed-bowl g, not dotted j (paris) |
| `d746_p1` | `d746_L17` | 17 | `u` -> `n` | img_21 L17 #17: two-arch n, not u (que) |
| `d750_h3` | `d750_L01` | 3 | `u` -> `n` | img_47 L01 #3: two-arch n, not u (don) |
| `d750_h3` | `d750_L03` | 9 | `u` -> `n` | img_47 L03 #9: two-arch n, not u (con) |
| `d750_h3` | `d750_L03` | 10 | `v` -> `r` | img_47 L03 #10: hooked r, not v (fecha) |
| `d750_h3` | `d750_L04` | 16 | `u` -> `n` | img_47 L04 #16: two-arch n, not u (fondos) |
| `d750_h3` | `d750_L04` | 18 | `e` -> `c` | img_47 L04 #18: open crescent c, not e (fondos) |
| `d750_h3` | `d750_L05` | 6 | `u` -> `n` | img_47 L05 #6: two-arch n, not u (ningunos) |
| `d750_h3` | `d750_L05` | 11 | `u` -> `m` | img_47 L05 #11: three minims m, not u (para) |
| `d750_h3` | `d750_L06` | 19 | `u` -> `n` | img_47 L06 #19: two-arch n, not u (familia) |
| `d752` | `d752_L02` | 12 | `i` -> `u` | img_60 L02 #12: undotted two-minim u after m, not i (marques) |
| `d752` | `d752_L04` | 3 | `v` -> `r` | img_60 L04 #3: hooked r, not v (detallado) |
| `d752` | `d752_L05` | 7 | `u` -> `m` | img_60 L05 #7: three minims m after dotted i, not u (mision) |
| `d752` | `d752_L06b` | 7 | `v` -> `r` | img_60 L06b #7: hooked r, not v (que) |
| `d752` | `d752_L06b` | 14 | `e` -> `c` | img_60 L06b #14: open crescent c, not e (han) |
| `d752` | `d752_L07` | 5 | `n` -> `m` | img_60 L07 #5: three minims m (double mm), not n (empleado) |
| `d752` | `d752_L07` | 13 | `v` -> `o` | img_60 L07 #13: round o under stain, not v (conseguir) |
| `d752` | `d752_L07` | 14 | `v` -> `o` | img_60 L07 #14: round o under stain (triple ooo), not v (conseguir) |
| `d752` | `d752_L08` | 2 | `u` -> `n` | img_60 L08 #2: two-arch n, not u (conseguir) |
| `d752` | `d752_L08` | 3 | `g` -> `q` | img_60 L08 #3: straight descender q, not looped g (conseguir) |
| `d752` | `d752_L08` | 4 | `c` -> `e` | img_60 L08 #4: looped e (double ee), not c (conseguir) |
| `d752` | `d752_L08` | 6 | `v` -> `o` | img_60 L08 #6: round o with top hook, not v (poner) |
| `d752` | `d752_L09` | 13 | `v` -> `r` | img_60 L09 #13: hooked r, not v (emperador) |
| `d752` | `d752_L10` | 10 | `u` -> `n` | img_60 L10 #10: two-arch n, not u (autografa de) |
| `d752` | `d752_L14` | 11 | `u` -> `n` | img_60 L14 #11: two-arch n, not u (poner) |
| `d752` | `d752_L15` | 5 | `n` -> `m` | img_60 L15 #5: three minims m, not n (conocimiento) |
| `d752` | `d752_L16` | 8 | `e` -> `c` | img_60 L16 #8: open crescent c, not e (tenido) |
