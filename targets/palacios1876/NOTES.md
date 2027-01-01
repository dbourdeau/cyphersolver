# palacios1876: General M. Palacios (and General M. Escobedo), San Luis Potosí, to the Minister of War, 21 January – 2 April 1876 (Catalogue #13025)

Status: **read in part, open avenues** (114 of 137 cipher words = 83.2% in telegrams T1 to T7; telegram T8, 5 of 9 words, is *decoded, not read* and is left out of the count).

1 January 2027: 2 more telegrams (issue #5882; 2 read), in the section "Two more telegrams, February and March 1876". All 15 texts of the folder: 12 read, 1 read in part, 2 decoded, not read; 339 of 381 cipher words (89.0%), the decoded ones left out.

31 December 2026: 5 more telegrams (issues #5688 and #5730; 3 read, 1 decoded, not read, 1 read in part), in the section "Five more telegrams, January to March 1876".

One letter stands for one letter, *ll* is a sign of its own, and `w` stands between the words. 840 signs, of them 702 letters. No sign is unread, but 27 of the 146 words of all eight telegrams have a wrong, missing or extra letter. Trigram control: Z = +19.56, 0 of 5,000. No person has checked the reading.

## Provenance & Image Conditions
- **Archive:** Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares:
  - `exp. XI/481.4/11632`, PDF pp. 2, 3, 5, 6, 7, 10, 23 (ff. 1, 2, 4, 5, 6, 9, 20) — telegrams T1–T2, T4–T8.
  - `exp. XI/481.4/11530`, PDF p. 2 (f. 1) — telegram T3 (19 Feb 1876, received 20 Feb).
  - `exp. XI/481.4/11282`, PDF pp. 2, 3 — listed in catalogue #13025, but `SEDENA_AH_XI_481_4_11282.pdf` returned HTTP 404 on Memórica México on 28 December 2026 and could not be downloaded or transcribed.
- **Image conditions:** Scans are crisp, legible copperplate receiving sheets linked by URL and SHA-256 in `sources.tsv`, not copied into this repository (`Uso educativo no comercial`).

## Cipher System, Shared Key & Prior Work
- **Shared key (`targets/tolentino1875b` & `condey1876`):** The key is the one of `targets/tolentino1875b` (already in the repository, Andrew Beling) and `condey1876` (PR `#4670`). All 15 values of `tolentino1875b` are the same here. All values of `condey1876` are the same except one: it has `m` for *z*, on one word (*diez*); here *z* is `n` and `m` is *x*.
- **Earlier project note (21 Dec 2026):** The project (`bourdeau`) noted this key on 21 December 2026 (`catalogue.json` `#13025`, `vetting.key_held`, hunt lane `21/digital`); `first_break` is `false`.
- **Independent corroborating evidence (issue `#4766`):** Lieutenant Colonel Ramírez sent the 17 March 1876 news (Telegram 7, `XI/481.4/11632` p. 10) in his own cipher the same day (`XI/481.4/11632` p. 9, [ramirez1876](../ramirez1876/NOTES.md), issue `#4766`). His telegram reads *no cabe duda que mañana se reunen gavillas de martines en hacienda buenavista salgo esta noche a impedirlo respondo del buen exito*. T7 has the same 22 words, except *el* for *del*. This confirms the five mended words of T7 (*duda*, *gavillas*, *en*, *Buenavista*, *éxito*).
- **System:** Pure 1-to-1 monoalphabetic letter substitution with 24 single letters, the Spanish digraph `ll = ll` (distinct from single `l = v`, though `Orellana` on T6_L07 uses double `a a` for `ll`), and explicit word separator `w` (26 attested symbols total). Single `c` represents both `n` and `ñ` (*Treviño*, *mañana*).
- **Key:** `a=l, b=m, c=n/ñ, d=d, e=o, f=q, g=r, h=h, i=s, j=u, l=v, ll=ll, m=x, n=z, o=a, p=p, q=b, r=c, s=e, t=t, u=f, v=g, w=<space>, x=i, y=y, z=j`. Notice that six letters (`d, h, p, t, y` and digraph `ll`) map to themselves.
- **Historical context:** During the early months of the Plan de Tuxtepec revolt (January–April 1876), General M. Palacios in San Luis Potosí (and General Mariano Escobedo in T8, 2 April 1876, using the identical key) sent ciphered intelligence to Minister of War Ignacio Mejía tracking Porfirista officers and rebel movements: Donato Guerra in Salinas (21 Jan), Gerónimo Treviño visiting Palacios's house (21 Jan), ex-Lt. Col. Muriel (19 Feb), General Sóstenes Rocha passing through Gogorrón with 11 armed men and barracks leaflets reading *"viva Mejía, muera Lerdo"* (20 Feb), rumors of Rocha marching to Zacatecas and alert to Revueltas (21 Feb), forty *gefes* and officers, among them one Orellana, who passed El Maguey on the way to Lagos (22 Feb), Lt. Col. Ramírez moving against Martínez's bands at Hacienda Buenavista (17 Mar, corroborated by issue `#4766`), and one Juan, called a commissioner of Porfirio to get funds, reported by Escobedo (2 Apr).

## Count

Whole cipher words, from separator to separator, or to a line in clear text. The replay ([replay.py](replay.py)) joins the lines of each telegram since 28 December 2026. Before that it took each line alone, so a word cut by the end of a line counted as two: 139 of 166 (83.7%) was a count of pieces of words, not of words.

| telegram | cipher words | as written | share | state |
|---|---|---|---|---|
| T1, 21 January | 18 | 12 | 66.7% | read in part |
| T2, 21 January | 11 | 11 | 100% | read |
| T3, 19 February | 14 | 13 | 92.9% | read (one hole, short text) |
| T4, 20 February | 25 | 23 | 92.0% | read (two holes, short text) |
| T5, 21 February | 29 | 24 | 82.8% | read in part |
| T6, 22 February | 18 | 14 | 77.8% | read in part |
| T7, 17 March | 22 | 17 | 77.3% | read in part |
| **T1 to T7** | **137** | **114** | **83.2%** | |
| T8, 2 April | 9 | 5 | 55.6% | decoded, not read (under 60%) |

A word with a corrected letter is a hole, also when the sentence makes it certain. `docs/_replay.py` gives 120 of 146 for all eight telegrams, one more than this table (119). It takes *u* and *v* as one letter, but they are two signs in this key, and *ga[v]illas* in T7 has the sign for *u*.

## Statistical Control (`control.py`)
- 5,000 random permutations of the 25 letter values in `key.tsv` (excluding word separator `w`) evaluated on all 702 letter tokens (706 decoded chars) under Spanish character-trigram log-likelihood (`embedded_es_corpus`): real = `-9.1026`, null = `-9.8136 +/- 0.0364` (max `-9.6102`), **`Z = +19.56`**, **`0/5000`** (`p < 0.00020`).

## Transcription audit & receiving-sheet slips
- All eight telegrams were re-read strictly letter-by-letter against the scans without key bias; every receiving-sheet slip is kept verbatim in `transcription.txt` and bracketed in `reading.md`. The review compared all eight again with the scans (29 December 2026) and corrected eight signs in T1, T4, T5, T6 and T8:
  - **Accents & closing flourishes:** The receiving telegrapher occasionally wrote acute accents over cipher vowels (`ó`, `á`, `í`) and an `e`-like closing flourish at the end of a dispatch (T3_L05, T4_L11, matching the flourish after the signature *Palacios*); these are scribal ornaments and not cipher letters.
  - **T1 (`11632` p. 2):** `r s` for `r x` and `d e e i` for `d e i` (*pronunc[i]ad[o]s*), `v s v s` for `v s u s` (*ge[f]e*), `r c g` for `r e g` (*c[o]r[r]eo*), single `g` in *Gue[rr]a* and *c[o]r[r]eo*, missing `n` in *fuer[z]a*, `s i t i` for `s m t s` (*e[x]t[e]rminar*).
  - **T3 (`11530` p. 2):** `o e t x v j e` for `o c t x v j e` (*a[n]tiguo*).
  - **T4 (`11632` p. 5):** stray `e` in `d e x r s c` (*d[i]cen*); `b j s q o` for `b j s g o` (*mue[r]a*); `b s z x o` decodes verbatim as *Mejía* (*viva Mejía, muera Lerdo*), possibly a genuine slogan or a telegraph slip for *Méjico*.
  - **T5 (`11632` p. 6):** `x o` for `a o` (*[l]a*), `b o c o e o` for `b o c o c o` (*maña[n]a*), `h e i` for `h e y` (*ho[y]*), `e e` for `c e` (*[n]o*), `s i f j x n o i` for `s i f j x i o i` (*pesqui[s]as*). The separator after *doy* and after *mis* is written `n`; it is entered as `w`.
  - **T6 (`11632` p. 7):** `d x r h l i` for `d x r h e i` (*dich[o]s*), `v s v s i` for `v s u s i` (*ge[f]es*); `g s a a o e o` for `g s a a o c o` (*Orella[n]a*); `a o u e i` (`lafos`), over the end of a line, is *La[g]os*: `u` for `v`, the two signs that this copyist also exchanges in *ge[f]e* (T1), *ge[f]es* (T6) and *conse[g]uir* (T8). Read at the write-up of 28 December 2026 by an AI agent, which looked at the scan: the sheet has `a o`, a new line, then `u e i w`.
  - **T7 (`11632` p. 10):** `d e j d o` (`[duda]`), `v o j x ll o i` (`ga[v]illas`), `s b w` (`e[n]`), `w l j s c o l x i t o` (`[B]uenavista`), `s m x r t e w` (`[éxito]`).
  - **T8 (`11632` p. 23):** `o u s i o` (`afesa`) before *Juan* is probably *a esa* ("in that city"), with `u` for the separator `w`. It goes with the clear words *debe llegar*. Proposed at the write-up of 28 December 2026 by an AI agent, which looked at the scan. The sheet has 6 April as the day of receipt, not 5 April as first copied; `z j o e` (*Jua[n]*), `r e c i s u j x g` (*conse[g]uir*), and `g s r j q g i c y` (*[recursos]*).

## Transcription doubts

- none: the review compared all eight telegrams with the scans sign by sign and recorded no sign as doubtful; the eight signs that it changed are in the list above.

## Five more telegrams, January to March 1876 (issues #5688 and #5730)

Added on 31 December 2026 from issues #5688 and #5730 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_5688-5730.md) · [English](translation_5688-5730.md) · [transcription](transcription_5688-5730.txt) · [word by word](words_5688-5730.tsv) · [check](decode_5688-5730.py)

Four of General Palacios at San Luis Potosí and one from Veracruz, by Juan E. de Foster: the key was used there too. [condey1876](../condey1876/NOTES.md) and [tolentino1875b](../tolentino1875b/NOTES.md) are in the same key. Those of 18 January and 13 March have clear copies.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [11359 p. 8](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11359.pdf#page=8) | Gen. M. Palacios to the Minister of War | San Luis Potosí, 17 January 1876 | none | 29 | 6 | 4 | 0 | 2 | read (floor) |
| [11359 p. 9](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11359.pdf#page=9) | Gen. M. Palacios to the Minister of War | San Luis Potosí, 18 January 1876 | p. 10 | 136 | 34 | 27 | 7 | 0 | read |
| [11627 p. 96](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11627.pdf#page=96) | Juan E. de Foster to the Minister of War | Veracruz, 13 March 1876 | p. 97 | 304 | 62 | 52 | 10 | 0 | read |
| [11359 p. 32](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11359.pdf#page=32) | Gen. M. Palacios to the Minister of War | San Luis Potosí, 15 March 1876 | none | 32 | 7 | 4 | 0 | 3 | decoded, not read |
| [11359 p. 31](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11359.pdf#page=31) | Gen. M. Palacios to the Minister of War | San Luis Potosí, 15 March 1876 (second) | none | 111 | 20 | 16 | 0 | 4 | read in part |

Together: 612 signs, 129 cipher words, 103 from the key, 17 more from a clear text of the time, 9 holes (120 of 129, 93.0%).

Words that the signs do not give exactly (in brackets what the key gives):

- 11359 p. 8: *Treviño* (trevijo) hole, *haré* (har) hole
- 11359 p. 9: *Hablé* (harle), *anoche* (anoohe), *Treviño* (treuio), *lo* (ln), *Ciudad* (c), *Escribí* (escribj), *Canales* (canale)
- 11627 p. 96: *Juárez* (juarer), *García* (garica), *conveniente* (coveniente), *en* (eo), *nombrar* (nombra), *Hernández* (hernx), *Hernández* (hen), *comandante* (xonte), *militar* (mtar), *en* (eo)
- 11359 p. 32: *salen* (saleo) hole, *haberes* (paberes) hole, *Tula* (eula) hole
- 11359 p. 31: *Doctor* (dotor) hole, *Ramírez* (ramrez) hole, *Palmillas* (palmllas) hole, *reunirse* (reqnirse) hole

Checks:

- The key was run over all the signs by script (decode_5688-5730.py --check): the counts are in the table. A word with a wrong, missing or supplied letter is a hole, unless a clear text of the time gives it.
- The scans were not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts. The printed literature and DECODE were not searched for these telegrams.

Credit: tox5tox5, with Claude (Anthropic) (issues #5688 and #5730): the copies, the readings and the translations. Images: AHSEDENA, Memórica México (linked, not copied).

## Two more telegrams, February and March 1876 (issue #5882)

Added on 1 January 2027 from issue #5882 (tox5tox5, with Claude, CC BY 4.0). [Reading](reading_5882.md) · [English](translation_5882.md) · [transcription](transcription_5882.txt) · [word by word](words_5882.tsv) · [check](decode_5882.py)

That of 26 February has a clear copy. One of its words, `v s d p l g`, is not settled; the word *libre* after it stands on the sheet in plain letters and is not counted. That of 3 March has no clear text: 12 of its 68 words have a wrong letter, and the text runs on from end to end all the same. The hunt notes of this repository (research/hunt_2026-12-23/mexico/held.json) list both pages.

| page | from, to | place, date | clear text of the time | signs | cipher words | from the key | from the clear text | holes | state |
|---|---|---|---|---|---|---|---|---|---|
| [11565 pp. 4-5](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11565.pdf#page=4) | Gen. M. Palacios to the Minister of War | San Luis Potosí, 26 February 1876 | p. 3 | 309 | 54 | 45 | 8 | 1 | read |
| [11565 pp. 6-7](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11565.pdf#page=6) | Gen. M. Palacios to the Minister of War | San Luis Potosí, 3 March 1876 | none | 385 | 68 | 56 | 0 | 12 | read |

Together: 694 signs, 122 cipher words, 101 from the key, 8 more from a clear text of the time, 13 holes (109 of 122, 89.3%).

Words that the signs do not give exactly (in brackets what the key gives):

- 11565 pp. 4-5: *Rocha* (roch), *inmediatas* (indediatas), *caballería* (caialleria), *[?]* (vsdplg) hole, *tengo* (teno), *gasto* (grs), *sublevados* (surletados), *impunemente* (impunemete), *plaza* (plaxa)
- 11565 pp. 6-7: *caballería* (caralleria) hole, *contra* (conqra) hole, *tengo* (teno) hole, *venido* (vanido) hole, *importancia* (imporvancia) hole, *abandono* (lbandono) hole, *su* (sr) hole, *más* (may) hole, *tarde* (varde) hole, *alguna* (alquna) hole, *órdenes* (nrdeoes) hole, *revoltosos* (revolv) hole; signs left over: e i e i (osos)

Checks:

- The key was run over all the signs by script (decode_5882.py --check): the counts are in the table. A word with a wrong, missing or supplied letter is a hole, unless a clear text of the time gives it.
- The scans were not compared in the review; the transcription is the contributor's.
- No person has checked the images or the texts. The printed literature and DECODE were not searched for these telegrams.

Credit: tox5tox5, with Claude (Anthropic) (issue #5882): the copies, the readings and the translations. Images: AHSEDENA, Memórica México (linked, not copied).

## Remaining gaps

- `AHSEDENA XI/481.4/11282` (PDF pp. 2, 3) - blocker: needs-physical-access; the file gives HTTP 404 on Memórica México (28 December 2026).
- T8, the first group (`ousio`) and the sense of the clear words *clave del Gobor. de este Estado* before it - blocker: workable; *a esa* is proposed, and a telegram of General Fuero of about 1 April 1876 could settle it.
- T7, five words with a wrong letter - blocker: workable; Ramírez's telegram of the same day has the same words. They stay holes, because it is another message in another cipher.
- 20 words with a wrong, missing or extra letter in T1 to T6 and T8, other than *La[g]os* and `ousio` - blocker: workable; the sentence makes them certain, and the office copy sent from San Luis Potosí could confirm them.
- T6, *La[g]os* - blocker: workable; it rests on one changed sign. Clear telegrams of February 1876 on the same band could name the place.
- 11359 p. 32: 3 of 7 cipher words: not sure or not read. Blocker: illegible; garbled on the only copy known; no clear text of the time was found.
- 11359 p. 31: 4 of 20 cipher words: not sure or not read. Blocker: illegible; garbled on the only copy known; no clear text of the time was found.

## Escalation
- [x] siblings: condey1876 and tolentino1875b have the same key; ramirez1876 has the text of T7.
- [x] clear-pages: no decipherment on the sheets; the clear words around the cipher fit.
- [x] known-keys: compared with the key tables of the Mexican folders (review, 28 December 2026).
- [x] print: Narváez, Historia Mexicana 65/2 (2015), checked (PRIOR_ART.md); his book of 2019 (SRE) not checked.
- [x] key-rebuild: n/a, every sign that recurs has a value.
- [x] retry: all eight telegrams compared again with the scans (review, 29 December 2026); the two groups left unread were tried again at the write-up (*La[g]os*, *a esa*).
- [x] Checked `catalogue.json`, `targets/tolentino1875b`, `condey1876` (`#4670`), issue `#4766`, DECODE, Cryptiana, and Narváez (2015); noted the project's 21 Dec 2026 key (`first_break: false`).
- [x] Re-read all 8 available telegrams (`XI/481.4/11632` pp. 2, 3, 5, 6, 7, 10, 23 and `XI/481.4/11530` p. 2) strictly letter-by-letter without key bias, keeping every sheet slip in `transcription.txt` and bracketing every corrected letter in `reading.md`.
- [x] Verified mechanical replay (`docs/_replay.py`, by whole words: 120 of 146 exact, 26 marked, 0 unread, `0.0%` unmarked diffs; see Count) and 5,000-trial Spanish trigram permutation control (`Z = +19.56`, `0/5000`).

## Open avenues

- Try the file 11282 on Memórica México again: two pages in this key wait there, by the catalogue.
- Look for General Fuero's telegram to Escobedo of about 1 April 1876, for T8.
- Look for telegrams of February 1876 on the forty officers who went from El Maguey to Lagos, for T6.
- Look for the office copies at San Luis Potosí, which could show whose slips these are.
