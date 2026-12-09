# Cardinal Gil de Albornoz → Count of Oñate (Rome, 9 March 1648)

**Cyphersolver Catalogue Entry:** `#4183` (Class A, Italy / Spain, Spanish)  
**Archive:** Archivo Histórico de la Nobleza (Toledo), **`OSUNA,CT.8,D.2`**, f. 1r (**PARES `3939457`**, frame 2 / image `6270586`; docket on frame 1 / image `6270585`: *Roma 9 de Marzo 1648 — Al señor Conde*).  
**Credits:** Transcribed, deciphered, and verified by **Viktor Kvant (ORCID 0009-0005-3886-6007)** / **Tydverk**.  
*(No copyrighted/archival manuscript images are committed.)*

---

## 1. Cipher System & Archival Key Witnesses (`K1` Family, 1644–1648)

The 6-line cipher passage (82 cipher tokens + closing crescent delimiter `[C]`, 33 words) uses the Spanish royal **`K1`** family key (known previously from `OSUNA,CT.2,D.16` and `D.20`, 1644–1645), which we extended directly from three additional cipher+clear royal dispatches to Cardinal Albornoz and the Count of Siruela in the same fonds:
- **`OSUNA,CT.2,D.13(1–4)`** (PARES `3939412`, 16 Nov 1644, cipher f02 ↔ clear f08): directly witnesses **`ff = a`** (`admitió`).
- **`OSUNA,CT.2,D.18(1–4)`** (PARES `3939417`, 31 Dec 1644, cipher f02–f04 ↔ clear f10–f11): directly witnesses **`p+ = b`** four times (`amigable`, `hablar`, `sobre`, `obliga`), **`14 = l`** twice (`aquel`, `en el`), **`ff = a`** (`a ajustar`), **`26 56 8 = querer`** (`a querer`), and **`15 ep A m 55 20 = aseguran-`** (`asegurando`).
- **`OSUNA,CT.2,D.23(1–2)`** (PARES `3939393`, cipher f02–f04 ↔ clear f06–f07): directly witnesses **`16 = r`** (`Portugal`, `Cardenal`, `escusarse`), **`ff = a`** twice more (`al`, `algo`), and **`250 = Rey`** (anchoring the alphabetical nomenclator spine `235 quanto`, `236 quenta`, ..., `250 Rey`, `257 remedio`, `264 su Santidad`, `266 su Beatitud`, ..., `294 tambien`).

