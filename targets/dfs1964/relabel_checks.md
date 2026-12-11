# Visual Relabel Checks & Original Telegraph / Clerk Transmission Anomalies (#5467)

## 1. Blind Two-Reader Consensus & Visual Adjudication

Independent blind readers A (`blind_pass1_reader_a.txt`) and B (`blind_pass1_reader_b.txt`) transcribed all 100 cipher lines across the five original Telégrafos Nacionales forms (`img_15`–`img_19`, folios `18`–`22`) with **zero cipher key**:
- **98 of 100 lines agreed 100.0% verbatim** (**2,006 / 2,014 tokens = `99.60%`** raw blind agreement).
- **Zero legible digits were relabelled.** Every original typist/encipherer error on the form (see Section 2) is preserved verbatim in `transcription.txt` and `decryption.txt` rather than silently corrected.
- Only **two lines** had any difference between Reader A and Reader B:
  1. **P1 L15 (`0,7` vs `0.7`):** Both readers saw the same 2-digit group `07` interrupted by a stray typed punctuation mark (`0.7` / `0,7`, inside `ALB[D/E]RTO`). Normalized to `07` (keeping the original `07`-for-`08` clerk slip untouched).
  2. **P3 L17 (6 overstruck groups at end of line):** On `img_17.jpg` (4608×3456 px), a line of typed hyphens (`---`) overstrikes the upper half of the last 6 groups after `62-18-17-28-` (`CONV`). A 6× raw crop of `img_17.jpg` confirms the lower halves of all six groups:
     - g18: `97` (`E`) — curved lower descender of `9`, sharp diagonal of `7` (both readers saw `?7`, Reader A favored `97`).
     - g19: `73` (`N`) — diagonal stem of `7`, rounded lower loop of `3` (slightly blotted).
     - g20: `41` (`I`) — clear `4`, vertical serifed foot of `1`.
     - g21: `37` (`E`) — curved base of `3`, crisp `7` (both readers saw `[3?]7`).
     - g22: `17` (`N`) — vertical serifed foot of `1`, crisp `7` (Reader B gave `[1/4]7`).
     - g23: `23` (`T`) — flat horizontal base of `2`, rounded lower bowl of `3` (Reader A gave `[2?]3`).
     Together with `62-18-17-28` (`CONV`) and P3 L18 `08-22` (`ES`), this reads **`CONVENIENTES`** (*"medidas estimen convenientes de lucha"*).

## 2. Original Physical Telegraphist & Encipherer Slips Preserved Verbatim

Because this is a received *colacionado* Telégrafos Nacionales wire transcribed in Chilpancingo and received in Mexico City, the original paper forms contain three classes of genuine historical transmission/encoding slips—**all preserved verbatim in `transcription.txt`** (never silently edited):

1. **The P1–P2 `07`-for-`08` encipherer slip (15 occurrences, P1 L12 – P2 L18):**
   Across the contiguous stretch from P1 L12 (`IMPERIO`) to P2 L18 (`ASISTIERON`), the enciphering clerk repeatedly wrote **`07`** (`D`) where **`08`** (`E`) was intended (`IMPERIO`, `REBOLLEDO`, `MORALES`, `ALBERTO`, `CONTENIDO`, `GOBIERNO` [2×], `PIDIERON`, `DECRETO`, `ESTABLECE`, `DELITOS`, `ÉPOCA`, `CABALLERO`, `SECRETA`, `ASISTIERON`). High-resolution 6× crops of `img_15.jpg` and `img_16.jpg` prove that `07` is crisply typed on the paper in every single case. This slip never occurs on Pages 3, 4, or 5.
2. **Three typist digit-length anomalies (`<446>`, `<24234>`, `<227>`):**
   - P1 L11 `33-446-10-37-15`: doubled `4` in `46` (`N`) → *ÁNGEL*.
   - P2 L10 `19-24234-15-41-62-33`: dropped hyphen + extra `2` between `24` (`U`) and `34` (`B`) → *PÚBLICA*.
   - P5 L02 `227-...`: doubled `2` in `27` (`U`) inside the line-break repetition of *ESTUDIANTILES*.
3. **Three telegraphist line-break dittographies (marked `DITTO` in `reading.tsv`):**
   - P2 L13–L14: `21-45-93-71-08-50-21-27-50-60-15-37-22-31-20-27-18-97-51-23-33-17-37` repeats `-ermalerruralesyquoestan` from L12–L13.
   - P5 L01–L02: `5.2 227-36-12-33-46-86-41-71-37-22-52-27-36-12-33-46 86-41-71-37-78` repeats `-tudiantiles -tudiantiles` twice.
   - P5 L08–L09: `18-52-21-46-51-12-23-18-31` repeats `o-trnsito y` across the line break.
4. **Isolated 1-digit keyboard/Morse slips and single-letter omissions:** Logged individually in the `note` column of `reading.tsv` (e.g., `01(x)` for `02(y)` in *apoyo*, `98(f)` for `93(a)` in *Puebla*, `50(r)` for `51(s)` in *normales*, `44(l)` for `41(i)` in *P.R.I.*, `87(u)` for `86(t)` in *tomarán*, `27(u)` for `47(o)` in *poderes*).
