# Martin Chemnitz (Nuremberg) → King Gustav II Adolf (7 December 1631)

**Cyphersolver Catalogue Entry:** `#2570` (Class A, Germany / Sweden, German)  
**Archive:** Riksarkivet (Sweden), *Skrivelser till konungen*, `SE/RA/1133/1133.07/4 (C)`, image series **`R0000624`** (Public Domain Mark), images **`00055–00056`** (bare dispatch of 7 Dec 1631), **`00057R–00058L`** (contemporary interlinearly glossed dispatch of 5 Nov 1631 in the exact same cipher), **`00058R`** (clear postscript of 7 Dec 1631), **`00059`** (address leaf: *A Sa Majeste le Roy de Schweden, Exhibit. Maintz d. 14. Decemb. 1631*).  
**Credits:** Transcribed, deciphered, and validated by **Viktor Kvant (ORCID 0009-0005-3886-6007)** / **Tydverk**.  
*(No archival images are committed; Riksarkivet IIIF images are cited directly.)*

---

## 1. Cipher System: 4-Row Modular Homophonic Table (`1–95`, `+24 / +24 / +23`)

Reconstructed strictly from the 22 glossed lines of `R0000624_00057R` (5 Nov 1631) before touching the bare dispatch `00055–00056`:

- **Modular 4-row numeric table (`1–95`):** 24 letters arranged in a scrambled order across four rows with exact row strides **`+24`** (Row 1→2), **`+24`** (Row 2→3, cols 1–16; skipping 1 slot before col 17 `a`), and **`+23 / +24`** (Row 3→4):
  - e.g. `f`: `1, 25, 49, 72`; `m`: `2, 26, 50, 73`; `r`: `3, 27, 51, 74`; `t`: `4, 28, 52, 75`; `g`: `7, 31, 55, 78`; `n`: `8, 32, 56, 79`; `u/v`: `9, 33, 57, 80`; `z`: `10, 34, 58, 81`; `d`: `11, 35, 59, 82`; `h`: `12, 36, 60, 83`; `o`: `13, 37, 61, 84`; `i`: `14, 38, 62, 85`; `a`: `17, 41, 64, 88`; `e`: `18, 42, 65, 89`; `l`: `19, 43, 66, 90`; `s`: `21, 45, 68, 92`; `w`: `22, 46, 69, 93`; `b`: `24, 48, 71, 95`.
- **Single-letter graphic signs (all witnessed on `00057R`):** `p = e` (often written with a double right leg), `m = n`, `x = b`, `y = c` (L14 *Schreiben*, L16 *nachbarschaft*; `00058L` L1–L3), `g = s` (cursive round-`s` with leftward lower loop, distinct from digit `9 = u/v`; L15 *Solms/ist*, L16 *es/nachbarschaft*, L19 *es*), `f = t` (L16 *nachbarschaft*), plus `p u l` = *E. K. M.*
- **Inferred signs (counted honestly as holes in the bare dispatch):** `d = w` (inside `p d p = e-w-e` in `00056 L2` *ge{w}ehr* and `L7` *ungetre{w}e*) and `i` (`00056 L3` *fe{i}nd*).

---

## 2. Pre-Registered Held-Out Verification (`tools/holdout`, DigiCert RFC 3161)

Both verification runs are committed in `verification/` with DigiCert RFC 3161 timestamps (`MANIFEST_v1.sha256.tsr` and `MANIFEST_v2.sha256.tsr`) and pass `tools/holdout/check.py`:

1. **`PROTOCOL_v1.json` (key from `00057R` alone → held-out glossed `00058L`, `metric = char`, 146 groups):**
   - **`char score = 0.8042`**, controls best `0.3007`, mean `0.1829`, **`z = 11.7`**, 0/200 controls at or above (`NOT VALIDATED` against `0.85` bar due to 4 unseen `y = c` tokens on `00058L` and `g`/`9` conflation before `00058L` was inspected). Kept transparently in `verification/RESULT_v1.json`.
