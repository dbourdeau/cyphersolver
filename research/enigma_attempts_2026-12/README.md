# Attempts on two Enigma entries of the catalogue, 6226 and 12044 (December 2026)

Scan notes and searches without a result, sent in by Bryce Adams (https://bryce.se) in issue #5215 on 30 December 2026, CC BY 4.0, made with AI assistance (Antigravity / Gemini). The text below is his. **The searches were not repeated**, so a key that he excludes is excluded by his report only.

**One check of the scan (AI agent for the maintainers, 30 December 2026).** The [form of no. 53](https://www.cryptocellar.org/bgac/spruch/28061941-053-in.pdf) was opened at eight times its size. The form has 107 boxes after the Kenngruppe, with two dots, as he counts. We cannot confirm his change in group 16: the third letter looks to us like the *x* at the start of the same group (two crossed strokes), and not like the *d* of *smrdd* or *jgpdd*, which has a curved top. So XHXRQ stands, as CryptoCellar has it, with *d* as a doubt; both should be tried. The fifth letter of group 9 is written over another one, as he says. The frames of roll 3844 were not opened again.

## 1. Catalogue `6226` — German Army Enigma Nr. 53 (`RXPSB`, 28 June 1941)

### 400%-Zoom Paleographic Scan Audit (300-DPI PDF)
- **Ink correction (`Group 16, pos. 3`, body index `72`):** CryptoCellar transcribes `xhxrq`, but at 400% zoom on the original 300-DPI scan the third letter is unmistakably **`d`** (**`XHDRQ`**), matching the backwards-`∂` cursive `d` used throughout the form (`rdhlu`, `smrdd`, `jgpdd`, `ed`), not `x`.
- **Two genuinely ambiguous pencil boxes:** `Group 9, pos. 5` (`igygy`, body index `39`: overwritten `y`/`q`/`f`) and `Group 19, pos. 2` (`jgpdd`, body index `86`: `g` with tick vs. `q`).
- **Two silent character drops (`112` boxes vs. `114` header):** The form carries `5` Kenngruppe boxes (`RXPSB`) + `107` body boxes (`105` letters + `2` explicit reception dots at `gx·we` [idx `17`] and `unu·t` [idx `103`]), leaving `2` silent drops against the declared `114`-letter preamble (`(1020) - 114 - ZDN QMF -`). The clean 85-letter dot-free tail `WEOUB...XMUNU` (`idx 18..102`) is immune to any phase shift at `gx·we` or `unu·t`.
- **Ink-corrected 107-slot body string:**
  ```text
  RDHLUZNUQXTFYJJGX-WEOUBHLKSCGYMUTUPIGYGYGANNMPMQGASEQGTMLGHTUAFAMSMRDDXHDRQOQAZLGWTUHJGPDDFJLUCMXXYMUNU-TED
  ```
- **Same-day sibling checked (`28.06.1941 Nr. 52 AFKZT`, `N.F. -> Ib`, `0840 - 124 -`, no indicator):** Visually audited at 300 DPI (`124` crisp letters, `0` dots, `2` `J`s, even-aligned double `BB` at pos. 120–121 ruling out Truppenschlüssel/Playfair).

### Negative Cryptanalytic Space Exhausted (`0` German Hits)
- **Published 1941 keys & error neighborhoods:** All `47` Steckerboards (`46` CryptoCellar 1941 boards + `NO_PLUGS`) × `60` orders × `17,576` starts (`UKW-B`, plus `UKW-A/C` priority boards); `1,249` plugboard perturbations (`1,024` plug-omission subsets + `225` 1-/2-plug edits), all `17,576` Ringstellungen × 4 indicator modes, and all 1-char deletions / 1- & 2-char insertions on `27.06`, `01.07`, `05.07`; plus Naval rotors `I–VIII` (`336` orders).
- **Turing–Welchman Bombe (`60/60` orders, `UKW-B`):** `20,300+` menus on `6226` (`107` & `109` `gx---we`) and `17,567` menus on `AFKZT_124` covering `turns=0`, 1-garble `dropone`, `turns=1 min_c0=2`, and `turns=1 min_c0=1` (calibrated live on real `06.07 Nr. 108 ABAHP`, recovering 10/10 exact plugs in `4.4s`).
- **Calibrated low-IC Army blind sweeps (`step_t0 = 1`, `223.0M` full rotor states across Waves 1+2):** Leave-out calibrated to recover real `LYASO_138` (`IC=0.0636`, 10/10 exact plugs) at rank `#1 / 456,976` and converge down to `L = 81–85` (`LYASO_85`, `NOEGP_85`, `ABAHP_81`). Achieved **60/60 `UKW-B` orders** on all five hypotheses (`6226_TAIL85`, `6226_TAIL85_MASKED`, `6226_109` `gx---we`, `6226_107`, and `AFKZT_124`), plus internal left-wheel double-steps `DS1–DS3` (`32` non-clashing orders vs. `27.06 = 352`) and **`UKW-C`** (`60/60` on `6226_TAIL85`, `32` non-clashing on `AFKZT_124`).

---

## 2. Catalogue `12044` — NARA T1022 Roll 3844, `ff. 342 & 345` (Tokyo / Norddeich, 9 & 17 May 1941)

### Archival Attribution & Scan Audit (`ff. 340–352`)
- **Network identification:** Surrounding frames `f. 341` (`Mar.Att. 365`, 9 May `1616 MGZ`), `f. 344` (`Mar.Att. 377`, 12 May `1616 MGZ`, bearing the MNO note **`Kurzsignal von Schiff 36`** = auxiliary cruiser HSK *Orion*), and `f. 347` (`Mar.Att. 351`, `"zur Vermeidung Gefährdung DJ"`) identify `f. 342` (`Mar.Att. 369`, 9 May `1635–1641 MGZ`, `99 Gruppen mit DJ beginnend`, `"Gruppenzahlangabe fehlt"`) as traffic on the Kriegsmarine **`Schlüssel M — Außerheimische Gewässer`** (later *Aegir* / British *Pike*) Indian Ocean/Pacific *Hilfskreuzer* network — unbroken by Bletchley Park throughout WWII, with no published May 1941 daily keys (distinct from *Heimische Gewässer* / *Dolphin* captured from *U-110* on 9 May 1941).
- **Cipher-type confirmation:** Both `f. 342` (`ILNR CBYX ... ILNR CBYX`) and `f. 345` (`RLGK ODKZ ... RLGK ODKZ`) carry identical opening and closing bigrammed 4-letter indicator groups, confirming May 1941 Kriegsmarine `Schlüssel M` (`M.Dv. 32/1`, Enigma M3).
- **`f. 345` Morse-split catch (`Mar.Att. 399`, 17 May `1536 MGZ`, 23 groups):** Group 6 is typed as a **5-letter group `XNEIT`** — a classic CW Morse split error (`NE→D`, `EI→S`, or `IT→U`), directly paralleling Berlin's own diagnosis on `f. 350` (`Mar.Att. 410`: `P` misread as `AN`).
- **`f. 342` gap structure:** `380` body slots (`351` valid letters + `29` `-` dashes across two multi-group Bolinas-Radio fades of `15` and `10` chars plus 3 intra-group dashes `LUC-`, `ON--`, `-NLR`, and 3 overstrikes `CARS`/`ERQT`/`ZDEU`), `IC = 0.04072`, `0` repeated 4-letter groups, `0` cross-depth vs. `f. 345`. Clean multi-group-fade-free tail (`G37–G97`, `tail242`) has `238/242` valid letters.

### Negative Cryptanalytic Space Exhausted (`0` Genuine Breaks)
- **0-plug exhaustive:** All `672` M3 rotor orders (`I–VIII`, `UKW-B` + `UKW-C`, `11.8M` states) on `f. 342` & `f. 345`.
- **Blind M3 Prose (`tail242`, Blood v5.1):** **336/336** orders × full multi-double-step grid on **`UKW-B`** (`top_k=150k, err=3%`) and **336/336** orders on **`UKW-C`** (`top_k=180k, err=5%`), plus high-sensitivity full `body380` (`UKW-B`, `top_k=250k, err=8%`, `t1a` `420` order-slices).
- **Turing–Welchman Bombe (`336/336` orders, `UKW-B` & `UKW-C`):** `OFFIZIERXOFFIZIER` (both messages, both reflectors) + 14 SKL / *Hilfskreuzer* openings.
- **Mod-4 Codebook Mode (`tail244` group-aligned, Blood v5.2):** **336/336** orders × full multi-DS grid (`UKW-B`, `top_k=120k`).
- **Best archival next step:** Locate the simultaneous **Norddeich reception copy** referenced on `f. 342` (or `KTB Skl` Teil A Bd. 21 / *Schiff 36* *Orion* signal logs for 9 & 17 May 1941) to fill the 29 Bolinas-Radio fade gaps and check for a `±1` Morse-split shift inside `LUC-`/`ON--`/`-NLR` or *Offizier* double-encipherment.
