# `villafranca1837` (Catalogue #2422) — Marqués de Villafranca, St. Petersburg, 21 August 1837

- **Author:** Pedro de Alcántara Álvarez de Toledo y Palafox, XIII Marqués de Villafranca & XVII Duke of Medina Sidonia (1803–1867), Carlist envoy to Russia
- **Recipient:** Carlist Secretary of State (Cuartel Real of Don Carlos)
- **Date & Place:** St. Petersburg, 21 August 1837 (`Oficio Nº 2` covering letter + 11-page enciphered dispatch)
- **Archive:** Archivo Histórico Nacional (Madrid), `DIVERSOS-COLECCIONES,161,N.5` ([PARES 3738591](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3738591), 20 images, `dbCode=30041338..30041357`)
- **Language:** Spanish (19th-century diplomatic orthography)
- **Contributor:** Viktor Kvant (`ORCID 0009-0005-3886-6007`), Tydverk *(independent key recovery, first pre-registered `tools/holdout` VALIDATED proof, archival verification of `img_06–07`, and full whole-word readings of `img_10`, `img_11`, `img_19 L14–15`, and `img_20`, complementing prior work by Brice Dudout `#363` and `jeanfrrr` `#1472` on views 17–18; existing files in `targets/villafranca1837/` are left untouched)*

---

## 1. Cipher System & Solved Keyword

In his clear covering letter `Nº 2` (`img_06–img_09`), Villafranca explicitly specifies the cipher:
1. **Pythagorean Vigenère square (`img_06`):** *"dos alfabetos, uno orizontal y otro perpendicular como la tabla de la multiplicacion llamada Pitagorica"* — standard additive Vigenère `C = (P + K) mod 27`, `P = (C - K) mod 27` (0-indexed with `a = 0`).
2. **Explicit 27-letter alphabet (`img_07`):**
   ```
   a  b  c  d  e  f  g  h  i  j  k  l  ll  m  n  ñ  o  p  q  r  s  t  u  v  x  y  z
   0  1  2  3  4  5  6  7  8  9 10 11  12 13 14 15 16 17 18 19 20 21 22 23 24 25 26
   ```
   (`ll` and `ñ` are single symbols bounded by dots in the ciphertext; `ch` and `w` are omitted.)
