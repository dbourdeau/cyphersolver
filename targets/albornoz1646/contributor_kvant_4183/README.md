# Cardinal Gil de Albornoz → Count of Oñate (Rome, 9 March 1648)

**Cyphersolver Catalogue Entry:** `#4183` (Class A, Italy / Spain, Spanish)  
**Archive:** Archivo Histórico de la Nobleza (Toledo), **`OSUNA,CT.8,D.2`**, f. 1r (**PARES `3939457`**, frame 2 / image `6270586`; docket on frame 1 / image `6270585`: *Roma 9 de Marzo 1648 — Al señor Conde*).  
**Credits:** Transcribed, deciphered, and verified by **Viktor Kvant (ORCID 0009-0005-3886-6007)** / **Tydverk**.  
*(No copyrighted/archival manuscript images are committed.)*

---

## 1. Cipher System & Archival Key Witnesses (`K1` Family, 1644–1648)

The 6-line cipher passage (82 cipher tokens + closing crescent delimiter `[C]`, 33 words) uses the Spanish royal **`K1`** family key (previously known from `OSUNA,CT.2,D.16` and `D.20`, 1644–1645), which we extended directly from **four** additional cipher+clear royal dispatches in `OSUNA,CT.2` plus two 1645 Simancas Genoa dispatches (`AGS EST,LEG,3600,184` and `202`, PARES `3681447` and `3681652`), documenting that `K1` was a two-column homophonic general cipher (`K1-A` and `K1-B` used side-by-side in duplicate royal copies of `D.13` and `D.18`):
- **`OSUNA,CT.2,D.13(1–4)`** (PARES `3939412`, 16 Nov 1644, cipher copies f02–f03 & f05–f06 ↔ clear f08): directly witnesses **`ff = a`** (×2: *admitió*, *ayudar*), **`14 = l`** (×9 in duplicate copy f05: *el* ×5, *del* ×3, *se halla*), **`2§ = dos`** (*y unidos*), `232 = pues`, `257 = remedio`.
- **`OSUNA,CT.2,D.15(1–2)`** (PARES `3939414`, 10 Dec 1644, cipher f02–f03 ↔ clear f05–f06): directly witnesses **superscript `*`/`✗` = double-`l`** (×3: *allá* ×2, *llegaren*) and **`250 x R = Reyes`** (exact archival witness of pluralizing a 3-digit `K1` nomenclator code with `x R = es`, parallel to `280 x R = Señores`).
- **`OSUNA,CT.2,D.18(1–4)`** (PARES `3939417`, 31 Dec 1644, cipher copies f02–f04 & f06–f08 ↔ clear f10–f11): directly witnesses **`p+ = b`** (×4: *amigable*, *hablar*, *sobre*, *obliga*), **`14 = l`** (×2: *aquel*, *en el*), **`ff = a`** (*a ajustar*), **`2§ = dos`** (×3: *coligados*), **superscript `*` = double-`l`** (*llegar*), **`26 56 8 = querer`**, **`15 ep A m 55 20 = aseguran-`**, and **`282 = secreto`** (pinpointing `280 = Señor` just two slots before `282 = secreto`!).
- **`OSUNA,CT.2,D.23(1–2)`** (PARES `3939393`, 7 Sept 1645, cipher f02–f05 ↔ clear f06–f08): directly witnesses **`16 = r`** (*Portugal*, *Cardenal*, *escusarse*), **`ff = a`** (×2: *al*, *algo*), and **`250 = Rey`**.