Out of the **82 cipher tokens (33 words)** in `#4183`:
- **74 / 82 tokens (90.2%)** and **25 / 33 words (75.8%)** rest **100% on direct archival cipher+clear witnesses** in `OSUNA,CT.2` (`D.13`, `D.16`, `D.18`, `D.20`, `D.23`; full line-by-line references in `witness_table_osuna_ct2.tsv`).
- Under Cyphersolver's strict 19 Nov 2026 word-count rule (counting any word containing an unglossed structural or contextual sign separately as grade I / non-witnessed), **25 / 33 words (75.8%)** are 100% archive-witnessed, **2 / 33 (`dos`, `llamo`)** use K1 structural rules directly parallel to `D.16`, and **6 / 33 (`quien`, `Señores`, `Cardenales`, `Condestable`, `Excelencia`, `él`)** use contextual/alphabetical K1 extensions — with **33 / 33 words (100.0%, 82 / 82 tokens)** replaying cleanly with 0 mismatches.
- The remaining **8 tokens** (7 distinct signs across 8 words) are transparent structural/contextual `K1` extensions, all tagged explicitly in `key_k1_1648.tsv` and `reading_4183.tsv`:
  - `h = e` (forced independently at **two** positions: `h 14 = él` with witnessed `14 = l`, and `88 h s = Cardenales` parallel to `D.16`'s `88 x t`),
  - `2= = dos` (structural parallel to `D.16` `2§ = dos`, before plural `Señores Cardenales` and plural verb `me aseguran`),
  - `24* = ll` (structural double-consonant `*` diacritic parallel to `D.16` `ē = ll`: `asi le llamo el criado`),
  - `280 = Señor` (alphabetical `S` slot between `266 su Beatitud` and `294 tambien`: `dos Señores Cardenales`),
  - `240 = quien` (alphabetical `Q` slot right after `235 quanto` / `236 quenta`: `a quien`, supplying the required indirect object of `envió recaudo`),
  - `ser = Conde` (3-letter `K1` word-code class: `y e ser R 35 p+ ec = el Condestable`),
  - `9- = x` (horizontally barred `9`, distinct from plain `9 = p`: `up x 9- 51 ec 20 52 ff = Su Excelencia`).

---

## 2. Quantitative Validation (Blind Pass 1 + Archive-Only + Full Controls)

1. **Pass 1 (100% Blind Visual Transcription, `blind_pass1_transcription.txt`, SHA-256 `9dbd1c196db8c57a361ddd51f8731ed32edc67bc494bac89ad94d2480e186864`):**
   - Produced from zoomed crops with zero Spanish values or key information supplied.
   - Applying **archive-witnessed K1 tokens ONLY** (zero values from `#4183`, 67/82 tokens matched) beats all **200 / 200** shuffled-key controls on 17th-century Spanish 5-gram perplexity (`es17-26-n5`: **`3.8541 bpt`** vs control mean `4.8911`, best `4.0645`, **`z = +3.14`**) and scores `0.4196` (`z = +2.29`) on `lang/lexicons/es.json.gz` (min word length 5).
2. **Adjudicated Transcription + Archive-Witnessed K1 ONLY (74/82 tokens, zero `#4183` values):**
   - `es.json.gz` (len ≥ 4): **`0.6667`** vs 200 controls (`max 0.6304`, **`z = +3.21`**).
   - `es.json.gz` (len ≥ 5): **`0.5285`** vs 200 controls (`mean 0.2067`, `max 0.4027`, **`z = +4.38`**).
   - `es17-26-n5`: **`3.3126 bpt`** vs 200 controls (`mean 4.9403`, `best 4.1863`, **`z = +5.54`**).
3. **Adjudicated + Full K1 (82/82 tokens = 100.0% exact replay via `verify_replay.py`, 0 mismatches):**
   - `es.json.gz` (len ≥ 4): **`0.7740`** vs 200 controls (`max 0.6505`, **`z = +4.39`**).
   - `es.json.gz` (len ≥ 5): **`0.6644`** vs 200 controls (`mean 0.3283`, `max 0.5030`, **`z = +5.06`**).
   - `es17-26-n5`: **`2.6698 bpt`** vs 200 controls (`mean 4.7057`, `best 3.8843`, **`z = +6.89`**).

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
- `README.md` — Summary, archival key provenance (`D.13`, `D.16`, `D.18`, `D.20`, `D.23`), validation controls, and reading.
- `key_k1_1648.tsv` — Complete provenance-tagged K1 table for all tokens in `#4183`.
- `witness_table_osuna_ct2.tsv` — Line-by-line archival cipher+clear witness table from `OSUNA,CT.2,D.13`, `D.18`, and `D.23` (PARES `3939412`, `3939417`, `3939393`).
- `blind_pass1_transcription.txt` — Untouched 100% blind visual transcription (SHA-256 frozen before decoding).
- `reading_4183.tsv` — Word-by-word 100% exact-replay table (82 cipher tokens, 33 words).
- `decryption.txt` — Full clear context, line-by-line cipher replay, edited Spanish text, and English translation.
- `validation.json` — Machine-verifiable lexicon (`len ≥ 4`, `len ≥ 5`) and 17th-century Spanish 5-gram control statistics.
- `verify_replay.py` — Standalone zero-dependency verifier confirming 82/82 exact token replay (0 mismatches).
