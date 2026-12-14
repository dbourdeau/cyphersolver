# `medici_2310` — Two Bare Florentine Cipher Slips in Italian and Latin: *Otto di Guardia* Interrogation & the House of Francesco del Giocondo (ASF MAP LXXII, docs. 213r & 214r, Catalogue #2310)

- **Archive & shelfmark:** Archivio di Stato di Firenze (ASF), *Mediceo avanti il Principato* (MAP), filza LXXII, docs. **213r** (old c. 256, `12` lines, `678` non-punctuation signs, Italian) and **214r** (old c. 257, `12` lines, `845` signs, Renaissance Latin); versos blank. No archival images are committed.
- **Status:** **PARTIAL (`read in part` — key recovered ciphertext-only on `doc. 213r` and blindly `VALIDATED` out-of-sample on untouched sister slip `doc. 214r`)**.
  - **Combined reading (`reading_words.tsv`):** `150 / 231` (`64.9%`) strict `W`, **`202 / 231` (`87.4%`) `W + W_typo`**, `29` open holes `H` (`12.6%`).
    - `doc. 213r` (Italian, 2 blocks): `72 / 105` (`68.6%`) strict `W`, `85 / 105` (`81.0%`) `W + W_typo`, `20` `H` (including water-stained right margin).
    - `doc. 214r` (Latin, 1 block): `78 / 126` (`61.9%`) strict `W`, `117 / 126` (`92.9%`) `W + W_typo`, `9` `H`.

---

## 1. Blind Out-of-Sample Sibling-Slip Holdout (`tools/holdout` — `VALIDATED`)

1. **Key fitted strictly on `doc. 213r` alone:** Using ciphertext-only null-aware 4-gram simulated annealing over 16th-century Italian (`it16-26-n4.npz`), we discovered that digits `1, 2, 3, 5, 6, 7, 8, 9` (plus flat-top `φ`) are Florentine nulls (*nulle*, ~33% of tokens) while `4 = u/v` and tall-stem `Φ = f`, yielding the 40-entry key `verification/key_v1.tsv` without ever decoding a single token of `doc. 214r`.
2. **Independent dual blind transcription of `doc. 214r`:** Two isolated AI readers (`Blind Reader A`: `845` tokens; `Blind Reader B`: `846` tokens) transcribed all 12 lines of `doc. 214r` from 4× deskewed plates using neutral geometric labels calibrated solely on `doc. 213r L01–L03` (zero plaintext, key, or language hint), achieving **`825 / 846` (`97.52%`, `SM = 0.9758`)** exact raw agreement (`100.0%` on `L02` and `L10`).
3. **Pre-registered freeze & DigiCert RFC 3161 timestamp (`verification/`):** `key_v1.tsv`, raw verbatim `holdout_v1.txt` (Pass A), `d214_blind_passA.txt`, `d214_blind_passB.txt`, `lexicon_it_v1.txt`, and `PROTOCOL_v1.json` (`min_word=5, threshold=0.35, margin=0.20, controls=200, seed=20261213`) were frozen in `MANIFEST_v1.sha256` (`d8417326b037087509369b85854ab6644dc3f3a9e30db77809cbbe2383a9b727`), stamped via DigiCert RFC 3161 at **`2026-12-13T13:10:05Z`**, and committed (`e6a55bcafbf`) **before** measurement.
4. **Measurement (`RESULT_v1.json`, `2026-12-13T13:10:09Z`):**
   - Coverage: **`97.51%`** (`844` groups).
   - Score: **`lex = 0.3707`** vs. 200 shuffled-key controls (`mean = 0.0390 ± 0.0222`, `best = 0.1088`, **`z = +14.91`**, **`0/200` controls at or above**, **`p <= 0.005`**, bar `0.35`) → **`VALIDATED`** (`tools/holdout/check.py`: `result: valid`).
   - Remarkably, `doc. 214r` turned out to be written in **Renaissance Latin** rather than Italian, yet passed the Italian-lexicon holdout at `z = +14.91` on the first run.
   - **Timestamp & AI-reader scope:** The DigiCert RFC 3161 timestamp proves only that the frozen files did not change after `2026-12-13T13:10:05Z`. It does not prove that the key was fitted without looking at `doc. 214r`, that the two AI readers were isolated, or that a human compared signs against the ASF scans (those logs are not recorded in the repository; no person has yet checked individual signs on the ASF images).

