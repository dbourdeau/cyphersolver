# BnF italien 1585, f. 30 (22 February 1448) — Complete Decipherment from R5318

## Summary
- **Source**: Nicodemo Tranchedini (Florence) to Francesco Sforza, 22 February 1448 — BnF italien 1585, f. 30 recto–verso (Gallica `btv1b52525947w`, views 58–59), checked against the later (18th- or 19th-century) clear copy f. 29 (views 56–57).
- **Key**: `key_1448.tsv` — the exact visual key from DECODE `R5318` ("Nicodemus", ASMi Carteggio Sforzesco cart. 1597 no. 18) used for `f. 139`, with the single documented 1448 nomenclator update (`bar_o_bar_o` = `Venetiani`, reassigned after Duke Filippo Maria Visconti's death in Aug 1447). Zero contextual splitting: native R5318 polyphones (`p/ss`, `sa/con`, `c/d`, `b/f`, `bu/cu`, `du/lo`) remain single visual glyph IDs.
- **Coverage**: **846 / 848 signs (99.76%)** valued directly from `R5318` across all 13 cipher runs (all 191 previously unvalued signs resolved!).
- **Unlabelled R5318 reserve signs (2/848)**: Only two single-occurrence tokens (`H_2loops` in R6 L21 and `L_dot` in R8 L25) are outside R5318's labelled tables. Both appear side by side in the unlabelled reserve pool at the foot of `R5318`, and both were copied identically as unread symbols in the left margin of `f. 29`.
- **Verification (`verify.py`)**:
  - Byte-for-byte deterministic replay of `decryption.txt` from `key_1448.tsv` × `transcription.txt`.
  - **Character agreement vs unmodified `dudout1448/texts/f29_reference.txt`** (using the exact `r5318/f30_check.py` metric and strict first-branch polyphone evaluation; the transcription was cross-checked against the copy, so this is not a blind test): **0.9368** (up from 0.650 / 0.729; R1=0.9963, R3=1.0000, R2=0.9615, R13=0.9605, R12=0.9508).
  - **200-trial within-class shuffle control**: Real `0.9368` vs shuffled `0.2004 ± 0.0210` (best `0.2555`), **`Z = +35.01 sigma`**.
- **Credit**: Kosuke Hatai (hatai, https://github.com/roiponn), with Antigravity / Gemini; text and transcriptions under CC BY 4.0, scripts under MIT.
