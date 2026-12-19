# Sortie 01 Verification Packet — `mccarty1911` (`CMXV.16.1561.12-13`)

**Target:** `targets/mccarty1911/` — Telegram from Francisco Vázquez Gómez (Washington, D.C.) to Francisco I. Madero, c/o Federico González Garza (El Paso), 19 April 1911, 4:08 p.m. (`Clave G.A.`).  
**Scope:** Independent primary-source collation against the sender's published memoir text, verifying all 6/6 cipher runs and every clear-text token against Cyphersolver's live `transcription_1561-12-13.txt`, `decryption_1561-12-13.txt`, `reading_1561-12-13.md`, and `key.tsv` (byte-for-byte matched against `dbourdeau/cyphersolver` `main`).

## 1. Source Provenance

- **Memoir source:** Francisco Vázquez Gómez, *Memorias políticas (1909–1913)*, Part I, Chapter XI (*"Mi controversia con el señor De la Barra y con el embajador Zamacona Inclán. El armisticio."*).
- **Online witness verified:** `http://www.antorcha.net/biblioteca_virtual/historia/vazquez/11.html` (Biblioteca Virtual Antorcha, transcription of the **1933 Imprenta Mundial** print edition; saved verbatim as `ch11_raw.txt`, `18,152` chars, SHA-256 `e60d6dc71fa3715d...`).
- **Caveat:** This is an online transcription of the 1933 print edition; the **physical print page number has not been independently verified** against a scanned copy of the 1933 volume.

### Verbatim Telegram Extracted from `ch11_raw.txt` (`chars [8462:8953]`)

> Washington, D. C. 19 de abril de 1911. A Francisco I. Madero. C/o. Federico González Garza. El Paso, Texas. Conviene déme facultades telégrafo arreglar armisticio inmediato Chihuahua y norte Sonora. Triunfo está dándolo Coahuila y sur del país. Durante tregua trataré con México condiciones fundamentales de paz con instrucciones daráme usted aquí. Gobierno ofrece pronta y fácil comunicación. Convenido lo fundamental, comisiones harán tratos formales. Mis felicitaciones. F. Vázquez Gómez.

## 2. Deterministic Verification: 6/6 Cipher Runs Confirmed

Verified programmatically by `verify_mccarty_sortie01.py` directly from `key.tsv` (zero hand-typed decodes; `40` digraphic pairs decoded across `6` runs, `5` one-letter slips confirmed, exit `0`):

| Run | Ciphertext (`transcription_1561-12-13.txt`) | Pairs | Raw `key.tsv` Decode | Repaired 1-Letter Slips | Memoir (Ch. XI) | Status |
|---|---|---|---|---|---|---|
| Run 1 | `iegbt azlwf coglp ytlwo` | `ie gb ta zl wf co gl py tl wo` | `armisticit` | `wo→wq` (`t→o`) | `armisticio` | **CONFIRMED** (1 slip) |
| Run 2 | `ztwbg lznka mlmk pbzf goth` | `zt wb gl zn ka ml mk pb zf go th` | `?riunf?esta` | `zt→zo` (`?→t`), `mk→mj` (`?→o`) | `Triunfo está` | **CONFIRMED** (2 slips) |
| Run 3 | `gthbi. bkhzn` (+ fused `a` of `atratare`) | `gt hb ib kh zn` + `[a]` | `??egu` + `a` | `gt→go` (`?→t`), `hb→wb` (`?→r`) | `tregua` | **CONFIRMED** (2 slips + fused boundary) |
| Run 4 | `pyzqn zaibx` | `py zq [n] za ib [x]` | `conmex` | none (clear `n`, `x` embedded) | `con México` | **CONFIRMED** (abbreviated `Méx.`) |
| Run 5 | `pnibk fiems` | `pn ib kf ie ms` | `depaz` | none (0 slips) | `de paz` | **CONFIRMED** (0 slips) |
| Run 6 | `gowbt hzocq` | `go wb th zo cq` | `trato` | none (0 slips) | `tratos` | **CONFIRMED** (sg. wire vs. pl. memoir) |

All **5** one-letter cipher slips in the received El Paso telegraph copy are confirmed against the sender's published text (`armisticio`, `Triunfo está`, `tregua`).