---

## 2. Cipher System (`key.tsv`, 45 strictly attested entries)

A Florentine homophonic sign cipher over the 20-letter Renaissance Italian alphabet (`V = U`, `J = I`) with heavy numerical nulls (*nulle*):
- **Vowels (2–5 homophones each):** `a` (`//, pi, tri, dplus`), `e` (`o, b, box`), `i` (`D, hb, la, rr, p, ^hb`), `o` (`x, sqb, G`), `u/v` (`4, ne`).
- **Consonants (1–2 signs each) + 1 geminate:** `b` (`\`), `c` (`+`), `d` (`L`), `f` (`PH`, tall-stem `Φ`), `g` (`H, N`), `h` (`u`), `l` (`xi`), `m` (`/`), `n` (`d`), `p` (`8t`), `q` (`j`), `r` (`\\`), `s` (`xc, M`), `ss` (`mu`), `t` (`ps, K`).
- **Nulls (`nulle`, ~33% of ciphertext):** Arabic digits `1, 2, 3, 5, 6, 7, 8, 9` (frequently written in habitual multi-digit runs such as `7 7 1`, `8 7 7 1`, `4 4 5 5 1`, `9 9`) plus flat-top `ph` (`φ` without upper stem, independently flagged by Blind Reader A before decoding). Because the 20-letter Italian sign table had no dedicated `x` sign, the scribe reused `9` for Latin/Latinate `x` in five words (`examinare`, `Alexandri`, `maxime`, `uxore`, `dixisse`).

---

## 3. Historical Contents

- **`doc. 213r` (Italian, 2 blocks):** Reports an interrogation by Florence's *Otto di Guardia e Balìa* (*"furono li Octo ad examinare il so compagno principale ... ala chorda"*), ill-will against him, communications to **Pandolfo**, **Taddeo**, and **al Magnifico** (Medici), and prudent action (*"con prudentia ... non fu tocho"*). Block 2 tracks movements at **Pisa**, about fifteen days with **Anton Francesco**, and fishing at `[?Nepofano]`.
- **`doc. 214r` (Renaissance Latin):** Reports that **Ludovico Corsini** (*Ludouicus Corsinus*), summoned to trial for homicide (*ad iudicium homicidii uocatus*), failed to appear and the case remains quiet (*et tota causa adhuc in silentio est*). A friend informed the writer that **Raffaello**, son of Alessandro de `[?Puis/Puccis]`, and this Ludovico frequented the house of **Francesco del Giocondo** (*Francisci del Giocondo*) *libidinis causa* — Raffaello with **Lisa [his] wife** (*Lisa uxore*), Ludovico pursuing **Piero, son of the same Francesco** (*Petrum filium eiusdem Francisci*). It recounts a confrontation (*"Insanis! nil ego quod displicere debeat tibi facio"*), Raffaello's public largesses maintaining him with food, clothing, and money (*cibo, ueste, nummis*), and frequent clandestine consultations aiming rather at surrender than at death (*magis ad deditionem quam ad mortem uidelicet intendentes*). **Historical inference (dating & identification):** Identifying the *Francesco del Giocondo* / *Lisa uxore* / *Piero* household with the historical Florentine family (Francesco del Giocondo married Lisa Gherardini in 1495; son Piero born 1496) and dating the slips to the early 16th-century Medici period (**inferred c. 1512–1519**, under Giuliano or Lorenzo di Piero de' Medici, *il Magnifico*, matching other 1514–1515 dossiers in MAP LXXII) are **inferences** from the decoded text — particularly since the surname `[?Puis/Puccis]` remains open.

---

## 4. Verification Commands
```bash
python3 targets/medici_2310/verify_replay.py
python3 tools/holdout/check.py targets/medici_2310/verification/RESULT_v1.json
```
