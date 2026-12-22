# Fritz Salmen to Franziska ("Fränz") Braun, Dortmund Postcard (18 October 1901; Catalogue #7179 / HCPortal 1087)

Status: read (29 of 29 cipher words read verbatim, `1.000`; 129 cipher units, 0 holes; `first_break: false`, `read with known key`). Completes and corrects the partial reading published in the HCPortal AI Decipherment Register (`HCPortal_FritzSalmen_20_report.pdf`, 3 November 2026) under the shared 25-letter `I/J=9` Dortmund numerical alphabet published by `offgramercy` (8 September 2026) and documented in sibling targets `salmen1901` (#7176) and `salmen1902` (#7177).

## 1. Archival Context & Prior Art Audit
- **Object:** Chromolithographed *Gruss aus Dortmund* postcard (`cpc_1901-10-18_DE_Dortmund_DE_Hier_fritzsalmen-20`, HCPortal `1087`, Tobias Schrödel collection), postmarked `DORTMUND 1 18.10.01 8-9N`, addressed locally to *Fräulein Franziska Braun, Hier, Karlstr[aße] 5*. Unlike most cards in the Salmen dossier (sent by Franziska Braun to Fritz Salmen), this card travels in the **reverse direction**, written and signed by Fritz Salmen (`6-17-9-19-25 = Fritz`) to `Fränz` (`6-17-1̈-13-25!`).
- **Prior art (`first_break: false`):**
  1. `offgramercy` published the shared 25-letter `I/J=9` numerical alphabet (`A=1 .. I/J=9, K=10 .. Z=25`, with diaeresis dots placed directly over the vowel number `1̈=ä, 14̈=ö, 20̈=ü` and periods terminating each unspaced digit word) on CrackCiphers problem 134 (`2026-09-08`).
  2. Eugen Antal published a partial automated transcription and reading of this card (`HCPortal_FritzSalmen_20_report.pdf`, `2026-11-03`), which recovered the greeting, closing, and L4, but misread L2 `10117195.` (`Karte`) as `[Klugheit?]`, missed L2 `711325` (`ganz`), skipped the double-underlined clear Kurrent word in L3, left L5 `4118. 751320̈719.` (`Das genügt.`) and L6 `938` (`ich`) unresolved, and left all of L7 (`aber morgen, hörst du?`) undeciphered.
- **Orthographic joke resolved (L3 *reitzend* vs. L5 *reizend*):** Inspecting the unresized **3468×2298** master scan (`media/3321/..._pic.jpg`) resolves the puzzle of why L3 embeds a double-underlined Kurrent word before `91819.` (`ist`) while L5 underlines `1759255134.` (`reizend.`) in cipher. In L3, Fritz writes **`reitzend`** in Kurrent script—with an upward `t` stem immediately preceding the `z` descender loop (`tz`)—teasing Fränz for spelling *reizend* with an old-fashioned/erroneous `tz` on her previous postcard (four months after the June 1901 *II. Orthographische Konferenz* standardized German spelling), and then contrasts it with the underlined cipher spelling **`17-5-9-25-5-13-4.`** (`reizend.`, without `19 = t`) in L5: *"Deine Karte ist ganz gut; aber **reitzend** ist sie doch nicht, sondern nur **reizend**. Das genügt."*

## Transcription doubts
- `10117195.` (L2 word 2, `cipher_panel_L1_L8.jpg`) - read: `10-1-17-19-5` (`Karte`); checked: image, decode; crossed by the `CIPHERS` arc of the HCPortal watermark, but `10` (`K`), `1` (`a`), looped German `17` (`r`), `19` (`t`), and `5` (`e`) are intact at 3468×2298 resolution.
- `751320̈719.` (L5 word 4, `L3_kurrent_reitzend_vs_L5_reizend.jpg`) - read: `7-5-13-20̈-7-19` (`genügt`); checked: image, decode; two diagonal umlaut strokes appear clearly above `20` (`ü`), followed by `7` (`g`) and `19.` (`t.`).
- `938` (L6 word 4, `L3_kurrent_reitzend_vs_L5_reizend.jpg`) - read: `9-3-8` (`ich`); checked: image, decode; sits directly under the inverted `Schrödel` text of the watermark ring (`9` + `3` + `8`), completing `Aber heute komme ich nicht,`.
- `814̈171819. 420.?` (L7 words 3–4, `L3_kurrent_reitzend_vs_L5_reizend.jpg`) - read: `8-14̈-17-18-19` (`hörst`) and `4-20` (`du?`); checked: image, decode; umlaut mark sits above `14` (`ö`), and `420.` under `OF HI` is followed by a clear question mark `?`.

## Escalation
- [x] siblings: cross-checked `targets/salmen1901` (#7176) and `targets/salmen1902` (#7177) in the same Dortmund Fritz Salmen / Franziska Braun correspondence
- [x] clear-pages: examined both 3468×2298 master scans (`pic` and `adr`), reading the clear header `D. 18/10 01.`, the double-underlined Kurrent `reitzend` in L3, and the Karlstraße 5 Dortmund address
- [x] known-keys: applied the published 25-letter `I/J=9` Salmen alphabet (`offgramercy` 2026-09-08; `antal_eugen` 2026-11-03) and verified 100% reproduction across all 29 cipher words (129 units)
- [x] print: audited `HCPortal_FritzSalmen_20_report.pdf` line-by-line, documenting all prior omissions and the L3 *reitzend* / L5 *reizend* orthographic wordplay
- [x] key-rebuild: verified zero additional homophones or exceptions beyond standard umlaut marks `1̈=ä`, `14̈=ö`, `20̈=ü`
- [x] retry: re-checked every watermark-overlaid digit group (`L2`, `L5`, `L6`, `L7`) on the unresized 3468×2298 master image (`0` holes remaining)
- [x] physical: n/a — unresized 3468×2298 master archival scan from `api.hcportal.eu/media/3321/` resolves every pencil stroke beneath the digital watermark