## 3. Complete Clear-Text & Variant Collation (`memoir_alignment_1561-12-13.tsv`, 47 rows)

Every token of the received wire and every word of the memoir telegram (51 body+signature words plus header/routing metadata) is aligned 1-to-1 in `memoir_alignment_1561-12-13.tsv`. Key substantive and clear-text differences:

| Type | Received Wire (`transcription_1561-12-13.txt`) | `reading_1561-12-13.md` | Memoir (Ch. XI) | Note |
|---|---|---|---|---|
| **Reading fix** | `paran` | `para` (line 8; listed as `paran` on line 17) | **`harán`** | Telegraph typo `p` for `h` (`paran` = `harán`, "will conduct/make"). `reading_1561-12-13.md` rendered this as preposition `para` ("for formal negotiations"); should read *"comisiones **harán** tratos formales"* ("commissions **will conduct** formal negotiations"). |
| **Wording variant** | `ofreceme` | `ofréceme` | `ofrece` | Enclitic `-me` present on the wire, dropped in the memoir. |
| **Number variant** | `gowbt hzocq` (`trato`) | `⟦trato⟧` | `tratos` | Singular on the wire (0 card slips) vs. plural in the memoir. |
| **Telegraph typos (4)** | `instruccioner`, `darameusten`, `agui`, `fmcil` | `instrucciones`, `daráme usted`, `aquí`, `fácil` | `instrucciones`, `daráme usted`, `aquí`, `fácil` | Standard received-form typing errors (`r/s`, `n/d`+merge, `g/q`, `m/a`). |
| **Abbreviations & merges** | `Chih[t]y` (`chthy`), `coahy`, `gobno`, `V Gomez`, `F Y Madero`, `Washington DC Al 19-11`, `c/o F Gonzalez, Garza, Caples Blg El-paso`, `atratare`, `prontay`, `convenidolo` | expanded in `[...]` | `Chihuahua y`, `Coahuila y`, `Gobierno`, `F. Vázquez Gómez`, `A Francisco I. Madero`, `Washington, D. C. 19 de abril de 1911`, `C/o. Federico González Garza. El Paso, Texas.`, `trataré`, `pronta y`, `Convenido lo` | Note `chthy` = `Chih` + `y` with typing slip `t` for `i`; `F Y Madero` uses 19th/early-20th c. Spanish `Y` for `I.` |
| **Form metadata (2)** | `14od j 52`, `408-pm,` | omitted | not in memoir | Texas Telegraph Co. routing header and El Paso receipt timestamp (4:08 p.m.). |
| **Accents (5)** | `deme`, `telegrafo`, `dandolo`, `pais`, `comunicacion` | accented | `déme`, `telégrafo`, `dándolo`, `país`, `comunicación` | Accents omitted on telegraph form. |
| **Exact matches (17)** | — | — | — | Remaining 17 clear-text words match identically (case/punctuation only). |

## 4. Effect on Repository Status Notes

This verification cleanly lifts the **"(not opened here)"** / **`needs-physical-access`** blocker on the memoir comparison in:
- `targets/mccarty1911/reading_1561-12-13.md` line 19 (*"the sender's own text is printed in Vázquez Gómez, Memorias políticas 1909-1913, part I, ch. XI (not opened here)"*), and
- `targets/mccarty1911/NOTES.md` lines 78 and 92 (*"antorcha.net, the text was not opened here"*; *"only the sender's form, or the memoir's printed text (not opened), would settle them"*).

Note: physical access remains open only for the **original sent telegraph form** (and independent physical page verification of the 1933 Imprenta Mundial print volume), whereas the **content and all 6 cipher runs** are now directly collated against the published memoir text. No claim is made about `mccarty1911`'s overall class (kept *read in part*).

## 5. Reproduction & Files

- `verify_mccarty_sortie01.py` (exit `0`)
- `memoir_alignment_1561-12-13.tsv` (`47` rows, full token-by-token collation)
- `mccarty_sortie01_stats.json` (SHA-256 digests and exact category counts)
- `ch11_raw.txt` (verbatim Part I, Ch. XI from `antorcha.net`)
- `key.tsv`, `transcription_1561-12-13.txt`, `decryption_1561-12-13.txt`, `reading_1561-12-13.md` (read-only mirrors verified byte-for-byte identical to `dbourdeau/cyphersolver` `main`)
