# dfs1964 — Governor Raymundo Abarca Alarcón to Subsecretario Luis Echeverría (Chilpancingo, 5 November 1964; Catalogue #5467)

Decoded by **Viktor Kvant** (ORCID `0009-0005-3886-6007`, **Tydverk**).

## Summary

**Catalogue #5467** (Class A; *Dirección Federal de Seguridad*, caja `2851-A-60-10-08 a 69-05-20`, archive item `42550`, images 15–19 / pencilled folios 18–22; Telégrafos Nacionales urgent circular `I-396`, Chilpancingo, Gro., 5 November 1964) is a five-page, 100-line, **2,108-group** encrypted political intelligence telegram from Guerrero Governor **Dr. Raymundo Abarca Alarcón** to Acting Secretary of Gobernación **Lic. Luis Echeverría Álvarez**.

It is enciphered in the 1964 Mexican **Secretaría de Gobernación `CLAVE CIRCULAR`** — a **4-strip modular 2-digit homophonic substitution (`01–99`)** mapping the 26-letter Spanish telegraph alphabet (`A–Z`, with `Ñ` enciphered as `N`) across four cyclically shifted strips (`01–26`: `A=04`, `27–52`: `A=33`, `53–78`: `A=60`, `79–99`: `A=93`).

- **Strictly period-witnessed key (`key.tsv`):** **84 of the 86 entries (`W`)** are directly witnessed across 8 contemporary cipher+clear sibling telegrams in the same archive folder (`item 42550`, covering Guanajuato/Coahuila, Nuevo León, Tamaulipas, Guerrero, Michoacán, Tabasco, Colima, and Oaxaca, 1964–Jan 1965). Only **2 entries** used in `#5467` (`42 = j` [4×] and `69 = j` [1×]) are structural (`S`) from the exact 4-strip modular progression (`J = 13, 42, 69`, where `13 = j` is directly witnessed in Oaxaca `img_45/46` *JULIO*). **Zero context-inferred entries.**
- **Token-level replay (`verify_replay.py`):** **2,108 / 2,108 tokens replayed (`0` mismatches)** — **2,100 / 2,108 (`99.62%`) strictly period-witnessed `W`**, `5` structural `S` (`42/69`), and `3` original typist length anomalies (`446`, `24234`, `227`).
- **Word-level accounting (`reading.tsv`, excluding 3 obvious telegraphist line-break dittographies):**
  - **282 / 287 Spanish words (`98.3%`) strictly pure `W`** (`225` exact clean `W` + `57` pure-`W` words containing minor original Chilpancingo telegraphist/clerk transmission slips, all documented verbatim in `relabel_checks.md`).
  - **287 / 287 Spanish words (`100.0%`) on `W + S`** (only 5 words contain structural `42=j` or `69=j`).
  - **Proposed state: `read`**.

## Pre-Registered DigiCert RFC 3161 Verification (`tools/holdout`)

Before decoding `#5467` or using the held-out Oaxaca pair (`img_45/46`), we built `verification/key_v1.tsv` (82 strictly training-witnessed `W` codes from 7 sibling pairs only), froze two manifests with DigiCert RFC 3161 timestamps (`commit 6aa5efd776`), and ran `tools/holdout/measure.py` once on each. Both tests **passed with massive margins** (`python3 tools/holdout/check.py dfs1964` → **`2 result(s) checked. result: valid`**):

| Test | Target | Metric | Groups | Coverage | Score | Best Control | Mean ± SD | `z`-score | Controls ≥ Real | Bar | Verdict |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| **H1** (`RESULT_v1.json`) | Untouched Oaxaca sibling pair (`img_45/46`, 8 Jun 1964) | `char` | 177 | `0.9887` | **`0.9429`** | `0.3314` | `0.1833 ± 0.0486` | **`15.64`** | **`0 / 200`** (`p = 0.005`) | `0.7500` | **`VALIDATED`** |
| **H2** (`RESULT_v2.json`) | Untouched blind Pass 1 of bare Class A `#5467` (`img_15–19`) | `lex` (`es.json.gz`, len ≥ 4) | 2,109 | `0.9886` | **`0.6197`** | `0.0806` | `0.0357 ± 0.0149` | **`39.08`** | **`0 / 200`** (`p = 0.005`) | `0.5000` | **`VALIDATED`** |

## Independent Blind Transcription & Visual Audit

- **Two-Reader Blind Consensus:** `blind_pass1_reader_a.txt` and `blind_pass1_reader_b.txt` agreed on **98 / 100 cipher lines verbatim** (**2,006 / 2,014 raw tokens = `99.60%`**). The only two line differences were `0,7` vs `0.7` on P1 L15 and the 6 hyphen-overstruck groups at the end of P3 L17, resolved on 6× raw crop (`97-73-41-37-17-23` → *convenientes*; see `relabel_checks.md`).
- **Standalone Replay Verifier:** Run `python3 targets/dfs1964/verify_replay.py` → confirms 86 key entries (`84 W + 2 S`), `2,108/2,108` tokens, `282/287` (`98.3%`) pure `W` words, `287/287` (`100.0%`) `W+S`, and **0 mismatches**.

## Historical Summary (`reading.md`)

Writing from Chilpancingo on 5 November 1964—two weeks after the student protests in Puebla that toppled Governor Antonio Nava Castillo and three days after Día de Muertos—Governor Abarca Alarcón reports to Luis Echeverría on an escalating student movement in Guerrero:
1. A 21 October rally of ~250 students in Plaza Nicolás Bravo in solidarity with Puebla, naming eight speakers (`Armando Rivera, Ángel Rodríguez, Imperio Rebolledo, Arnulfo Morales, Rubén Fuentes Alarcón, Lorenzo Sandoval, Luis Alberto Cisneros, Francisco Villadávila`) who demanded repeal of **Decree 29** (the social-dissolution statute promulgated under former Governor **Raúl Caballero Aburto**) and protested the rumored closure of rural normal schools.
2. A 3 November PRI-sponsored oratory contest where a student (`Jorge Vielma Moras`) took the floor without authorization to denounce the federal and state governments.
3. A dossier on four named "principal directors" of the agitation: former federal deputy **Lic. Salvador Castro Villalpando**, **Pablo Sandoval** (son of a communist leader), university professor **Ing. Gonzalo Arteaga**, and Puebla-linked student **Juan Sánchez Andraca**, plus **Lic. Teófilo Berdeja**.
4. A Día de Muertos demonstration burning effigy coffins of the Secretary General of Government, State Attorney General, and Traffic Director, aimed—Abarca warns—at provoking federal **desaparición de poderes** (dissolution of state powers) in Guerrero.

## Files
- `README.md`, `KEY.md`, `SOURCES.md`, `reading.md`, `relabel_checks.md`
- `key.tsv` — 84 strictly period-witnessed `W` entries + 2 structural `S` entries (`42=j`, `69=j`)
- `blind_pass1_reader_a.txt`, `blind_pass1_reader_b.txt` — independent blind transcriptions
- `transcription.txt`, `decryption.txt`, `reading.tsv` — adjudicated transcription, unedited mechanical decode, and 287-word alignment
- `verify_replay.py` — standalone zero-dependency replay checker
- `verification/` — dual DigiCert RFC 3161 frozen holdout manifests and `VALIDATED` results (`H1` and `H2`)
