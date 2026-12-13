# charisius1655 (Catalogue #2542) — Notes & Forensic Summary

## Provenance
- **Target:** Rigsarkivet (Copenhagen), Tyske Kancelli, Udenrigske Afdeling (TKUA), Speciel del, Nederlandene B.44 (1646–59), folder *Relationer fra Resident Peder Charisius 1655*, Arkivalieronline unit `261381`, image `441` right (`https://api.rigsarkivet.dk/ao/v1/images/48902531`).
- **Sibling key witness (100% external training source):** Paul von Klingenberg, embassy journal A (1665–1667), TKUA Nederlandene, Arkivalieronline unit `673416` (`https://arkivalieronline.rigsarkivet.dk/da/billedviser?epid=23897977#673416,95906962`), specifically marginally-glossed cipher passages on images `145` (p. 270), `349–350` (pp. 685–686), `432–434` (pp. 851–854), `450` (p. 886), `454–455` (pp. 894–896), `480` (pp. 946–947), `550–551` (pp. 1086–1088), and `650–651` (pp. 1280, 1288–1289).

## Dual Blind Transcription
- Two independent blind readers (`Reader A` and `Reader B`) transcribed image `441` from 2× split high-resolution crops without seeing Klingenberg's journal or any cipher key.
- Raw token agreement: **80/84 (95.24%)** exact match across all cipher tokens (`L09–L26`); the 4 minor discrepancies (`HBAR` vs `HBAR|XSIGN`, `103|105` vs `103`, `[DEL:?]` vs `[DEL:???]`, `d|[crossed-d]` vs `d`) were adjudicated visually at 6× zoom.
- **Paleographic note on Charisius's hooked digit `1`:** Both blind readers initially transcribed Charisius's hooked/curved `1` in four codes as `2a`, `6a`, `202`, `266` (matching the catalogue description's `2a` and `6a`). Microscope comparison against Klingenberg's Journal A confirms these are the exact Danish Chancery codes `21` (*Holland*, p. 1288–1289), `61` (*König von Franckreich*, p. 894–895), `201` (*Equipage*, p. 896), and `166` (*in*, p. 270, 894, 1088, 1280).
- **Important honesty check:** The frozen RFC 3161 holdout `verification/holdout_charisius2542.txt` (MANIFEST_v1) preserves the **raw unedited blind transcription** (`2a`, `6a`, `202`, `266`, `105`), untouched after seeing Klingenberg!

## Cipher System
- **Mixed graphic-sign monoalphabetic cipher + numerical nomenclator** used by Danish envoys in The Hague (Charisius & Klingenberg).
- **21 graphic signs** (`y=a, x=b, +=c, ≠=d, Λ=e, ⌠=f, L=g, đ/t=h, d=i/j, k-hook=k, ⊥=l, o=m, -=n, #=o, ω=p, Γ=r, H=s, q=t, φ=u/v, 7=w, z=z`).
- **Numerical nomenclator** (`1–370+`, plus `∞`-prefixed codes `∞1=Engelandt, ∞3=bey, ∞7=diesem` in Klingenberg; Charisius uses `283=bey` in L19 & L26).
- **Overlined numbers:** `105_bar` (L11) and `144_bar` (L15) carry crisp horizontal overlines in `#2542`. `105_bar` is kept separate from unlined `105` (*sondern*) and left honestly bracketed.

## Verification
- **H1 (`verification/RESULT_v1.json`, DigiCert RFC 3161 `2026-12-13T20:17:40Z`, commit `942ceca6480`):** Applying the 100% Klingenberg-derived graphic alphabet + articles (`6=der, 10=die`) blindly to the raw unedited dual-blind transcription of `#2542` against `lang/lexicons/de.json.gz` (`min_word=4, min_groups=2`):
  - `coverage = 0.6429`, **`lex score = 0.8226`** vs 200 shuffled controls (best `0.5000`, mean `0.2217`), **`z = +5.59`**, **`0/200`** controls at or above, bar `0.75` → **`VALIDATED`**.
- **Mechanical replay (`verify_replay.py`):** **77/83 (92.77%)** non-deleted tokens decoded strictly from Klingenberg Journal A (0 parameters fitted on `#2542`); 6 honest residual tokens (`105_bar, 145, 283x2, 272, 142`).
