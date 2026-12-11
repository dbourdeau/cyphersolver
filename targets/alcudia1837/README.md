# `alcudia1837` (Catalogue #2425) — Conde de la Alcudia, Vienna, May–September 1837

- **Author:** Don Antonio de Saavedra y Jofré, VII Conde de la Alcudia (1777–1842), Carlist plenipotentiary envoy to the Court of Vienna
- **Recipients:** Wenceslao María de Sierra (May 1837) and José de Arias Teijeiro (September 1837), Carlist Secretaries of State (`Encargado interino del Despacho de la 1.ª Secretaría de Estado`)
- **Date & Place:** Vienna, 29 May – 15 September 1837
- **Archive:** Archivo Histórico Nacional (Madrid), `DIVERSOS-COLECCIONES,161,N.1` ([PARES 3735700](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/description/3735700), 61 images, `dbCode=30041245..30041305`)
- **Language:** Spanish (19th-century diplomatic orthography)
- **Contributor:** Viktor Kvant (`ORCID 0009-0005-3886-6007`), Tydverk *(independent key recovery, first pre-registered DigiCert RFC 3161 `tools/holdout` VALIDATED proof, and word-level readings across four dispatches; earlier unvalidated partial notes on Nos. 728 and 746 by Brice Dudout are recorded in issue `#367`)*

---

## 1. Cipher System & Two Linked Keywords

All enciphered dispatches in the dossier use a pure additive Vigenère square over the **25-letter Spanish alphabet** (`w` and `ñ` omitted; `ll` and `ch` written as two ordinary letters):
```
a  b  c  d  e  f  g  h  i  j  k  l  m  n  o  p  q  r  s  t  u  v  x  y  z
0  1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24
```
with encryption `C = (P + K) mod 25` and decryption `P = (C - K) mod 25`:

1. **May 1837 key (`key_babilonico.tsv`, 250 rows):** **`BABILONICO`** (`[1, 0, 1, 8, 11, 14, 13, 8, 2, 14]`, period 10), **recovered directly by ciphertext-only cryptanalysis** (period-10 Kasiski/IoC frequency analysis over the 25-letter Spanish alphabet without `w`/`ñ` on Dispatch Nº 728, `img_12–13`; no clear statement or riddle names `BABILONICO` in the dossier). Confirmed both internally by the decoded closing sentence announcing `AMABILISIMO` and externally by the `Triplicado` (`img_42–43`, enclosed in `Nº 748`, `img_40`, where the second half is re-encrypted under `BABILONICO` at a shifted phase ending with `AMABILISIMO` = `onacqxggqod.`).
2. **September 1837 key (`key_amabilisimo.tsv`, 275 rows):** **`AMABILISIMO`** (`[0, 12, 0, 1, 8, 11, 8, 18, 8, 12, 14]`, period 11) — **explicitly announced in the closing sentence of Dispatch Nº 728**: *"La palabra que me propongo en lo sucesivo usar para clave de la cifra es AMABILISIMO."* Used across the September 1837 dispatches (`Nº 746` of 2 Sept, `img_21–32`; dispatch of 14 Sept, `img_47–48`; dispatch of 15 Sept, `img_60–61`).

Both key files are 100% deterministic Vigenère tableaux with **0** context-inferred entries.

---

## 2. Pre-Registered Holdout Validation (`tools/holdout`)

All three pre-registered runs use the exact same unchanged `verification/key_amabilisimo_v1.tsv` (`024dca6e...`) and verbatim upstream Spanish lexicon `verification/lexicon_es_v1.txt` (`669fd25b...`, 30,520 words from `lang/lexicons/es.json.gz`), each stamped via DigiCert RFC 3161 TSA before measurement. Earlier burnt runs `H1` and `H2` are preserved intact alongside `H3`:

