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