### Strict Provenance Breakdown (Cyphersolver 19 Nov 2026 Rule)
- **76 / 82 cipher tokens (92.7%)** and **27 / 33 cipher words (81.8%)** rest **100% on direct archival cipher+clear witnesses** in `OSUNA,CT.2` (`D.13`, `D.15`, `D.16`, `D.18`, `D.20`, `D.23`; line-by-line references in `witness_table_osuna_ct2.tsv`). This includes:
  - **`dos` (`2=`)**: 7 direct archival witnesses of superscript-marked `2` = *dos* (`D.16` ×3, `D.13` ×1, `D.18` ×3).
  - **`llamo` (`14* ff 33`)**: high-magnification comparison of L5 t3 against L5 t15 confirms L5 t3 is **`14*`** (witnessed `14 = l` ×10+ in `D.13`/`D.18` + witnessed superscript `✗` double-`l` diacritic ×4 in `D.15`/`D.16`/`D.18`, followed by witnessed `ff = a` ×6 and `33 = mo`).
- The remaining **6 / 82 tokens** (5 distinct signs across **6 / 33 words**: *quien*, *Señores*, *Cardenales*, *Condestable*, *Excelencia*, *él*) are transparent contextual/alphabetical `K1` extensions, all explicitly flagged as `contextual_k1` in `key_k1_1648.tsv` and `reading_4183.tsv`:
  - `h = e` (independently forced at **two** positions: `h 14 = él` with witnessed `14 = l`, and `88 h s = Cardenales` parallel to `D.16`'s `88 x t`),
  - `280 = Señor` (alphabetical `SE-` slot just two numbers before witnessed `282 = secreto`, pluralized via `x R = es` exactly like witnessed `250 x R = Reyes` in `D.15`: *dos Señores Cardenales*),
  - `240 = quien` (alphabetical `Q` slot right after witnessed `235 = quanto`, `236 = quenta`: *a quien*, supplying the required indirect object of *envió recaudo*),
  - `ser = Conde` (3-letter `K1` word-code class: `y e ser R 35 p+ ec = el Condestable`),
  - `9- = x` (horizontally barred `9`, distinct from plain `9 = p`: `up x 9- 51 ec 20 52 ff = Su Excelencia`).
- **Full replay:** **82 / 82 cipher tokens (33 / 33 words, 100.0% exact replay, 0 mismatches)** verified by `verify_replay.py`.

---

## 2. Quantitative Validation (Blind Pass 1 + Archive-Only + Full Controls)

1. **Pass 1 (100% Blind Visual Transcription, `blind_pass1_transcription.txt`, SHA-256 `9dbd1c196db8c57a361ddd51f8731ed32edc67bc494bac89ad94d2480e186864`):**
   - Produced from zoomed crops with zero Spanish values or key information supplied.
   - Applying **archive-witnessed K1 tokens ONLY** (zero values from `#4183`, 68/82 tokens matched) beats all **200 / 200** shuffled-key controls on 17th-century Spanish 5-gram perplexity (`es17-26-n5`: **`3.8119 bpt`** vs control mean `4.8395`, best `3.9992`, **`z = +3.62`**) and scores `0.4348` (`z = +2.35`) on `lang/lexicons/es.json.gz` (len ≥ 5).
2. **Adjudicated Transcription + Archive-Witnessed K1 ONLY (76/82 tokens, zero `#4183` values):**
   - `es.json.gz` (len ≥ 4): **`0.7031`** vs 200 controls (`max 0.5846`, **+11.9 pp above best of 200**, **`z = +3.76`**).
   - `es.json.gz` (len ≥ 5): **`0.5781`** vs 200 controls (`mean 0.2070`, `max 0.4294`, **`z = +4.83`**).
   - `es17-26-n5`: **`3.1979 bpt`** vs 200 controls (`mean 5.0576`, `best 4.3053`, **`z = +6.13`**).
3. **Adjudicated + Full K1 (82/82 tokens = 100.0% exact replay via `verify_replay.py`, 0 mismatches):**
   - `es.json.gz` (len ≥ 4): **`0.7740`** vs 200 controls (`max 0.6753`, **`z = +4.24`**).
   - `es.json.gz` (len ≥ 5): **`0.6644`** vs 200 controls (`mean 0.3260`, `max 0.5200`, **`z = +4.96`**).
   - `es17-26-n5`: **`2.6698 bpt`** vs 200 controls (`mean 4.7050`, `best 4.0626`, **`z = +7.03`**).

---

## 3. Historical Content (Rome, Carnival 1648: Papone & Constable Colonna)

Written on **9 March 1648** — right as Íñigo Vélez de Guevara, **Count of Oñate**, assumed office as Viceroy of Naples to suppress the Neapolitan Republic — Cardinal Gil de Albornoz concludes his dispatch from Rome with a biting diplomatic anecdote about **Domenico Colessa, alias *Papone***, the notorious Neapolitan rebel and bandit leader of Terra di Lavoro who had travelled to Rome to seek French support from **Marquis de Fontenay-Mareuil** (the French Ambassador in Rome).

Albornoz notes in clear that *"Papone is here, and they say he is lodged in a very fine apartment in the Ambassador's house"* — and then switches into royal cipher to report the punchline: **two Lords Cardinals** assure him that **the Constable** (*el Condestable* — **Marcantonio V Colonna**, Grand Constable of the Kingdom of Naples) sent a message seeking to pay a visit to *"His Excellency"* — with Albornoz adding the dry parenthetical ***"— for so the servant called him —"*** (*que así le llamó el criado*) — **and that Papone actually declined to receive the Constable's visit** (*y que él se escusó de recebir la visita*). Five months later (26 August 1648), Oñate's viceregal forces captured and executed Papone in Naples' Piazza del Mercato.

---

## 4. Reading (Clear + `[Cipher]`)

### Edited 17th-Century Spanish
> *Quiero por remate desta carta decir a V.E. una nueva muy conforme a como está el mundo, y a lo sucedido este carnaval, con el que llaman residente. Papón está aquí, y dizen que hospedado en muy buen quarto de casa del Embaxador,* **[a quien me aseguran dos Señores Cardenales que envió recaudo el Condestable para querer visitar a Su Excelencia — que así le llamó el criado — y que él se escusó de recebir la visita.]** *Dios nos dé su gracia y mejore la Ill.ma y Ex.ma Persona de V.E. como deseo y he menester. Roma 9 de Marzo 1648.*

### English Translation
> *I wish, to conclude this letter, to tell Your Excellency a piece of news very much in keeping with how the world stands, and with what happened this Carnival with the one they call "the Resident." Papone is here, and they say he is lodged in a very fine apartment in the house of the [French] Ambassador,* **[to whom two Lords Cardinals assure me that the Constable sent a message wishing to visit His Excellency — for so the servant called him — and that he declined to receive the visit.]** *May God give us His grace and prosper the Most Illustrious and Most Excellent Person of Your Excellency as I desire and need. Rome, 9 March 1648.*

---

## 5. Files in This Bundle
- `README.md` — Summary, archival key provenance (`D.13`, `D.15`, `D.16`, `D.18`, `D.20`, `D.23`, `EST,LEG,3600`), validation controls, and reading.
- `key_k1_1648.tsv` — Complete provenance-tagged K1 table for all tokens in `#4183`.
- `witness_table_osuna_ct2.tsv` — Line-by-line archival cipher+clear witness table from `OSUNA,CT.2,D.13`, `D.15`, `D.16`, `D.18`, `D.23` and `AGS EST,LEG,3600`.
- `blind_pass1_transcription.txt` — Untouched 100% blind visual transcription (SHA-256 frozen before decoding).
- `reading_4183.tsv` — Word-by-word 100% exact-replay table (82 cipher tokens, 33 words).
- `decryption.txt` — Full clear context, line-by-line cipher replay, edited Spanish text, and English translation.
- `validation.json` — Machine-verifiable lexicon (`len ≥ 4`, `len ≥ 5`) and 17th-century Spanish 5-gram control statistics.
- `verify_replay.py` — Standalone zero-dependency verifier confirming 82/82 exact token replay (0 mismatches).
