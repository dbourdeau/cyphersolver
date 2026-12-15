# Solution: Lead 2260 — Consul J. A. Molinari's Unsegmented French Cipher from Tunis (1765–1770)
**Archive:** Riksarkivet (Sweden), *Diplomatica Turcica, bihang Tunisica*, `SE/RA/2119/2119.7/2` (`R0003585`, Public Domain Mark)  
**IIIF:** `https://lbiiif.riksarkivet.se/arkis!R0003585_00172/full/max/0/default.jpg` (blind held-out), `_00364` & `_00366` (7 July 1770 original & duplicate).  
**Credit:** Viktor Kvant (`@Precatio`, *Arcana regni* / *Chifferverkstad*)  
**Tools:** Independent dual-reader transcription across 19 full-res IIIF crops (`13,350 / 13,361 = 99.918%` digit agreement; 13/19 crops 100.00% exact), zero-seed automated anchor detection + semi-Markov syllable/word EM (`skript/tunis_1765.py`), 1,000-permutation tests, AI vision/text assistance verified against Riksarkivet IIIF scans.

## 1. Key Architecture & Null Digits (Disproving Lead 2314's Single-Code Hypothesis)
- **Self-synchronizing unsegmented 3-digit French syllabary/nomenclator with `{0, 9}` single-digit nulls:** All regular 3-digit codes lie strictly in `[1–6][1–9][1–7]` (zero never appears inside a code; plus block marker `698` and period marker `255`), while single digits **`0`** and **`9`** act as freely inserted nulls at code boundaries (entropy drops from `8.804` bits → `7.341` bits upon stripping `{0, 9}`).
- **Direct paleographic proof from original `00364_R` vs. Chancery duplicate `00366_R` (7 July 1770):**
  - `L04–L05`: `...314 9 122...` (`00364_R`) vs. `...314 122...` (`00366_R`) — `9` freely omitted.
  - `L06`: `...32687 09 114...` (`00364_R`) vs. `...32687 90 114...` (`00366_R`) — `09` ↔ `90` swapped.
  - `L08`: `...537 0 244...` (`00364_R`) vs. `...537 244...` (`00366_R`) — `0` freely omitted.
  - `L10`: `...665 364 275` (`00364_R`) vs. `...665 364 90 275 7860` (`00366_R`) — `90` inserted + trailing nulls `7860`.
- **Distinct from Morocco (`R0003632`, Lead 2314):** Molinari's Tunis cipher is French with `{0, 9}` nulls; Wulf/Wenström's Morocco cipher is Swedish with pure 3-digit `100–799` codes and no nulls.

## 2. Zero-Seed Reconstruction & Blind Held-Out Results (289 Codes)
- Reconstructed with **zero manual seeds** (`22` auto-detected anchors → `148` aligned sub-blocks, `3,108` codes, `289` reconstructed values in `nyckel_tunis_1765.tsv`, including whole words `296=consul`, `655=avoir`, `675=article`, `476=envoye`, `137=point`, `496=votre excellence`, `665=autori`).
- **Gate A (100% blind held-out `R0003585_00172_L + 00172_R`, `360` codes, `99.2%` coverage):**
  - **`SM = 0.9441`** vs. 1,000 random key permutations `0.1542 ± 0.0389` (max `0.2586`) → **`z_SM = +20.28` (`1,000/1,000` beaten)**.
  - **`fr17 bpt = 2.7301`** (ground truth `2.3752`) vs. 1,000 permutations `5.2085 ± 0.2127` → **`z_bpt = +11.65` (`1,000/1,000` beaten)**.
- **Honest finding on visually "bare" bottom rows (`00364_R`, `00150_L`, `00156_L`, `00133_R`):** Blind decoding (`fr17 = 3.0387 bpt`, `z = +7.59`, `1,000/1,000` beaten) proved these trailing digit rows are **line-lag continuations** of the tighter interlinear French gloss written above them (e.g., 6 gloss lines over 10 cipher lines on `00364_R`), NOT unread separate messages.

## 3. Correction of a 256-Year-Old Reversed Mistranslation in Stockholm (7 July 1770, `00364_R` / `00366_R`)
During France's naval blockade and bombardment of Tunisia in July 1770, Molinari reports on friction between the Bey and the Divan:
- **Stockholm clerk's interlinear gloss (`00364_R L04–06`):**
  > *"Deja le public Se plaint et le Divan encore plus de ce qu'il n'a pas eté consulté dans les formes requises : C'est qu'il n'est point consideré et que le Bey **manque d'autorité**."* ("...and that the Bey **lacks authority**.")
- **Exact code-by-code decryption of both `00364_R L10` and duplicate `00366_R L10`:**
  `142` (`et`, 48×) · `673` (`que`, 58×) · `123` (`le`, 62×) · `331` (`be`, 9×) · `155` (`y`, 33×) · `517` (`a`, 20×) · `384` (`to`, 11×, conf `0.99`) · `594` (`ut`, 8×, conf `0.86`) · `557` (`e`, 43×, conf `0.86`) · `617` (`l`, 50×, conf `0.92`) · `665` (`autori`, verified 2× on `00149` in `grande autorité` / `l'autorité des Algeriens`) · `364` (`te`, 48×) · `275` (`e`, 44×):
  > ***"...c'est qu'il n'est point consideré et que le Bey a toute l'autorité."***
- **English translation:** *"...already the public complains, and the Divan even more so, that it has not been consulted in the required forms: that is because it is not respected at all, and because the Bey **holds all authority**."* (The Stockholm clerk inverted the political meaning 180 degrees.)