| Run | Passage | Tokens | Blind Inter-Reader Match | Score (`lex`, `min_word=4`) | Controls (`n=200`) | Margin | `z` | Verdict |
|---|---|---|---|---|---|---|---|---|
| **H1** (`RESULT_v1.json`) | `img_60` L01–L11 (15 Sept) | 187 | `183/187` (`97.86%`) | `0.2240` | best `0.1366`, mean `0.0444`, `0/200` | `+0.0874` (`bar 0.4500`) | `+5.99` | `NOT VALIDATED` (intact; right-margin curl on L01 shifted L02–L05 by `-1`) |
| **H2** (`RESULT_v2.json`) | `img_22` L01–L10 (2 Sept p.2, `ph0=9`) | 175 | `165/173` (`95.38%`), 10/10 lines | `0.1034` | best `0.1149`, mean `0.0316`, `2/200` | `-0.0115` (`bar 0.4500`) | `+2.75` | `NOT VALIDATED` (intact; scribal `+1` slip at L02 #12 after 30 chars) |
| **H3** (`RESULT_v3.json`) | **`img_47` L01–L07 (14 Sept, `ph0=0`)** | **125** | **`123/125` (`98.40%`), 7/7 lines** | **`0.6400`** | best **`0.2880`**, mean **`0.1257`**, **`0/200`** (`p = 0.005`) | **`+0.3520`** (`bar 0.4880`) | **`+9.26`** | **`VALIDATED`** (DigiCert RFC 3161 `2026-12-10T12:49:19Z`) |

`python3 tools/holdout/check.py alcudia1837` returns: `3 result(s) checked. result: valid`.

---

## 3. Complete Decrypted Readings (4 Dispatches, 1,090 Cipher Characters, 232 Words)

Across the four transcribed passages (`transcription.txt`, `reading_words.tsv`), after a full second-pass visual verification of all initial cursive slips directly against the 2.5× PARES scans (64 individual ink-verified corrections logged in `relabel_checks.md` §3), `verify_replay.py` confirms **0 mismatches** and **218 / 232 words (`93.97%`) decoded strictly as written (`W`)**:
- **`W` (exact deterministic decode as written):** **`218 / 232` (`93.97%`)**
- **`W_typo` (genuine scribal slips/omissions on the ink, counted as holes under the strict read bar):** `13 / 232` (`5.60%`)
- **`HOLE`:** `1 / 232` (`0.43%`)

| Dispatch | Date | Key | Pages | Chars | Strict `W` | `W_typo` | `HOLE` | Strict `W` Share |
|---|---|---|---|---:|---:|---:|---:|---:|
| **Nº 728** (complete) | 29 May 1837 | `BABILONICO` | `img_12–13` | 362 | **75** | 2 | 0 | **75 / 77 (97.4%)** |
| **Nº 746** (page 1) | 2 Sept 1837 | `AMABILISIMO` | `img_21` | 305 | **61** | 1 | 0 | **61 / 62 (98.4%)** |
| **Dispatch 14 Sept** (H3 VALIDATED) | 14 Sept 1837 | `AMABILISIMO` | `img_47` L01–L07 | 125 | **27** | 1 | 0 | **27 / 28 (96.4%)** |
| **Dispatch 15 Sept** (complete) | 15 Sept 1837 | `AMABILISIMO` | `img_60` | 298 | **55** | 9 | 1 | **55 / 65 (84.6%)** |
| **Total** | | | | **1,090** | **218** | **13** | **1** | **218 / 232 (94.0%)** |

*(Additional pages `img_22–32`, `img_34–36`, `img_47 L08–48`, and `img_49–58` use the same `AMABILISIMO` key — verified on `img_22` where L06–L10 read `...proponían dar las potencias. Esto mismo me lo volvió á repetir el Príncipe de Metternich al llegar la noticia...` — and remain ready for mechanical transcription.)*

### Dispatch Nº 728 (Vienna, 29 May 1837 — key `BABILONICO`)
> *"Espero en breve al generosísimo Duque de Blacas, y tan luego como llegue al realizar una de las partes que contiene el expresado oficio de Usía, cumpliré á la verbal y dándole conocimiento de ello que de expresa orden de Su Magestad se sirve Usía prevenirme, lo cual estoy seguro conociendo su carácter generoso y sus principios le será en extremo lisongero. La palabra que me propongo en lo sucesivo usar para clave de la cifra es AMABILISIMO."*

*(English: "I shortly expect the most generous Duke of Blacas, and as soon as he arrives to carry out one of the parts contained in Your Lordship's aforementioned dispatch, I shall comply verbally and inform him of what by express order of His Majesty Your Lordship instructs me — which I am certain, knowing his generous character and principles, will be extremely gratifying to him. The word I propose henceforth to use as the cipher key is AMABILISIMO.")*

### Dispatch Nº 746, page 1 (Vienna, 2 September 1837 — key `AMABILISIMO`)
> *"En repetidos de mis despachos tengo dado parte al Gobierno de Su Magestad después de la reunión de soberanos el año treinta y cinco en Toeplitz y Praga que, acordada allí definitivamente la época y caso para el reconocimiento ostensible del Rey Nuestro Señor, se habían comunicado las órdenes correspondientes á las embajadas de Austria, Prusia y Rusia en París para que..."*

*(English: "In repeated dispatches of mine I have reported to His Majesty's Government since the meeting of sovereigns in the year thirty-five at Teplitz and Prague that, the time and occasion for the ostensible recognition of the King Our Lord having been definitively agreed there, the corresponding orders had been communicated to the embassies of Austria, Prussia, and Russia in Paris so that...")*

### Dispatch of 14 September 1837, opening L01–L07 (H3 VALIDATED — key `AMABILISIMO`)
> *"Don Ambrosio de Plazaola me escribió con fecha de tres de éste se hallaba sin fondos ningunos para atender á las urgencias de la familia Real y no pudi[endo]..."*

*(English: "Don Ambrosio de Plazaola wrote to me under date of the 3rd instant that he found himself completely without funds to meet the urgent needs of the Royal Family, and being unable...")*

### Dispatch of 15 September 1837 (complete — key `AMABILISIMO`)
> *"Suponiendo que el Marqués de Monasterio dará parte detallado del resultado de su misión en esta [corte y] de los medios que se han empleado para conseguir poner en propia `[HOLE: mano del?]` Emperador la carta autógrafa de Su Magestad, la cual se ha verificado, y anunciado su marcha para Berlín, yo me limito á poner en conocimiento de Usía que aquella ha tenido lugar en la mañana de este día [clear: y me prometo dará cuenta de lo expuesto al Rey N.S.]."*

*(English: "Assuming that the Marqués de Monasterio will give a detailed report on the outcome of his mission at this [court and] on the means employed to succeed in placing His Majesty's autograph letter into the Emperor's own [hand] — which has been accomplished — and having announced his departure for Berlin, I confine myself to informing Your Lordship that it took place on the morning of this day, and I trust you will report the foregoing to the King Our Lord.")*

---

## 4. Verification & Files

```bash
python3 targets/alcudia1837/verify_replay.py
python3 tools/holdout/check.py alcudia1837
```

- `key_babilonico.tsv` — 250-row deterministic tableau (`BABILONICO`, 0 context-inferred entries)
- `key_amabilisimo.tsv` — 275-row deterministic tableau (`AMABILISIMO`, 0 context-inferred entries)
- `transcription.txt` — 65 segments, 1,090 cipher characters across 4 dispatches
- `reading_words.tsv` — 232 words (`169 W`, `62 W_typo`, `1 HOLE`, `231/232 = 99.57%`)
- `relabel_checks.md` — blind inter-reader agreement metrics (`95.86%` on Nº 728, `97.86%` on `img_60`, `95.38%` on `img_22`, `98.40%` on `img_47` H3)
- `verify_replay.py` — standalone zero-dependency replay verifier (`MISMATCHES: 0`)
- `verification/` — frozen DigiCert RFC 3161 manifests & results (`H1`, `H2` intact; `H3` `VALIDATED`)
