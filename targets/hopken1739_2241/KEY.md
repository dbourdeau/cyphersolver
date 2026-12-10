# Key Structure — Höpken & Carleson, Constantinople (`#2241`, 1738–1741)

Catalogue `#2241` (`Riksarkivet Diplomatica Turcica SE/RA/2119/2119.1/I/9/23`, `R0003592`) explicitly documents **two distinct cipher systems**, both solved here:

## System 2 — Bare 3-Digit Swedish Monoalphabetic Cipher (`100–181`, `img_265`, 17/28 Feb 1739)
A compact 18-letter Swedish 3-digit substitution cipher with systematic superscript diacritics and occasional nomenclator codes:
- **18 base letter codes (`key_sys2.tsv`):** `100=t, 103=f, 104=h, 106=b, 108=n, 111=g, 115=p, 116=d, 119=o, 121=i/j, 123=r, 125=l, 135=e, 140=k, 152=m, 154=a, 155=s, 181=u/v/w`.
- **Deterministic diacritic rules:**
  - Overbar `¯` = geminate double consonant (`100¯ = tt`, `108¯ = nn`, `115¯ = pp`).
  - Ring `°` above `154` = `å` (`154° = å`, in *någet*, *på*).
  - Umlaut/tick `"` or `'` = front vowel shift (`154"/154' = ä`, `119"/119' = ö`, `181"/181' = y`).
- **2 single-occurrence nomenclator holes (strictly excluded from `key_sys2.tsv`):**
  - `168` (`om [168] begynner någet` → `{Sverige/vi}`),
  - `105` (`en konfederation i [105]` → `{Polen}`, matching line 4 *"ang:de Polen"*).

## System 1 — 4-Digit Syllabic Nomenclator (`1000–1750`, `img_037` et al.)
The shared **Höpken–Carleson 4-digit French/Swedish syllabic nomenclator** (`1000–1750`, also used in sister volumes `I/9/20` `R0003581` [1735–37] and `I/9/21` `R0003582` [1739–41]). Every entry in `key_sys1.tsv` (**248 entries**) is strictly period-witnessed (`W`) from contemporary interlinear decipherments (`R0003581`, `R0003582`, and `R0003592` glossed leaves `97`, `145`, `157`, `183`, `235`, `366`), with **0** context-inferred entries.
