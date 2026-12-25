# Worklog — catalogue #11564 (`lagarde1577`, WVO nr. 6179)

Date: 2026-12-23
Contributor: Jakub Frąckiewicz (`kubafracek`), assisted by Gemini.

## Chronology

1. **Source acquisition and context.** Inspected the pre-downloaded 4-page PDF scan of Koninklijk Huisarchief, The Hague, A 11/XIV C/G-1 (`11564_wvo_06179.pdf`, WVO nr. 6179). Fetched the WVO catalogue record (`brief?nr=6179`, noting *"Gedeeltelijk in onopgelost cijferschrift"*) and Groen van Prinsterer, *Archives*, 1st ser., VI (1839), pp. 249–251, no. DCCLXXXIX (where footnote 1 records *"Les lacunes sont occasionnées par des passages chiffrés"*). Confirmed no prior publication or repository target contains this letter or key.
2. **Imaging and transcription.** Rendered pp. 2–3 at 300 DPI, cropped the six cipher blocks at 450–600 DPI, and generated 800–1200 DPI zoomed strips of every line and doubtful glyph. Transcribed all 186 numeric tokens strictly in the range `1..24`, separating bare figures from overlined (macron) figures (`_`) and recording the tall cycle-boundary marks (`;`, `/`, `†`, `||`, and the ornamental crossed-circle mark on p. 3 and P3).
3. **Statistical diagnostics.**
   - Overall IC (ignoring macrons): `0.04226` (close to random `1/24 = 0.04167`).
   - Joint `(num, macron)` IC: `0.02732`.
   - Per-passage period sweep (`p = 1..10`, reset at the start of each passage): sharp IC spike exclusively at **`p = 7`** (`0.05838`, vs `0.041–0.044` for all other periods).
   - Cycle-boundary marks occurred strictly at multiples of 7 (`P1`: 7, 7; `P2`: 7, 7, 7; `P3`: 14, 7; `P4`: 7, 7, 7, 7, 7; `P5`: 7, 7, 7; `P6`: 7).
4. **Initial polyalphabetic probe (partial lead).** Unigram log-likelihood scoring per column (`p = 7`, 24-letter alphabet `abcdefghiklmnopqrstuvxyz`) immediately surfaced readable fragments on bare tokens (`seigneu`, `contin`, `leuer`, `defia`, `audict`, `eurde`, `fiance`, `quiluyg`) with 0-based shifts `[21, 11, 13, 16, 12, 5, 7]` (`xmornfh`), confirming a period-7 shift reset at each passage — with ~43 discrepancies mostly on macron numbers and three apparent `r = 0` tokens.
5. **False lead turned breakthrough (`±10` → `26 - c` → `DOMINUS`).** Comparing known P3/P4 words (`leuerladefianceaudictsieurdelalaing`, `continuealesentretenir...`) showed several macron positions differing by `±10` and others by `±2` or `±6` — checking `(c_bare + c_barred)` immediately revealed the exact involution **`c_eff = (26 - c) mod 24`** (i.e. negating the 0-based offset `c - 1` modulo 24!). Applying negation on macron tokens snapped all 6 passages into plain French instantaneously. Negating the shift vector `[21, 11, 13, 16, 12, 5, 7]` modulo 24 yielded `[3, 13, 11, 8, 12, 19, 17]`, which spells the Latin keyword **`DOMINUS`**.
6. **Image re-check of the remaining 5 spots.**
   - `P4 G3 r=0` and `P5 G3 r=0`: 1200 DPI crops proved the glyph read as `12` was actually the vertical stem of the preceding cycle-boundary mark abutting `2` (`e` in `defiance`, `quelque`)!
   - `P3 G4 r=0`: 1200 DPI crop showed `12` directly under the crossbar of the cycle-boundary mark, reading `12_` (`r` in `entretenir`).
   - `P3 G1 r=6`: bare `3` (`u` in `continue`), not overlined.
   - `P1 G2 r=2`: `18` (`e` in `et`) intersected by the descender of *q* in *harquebusiers* above.
   - Verified `P2 G3 r=6` (`1` = `s`, scribal omission of `a` in `d'occ[a]sion`), `P3 G7 r=2` (`10_` = `c` in `lettre[s]`), and `P5 G4 r=1` (`20` = `i` in `l[e]tre` / *leitre*) are genuine 1-letter slips in the manuscript, not transcription errors.
7. **Macron mechanism check.** Confirmed `n = 1` (0/11 barred, 0.0%) and `n = 13` (0/4 barred, 0.0%) are *never* overlined because `+0 ≡ -0` and `+12 ≡ -12 (mod 24)`, while all other distances `d = 1..11` mix bare and barred freely (43/171 = 25.1% barred; 25 distinct `(key, plain)` pairs occur both bare and barred).
8. **Validation & deliverables.** Built `transcription.txt`, `key.tsv`, `decode.py`, `decryption.txt`, `validation.tsv`, `validate_dominus.py`, `reading.md`, `translation_en.md`, `NOTES.md`, and `profile.json`. Ran equal-budget matched shuffled-control test (`validate_dominus.py`) and repository checks (`_check_profile.py`, `_check_reading.py`, `_check_terms.py`, `_texts.reading_problems`).
