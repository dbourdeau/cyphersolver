# `medici1460_2353` — Anonymous Diplomatic Letter to a Son of Cosimo de' Medici (pre-August 1464, ASF MAP CXIX 126)

- **Unsolved Catalogue:** **No. 2353** (Class A)
- **Archive & shelfmark:** Archivio di Stato di Firenze (ASF), *Mediceo avanti il Principato* (MAP), filza CXIX, doc. 126 (old c. 127), recto (`19` lines, `695` cipher tokens, bare; IIIF `A0000296.ptif`, `1120 × 827` px). No archival images are committed in this repository.
- **Date & historical re-dating:** **Pre-August 1464** (c. 1450s–1464; earlier catalogued c. 1478–1492 because the leaf was bound among Lorenzo de' Medici's key sheets in MAP CXIX). Line 5 explicitly refers to **`Cosmo uostro patre`** (*Cosimo de' Medici*, d. 1 August 1464) as living and active, addressing one of his sons (**Piero** or **Giovanni di Cosimo de' Medici**).
- **Status:** **PARTIAL (ciphertext-only key recovered)** — **140 / 161 whole cipher words (`87.0%`) pure strict `W`**, **147 / 161 (`91.3%`) `W + W_typo`** (including 7 preserved manuscript slips), and **683 / 695 tokens (`98.3%`)** decoded by **47 strictly attested key entries (`0` context-inferred entries; every entry attested `2×`–`59×`)**. Under the 95% `read` bar solely because 10 unmapped rare symbols (`8` single-occurrence hapax signs + `2` two-occurrence special/nomenclator signs, `12 / 695` tokens = `1.7%`) and 7 clerical slips are deliberately kept open rather than context-inferred.
- **Solver & credit:** Viktor Kvant (ORCID `0009-0005-3886-6007`), **Tydwerk**.

---

## Cipher System (Recovered Ciphertext-Only)

A 15th-century Florentine homophonic sign cipher over the 20-letter Renaissance Italian alphabet (`V=U`, `J=I`), with digraphs, geminates, nulls, and at least one nomenclator code:

- **Letter homophones (1–3 per letter):**
  - `a`: `rt` (39×), `fe` (26×), `3` (12×)
  - `b`: `o` (4×)
  - `c`: `h` (23×), `b` (3×)
  - `d`: `qd` (8×), `6` (6×)
  - `e`: `q3` (59×), `qb` (25×), `q` (22×)
  - `f`: `n` (8×), `lam` (4×)
  - `g`: `inf` (7×), `eq` (5×)
  - `h`: `7b` (9×), `p` (5×)
  - `i`: `4o` (31×), `bb` (14×)
  - `l`: `x` (21×), `ce` (10×)
  - `m`: `L` (15×)
  - `n`: `pl` (29×), `al` (2×)
  - `o`: `ob` (38×), `pb` (30×), `fo` (8×)
  - `p`: `pio` (16×), `9` (5×), `pi` (3×)
  - `r`: `d` (40×), `hb` (22×)
  - `s`: `7` (20×), `Lo` (3×)
  - `t`: `m` (20×), `v` (16×)
  - `u`: `phi` (15×), `sig` (11×)
  - `z`: `a` (3×)
- **Digraphs & geminates:** `ox` = `et` (12×), `zo` = `qu` (8×), `a9` = `ss` (8×), `an` = `tt` (3×), `u` = `tt` (2×).
- **Nulls (*nulle*):** `ac` (9×, appearing both mid-word in *c[ac]omo* and at clause boundaries), plus framing/padding nulls `sic` (2×: `L01`, `L19`) and `X` (2×: `L01`, `L19`).
- **Deliberately excluded from `key.tsv` (`10` symbols, `12 / 695` tokens = `1.7%`):**
  - 8 single-occurrence hapax signs: `G` (`L01 d[G]sse`), `B` (`L01 bo[B]a`), `4` (`L02 [4]ono`), `H` (`L06 [H]ia`), `pp` (`L09 que[pp]o`), `F` (`L11 e[F]etto`), `ao` (`L11 comodi[ao]a`), `hbar` (`L15 [hbar]odo`).
  - 2 two-occurrence special/nomenclator signs: `Eu` (rounded uncial `Є` at `L01` and `L16`; unidentified third-party lord whom the writer wishes to have as *"patre et signore"* with Cosimo asked to mediate — **not** Cosimo) and `E` (angular capital `E` at `L11` in `[E]pare [E] laltro`).

---

## Recovery Method & Statistical Verification

### 1. Ciphertext-Only Attack
After confirming visually that none of the neighboring key sheets in ASF MAP CXIX 115–125/127, MAP LXXII 178–188, or Gabbrielli Vol. 1 matched doc. 126, the full 19-line leaf was transcribed from 5× zoomed half-line crops. Directed left-vs-right spectral bipartite analysis separated high-frequency word/null signs (`ox`, `ac`, `eq`, `inf`, `Eu`) as broken-window barriers, and unigram-anchored Simulated Annealing over a 20-letter Renaissance Italian diplomatic 4-gram model (`672,088` characters from 15th/16th-century Italian letters in this repository) converged directly on the Florentine plaintext.