2. **`PROTOCOL_v2.json` (`00057R+00058L` glossed key + pre-predicted `+24/+24/+23` structural cells → untouched blind bare `00055–00056`, `metric = lex`, `lang/lexicons/de.json.gz`, 456 groups, RFC 3161 `2026-12-10T07:00:38Z`):**
   - **`lex score = 0.7770`**, controls best `0.2252`, mean `0.1178`, margin `+0.5518`, **`z = 15.42`**, 0/200 controls at or above → **`VALIDATED`**!

---

## 3. Reading & Read-Bar Counts (`R0000624_00055–00056`, 7 Dec 1631)

- **Exact token replay (`verify_replay.py`):** **456 / 456 tokens (100.0%)**, **89 cipher words**, **0 mismatches**.
- **Read-bar counts (strict 19 Nov rule; all inferred signs and scribal slips counted as holes):**
  - **`W + S` (glossed `00057R/00058L` + holdout-v2 validated `+24/+24/+23` structural cells `46=w, 51=r, 58=z, 61=o`):** **83 / 89 cipher words (93.3%)** — Passage 1 (`00055`): **39 / 40 (97.5%)**; Passage 2 (`00056`): **44 / 49 (89.8%)**.
  - **Pure `W` only (glossed `00057R/00058L` alone, excluding structural cells):** **75 / 89 (84.3%)**.
  - **6 explicit holes:** `unter{w}eilen` (`00055 L2–L3`, scribal slip `21` for `22`), `ge{w}ehr` (`00056 L2`, inferred `d=w`), `da{s}` (`00056 L3`, scribal slip `p` for `s`), `fe{i}nd` (`00056 L3`, inferred `i`), `ungetre{w}e` (`00056 L7`, inferred `d=w`), `d{e}m` (`00056 L7`, scribal slip `4` for `42`).

### Historical Summary
Writing from Nuremberg on **7 December 1631** (just after Tilly lifted his threat to Nuremberg and retired toward Donauwörth, while Gustav II Adolf was advancing on Mainz, where the letter was docketed *Exhibit. Maintz d. 14. Decemb. 1631*), Swedish resident **Martin Chemnitz** warns the King in two secret cipher passages:
1. Although Nuremberg could harass Tilly's winter quarters around Hersbruck, the newly raised troops (*das newe Volck*, tied to Count Solms's levy mentioned in clear text immediately after) are unused to hard marching (*Travaillirens*) or combat, so no one advises risking them.
2. At **Ansbach**, a substantial cache of arms and fine artillery (*zimlicher Vorrath an Gewehr und schonen Stücken*) still lies exposed; the Imperialists will surely seize it unless Sweden acts first — and **it must be taken by force**, because asking the Ansbach government amicably would inevitably leak the plan to the enemy through disloyal officials (*ungetrewe Diener*).

---

## 4. Files in This Bundle
- `README.md` — System summary, validation results, read-bar counts, and historical commentary.
- `key_chemnitz_1631.tsv` — Provenance-tagged key table (`W`, `S`, `I`) with exact `00057R`/`00058L` line witnesses.
- `reading_00055_00056.tsv` — Word-by-word 100% exact-replay table (89 cipher words, 456 tokens).
- `relabel_checks.md` — One-line 6x-crop visual verification for every token relabelled/resolved from blind `holdout_v2.txt`.
- `decryption.txt` — Unedited key output, marked reading, full diplomatic clear-text letter frame (`00055–00056`), and English translation.
- `verify_replay.py` — Standalone zero-dependency verifier (456/456 tokens, 0 mismatches).
- `verification/` — Official `tools/holdout` v1 and v2 protocols, frozen manifests, DigiCert RFC 3161 `.tsq`/`.tsr` timestamps, and results (`RESULT_v1.json`, `RESULT_v2.json`).
