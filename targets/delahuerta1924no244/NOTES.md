# Cryptanalytic Notes — Catalogue 11468 (`targets/delahuerta1924no244`)

Status: read in part (10 of 13 cipher words exact, strict count; 76.9%; 3 single-letter telegraph/handwriting slips bracketed).

Class since 1 Jan 2027: **read (at least 75% of the cipher words)**, by the thresholds of README Conventions; the counts are unchanged. Lines that cite the 95% bar are older.

- **Document**: Adolfo de la Huerta (Frontera, Tabasco) to Sr. Villegas (New Orleans), cipher message no. 244 of 29 February 1924 (Catalogue 11468)
- **Archive Source**: FAPECFT, Archivo Plutarco Elías Calles, El Colegio de México, `MX CM_CFCE_0020_0810`, PDF p. 56 ([scan](https://repositorio.colmex.mx/downloads/qv33s157g?locale=es#page=56))
- **System & Key**: Bijective monoalphabetic simple substitution (`18` distinct cipher letters mapped to `18` Spanish plaintext letters; `74` letters in `15` groups, `IC = 0.0700`).
- **Strict Word Count**: `10 / 13` exact zero-repair words (`0.769231`), `3` bracket-marked single-letter slips (`[tratar]` from `tratrar` in `mekme`, `[anoche]` from `anochr` in `dyqea`, `[llegado]` from `lqegado` in `oiert`), `0` unmarked differences.
- **Statistical Controls**:
  - **5,000-trial random-key lexicon control** (`control.py`): see `control.py` output (`0/5000` exceedances).
  - **100-shuffle equal-budget SA refit control**: Real Spanish 4-gram score `-10.728751` nats/4g vs shuffled-and-refitted `-12.396292 ± 0.373851` (max `-11.577349`, **`z = 4.46`**, `0/100` exceedances).

## Remaining gaps
- **Three single-letter telegraph/handwriting slips (`mekme`, `dyqea`, `oiert`)** (`blocker: needs-physical-access`): Each repaired word (`[tratar]`, `[anoche]`, `[llegado]`) is uniquely fixed by Spanish syntax and context; verifying the original outgoing encipherment sheet would require the Frontera/New Orleans correspondence file.

## Transcription doubts
- `mekme` (group 1) - read: `mekme` (`tratr` + `ar` = `tratrar`, likely encipherment/reception slip for `tratar`); checked: image, decode.
- `ekztl` (group 9) and `cizkz` (group 10) - read: `ekztl`, `cizkz`; handwritten `z` resembles `x` at low zoom; high-resolution zoom confirms the same cursive `z` as in `zmdge`, `zrcyi`, `zycka`; checked: image, decode.
- `dyqea` (group 11) - read: `dyqea`; 4th letter is written as an undotted loop `e` (`r`) rather than `i` (`e`), yielding `anochr` for `[anoche]`; checked: image, decode.
- `oiert` (group 13) - read: `oiert`; 5th letter has a horizontal cross-stroke resembling `t` (`q`) rather than `r` (`l`), yielding `lqegado` for `[llegado]`; checked: image, decode.

## Escalation
- [x] siblings: inspected sibling messages in `MX CM_CFCE_0020_0810` (pp. 28, 38–39, 45, 56); Rafael Zubarán Capmany signs clear telegram no. 105 on p. 28.
- [x] clear-pages: read clear opening (`Frontera Feb 29. Sr Villegas - New Orleans N° 244 - Sus mensajes fl...`) and closing (`afectte - A de la Huerta`) directly from PDF p. 56.
- [x] known-keys: previous Obregón 5-alphabet test ruled out; recovered the message's own 18-letter monoalphabetic substitution from ciphertext-only after re-transcribing the handwritten groups at high zoom.
- [x] print: checked `PRIOR_ART.md`; no prior published reading found.
- [x] key-rebuild: verified mechanical replay (`replay.py`, `docs/_replay.py --check`, `0` unmarked differences) and statistical controls (`control.py`).
- [x] retry: re-examined every handwritten group at 4× zoom on PDF p. 56, resolving the `z`/`x`, `q`/`g`, and `e`/`i` stroke ambiguities.
- [ ] physical: verifying the three single-letter slips against an original outgoing copy requires archival access (`needs-physical-access`).