### 2. Full-Document Permutation Test (`1,000` Shuffles)
Permuting the 47 key values randomly across the 47 mapped symbols (`seed = 2353`, `1,000` trials) over the `703` decoded characters of `transcription.txt`:
- **4-gram cross-entropy (`it15_dipl`):** real **`2.9181 bpt`** vs. null **`6.0870 ± 0.1500 bpt`** — **`z = -21.13`**, `0 / 1,000` shuffles better (`p <= 0.001`).
- **Independent Italian lexicon DP coverage (`lang/lexicons/it.json.gz`, `>= 4` chars, `v→u`):** real **`87.06%`** vs. null **`19.20% ± 5.28%`** — **`z = +12.84`**, `0 / 1,000` shuffles better (`p <= 0.001`).

### 3. Independent Blind Cross-Reader Check & Pre-Registered `tools/holdout` Runs (`RFC 3161`)
Because the initial 47-entry key (`key_v1.tsv`) was recovered on the full 19-line leaf, we ran two isolated **blind** transcribers (`blind_pass1_reader_a_L12_L19.txt` and `blind_pass1_reader_b_L12_L19.txt`) on lines `L12–L19` (`259–260` tokens) using ONLY neutral shape labels from `L02, L04, L05, L07, L08` (no plaintext, no key, no language hint), achieving **`91.5%` (`238 / 260`)** raw inter-reader agreement.

To provide genuine **out-of-sample key evidence** (as requested in Round 34 review on PR #1746), we ran a deterministic, zero-leakage ciphertext-only solver (`verification/refit_L01_L11.py`) that reads **only** `L01–L11` (`437` tokens; never opens `L12–L19` or `key.tsv`) and fits the 44 symbols occurring `>= 2×` in `L01–L11` purely against the repository's Renaissance Italian 4-gram corpus (`lang/corpora/it-renaissance.txt` + `it-nunziature.txt`), froze `key_v2_L01_L11_only.tsv` with `tools/holdout/freeze.py` + DigiCert RFC 3161 (`2026-12-11T06:25:01Z`, committed before measurement), and measured it once on untouched Blind Reader A (`L12–L19`):

| Run | Key | Held-out passage | Metric | Groups | Coverage | Score | Controls best / mean | $z$ | $\ge$ real | Bar | Verdict |
|---|---|---|---|---:|---:|---:|---|---:|---:|---:|---|
| **H1** (`RESULT_v1.json`) | 47 strict entries (fitted on L01–L19, attested in L01–L11) | Untouched Blind Reader A (`L12–L19`) | `lex` (`it.json.gz`, `min_word=4, min_groups=3`) | 259 | 0.9807 | **0.7529** | 0.3440 / 0.1575 | **10.59** | 0 / 200 | 0.594 | **VALIDATED** |
| **H2** (`RESULT_v2.json`) | **44 entries refitted strictly on `L01–L11` alone** (`refit_L01_L11.py`, zero access to `L12–L19` or `key.tsv`) | Untouched Blind Reader A (`L12–L19`) | `lex` (`it.json.gz`, `min_word=4, min_groups=3`) | 259 | 0.9691 | **0.7364** | 0.4298 / 0.2231 | **7.32** | 0 / 200 | 0.6798 | **VALIDATED** |

`python3 tools/holdout/check.py medici1460_2353` → **`2 result(s) checked. result: valid`**. *(H1 tests an independent blind transcription of `L12–L19` against the full-leaf key; **H2** tests a key fitted strictly on `L01–L11` alone — with zero leakage from `L12–L19` — on that untouched blind transcription of `L12–L19`, passing both the `0.45` floor and the `+0.25` margin above the best shuffled control.)*

---

## Standalone Replay Verification

Run `python3 targets/medici1460_2353/verify_replay.py` (zero external dependencies):
- **Lines:** `19`
- **Key entries:** `47` (`0` context-inferred)
- **Tokens:** `695` total | `683` mapped (`98.3%`) | `12` unmapped (`1.7%`)
- **Words (`reading_words.tsv`):** `161` total | **`W = 140` (`87.0%`)** | `W_typo = 7` (`4.3%`) | `HOLE = 14` (`8.7%`) | **`W + W_typo = 147` (`91.3%`)**
- **`MISMATCHES: 0`**

---

## Files

- [`key.tsv`](key.tsv) — 47 strictly attested key entries (`0` context-inferred)
- [`transcription.txt`](transcription.txt) — 19-line consensus visual transcription (`695` tokens)
- [`decryption.txt`](decryption.txt) — unedited mechanical replay of `transcription.txt` through `key.tsv`
- [`reading_words.tsv`](reading_words.tsv) — exact 161-word replay table (`W` / `W_typo` / `HOLE`)
- [`reading.md`](reading.md) — Renaissance Italian diplomatic reading, English translation, and pre-1464 historical analysis
- [`translation_en.txt`](translation_en.txt) — English translation
- [`blind_pass1_reader_a_L12_L19.txt`](blind_pass1_reader_a_L12_L19.txt), [`blind_pass1_reader_b_L12_L19.txt`](blind_pass1_reader_b_L12_L19.txt) — untouched blind Pass 1 transcriptions (`L12–L19`)
- [`relabel_checks.md`](relabel_checks.md) — blind cross-reader reconciliation and visual check log
- [`verify_replay.py`](verify_replay.py) — standalone zero-dependency replay verifier (`MISMATCHES: 0`)
- [`SOURCES.md`](SOURCES.md) — archival shelfmark, IIIF link, and negative key-sheet checks
- [`profile.json`](profile.json) — structured target metadata
- [`verification/`](verification/) — frozen `tools/holdout` protocol, manifest, DigiCert RFC 3161 `.tsq`/`.tsr`, and `RESULT_v1.json`