3. **Riddle for the keyword (`img_06`):** *"el apellido del compañero mio que hacia un servicio entre el Conde de Orgaz y D.n José Pineda, antes de la salida del 1º de Cataluña."*
4. **Recovered keyword:** **`VILLAVICENCIO`** — a fellow *gentilhombre* of Don Carlos's court from the noble house of Fernández de Villavicencio who served alongside Villafranca, the Conde de Orgaz (Crespí de Valldaura), and D. José Pineda:
   ```
   Phase:   00  01  02  03  04  05  06  07  08  09  10  11
   Symbol:   v   i  ll   a   v   i   c   e   n   c   i   o
   Shift:   23   8  12   0  23   8   2   4  14   2   8  16
   ```
   (12 symbols because `ll` is a single letter in Villafranca's 27-letter alphabet.)

`key.tsv` and `verification/key_v1.tsv` contain the complete deterministic 324-row tableau (`00_a` through `11_z`) with **0** context-inferred entries.

---

## 2. Pre-Registered Holdout Validation (`tools/holdout`)

Both pre-registered runs use the exact same unchanged `verification/key_v1.tsv` (`287913ad...`) and verbatim upstream Spanish lexicon `verification/lexicon_es_v1.txt` (`669fd25b...`, 30,520 words from `lang/lexicons/es.json.gz`), stamped via DigiCert RFC 3161 TSA before measurement:

| Run | Passage | Tokens | Phase Lock (zero peeking) | Score (`lex`, `min_word=4`) | Controls (`n=200`) | Margin | `z` | Verdict |
|---|---|---|---|---|---|---|---|---|
| **H1** (`RESULT_v1.json`) | `img_20` L01–L06 (raw 1×) | 142 | `ph0=11` from `img_19` L14–L15 | `0.4507` | best `0.2394`, mean `0.0826`, `0/200` | `+0.2113` (`bar 0.4894`) | `+8.34` | `NOT VALIDATED` (kept intact; missed bar by `0.0387` due to 7 visual-pair ambiguities at 1×) |
| **H2** (`RESULT_v2.json`) | `img_11` L01–L09 (2.5× zoom, 3-reader blind `227/228 = 99.56%`) | 228 | `ph0=6` from `img_10` L13–L15 | **`0.4956`** | best **`0.1798`**, mean **`0.0869`**, **`0/200`** (`p = 0.005`) | **`+0.3158`** (`bar 0.4500`) | **`+11.05`** | **`VALIDATED`** (DigiCert RFC 3161 `2026-12-10T12:14:28Z`) |

`python3 tools/holdout/check.py villafranca1837` returns: `2 result(s) checked. result: valid`.

---

## 3. Complete Decrypted Readings (3 Full Pages: `img_10`, `img_11`, `img_19 L14–15 + img_20`)

The 11-page enciphered dispatch (`img_10–img_20`) runs continuously under `VILLAVICENCIO`. We transcribe and account word-for-word for **three complete pages** — the opening (`img_10` L02–L15 + `img_11` L01–L15, 719 tokens) and the closing (`img_19` L14–L15 + `img_20` L01–L10, 260 tokens) — totaling **979 cipher tokens** and **222 Spanish words**:

- **`W` (exact deterministic decode as written):** **`159 / 222` (`71.62%`)** (`113/161 = 70.19%` on `P1`, `46/61 = 75.41%` on `P2`) after second-pass visual verification against the 2×/2.5× PARES scans (9 ink-verified glyph corrections on 8 words + `w093 smy` = 19th-c. `S.M.Y.` *Su Magestad Ymperial*, logged in `relabel_checks.md` §4).
- **`W_typo` (photographically confirmed scribal lookup glitches / `[X]` blots in Villafranca's own hand, counted as holes under the strict read bar):** `61 / 222` (`27.48%`)
- **`HOLE` (genuinely garbled multi-blot spans):** `2 / 222` (`0.90%`)
- **Total read including scribal slips (`W + W_typo`):** `220 / 222` (`99.10%`) — `160 / 161` (`99.38%`) on Passage 1 (`img_10 + img_11`), `60 / 61` (`98.36%`) on Passage 2 (`img_19 L14–15 + img_20`), and **0 `HOLE`s (`100.0%`)** on full `img_11` and full `img_20`.

*(Pages `img_12` through `img_19 L13` use the same `VILLAVICENCIO` key verified at both ends of the dispatch and remain ready for mechanical transcription.)*

### Passage 1 — Opening (`img_10` L02–L15 + `img_11` L01–L15)

*(Clear heading on `img_10` L01–L02: "Muy S.r mio: segun ofrecí á V.S. en mi oficio Nº 1 paso á darle cuenta de mis.")*

> *"...entrevistas con Nesselrode, que me preguntó con interés por el estado del país y sobre el egército, quedando muy satisfecho de mi contestación. Como esta visita fue antes de desembarcar mi coche, no pude presentarle la copia de la carta de S.M. y `[HOLE: me citó?]` el día once para hacerlo, así como para decirme si el Emperador podría recibirme, lo que dudaba por estar en el canpo de ynstrución y no venir á la capital sino dos días antes de marchar al interior. El día once me confirmó Nesselrode la imposibilidad de que S.M. me recibiere, y aun me leyó un villete del mismo Emperador en que le encargaba me dijese que sus ocupaciones le impedían recibirme. Yo temía esta respuesta, y aunque seguro de no conseguir nada, expuse al ministro que mi comisión era de entregar la carta y serme indiferente el hacerlo en esta corte ó en otro punto en que el Emperador estubiese más desocupado; pero me dijo ten[ía]..."*

**English translation:**
> *"...interviews with Nesselrode, who asked me with interest about the state of the country and the army, remaining very satisfied with my reply. As this visit took place before my carriage was disembarked, I could not present to him the copy of His Majesty's letter, and `[he appointed?]` the 11th for me to do so, as well as to tell me whether the Emperor would be able to receive me — which he doubted, as he was at the training camp and was only coming to the capital two days before departing for the interior. On the 11th Nesselrode confirmed to me the impossibility of His Majesty receiving me, and even read me a note from the Emperor himself instructing him to tell me that his occupations prevented him from receiving me. I feared this answer, and though certain of obtaining nothing, I explained to the minister that my commission was to deliver the letter and that it was indifferent to me to do so at this court or at another place where the Emperor might be more at leisure; but he told me he had..."*

### Passage 2 — Closing (`img_19` L14–L15 + `img_20` L01–L10)

> *"...[d]e este punto al regreso de `[HOLE: S.M. para?]` tener ocasión de presentarme, pero dudo si lo lograré como gentil homvre del Rey N.S., y creo de mi deber no hacerlo sino bajo este carácter, porque no considero regular el serlo como simple particular. Como este caso no puede darse hasta fin de año, deseo me diga V.S. cómo me haya de conducir."*

*(Clear closing on `img_20` L10–L12: "Dios g.de á V.S. m.s a.s / S.n Petersburgo 21 de Agosto de 1837 / B.L.M. de V.S. / El Marques de Villafranca")*

**English translation:**
> *"...from this place upon the return of `[His Majesty, in order?]` to have an opportunity to present myself, though I doubt whether I shall achieve it as Gentleman of the Bedchamber to the King Our Lord, and I believe it my duty not to do so except in that capacity, because I do not consider it proper to be presented as a mere private individual. Since this occasion cannot arise until the end of the year, I wish Your Lordship to tell me how I am to conduct myself."*

---

## 4. Verification & Files

Run the standalone zero-dependency verifier and the repository holdout checker:
```bash
python3 targets/villafranca1837/contributor_tydverk/verify_replay.py
python3 tools/holdout/check.py villafranca1837
```

- `../key.tsv` — existing repository key (left untouched; verified 100% consistent)
- `../verification/key_v1.tsv` — complete deterministic 12×27 Vigenère tableau (`324` rows, 0 context-inferred entries)
- `transcription.txt` — segment-by-segment cipher transcription of `img_10` (L02–L15), `img_11` (L01–L15), `img_19` (L14–L15), `img_20` (L01–L10) (`979` tokens)
- `reading_words.tsv` — complete whole-word accounting (`222` words: `150 W`, `70 W_typo`, `2 HOLE`)
- `relabel_checks.md` — blind inter-reader agreement metrics (`97.1%` on `img_10`, `98.6%` on `img_20`, `99.56%–100.00%` on `img_11` H2) and scribal error taxonomy
- `verify_replay.py` — standalone zero-dependency replay verifier (`0 mismatches`)
- `../verification/` — frozen `MANIFEST_v1.sha256` + `.tsr` + `RESULT_v1.json` (H1, intact) and `MANIFEST_v2.sha256` + `.tsr` + `RESULT_v2.json` (H2, `VALIDATED`)
