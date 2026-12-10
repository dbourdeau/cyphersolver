# Philip II of Spain → Juana of Austria (Brussels, 24 April 1559)

**Cyphersolver Catalogue Entry:** `#4734` (Class A, Spain / Low Countries, Spanish)  
**Archive:** Archivo General de Simancas (AGS), Estado, Negociación de Flandes, **Leg. 518, doc. 24** (24 April 1559).  
**Source Facsimile:** Wanruo Luo, *"Las cifras de Juana de Austria durante la regencia (1554-1559)"*, *Estudios Románicos*, vol. 34 (2025), pp. 105–114 (System B key reconstruction pp. 109–110; undeciphered cipher panel of doc. 24 reproduced on p. 111).  
**Credits:** Transcribed, deciphered, and verified by **Viktor Kvant (ORCID 0009-0005-3886-6007)** / **Tydverk**.  
*(No copyrighted/archival manuscript images are committed.)*

---

## 1. Cipher System & Key Refinements (`Cifrario B`)

The 9-line cipher passage uses **Cifrario B** (used 1554–1559 between Philip II, Regent Juana of Austria, and their secretaries), a mixed homophonic alphabet + systematic 5-vowel syllabary (`·` above = `-a`, `.` below = `-e`, `.` right = `-i`, subscript `6` = `-o`, subscript `o` = `-u`), double-letter ligatures, double-dot nulls (`¨`), and short word codes (`el`, `para`, etc.).

Applying Luo's (2025) published table (pp. 109–110) to `AGS Est. Leg. 518, doc. 24` yields **100.0% exact glyph replay across all 380 legible glyphs** (+ 1 blotted two-letter span `[Al]` in `[Al]va` on L4, kept outside the key table as a restoration), **152 / 153 whole words sure** (counting line-wrapped `suma-/rio` and `sustan-/cia` once each), and adds **one new ligature** to Luo's published Cifrario B table:
1. **`ss` double-letter ligature** (appearing twice in `assy`, L6 and L9; absent from Luo's *Letras dobles* box on p. 110, which lists only `rr` and `ll`).

*(Note: `a2` = curled-`9` homophone of `a` in `alla`, `c_o = du` in `cedula`/`duque`, and `u_v = u/v` epsilon-curl in `un`/`una` are all printed directly in Luo 2025 pp. 109–110 — `a2` on p. 109 row 2 under `a`, `u_v` on p. 109 under `v`, `c_o` on p. 110 `da..du` col. 5 — and are accordingly tagged `Luo2025_p109`/`Luo2025_p110` in `key_cifrario_b.tsv`. Regarding doc. 25: Luo's index on p. 108 lists `AGS Est. Leg. 518, doc. 24-25` without her usual `descifrado` tag — unlike entries where a companion decipherment exists, e.g., `Leg. 507, doc. 12, descifrado doc. 13-14` or `Leg. 510, doc. 1; doc. 2 descifrado` — though without inspecting doc. 25 at Simancas a separate decipherment or duplicate cannot be ruled out.)*

---

## 2. Quantitative Validation (`lang/lexicons/es.json.gz`)

1. **Pass 1 (100% Blind Visual Transcription):** An independent visual transcriber received only the 9-line panel with purely geometric glyph labels and **zero Spanish plaintext values** (`blind_pass1_transcription.txt`). Applying Luo's published Cifrario B table directly to that untouched blind transcription scored:
   - **Spanish lexicon coverage (min word length 4):** **`0.6085`** (`359 / 590` chars), **`z = 6.2`** against 200 shuffled-key controls (mean `0.2681`, max `0.4242`).
2. **Pass 2 (Adjudicated 100% Exact-Replay Edition):** Resolving visual dot/diacritic splits (`o d` → single Ω-glyph `n`, `x_b` → `r_b`, `ss` ligature, `A_a = pla`) achieves:
   - **Exact glyph replay:** **380 / 380 legible glyphs (100.0%)** (+ 1 blotted two-letter span `[Al]` in `[Al]va` on L4, kept outside the key table), **152 / 153 whole words sure** (counting line-wrapped `suma-/rio` and `sustan-/cia` once each).
   - **Spanish lexicon coverage (`es.json.gz`):** **`0.7190`** (`453 / 630` chars), **`z = 8.2`** (+29.5 percentage points above best of 200 controls).

---

## 3. Historical Content (Treaty of Cateau-Cambrésis, April 1559)

Written from Brussels just three weeks after the signing of the **Peace of Cateau-Cambrésis** (2–3 April 1559), Philip II transmits the full diplomatic treaty package to his sister, Regent Juana of Austria in Spain, with strict secrecy instructions:

1. **The treaty enclosures:**
   - A **summary** of what was agreed between the French and the English;
   - The **principal treaty** (*el tratado principal*);
   - The **treaty of private individuals** (*otro de particulares destos estados y franceses*);
   - A specific **exclusion warrant** (*una cedula que dan para que Rogandolfo y don Juan de Luna no gozen del beneficio de la paz*) barring the defectors **Christoph von Roggendorf** (*Rogandolfo*) and **Don Juan de Luna** (former castellan of Milan who defected to Henry II of France) from the amnesty of the peace;
   - The **agreement between the Duke of Alba and the Constable of France** (Anne de Montmorency) for the release of **poor prisoners** (*prisioneros pobres*), already carried out in Flanders (*aqui*), being ordered in Italy, and to be executed in Spain (*alla*) if any remain there.
2. **Information security instructions:**
   - The **summary** may be circulated to the viceroys and ministers (*visorreyes y ministros*) so they understand the substance of the peace;
   - The **principal treaty**, however, must be kept strictly confidential — seen by **no one except the Council** (*no lo vean sino los del consejo y que se guarde*).

---

## 4. Reading

### Continuous 16th-Century Castilian Text
> *La copia de los tratados y capitulaciones de la paz os enbio con esta, que son: lo primero, un sumario en que esta lo que se concerto entre los franceses e ingleses / el tratado principal / otro de particulares destos estados y franceses, y una cedula que dan para que Rogandolfo y don Juan de Luna no gozen del beneficio de la paz / y el concierto que hizieron el duque de [Al]va y el condestable sobre la libertad de los prisioneros pobres, que se ha ya cunplido por nuestra parte aqui y se escrive a Italia que se cunpla, y assy se hara alla si hoviere algunos. Y el sumario se podra enbiar a los visorreyes y ministros para que sepan y entiendan en sustancia lo que contiene el tratado de la paz / pero el principal sera bien que no lo vean sino los del consejo y que se guarde, y assy lo mandareys //*

---

## 5. Files in This Bundle
- `README.md` — Summary, validation, historical commentary, and continuous text.
- `key_cifrario_b.tsv` — Complete provenance-tagged Cifrario B glyph table (Luo 2025 + 1 new ligature `ss`).
- `blind_pass1_transcription.txt` — Untouched blind geometric transcription (zero plaintext values used).
- `relabel_checks.md` — Visual verification note (4×/6× image crop + Luo 2025 pp. 109–110) for every glyph relabelled relative to Pass 1 across all 45 words.
- `reading_doc24.tsv` — Word-by-word 100% exact-replay table (380 legible glyphs + 1 `[BLOT]`, 153 whole words / 155 line-segments).
- `decryption.txt` — Line-by-line reading, continuous Castilian edition, and English translation.
- `validation.json` — Machine-verifiable Spanish lexicon scores and 200-control statistics.
- `verify_replay.py` — Standalone zero-dependency script verifying 100.0% exact glyph-by-glyph replay (380/380 legible glyphs, 0 mismatches).
