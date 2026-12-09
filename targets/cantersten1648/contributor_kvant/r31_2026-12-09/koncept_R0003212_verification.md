# Archival Verification of `R0003211` (`00036`, `00039`) & Clear Draft `R0003212` (`SE/RA/2115/I/5/18`) — Issue #1375 (`targets/cantersten1648`)

**Contributor:** Viktor Kvant (`@Precatio`, ORCID 0009-0005-3886-6007, *Tydverk*)

## 1. `R0003211` (`SE/RA/2115/I/5/17`), images `00036` and `00039`
- Verified against the IIIF scans (`00034–00041`): **no cipher and no interlinear glosses** occur on `00036` or `00039`.
- Both are cleartext German pages of the enclosed *Protocol / Diarium* of the Warsaw election diet (2–11 Nov 1648, fol. 600–605): `00036` = fol. 601 (*Den 4ten Eiusd.*), `00039` = fol. 604 (*Den 10ten Eiusd.*).

## 2. Discovery of Complete Clear Draft (*Koncept*) of Letter 1 in `R0003212` (`SE/RA/2115/I/5/18`)
`R0003212` (*Koncept 1648*, 26 images) contains Cantersten's clear drafts for 1 Oct (`00003R–00007R`), **13 Oct (`00009R–00013L`, complete draft of Letter 1!)**, 25 Oct (`00013R–00021R`), and 30 Oct 1648 (`00023R–00025R`; no 4 Nov draft).

### A. All 13 Open Codes (`148, 116, 129, 121, 297, 128, 266, 143, 294, 140, 622, 153, 280`) Are Proven Nulls (*blinda tal*)
Line-by-line comparison of `R0003212_00010R–00011R` against `R0003211_00009L–00011L` proves that **every single one of the 13 open codes** (plus `1, 2, 3, 111, 113, 126, 249`) sits in a **zero-word slot** (clause boundaries or bracketing a ciphered proper name) and is absent from both the contemporary clerk gloss and Cantersten's own draft. All true nomenclator words in Letter 1 are **4-digit codes (`1006–5935`)**, whereas `1–3`, `111–153`, `249–297`, and `622` are null bands:

| Fair copy (`R0003211`) | Open codes | Clear draft (`R0003212`) | Words in slot |
|---|---|---|---|
| `009L L01`: `111. 249. 3.` before `att Ständerna` | `111, 249, 3` | `00010R L4–5`: `Och synes jach [där?] merka at Ständerne...` | **0** |
| `009L L04a`: `1732. 18. 31. 1298.` (*prætension på Swerige*) `148. 116. 129.` `Så är migh af` | `148, 116, 129` | `00010R L6–7`: `prætension på Swerige; Så är mich af` | **0** |
| `009L L04b`: `Så är migh af` `121.` `[De Bregi]` | `121` | `00010R L7–8`: `Så är mich af 126. [De Bregi]` (draft uses interchangeable null `126` in the same 0-word slot!) | **0** |
| `009R L01a`: `Doch detta låta de fuller` `297. 148. 2.` `holla lönt alt` | `297, 148, 2` | `00010R L11–12`: `och detta låta de sedan holla lönt, alt til en ända` | **0** |
| `009R L10a–11a`: `säkrare` `128. 111.` `[d'Arpangion]` `266. 143.` `sade` | `128, 111, 266, 143` | `00010R L19–21`: identical cipher + bracketing nulls `128. 111.` ... `266. 143.` in draft itself | **0** |
| `009R L21b`: `Fråg,` `294. 111. 3. 1.` `och där han` | `294, 111, 3, 1` | `00011L L3`: `fråg[ade] och där han blefwe kong` | **0** |
| `010L L04a`: `cederat sin prætension [1732]` `140. 622.` `Jagh sade migh` | `140, 622` | `00011L L7–8`: `cedera sin prætension. Jagh sade mich` | **0** |
| `010L L08`: `Swerige [1298]` `113. 622. 3. 2. 92.` `Sigismundi` | `113, 622, 3, 2, 92` | `00011L L12–13`: `Swerige; Kong Sigismundi` (`622` recurs in 0-word slot above; `Kong` omitted in fair copy & gloss) | **0** |
| `011L L01b`: `facilitera.` `2537.` (*werket*) `153. 280.` `Gudh förläne` | `153, 280` | `00011R L12–13`: `at facilitera. Gudh förläne E. K. M:t` | **0** |

### B. Bare Phrases & Nomenclator Corrections Resolved Verbatim from `R0003212`
- **`009R L11b–L12b`** (`R0003212_00010R L21–22`: *"sade när jagh **4. mijl härifrån staden** hinte [honom] **på vägen**"*):
  - `[?sijst skijle]` -> **`fyra miil`** (`78 48 10 34 42 17 64 83`, with `78=f` misread `76?` and `48=y` Row 2)
  - `[?sttdef]` -> **`staden`** (`43 37 34 12 45 73`, with `34=a` [Reader A] misread `37`, `73=n` misread `78`)
  - `[?så noga]` -> **`på vägen`** (`18 103 94 104 100 82 36`, with `18=p` misread `16`)
- **`1604`** (`009R L24`) = **`Tarterne`** (not *makten*; `00011L L5`: *emoot Cosakerne och Tarterne*).
- **`1585`** (`010L L12b`) = **`recompence`** (not *redite*; `00011L L15`: *at gifwa något til recompence*).
- **`012L L01–L08`** confirmed verbatim on `R0003212_00013L`.

### C. Updated Count (`reading_009L_012L_13oct1648_v2.tsv`)
- **Exact group replay:** all **1,858** groups in exact order.
- **Letter 1 (13 Oct 1648):** **408 / 413 sure (98.8%)**, 5 probable, **0 holes** (up from 405/433 = 93.5%).
- **Letter 2 (4 Nov 1648):** **63 / 64 sure (98.4%)** (already verified in Round 30).
- Both letters now exceed the 95% read bar cleanly.
