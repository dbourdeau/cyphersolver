# General Mariano Escobedo and the Minister of War, twenty-one telegrams and letters in letter pairs, March to July 1876 (catalogue 11474)

Status: read in part: 410 of 461 cipher words (88.9%) in 26 texts; 21 of them are read, 2 read in part, 3 decoded only. The telegram of 15 April is read (5 cipher words in all: 3 read directly from the transmitted stream and 2 — *reparar* and *Tampico* — containing a letter restored from the 1-character telegraph slip; `floor_used: true`, `cipher_words: 5`, `holes: 2`).

1 January 2027: 5 more telegrams (issues #5882 and #5892; 4 read, 1 decoded, not read), in the section "Five more telegrams, March to August 1876". All 26 texts of the folder: 21 read, 2 read in part, 3 decoded, not read; 410 of 461 cipher words (88.9%).

31 December 2026: 20 more telegrams (issues #5688, #5694, #5732 and #5735; 14 read, 4 read in part, 2 decoded, not read), in the section "Twenty more telegrams and letters, March to July 1876".

## 1. The document

- **Archive:** AHSEDENA, Fondo Operaciones Militares, `exp. XI/481.4/10846`, f. 1 (PDF p. 3).
- **Route & Date:** Deposited in San Luis Potosí on 15 April 1876, received in Mexico City on 17 April 1876 at 4:05 PM (*por extraordinario de Apizaco á Jilotepec*), from General Mariano Escobedo to the Minister of War (Ignacio Mejía).
- **Mystery in 1876:** A clerk in the Ministry of War penciled nine decoded letters (`r a e u e u e s`, no letter over `yk`, then `t`) directly over pairs 1–8 and 10 of Run 1, then gave up. Minister Mejía endorsed the foot of the sheet in pencil: *"Abl 17/76 — El parte de la cifra esta ininteligible. Repitalo rectificando. — Mejía."*

## 2. Prior publication of the key and the 5×5 Polybius layout

The substitution table was previously published by **Roberto Narváez**, "Algunos ejemplos de criptografía militar mexicana (1860-1879)", *Historia Mexicana* 65:2 (2015), pp. 866–869 (https://www.scielo.org.mx/pdf/hm/v65n2/2448-6531-hm-65-02-00841.pdf), which solves another Escobedo telegram of 17 March 1876 in the same table. Our new contribution here is:

1. Identifying the underlying **5×5 column-major Polybius square** structure over the 25-letter Spanish alphabet (`abcdefghijlmnñopqrstuvxyz`, omitting `k` and `w`, including `ñ`) using the five coordinate letters `{x, y, k, b, z}` (where the looped letter is `b`, matching both the ink of exp. 10846 p. 3 and the facsimile in Narváez 2015);
2. Diagnosing the **lost `z`** (and merged trailing `y`) that shifted Run 1 and made the dispatch unreadable to the Ministry in 1876; and
3. Producing the full reading of this 15 April 1876 telegram (5 cipher words: *reparar*, *fortificación*, *de*, *Tampico*, *necesario*).

| Row \ Col | `x` | `b` | `y` | `z` | `k` |
|-----------|-----|-----|-----|-----|-----|
| **`x`** | `a` | `f` | `l` | `p` | `u` |
| **`y`** | `b` | `g` | `m` | `q` | `v` |
| **`k`** | `c` | `h` | `n` | `r` | `x` |
| **`b`** | `d` | `i` | `ñ` | `s` | `y` |
| **`z`** | `e` | `j` | `o` | `t` | `z` |

- **Confirmation from the 1876 Ministry clerk (9 of 9 pencil glosses):** Decoding Run 1's raw transmitted pairs 1–8 (`kz xx zx xk zx xk zx bz`) and pair 10 (`zz`) through this square produces **`r a e u e u e s`** and **`t`** — matching all **9 of 9** penciled letters written by the 1876 Ministry clerk on the original sheet (there is no pencil letter over pair 9 `yk`, so `yk = v` rests on the 5×5 square and Narváez 2015, not on a gloss).
- **Confirmation from Run 2:** Run 2 (`ky zx kx zx bz xx kz bb zy`) was transmitted without error and decodes directly to **`necesario`** (*"y por creerlo **necesario**"*).

## 3. Why the 1876 Ministry could not read Run 1

The intended plaintext of Run 1 (29 letters, 4 words) was **`reparar fortificacion de Tampico`**:

- **Intended 58-letter Polybius stream:**
  `kz zx xz xx kz xx kz xb zy kz zz bb xb bb kx xx kx bb zy ky bx zx zz xx yy xz bb kx zy`
- **What happened in transmission:** A single letter **`z`** was dropped at position 2 (inside `kz zx` = `re`, turning `k[z]zx` into `kzx...`). Because the telegraph office grouped incoming cipher letters strictly in pairs of two, every subsequent pair of Run 1 shifted left by one character (`kz. xx. zx. xk. zx. xk. zx. bz. yk. zz. ...`), turning the entire 28-pair run into gibberish (`raeueuesvt...`) and leaving the final letter `y` of `zy` (`o`) standing alone right before the clear Spanish conjunction `y` in `y por creerlo`, where the two `y`s merged (`...xz. y por creerlo`).
- **Word count:** 5 words in total are in cipher (*reparar*, *fortificación*, *de*, *Tampico*, *necesario*); two of them (*reparar* and *Tampico*) each contain one restored letter (`z` in *reparar*, trailing `y` in *Tampico*), recorded as `cipher_words: 5`, `holes: 2`, `floor_used: true`.
- **Historical cross-confirmation:** The clear closing sentence of the very same telegram reads: *"Teniente coronel Aldana está en **Tampico** y podría ayudar"* — independently confirming **`reparar fortificacion de Tampico`**.
- **Note on clear-text orthography:** Line 5–6 writes `poria ayudar` (clerk's omission of `d` in *podría*).

## Transcription doubts

Visual inspection of `exp. XI/481.4/10846`, PDF p. 3 (including a high-resolution crop of the cipher lines) was carried out by an AI vision session only (no independent human palaeographer checked the original sheet beyond the maintainer review of the looped `b` and the nine pencil letters).

- `b` (throughout R1 and R2, e.g. `bz`, `zb`, `bx`, `bb`, `bk`, `xb`, `yb`) - read: b; checked: image, decode, transcription; the sheet writes a looped lowercase `b`, matching the facsimile in Narváez (2015, pp. 866–869) (earlier draft misread this letter as `t`, corrected to `b` across all files).
- `yk` (Run 1, pair 9) - read: yk; checked: image, decode, transcription; there is no pencil letter over `yk` on the sheet (the clerk wrote nine pencil letters: `r a e u e u e s`, then `t` over `zz`).
- `poria` (clear text, line 5–6) - read: podría; checked: image, transcription (decode does not apply, the word stands in clear); ink clearly writes `po- / ria` (omitting `d`).

## Twenty more telegrams and letters, March to July 1876 (issues #5688, #5694, #5732 and #5735)

Added on 31 December 2026 from issues #5688, #5694, #5732 and #5735 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_5688-5735.md) · [English](translation_5688-5735.md) · [transcription](transcription_5688-5735.txt) · [word by word](words_5688-5735.tsv) · [check](decode_5688-5735.py)

They were sent between March and July 1876 by General Escobedo, except one of Governor Mena of Veracruz and one of the minister. The key is the square that Roberto Narváez printed in 2015 (section 2); with it they were read by tox5tox5. The hunt notes of this repository (research/hunt_2026-12-23/mexico/held.json, mexico3 and mexico4) list most of the pages, and the clerks of 1876 deciphered many of them between the lines. No cell had to be added to the square.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [11638 pp. 184-185](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11638.pdf#page=184) | Gov. José M. Mena to the Minister of War | Jalapa, 2 March 1876 | p. 186 | 281 | 49 | 36 | 13 | 0 | read |
| [11359 p. 33](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11359.pdf#page=33) | Gen. M. Escobedo to the Minister of War | Guanajuato, 16 March 1876 | p. 34 | 36 | 5 | 3 | 2 | 0 | read |
| [11361 p. 221](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11361.pdf#page=221) | Gen. M. Escobedo to the Minister of War | Guanajuato, 16 March 1876 (second) | between the lines, and p. 222 | 24 | 4 | 3 | 1 | 0 | read |
| [11364 pp. 4-5](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11364.pdf#page=4) | Gen. M. Escobedo to the Minister of War | San Luis Potosí, 5 April 1876 | p. 5 | 118 | 26 | 12 | 14 | 0 | read |
| [11359 p. 74](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11359.pdf#page=74) | Gen. M. Escobedo to the Minister of War | San Luis Potosí, 6 April 1876 | between the lines, and p. 75 | 78 | 19 | 14 | 5 | 0 | read |
| [11359 pp. 82-84](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11359.pdf#page=82) | Gen. M. Escobedo, letter to the Minister of War | San Luis Potosí, 7 April 1876 | between the lines | 203 | 46 | 45 | 1 | 0 | read |
| [11359 p. 81](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11359.pdf#page=81) | Gen. M. Escobedo to the Minister of War | San Luis Potosí, 12 April 1876 | between the lines | 85 | 16 | 14 | 2 | 0 | read |
| [11359 p. 137](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11359.pdf#page=137) | Gen. M. Escobedo to the Minister of War | San Luis Potosí, 16 April 1876 | between the lines | 60 | 15 | 11 | 4 | 0 | read |
| [11359 pp. 148-149](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11359.pdf#page=148) | Gen. M. Escobedo to the Minister of War | Monterrey, 2 May 1876 | between the lines | 206 | 40 | 22 | 15 | 3 | read in part |
| [11359 p. 147](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11359.pdf#page=147) | Gen. M. Escobedo to the Minister of War | Monterrey, 3 May 1876 | between the lines | 29 | 7 | 2 | 1 | 4 | decoded, not read |
| [11359 p. 172](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11359.pdf#page=172) | Gen. M. Escobedo to the Minister of War | Mier, 10 May 1876 | between the lines, first half only | 65 | 12 | 9 | 1 | 2 | read (floor) |
| [11359 p. 173](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11359.pdf#page=173) | Gen. M. Escobedo to the Minister of War | Mier, 11 May 1876 | none | 38 | 9 | 4 | 0 | 5 | decoded, not read |
| [11358-1 pp. 102-103](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11358_1.pdf#page=102) | Gen. M. Escobedo to the Minister of War | Camargo, 14 May 1876 | none | 189 | 41 | 29 | 0 | 12 | read in part |
| [11358-1 pp. 112-113](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11358_1.pdf#page=112) | Gen. M. Escobedo to the Minister of War | Reynosa, 17 May 1876 | first third | 171 | 32 | 26 | 2 | 4 | read in part |
| [11358-1 p. 114](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11358_1.pdf#page=114) | the Minister of War, I. Mejía to Gen. M. Escobedo | Mexico City, 22 May 1876 or later | first half | 59 | 10 | 10 | 0 | 0 | read |
| [11358-1 pp. 208-209](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11358_1.pdf#page=208) | Gen. M. Escobedo to the Minister of War | Monterrey, 8 June 1876 | first words | 78 | 22 | 16 | 0 | 6 | read in part |
| [11358-1 p. 230](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11358_1.pdf#page=230) | Gen. M. Escobedo to the Minister of War | Saltillo, 18 June 1876 | between the lines, letter by letter | 54 | 13 | 8 | 5 | 0 | read |
| [11631 pp. 43-44](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11631.pdf#page=43) | Gen. M. Escobedo to the Minister of War | Saltillo, 12 July 1876 | p. 45 | 81 | 11 | 8 | 3 | 0 | read |
| [11358-1 p. 277](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11358_1.pdf#page=277) | Gen. M. Escobedo to the Minister of War | Saltillo, 13 July 1876 | at the foot | 64 | 15 | 12 | 3 | 0 | read |
| [11640 p. 145](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11640.pdf#page=145) | Gen. M. Escobedo to the Minister of War | Monterrey, 25 July 1876 | letters above most of the cipher | 32 | 8 | 5 | 3 | 0 | read |

Together: 1951 signs, 400 cipher words, 289 from the key, 75 more from a clear text of the time, 36 holes (364 of 400, 91.0%).

Words that the signs do not give exactly (in brackets what the key gives):

- 11638 pp. 184-185: *Corella* (corena), *fué* (fuc), *Cristóbal* (crial), *Yanhuitlán* (yanhustlan), *en* (e?), *muchas* (muccas), *Cosamaloapan* (cosamaloalam), *llegó* (lego), *fuerza* (fuerzp), *si* (s), *usted* (usteb), *sírvase* (siruasz), *lleva* (leva)
- 11359 p. 33: *Doctor* (docto?), *Victoria* (?ictoria); written twice: *y*, *Victoria*
- 11361 p. 221: *encontrar* (enconerar)
- 11364 pp. 4-5: *el* (e?), *día* (??a), *ocupó* (?cupo), *Díaz* (d?az), *aquella* (aquela), *plaza* (plaua), *hombres* (hlmbres), *guarnición* (guarncion), *con* (ron), *ocuparon* (oczuparon), *Morelos* (morpl), *como* (o?), *de* (?e), *hombres* (hombred)
- 11359 p. 74: *Porfirio* (po?firio), *día* (d?a), *dos* (dod), *precaria* (preca?ia), *al* (a)
- 11359 pp. 82-84: *ocuparon* (ocuparn)
- 11359 p. 81: *veinte* (?einte), *arreglado* (arregla); signs left over: kx (c)
- 11359 p. 137: *rumbo* (rzmbo), *y* (no signs), *González* (vonzales), *recursos* (recucsos)
- 11359 pp. 148-149: *Matamoros* (gatameros), *[?]* (lonrelio) hole, *avanzadas* (avanzadadus), *Martínez* (mertinez), *en* (e), *de* (ie), *hombres* (hombrot), *Revueltas* (ieqelta), *leguas* (legua), *Palacios* (palacio), *movimiento* (meuuimielt) hole, *[?]* (no signs) hole, *caminos* (caminor), *iniciativa* (inicietiva), *lanzando* (lanzandl), *columnas* (clozmñas), *proporcionaran* (pso?orrionaram), *recursos* (recupsos); signs left over: bb (i)
- 11359 p. 147: *Van* (va) hole, *[?]* (iolo) hole, *tres* (tre) hole, *de* (de), *[?]* (haquehacer) hole; signs left over: bb (i)
- 11359 p. 172: *estado* (edtadl), *Bravo* (bravn) hole, *Zona* (tvna) hole; written twice: *lalio*
- 11359 p. 173: *doy* (do?) hole, *tropa* (trota) hole, *caballadas* (cabllas) hole, *pasado* (patado) hole, *sobre* (dobre) hole; signs left over: xx (a)
- 11358-1 pp. 102-103: *de* (da) hole, *pasturas* (pastucas) hole, *Unidos* (unmdls) hole, *alimento* (?limento) hole, *carne* (cacne) hole, *sola* (soll) hole, *un* (zn) hole, *centavo* (centlvo) hole, *algún* (alfun) hole, *urgencia* (ucgencia) hole, *situación* (situadhon) hole, *crítica* (ccitica) hole; signs left over: xk (u), yy zz (mt), xy (l)
- 11358-1 pp. 112-113: *Matamoros* (matamos), *Absoluta* (aqsoluta), *carencia* (carancila) hole, *pasturas* (paspuras) hole, *Estados* (estacos) hole, *Ruego* (ruegl) hole; signs left over: bz (s); written twice: *al*, *contado*
- 11358-1 pp. 208-209: *Díaz* (??az) hole, *compromiso* (colpromiso) hole, *para* (ara) hole, *de* (se) hole, *este* (eite) hole, *Rémington* (reminton) hole
- 11358-1 p. 230: *Díaz* (diau), *la* (oa), *Sierra* (fiecra), *de* (da), *que* (qua); signs left over: bx bb (di)
- 11631 pp. 43-44: *informe* (infosme), *interventor* (intervtor), *correos* (borreos)
- 11358-1 p. 277: *sigue* (siguiñ), *regresa* (regrda), *Monterrey* (meonteray)
- 11640 p. 145: *luego* (?uego), *jefe* (geje), *acabará* (acabaraajja)

Checks:

- The key was run over all the signs by script (decode_5688-5735.py --check): the counts are in the table. A word with a wrong, missing or supplied letter is a hole, unless a clear text of the time gives it.
- The scans were not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts. The printed literature and DECODE were not searched for these telegrams.

Credit: tox5tox5, with Claude (Anthropic) (issues #5688, #5694, #5732 and #5735): the copies, the readings and the translations. Images: AHSEDENA, Memórica México (linked, not copied).

## Five more telegrams, March to August 1876 (issues #5882 and #5892)

Added on 1 January 2027 from issues #5882 and #5892 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_5882-5892.md) · [English](translation_5882-5892.md) · [transcription](transcription_5882-5892.txt) · [word by word](words_5882-5892.tsv) · [check](decode_5882-5892.py)

Four of them have letters of 1876 written over the groups; that of 10 April only in its first half. That of 3 July has no clear text, and only one of its eleven words comes out without a wrong letter. Its sense is plain (*gobierno del Estado*, *medida urgente*), but by the count it is decoded, not read. In the telegram of 20 March the name *Buzo* is doubtful (contributor). The hunt notes of this repository (research/hunt_2026-12-23/mexico/held.json) list the first four. No cell had to be added to the square that Roberto Narváez printed in 2015.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [11522 p. 10](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11522.pdf#page=10) | Gen. Mariano Escobedo to the Minister of War | Guanajuato, 18 March 1876 | over the groups | 52 | 10 | 9 | 1 | 0 | read |
| [11565 p. 8](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11565.pdf#page=8) | Gen. Mariano Escobedo to the Minister of War | Celaya, 20 March 1876 | over the groups | 31 | 6 | 2 | 3 | 1 | read |
| [11522 pp. 40-41](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11522.pdf#page=40) | Gen. Mariano Escobedo to the Minister of War | San Luis Potosí, 10 April 1876 | over the groups, first half only | 130 | 21 | 17 | 2 | 2 | read |
| [11288 p. 75](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11288.pdf#page=75) | Gen. Mariano Escobedo to the Minister of War | Monterrey, 3 July 1876 | none | 74 | 11 | 1 | 0 | 10 | decoded, not read |
| [11522 p. 113](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11522.pdf#page=113) | Gen. Mariano Escobedo to the Minister of War | San Luis Potosí, 17 August 1876 | over the groups | 32 | 8 | 8 | 0 | 0 | read |

Together: 319 signs, 56 cipher words, 37 from the key, 6 more from a clear text of the time, 13 holes (43 of 56, 76.8%).

Words that the signs do not give exactly (in brackets what the key gives):

- 11522 p. 10: *cabe* (abe)
- 11565 p. 8: *Rocha* (cocha), *Buzo* (buz?) hole, *están* (esta?), *Salado* (dalado)
- 11522 pp. 40-41: *precisos* (precisod), *remplazos* (remplaazos), *fuerza* (fuarza) hole, *lejos* (lefos) hole
- 11288 p. 75: *del* (sel) hole, *Estado* (pftado) hole, *ha* (he) hole, *concentrado* (concentra) hole, *distritos* (distritsy) hole, *denunciado* (denuncipdo) hole, *pronunciarse* (prsnunciarse) hole, *con* (non) hole, *medida* (medidp) hole, *urgente* (rgente) hole

Checks:

- The key was run over all the signs by script (decode_5882-5892.py --check): the counts are in the table. A word with a wrong, missing or supplied letter is a hole, unless a clear text of the time gives it.
- The scans were not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts. The printed literature and DECODE were not searched for these telegrams.

Credit: tox5tox5, with Claude (Anthropic) (issues #5882 and #5892): the copies, the readings and the translations. Images: AHSEDENA, Memórica México (linked, not copied).

## Remaining gaps

- `reparar` (Run 1, word 1) and `Tampico` (Run 1, word 4) - blocker: illegible; each word contains one letter lost in 1876 telegraph transmission (dropped `z` at character 2 of Run 1 and trailing `y` absorbed into clear `y`); 3 of 5 cipher words decode without restoration and all 5 read cleanly after restoring the single dropped `z` and merged `y`.
- 11359 pp. 148-149: 3 of 40 cipher words: not sure or not read. Blocker: illegible; garbled on the only copy known; no clear text of the time was found.
- 11359 p. 147: 4 of 7 cipher words: not sure or not read. Blocker: illegible; garbled on the only copy known; no clear text of the time was found.
- 11359 p. 173: 5 of 9 cipher words: not sure or not read. Blocker: illegible; garbled on the only copy known; no clear text of the time was found.
- 11358-1 pp. 102-103: 12 of 41 cipher words: not sure or not read. Blocker: illegible; garbled on the only copy known; no clear text of the time was found.
- 11358-1 pp. 112-113: 4 of 32 cipher words: not sure or not read. Blocker: illegible; garbled on the only copy known; no clear text of the time was found.
- 11358-1 pp. 208-209: 6 of 22 cipher words: not sure or not read. Blocker: illegible; garbled on the only copy known; no clear text of the time was found.
- 11288 p. 75: 10 of 11 cipher words: not sure or not read. Blocker: illegible; garbled on the only copy known; no clear text of the time was found for them.

## Escalation

- [x] siblings: Narváez (2015, pp. 866–869) solves Escobedo's 17 March 1876 telegram in the same table.
- [x] clear-pages: clear opening and closing sentences on the same leaf (*está en Tampico y podría ayudar*) confirm the decoded place name.
- [x] known-keys: matched to Narváez (2015) and verified against the 5×5 column-major Spanish Polybius square (`rows=x,y,k,b,z`, `cols=x,b,y,z,k`) and all 9 of 9 Ministry clerk pencil glosses (`r a e u e u e s`, then `t`).
- [x] print: Roberto Narváez, *Historia Mexicana* 65:2 (2015), pp. 866–869.
- [x] key-rebuild: independently reconstructed the 5×5 column-major square and diagnosed the 1-character telegraph drop of `z` (+ merged trailing `y`).
- [x] retry: deterministic replay verified via `python3 targets/escobedo1876/decode.py`.
