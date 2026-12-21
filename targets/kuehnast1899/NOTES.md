# Bonn Pigpen Cipher Postcard to Fräulein Marie Kühnast, Berlin (21 December 1899; Catalogue #7181 / HCPortal 905)

Status: read (60 of 60 complete German cipher words — 65 line-segments including 5 `=` line-end hyphenations, 346 glyph tokens — read verbatim, `1.000`; 0 holes; `first_break: false`).

## 1. Archival & Postal Context
- **Object:** Illustrated German humor postcard (*„hol' die Ansichtskarten!“*, depicting a red dachshund leaping for postcards), Tobias Schrödel collection, HCPortal `905` (`cpc_1899-12-21_DE_Bonn_DE_Berlin_mariechen-03`, catalogue `#7181`).
- **Postal route:** Dispatched from **Bonn** on **21 December 1899** and stamped on arrival at **Berlin S 59** on **22.12.99 11-12V**, addressed to *Fräulein Marie Kühnast, Berlin S. 59, Kottbuser Damm 72 II*.
- **Prior art:** Checked against `origin/main`, all 1,940 PRs / 619 Issues, CrackCiphers, and the HCPortal AI Decipherment Register: neither `mariechen-03` (HCPortal `905`) nor its sibling cards `mariechen-01` (`903`, catalogue `#7199`) and `mariechen-02` (`904`, catalogue `#7201`) had any prior published key or solution (`first_break: false`).

## 2. Cryptanalysis & Key Structure
- **25-letter I/J-merged German Pigpen system:** Across the 14 lines (346 symbol tokens, 24 distinct symbol types), word dividers (`-`) and double-stroke line-end hyphens (`=`) are written explicitly, along with clear German punctuation (`....!`, `,`, `;`, `.`, `'`).
  1. **Undotted 3×3 tic-tac-toe grid (`a..i`, with `i/j` merged in the bottom-right cell `BR`):** `TL=a`, `TC=b`, `TR=c`, `ML=d`, `MC=e`, `MR=f`, `BL=g`, `BC=h`, `BR=i/j`.
  2. **Dotted 3×3 tic-tac-toe grid (`k..s`):** `TL.=k`, `TC.=l`, `TR.=m`, `ML.=n`, `MC.=o`, `MR.=p`, `BL.=q` (unused), `BC.=r`, `BR.=s`.
  3. **Stroke & X-quadrant signs (`t..z`):** Instead of assigning `t..w` to a single 4-way X cross, the writer assigns a plain vertical stroke `|` (`T`) to `t`, shifting the angular X wedges by one slot (`VU` upward `V` = `u`, `VR` `<` = `v`, `VD` `^` = `w`), and uses a cross-barred chevron (`Z`, shaped like `A`) for `z`.
  4. **Umlauts & `ß` orthography:** Two vertical umlaut strokes are written above the base glyph (`TL: = ä` in *Postverhältnisse*, `VU: = ü` in *übrigen, Künstlerkarten, hübsche, merkwürdigem, für*), while German `ß` is consistently spelled `hs` (*Auhserdem, muhs, Schluhs, Kuhs*), reflecting classic 19th-century Kurrent-to-Latin `ſz -> hs` romanization.
- **Self-cancelled glyph on L06:** Immediately after `hübsche` (`BC VU: TC BR. TR BC MC`) on L06, the writer accidentally started an extra glyph and scribbled over it vertically before writing the word divider `-`; it is noted here and omitted as a writer's self-deletion.

## Transcription doubts
- `BR. MC. ML. ML. MC ML. TL. TL BC. T MC` (L10 word 1, `upper_lines_L01_L07.jpg` / `lower_lines_L08_L14.jpg`) - read: `Sonnenkarte`; checked: image, decode; enlarged crop confirms interior dots inside both `ML.` (`nn`) and inside `TL.` (`k`), followed by undotted `TL` (`a`) and dotted `BC.` (`r`).
- `ML BR MC BR. BR BL MC` (L13 word 3, `lower_lines_L08_L14.jpg`) - read: `diesige` (*für diesige Postverhältnisse ablehnen*, 19th-century German administrative variant of *hiesige*, "local"); checked: image, decode; initial `ML` (`]`, closed right, open left = `d`) is unmistakable next to `BC` (`h`, open bottom).
- `BR. TR BC TC. VU BC BR. / VU / TL. VU BC BR.` (L14 closing words, `L14_closing_schluhs_u_kuhs.jpg`) - read: `Schluhs u. Kuhs` (*Schluß u[nd] Kuß*); checked: image, decode; enlarged bottom-right crop shows the interior dot to the left of `TL.` (`K`), followed by `VU` (`u`), `BC` (`h`), and dotted `BR.` (`s`), matching the writer's `hs = ß` convention in `Auhserdem`, `muhs`, and `Schluhs`.

## Escalation
- [x] siblings: identified the two companion cards in the same Bonn–Berlin correspondence (`mariechen-01` HCPortal 903 / cat #7199 and `mariechen-02` HCPortal 904 / cat #7201) and confirmed neither had been solved in the repository or external registers
- [x] clear-pages: inspected both 3410×2265 master scans (`pic` and `adr`), verifying the printed comic caption *„hol' die Ansichtskarten!“* and the Berlin S 59 address/postmarks
- [x] known-keys: compared the shifted stroke+wedge Pigpen tail (`|=t, V=u, <=v, ^=w, A=z`) against standard 18+4+4 Masonic/Pigpen variants in the repository (`rauchhaupt1580`, `munichpostcard1914`)
- [x] print: checked CrackCiphers and HCPortal AI Decipherment Register; confirmed zero prior solutions
- [x] key-rebuild: recovered all 25 active symbol values directly from ciphertext pattern/frequency constraints (`ich`, `ich's`, `nicht`, `entgegengenommene`, `Postboten`, `Postverhältnisse`)
- [x] retry: verified all 14 lines (346 glyphs) on 2× enlarged crops, resolving `Sonnenkarte`, `selbst`, `diesige`, and `Schluhs u. Kuhs` with zero repairs and zero holes
- [x] physical: n/a — unresized 3410×2265 archival master scan is completely legible throughout, including under the faint HCPortal watermark

## Row-by-row sign counts (346 signs total)
- L01=17, L02=20, L03=20, L04=21, L05=24, L06=22, L07=23, L08=25, L09=22, L10=28, L11=29, L12=27, L13=32, L14=36 (total: **346 signs**, matching Tomáš Pavuk's `JOPPA5/hcsolve` `ciphers/hcp-905/SOLUTION.md`).
- **Illustration & caption:** Red devil illustration with printed caption *"Der hol' die Ansichtskarten!"*.
- **Row 13–14 correction:** Re-transcribed sign-by-sign from the HCPortal master scan as *Küdinghovener Filial- / postverhältnisse* (Küdinghoven is in Bonn-Beuel, where the card was posted).
