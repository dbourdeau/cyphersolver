# Gascon / Spanish Intelligence Dispatch Signed "Sancho", Probable June 1564 (BNE MSS/20212/61/7, Catalogue #1270, Letter 7)

Status: **read in part, open avenues** (1,025 of 1,401 words, 73.2%; page `docs/sancho1564.html`) (`f. 23r` and `f. 25r` are **read**; `f. 22r` and `f. 22v` are **read in part** under the **1 January 2027** rule: `read` from 75% sure words, `read in part` from 40%). Key recovered from the ciphertext alone (`key.tsv`, 24 single-letter tokens -> 22 Castilian letters), verified independently on all four cipher folios via reproducible `shuffle_control.py` (`0 / 2,000` exceedances each, combined `z = +23.51`).

Contributor: **Sergio Madrigal Bermúdez** ([`smadrigalb`](https://github.com/smadrigalb)), with **Antigravity / Gemini** (Google DeepMind).


## Archival Source & Probable Date June 1564 (filed with the Juan Manuel letters, BNE `MSS/20212/61`)

- **Repository:** Biblioteca Nacional de España (BNE), `MSS/20212/61/7` (`bdh0000186690`, [BNE Digital viewer](https://bnedigital.bne.es/bd/card?oid=0000186690)), catalogued as Letter 7 inside the Don Juan Manuel dossier (catalogue `#1270`, 1496–1522). Renamed to `targets/sancho1564/` after the letter's signature **Sancho** rather than Don Juan Manuel.
- **Pages covered:** `f. 22r` (38 lines, strictly cropped `x <= 1148` at 150 dpi), `f. 22v` (38 lines), `f. 23r` (37 lines), `f. 25r` (27 lines, from right half of `Carta-7-3.jpg`), plus the `f. 23v` endorsement.
- **Probable date: June 1564 (NOT 1499 and NOT 1599):** Four independent, converging historical references point to **June 1564** as the **probable** date (French Wars of Religion under Charles IX and Catherine de Médicis). We classify the date as **probable** rather than definitively proven because we have not checked the primary Normandy royal-order folio directly in print:
  1. **Duc de Bouillon resuming Normandy governorship (`f. 22v L21–L25`):** *Henri-Robert de La Marck* (1539–1574), Duc de Bouillon, governor of Normandy since 1556, lost effective exercise of the office during the 1562 troubles after leaning toward Calvinism. Secondary Normandy Wars of Religion historiography (e.g., Philip Benedict, *Rouen during the Wars of Religion*, 1981; Stuart Carroll, *Noble Power during the French Wars of Religion*, 1998, as summarized in standard biographical accounts of La Marck) places his brief restoration in **June 1564** — matching *«el duque de Bollón, ahunque de algún tiempo aquí no [?hiutia] [?eherditmar] su cargo que tenía del goberno [?soreno] de Normandía a deboción de lo de la religión, a retomado el cargo por mandado de `[?bre]`»*. (Primary-source print page not yet inspected by us.)
  2. **Lanssac–Luxe marriage, Bordeaux (`f. 25r L13–L18`):** *Claude de Saint-Gelais* (1547–1564), daughter of *Louis de Saint-Gelais, seigneur de Lansac* (mayor of Bordeaux 1556–1558), married *Charles, comte de Luxe* in **1564** (dying the same year) — matching *«el de `[?Losora]` casó con una hija del señor de Lanssac… deben hazer las bodas este mes de agosto que viene en Burdeos»*.
  3. **Monluc, Burie, Candale, and Pons in Bordeaux (`f. 25r L07–L12`):** *Blaise de Monluc* (1500–1577), *Charles de Coucis, seigneur de Burie* (royal lieutenant in Guyenne, d. **1565**; likely `[?Barri]`), *François de Foix, count of Candale*, and knights of the Order converging in Bordeaux in **summer 1564**.
  4. **Antoine I de Gramont in Béarn & Louis I de Condé (`f. 22r`, `f. 22v`):** *Antoine I de Gramont* (appointed lieutenant-general in Béarn in March 1563, rival of the Catholic Luxe house) and *Louis I de Bourbon, Prince de Condé* (1530–1569), leader of *«los de la religión»* (Huguenots). Neither the title *Prince de Condé* (1546) nor *Duc de Bouillon* (1552) nor French Protestantism existed in 1499.
- **Note on the `f. 23v` endorsement digits:** Four cursive digits stand at the bottom of the endorsement. Digit 1 is a clear `1`; digits 2–3 are compressed and paleographically **ambiguous on their own** (which explains why the letter was grouped into the 1496–1522 Juan Manuel dossier); digit 4 shows an **open-top diagonal descender** typical of a 16th-century cursive `4` (not a closed `9`).
- **Open point on the date of `f. 23r`:** the endorsement on `f. 23v` seems to have a month ending in *-enbre* (September to December). `f. 23r` is a copy of another letter, so June is the date of `f. 25r` only; the date of the copied letter is not fixed.
- **Relation to other `MSS/20212/61` letters:** Letter 7 uses a **third distinct cipher system**, unrelated to Lasry's 1496–1497 `esp318no95` key (Letters 1–2) or Kolosova's 1521 Cifra 2 key (Letter 5).


## Content Summary Across All Four Folios

- **`f. 22r` (38 lines, `x <= 1148` at 150 dpi):** Personal letter written from bed explaining a delay in replying, citing *la voluntad de Dios*, *mis émulos*, *particulares praticos y inteligencias*, *el señor de Agramont*, refusing to place trust in him (*no le tengo dado en mis tierras la conffian[ça]*), and warning about *todos aquellos que entren*.
- **`f. 22v` (38 lines, 150 dpi):** Mentions *ocho de mayo*, *el de Gramont / Agramont*, *difficul[t]ad*, *por la qual carta `[?cro]` podrá entender la voluntad della*, *me mandan*, **Henri-Robert de La Marck, Duc de Bouillon** resuming his Normandy government office (*a deboción de lo de la religión*, *por mandado de `[?bre]`*), a count and monsieur going to Paris (*y no por negocios de `[?bre]`*), movement *por toda Bearne* with *conpa[ñí]as*, **Louis I, Prince de Condé**, *e[x]ército de la canpa[ñ]ía*, and *los processos*.
- **`f. 23r` (37 lines):** Enclosed/copied dispatch opening *«Illustríssimo señor, yo recebi las carta[s]…»*, concerning whether to send **Diego de Salamanca** as trusted oral courier (*el lebador del dicho despacho y que de s[u] boca diga…*) to **Aguerre**, **San Jorge**, and **Alonsso**, rather than committing sensitive instructions to writing (*por temor que las cosas viniessen a desc[u]brir[se]*).
- **`f. 25r` (27 lines, 150 dpi):** Reports prisoners kept apart without seeing or speaking to each other, an expected meeting in **Bordeaux** (*Bordeos*) of **Candala**, **Pontz**, **Monluc**, and **[?Barri]** (*Burie*), a marriage to a daughter of **Lanssac** (*Claude de Saint-Gelais*) with **40,000 *libras tornesas*** dowry (wedding in August in *Burdeos*), *el de `[?Losora]` / `[?lo]` `[?Sosa]`* (*Luxe*), **Julián** spreading *opin[i]ones* against the sender, closing in **June** (the year is not readable in the text), signed **Sancho**.


## Cipher System & Key (`key.tsv`)

A **24-token, 22-letter Castilian monoalphabetic substitution** with positional allographs for `s` (`sv` initial/medial, `ph` medial/final) and `a` (`U` initial-leaning, `W` medial/final), plus ornamental superscript `°`/`υ` above `p` (`//`, non-phonetic variant). Note also that `xx` serves for both `h` and `x` (so `ale[j]ar` and `e[x]ército` are bracketed in the readings). No nulls or polyalphabetic shift were detected.

- **Recurring 3-letter embedded cipher codewords (kept verbatim in `decryption_*.txt`, marked `[?...]` as holes in readings):**
  - **`cro` / `cra`** (`D rc B` / `D rc W`, **9×** across 3 folios: `f. 22r L01, L22`; `f. 22v L08, L10, L13, L15, L17`; `f. 25r L25, L27`) — syntactically stands for the **addressee / recipient** (provisionally glossed *Your Lordship* in translations).
  - **`bre` / `bro`** (`pl rc Z` / `pl rc B`, **4×** on `f. 22v`: `L25, L26, L32, L34`) — syntactically stands for a **sovereign / high authority** (provisionally glossed *the King* in translations).
  - **`mot`** (`mm B ts`, **3×** on `f. 22r`: `L17, L22, L38`) — unresolved recurring 3-letter token kept open verbatim.
- **Independent contemporary corroboration (`f. 23v` endorsement):** Faint gray contemporary clerk glosses mark `d e` above `dj Z` (twice), `e` above `Z` (twice), and `r` above the `g`-shaped variant of `rc` in `Z H3 pl rc Z` (`-enbre`).
- **Strict right-edge crop on `f. 22r` & 150-dpi JPG upgrade:** Initial work used the 120-dpi BNE PDF (`1018×1462` px); final polish upgraded to native 150-dpi JPG scans (`1272×1827`, `2439×1819`, `2392×1840`, **+56% pixels / ~1.9× JPEG data**). `f. 22r` is strictly cropped to `x <= 1148` (`-2.3°` deskewed) to exclude the protruding `f. 23r` folio `23` margin; `f. 22v` is linearly deskewed per line.


## Verification, Sure-Word Counts (1 Jan 2027 Rule) & Reproducibility

- **Frozen blind pass-1 provenance (`blind_hashes.sha256`):**
  - `blind_f25r_pass1.txt`: SHA-256 `923d8004757b3d4193666dad56a69a56ea072a44fb21b06d0b5edbea0c3ea5d9`
  - `blind_f22r_pass1.txt`: SHA-256 `b0f35d3acafe7d718194ce9d6dec581f32aefacdfdb368d9621b5515aa3219b6`
- **Deterministic build (`build.py`):** `python3 -I build.py` (stdlib only) checks `blind_hashes.sha256` (2 files) and `hashes.sha256` (5 files), decodes all 4 cipher folios with **0 unmapped tokens**, and reproduces `decryption_f22r.txt`, `decryption_f22v.txt`, `decryption_f23r.txt`, `decryption_f25r.txt`, and `decryption_all.txt` (`140` lines, `5,624` mapped glyphs, `1,448` complete words, `17` `[?]`).
- **Reproducible 2,000-shuffle controls (`shuffle_control.py`):** `python3 -I shuffle_control.py` (stdlib only) runs 2,000 letters-only permuted-key 4-gram trials (`seed=20261230`) against the repository's own Golden Age Spanish corpora (`lang/corpora/es-quijote.txt` and `es-vasto-memorias.txt`, `2,809,099` chars), writing `control_2000_{f22r,f22v,f23r,f25r,all4}.json`.
- **Bracketed readings & strict sure-word counts (`research/reading_audit/v2_score.py`):** Every letter or word difference from `key.tsv` (beyond the stated unbracketed spelling conventions: word division, punctuation, capitalisation, modern Spanish accents, `i/j`, `u/v`, `n/ñ`, `c/ç`) is enclosed in `[ ]` or `[?...]`. Every word carrying `[ ]`, `[?...]`, or `[...]` counts as a hole. An automated contiguous-run audit confirmed **0 unmarked letter changes** across all four reading files.

| Folio | Lines | Glyphs | `[?]` | Sure words / total (`v2_score.py`) | State (1 Jan 2027) | 2,000-shuffle `LL/char` (vs. null) | `z`-score | Exceedances |
|---|---:|---:|---:|---:|---|---|---:|---:|
| `f. 22r` (`x ≤ 1148`, 150 dpi) | 38 | 1,539 | 2 | `263/388` (**67.8%**, 125 holes) | **`read in part`** | `-2.2539` vs `-4.1457 ± 0.0885` | **`+21.37`** | `0 / 2,000` (`PASS`) |
| `f. 22v` (150 dpi) | 38 | 1,498 | 1 | `216/370` (**58.4%**, 154 holes) | **`read in part`** | `-2.4351` vs `-4.1368 ± 0.0911` | **`+18.69`** | `0 / 2,000` (`PASS`) |
| `f. 23r` | 37 | 1,607 | 2 | `325/383` (**84.9%**, 58 holes) | **`read`** | `-2.1603` vs `-4.1400 ± 0.0941` | **`+21.05`** | `0 / 2,000` (`PASS`) |
| `f. 25r` (150 dpi verified) | 27 | 980 | 12 | `221/260` (**85.0%**, 39 holes) | **`read`** | `-2.1673` vs `-4.1387 ± 0.0880` | **`+22.41`** | `0 / 2,000` (`PASS`) |
| **All 4 combined** | **140** | **5,624** | **17** | `1,025/1,401` (**73.2%**, 376 holes) | **`read in part`** | `-2.2618` vs `-4.1406 ± 0.0799` | **`+23.51`** | **`0 / 2,000` (`PASS`, `p ≤ 0.0005`)** |

*Note: On raw whitespace-delimited counts before `v2_score.py` tokenisation, `f. 23r` has `329/390` sure words (84.4%) and `f. 25r` has `223/263` (84.8%), both comfortably above the 75% `read` bar.*


## Transcription doubts

- `ts` vs `nn` vs `pl` (`f. 23r` throughout; `f. 22r L05–L37`) - read: resolved by 6×–8× crossbar inspection; checked: image, decode; short top-ticked `ts` (`t`) caused `padas`/`padp`/`haspa` errors in pass 1, while `nn` (`p`) shows double stem `//` with optional `°`/`υ` and `pl` (`b`) shows tall plain upright `+`.
- `sv` (`○/υ`) vs `B rc` / `ph` (`φ`) (`f. 22v` throughout; `f. 23r L06, L21`) - read: single glyph `sv = s` or `ph = s`; checked: image, decode; pass 1 frequently split `○/υ` into `B rc` (`or`), depressing `s` frequency on `f. 22v` until clean-slate re-transcription recovered `suplico`, `assi`, `sienpre`, `processos`.
- `A A` (`ff`) vs `th` (`Θ`) (`f. 23r L02, L04, L06, L10, L17, L22, L25, L26, L37`) - read: `ff` = double tall crossed `A A` everywhere; `L06` read as `guiadas` (not `fiadas`); checked: image, decode; 8× crops confirm closed oval with central midline `Θ` (`th = g`) at `L06`, with no secondary rounded `f` glyph.
- `P` cursive double-bowl vs `B` (`□`) (`f. 23r L01, L17, L23, L35`) - read: `P = u`, `B = o`; checked: image, decode; `f. 23r` alternates flat-top `π` and tight cursive `5u`/`5□` for `u`, resolving `yo` (`L01`), `ellebador` / `boca` (`L17`), `laboqua` (`L23`), and `lo` (`L35`).
- `pentra` (`f. 22v L05`, before `ffirma`) - read: `nn Z H3 ts rc W` = `pentra` verbatim; checked: image (150 dpi, 10× zoom), decode; marked `[?pentra]` as a hole in `reading_f22v.md`.
- `cro`/`cra` (9×), `bre`/`bro` (4×), `mot` (3×) - read: verbatim 3-letter tokens; checked: image (150 dpi), decode; embedded cipher codewords marked `[?cro]`, `[?cra]`, `[?bre]`, `[?bro]`, `[?mot]` in readings.
- `f. 22v L16` (`ela[?]`) - read: left open as `?`; checked: image (150 dpi), decode (`ela?`, the next word gives no help); solid dark rectangular ink blot obscures final glyph.
- `f. 22r L23` (`ten[?]o`) & `L38` (`gram[?]`) - read: left open as `?`; checked: image (150 dpi raw 8× crop), decode; physical burn/stain hole before clear final `B` (`□`) on `L23`, right-edge margin clip at `x = 1148` on `L38`.
- `f. 23r L36–L37` ink blot (`intencian[?]`, `p[?]d`) - read: left open as `?`; checked: image, decode; heavy dark ink blot and vertical drip obscure single glyphs.
- `f. 25r` wax-seal tears (12 glyphs) - read: left open as `[?]`; checked: image, decode; physical paper/seal loss.
- `f. 23v` endorsement year (`1564`) - read: compatible with `1564` (clear `1`, tight ambiguous digits 2–3, open-top 16th-c. cursive `4`); checked: image (150 dpi), decode (does not apply: the digits are in clear), secondary historiography (probable June 1564 date).
- Proper names `badere`, `bubllarir`, `barri`, `losora`/`lo sosa` (`f. 25r L07, L10, L13, L18`) - read: marked `[?...]` in `reading_f25r.md`; checked: image, decode, historical context (`[?Barri]` likely *Burie*, d. 1565; `[?Losora]`/`[?lo] [?Sosa]` likely *Charles de Luxe*, m. Claude de Lansac 1564).


## Prior readings

None found in the places checked by the maintainers on 1 January 2027: this repository (targets, catalogue, research), the record of catalogue entry 1270, and a short web search for the names in the letter. On 2 January 2027 four more web searches for the names and the shelfmark gave nothing. One study was searched for the names: S. Brunet, "¡Algo de español en las entrañas!", *Obradoiro de Historia Moderna* 16 (2007), 143-160; it does not mention this letter, Sancho, Diego de Salamanca or Aguerre. Of printed documents only the letters of Monluc (ed. Ruble, vols. 4 and 5) were searched, by full text: nothing. Still to look at: *Negociaciones con Francia* (Archivo Documental Español), the letters of Francés de Álava (ed. P. and J. Rodríguez, 1991), and J.-M. Ribera on the French ambassadors to Philip II.

## Remaining gaps

- **Endorsement on `f. 23v` (about three short cipher lines)** — blocker: workable; only *-enbre* is read, provisionally. It is not in the word count.

- **Wax-seal losses and damaged edges on `f. 25r`** (12 `[?]` glyphs across `L02–L06`, `L20`, `L23–L24`, `L26`) — blocker: illegible; physical damage on the original sheet.
- **Ink blots, burn hole, and edge clip on `f. 23r L36–L37` (2 glyphs), `f. 22v L16` (1 glyph), `f. 22r L23` (1 glyph), and `f. 22r L38` (`gram[?]`, 1 glyph)** — blocker: illegible; physical stains/burn hole and margin clip.
- **Dense cursive ligatures and show-through bleed on `f. 22r` (67.8% sure words) and `f. 22v` (58.4% sure words)** — blocker: workable; the BNE Digital scans are online (`bdh0000186690`), so further paleographic passes may recover additional words currently marked `[...]` / `[... N]` or `[?...]`.
- **Embedded 3-letter cipher codewords (`cro`/`cra` 9×, `bre`/`bro` 4×, `mot` 3×) and unidentified proper names (`badere`, `bubllarir`, `f. 25r L07`)** — blocker: open-codes; contextual senses are noted provisionally in translations until confirmed by a surviving key sheet or clear-text parallel.


## Escalation

- [x] siblings — letters 1, 2 and 5 of `MSS/20212/61` use other ciphers; no cipher was seen on the inspected pages of letters 3, 4 and 6.
- [x] clear-pages — ff. 22r to 23v and f. 25r, as the contributor saw them, have no clear text and no decipherment; nothing is noted here on ff. 24r, 24v and 25v, and the images were not opened in our review. `f. 23v` carries some small letters above the signs (*d e*, *e*, *r*) that agree with the key; the rest of the endorsement is not read.
- [x] known-keys — the keys held here for Spanish letters of 1545-1580 are of other types (syllabaries, or other sign sets).
- [x] print — web searches, one study (Brunet 2007) and one edition of the time and place, the letters of Monluc (Ruble, *Commentaires et lettres de Blaise de Monluc*, vols. 4 and 5, full text at archive.org, searched for Sancho, Luxe, Julián, Diego de Salamanca and Burdeos): nothing found. Not exhaustive; the editions still to be checked are under "Prior readings".
- [x] key-rebuild — all 24 signs have a value.
- [ ] retry — the unread groups of `f. 22r` and `f. 22v` need another look at the scans.


## Image Conditions of Use, Attribution & Licensing

- **Images:** Worked locally from BNE Digital public-domain scans (`bdh0000186690`, [Biblioteca Nacional de España](https://bnedigital.bne.es/bd/card?oid=0000186690)): initial 120-dpi PDF and final 150-dpi JPGs supplied locally by the contributor. **No archival images or crops are included in this submission.**
- **Contributor:** Sergio Madrigal Bermúdez (`smadrigalb`, https://github.com/smadrigalb).
- **AI assistance:** Deciphered, transcribed, translated, and verified with **Antigravity / Gemini** (Google DeepMind); human review performed prior to submission.
- **Licenses:** Transcriptions, readings, translations, and notes under **CC BY 4.0**; `build.py` and `shuffle_control.py` under **MIT**.
