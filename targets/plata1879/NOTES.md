# Abraham Plata, Morelia, 13 February 1879 (AHSEDENA exp. XI/481.4/11959, PDF p. 21)

Status: in progress (four code groups open on p. 21; seven of nine cipher words open in the telegram of Tolentino, added 26 December 2026)

Catalogue entry **#11499**. Telegram from General Abraham Plata (Morelia) to the Secretary of War (Manuel González, Mexico City), dated **13 February 1879**, received at Palacio Nacional **14 February 1879** at 1 p.m., marked *Duplicado*. Shelfmark: Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4/11959, PDF p. 21 (red pencil folio 19).

- **Source scan:** <https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11959.pdf#page=21>
- **Result:** Partially decoded (`outcome.class`: `not read`, `texts[].state`: `decoded, not read`), `outcome.method`: **key recovered based on adjacent plaintext**, `outcome.key`: **partial**.
- **Read share (counted by `decode.py`):** **8 of 12 cipher words (66.7%)** have a value from the slips: *recibió*, *que*, *remitió*, *Coronel*, *de*, *los*, *Distritos*, *recorrió*. Seven rest on values found in at least two telegrams; *recibió* rests on one slip for its stem (`1568`, p. 121). In tokens: **23 of 28 (82.1%)** confirmed, 24 of 28 (85.7%) with `1568`. Four groups are open: `1706`, `1941`, `aldama`, `801`.

## System and key recovery

The 179-page folder contains ~25 cipher telegrams sent by Abraham Plata from Morelia between February and October 1879, nearly all accompanied by contemporary War Ministry decipherment slips. The 24 pairs of telegram and slip are PDF pp. 12/13, 15/17, 36/35, 39/41, 40 (clear text on the same page), 50–51/52, 53/55, 57/58, 64–65/66, 68–69 and 71/70, 77/78, 94–95/96, 99/103, 100/101, 102/104, 117/118, 120–121/122, 124/125, 127–128/129, 131/132, 133/135, 140/142, 143–144/145 and 152/153. All were compared once more on 24 December 2026; pp. 15/17, 36/35, 39/41 and 99/103 were missing from the first list, and p. 41 belongs to p. 39, not to p. 40. They show a **three-layer mixed system** distinct from the other 1878–1879 AHSEDENA ciphers already in this repository (`canales1878`, `diezgutierrez1878`, `diezgutierrez1878b`, `enriquez1879`, `mierteran1879`, `patino1878`, `trevino1878`, `trevino1879`):

1. **Number-for-letter substitution (`132–160`):** Spanish alphabet shifted into `132–160`, with `c=132, ch=133, a=134, b=135, f=136, g=137, h=138, i=139, j=140` (also used for *g* before *e/i*, e.g. *refujiar* on p. 50), `l=142, ll=143, m=144, n=145, ñ=146, o=147, p=148, q=149, r=150, s=151, t=152, u=153, v=154, x=156, y=157, z=158, d=159, e=160`. 27 entries in `key.tsv`.
2. **Reversed letter-for-letter substitution (`a–z`, `ch`, `ll`, `ñ`):** A reversed Spanish alphabet table with `d↔d, e↔ch, f↔c, g↔b, h↔a, i↔v, l↔s, m↔q, n↔o, o↔ñ, p↔n, q↔m, r↔ll, s↔l, t↔k, u↔j, v↔i, x↔g, z↔e`, plus `a↔w, b↔z, c↔y, ch↔x`, and `r = ll`. In `p. 21`, `ll. ch. y,` decodes to `r e c`, completing `147. 150. 150. 139. 147.` (`o r r i o`) as **recorrió**. Verified across `p. 53` (*sale el cabo*, *francisco roxos*, *dicha*), `p. 131` (*que sigue*), `p. 144` (*eficaz*), and `p. 152` (*redoblar mi vigilancia*). (24 entries in `key.tsv`; `u` stands for *i* beside `v`.)
3. **Alphabetical codebook (71 to 1975) + Spanish code words + ending signs:**
   - **Code numbers (`code_num`, 75 entries, 22 of them confirmed):** in Spanish alphabetical order by initial letter, e.g. `71` = *aprehender*, `201` = *bat-*, `310` = *Coronel*, `507` = *Distrito*, `769` = *gavilla*, `779` = *Gobernador*, `822` = *hoy*, `1144` = *me*, `1211` = *novedad*, `1391` = *persecución*, `1495` = *que*, `1568` = *recib-*, `1640` = *sal-*, `1705` = *sin*, `1790` = *telégrama*, `1807` = *tom-*, `1852` = *Ud.*, `1975` = *Zitácuaro*. Short frequent words stand at the end of a letter block (`532` = *de*, `636` = *el*, `1144` = *me*, `1442` = *por*, `1705` = *sin*). Four numbers stand for persons and lie in the block of the surname: `557` Dorantes, `646` Estrada, `1093` Montiel, `1174` Montaño.
   - **Code words (`code_word`, 113 entries, 47 confirmed):** 111 of the 113 share an initial letter with their meaning (`papel` = *Pátzcuaro*, `suspiro` = *sexto*, `galon` = *Garibay*); the exceptions are `capado` = *noticias* and `gerga` = *juez*. On p. 21: `quintar` = *que*, `cimbra` = *Coronel*, `linage` = *los* and `de hacer`, for `deshacer` = *de*.
   - **Ending signs (`marker`, 12 entries, 7 confirmed):** `arrobas` = feminine *-a*; `quintales` or `qq` = plural *-s*; `libras` = *-mente*; and `<n> centavos` (also `<n> cs`) for verb endings: `1` = *-o*, `3` = *-a/-e*, `6` = *-n*, `15` = *-ó*, `77` = *-ir*, `81` = *-ó*, `82` = *-iendo*, `86` = *-ido*.
   - **`15 centavos` is no longer tentative.** On p. 120, `370. 15 centavos azul 134. 142.` is *comunicó / ayer / al*: `azul` is *ayer* and *al* follows in letters. The first version had `azul` = *al*, which left *ayer* without a sign and made the marker look doubtful. With `1640. 15 centavos` = *salió* (p. 127) two telegrams give *-ó*.

**Confidence in `key.tsv`:** `confirmed` = the slips of at least two telegrams give the value; `probable` = one telegram only. This rule now applies to all code words, numbers and ending signs, so some entries that the first version called confirmed are probable. PDF p. 21 is never counted as a witness. The last column gives the slip page.

### Corrections of 24 December 2026

After the maintainer's review of the pull request, each checked on the scan:

- `de hacer` (p. 21, line 3) is the code word `deshacer` (*de*) in two words without the s, not clear Spanish. `decode.py` has this as the rule `JOINED`; the transcription keeps the written form.
- p. 121: `1368` is `1568`. The second digit has the separate flag of this clerk's 5, although its lower part is close to a 3; the 3s of 132, 134 and 318 on the page have a round top and no flag.
- p. 127: `1907` is `1807`; the second digit has the form of the 8 in `1852` on the first line.
- Also misread before: p. 40 `1141` is `1144`, `1190` is `1790` (also on p. 15), `531` is `534`; p. 102 `347` is `349`.
- Wrong values before: `azul` is *ayer*, not *al*; `café` is *Compañía*, not *del* (pp. 53, 127, 140); `calendario` is *Capitán*, not *Capital* (pp. 39, 94, 131); `sufragio` is *su*, not *de*; `antefelico` is *Acuitzio*.
- New: 112 more entries in the key (139 to 251), among them all those named in the review.

Two signs were left out of the key because the slip gives no safe match: `1293. 3 cs` (p. 94, no word on the slip) and `128. 1288` (p. 131, where the slip has *disposición*).

**December 1878.** tox5tox5 found the system in two telegrams of Plata from Morelia with clear copies, 17 and 29 December 1878 (exp. XI/481.4/11958, PDF pp. 316 and 322; issue #4425, CC BY 4.0, with Claude). In the first, 154 139 143 134 133 153 134 152 147 gives *Villachuato* with the numbers of point 1, *juguete* stands for *Jalisco* and *paciencia* for *la Piedad*. The full lists of signs were not posted and the pages were not opened in the review, so nothing was added to `key.tsv`.

Note: `patino1878` (Bruno Patiño, Morelia, April 1878) also uses an alphabetically ordered numerical codebook, but with a different range (`400–6,400` for words, `30–319` for syllables) and without Plata's `132–160` letter shift or reversed alphabet.

## Other generals used the same book (26 December 2026)

Found by tox5tox5 (issue #4376, CC BY 4.0, with Claude). The word numbers of Francisco Tolentino (Guadalajara) and Canales (Matamoros) are Plata's numbers less a constant. The pairs are in [key_shifts.tsv](key_shifts.tsv); `decode_tolentino.py --check` counts them again:

| general | Plata's number is | words known in both | equal | best other shift from -15 to 15 |
|---|---|---|---|---|
| Tolentino | + 4 | 11 | 11 | 1 |
| Canales | + 7 | 8 | 8 | 0 |

So the book is one of the War Ministry, given to each general with his own numbering, like the list of [ogazon1877](../ogazon1877/NOTES.md). `canales1879` is another system. Any telegram of these generals with a clear copy now extends this key.

**Catalogue 11503.** Tolentino, Guadalajara, to the Secretary of War, 3 June 1879, received 5 June: [exp. XI/481.4/9924, PDF p. 67](https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_9924.pdf#page=67). The shift comes from his telegrams of May 1880. It gives 273 = *Capitán* before the name Medina, and the letters 141 149 142 143 = *Nuño* (the letters shift by 4 too). That is 2 of 9 cipher words. See [reading_tolentino.md](reading_tolentino.md) and [translation_tolentino.md](translation_tolentino.md). The scan was compared in the review: no difference. The pencil note is "Se aprueba la propuesta."

**Proposals for p. 21**, not counted: `1706` *si* (next to 1705 *sin*; "Dígnese U. decirme si"), and `1941` six places before *ya* (1947, from Tolentino's 1943).

## Unedited decode and reading

`python targets/plata1879/decode.py --write` produces (`decryption.txt`):

```text
Sr Srio de Guerra
Dignese U decirme [1706] [1941] [?recib-] {-ó}
[aldama] {que} r e m i t i o
{Coronel} [801] {de} {los} {Distrito} s que r
e c o r r i o
Abraham Plata
```

See [reading.md](reading.md) and [translation_en.md](translation_en.md) for the formatted Spanish and English texts.

## Transcription doubts

Checked at 250–700 dpi renders of PDF p. 21 (`p021_line1..4.png`, `p021_nums_700.png`, `p021_remitio_700.png`, `p021_cimbra_700.png`, `p021_salutation_600.png`):

- `139.` (6th token of `150. 160. 144. 139. 152. 139. 147.`, line 2) - read: `139`; checked: image, decode; the second loop of `3` is slightly open on the left and superficially resembles `2` (`129`), whereas the 4th token is clearly `139` and the decode unambiguously requires `139=i` (*remitió*, not *remit?o*).
- `1941.` (line 1) - read: `1941`; checked: image; 700 dpi crop shows a closed loop and descending stem for `9` (distinct from the barred `7` in `1706`, `507`, and `147`), crossed `4`, and clear `1`.
- `15` (before `centavos`, line 1) - read: `15`; checked: image, decode; the `5` carries a long rightward top bar extending over the `c` of `centavos`, matching 19th-century cursive `5` in `1568` and `151`.
- `de hacer` (line 3) - read: `de hacer`; checked: image; two words, no s. Taken as `deshacer`, see above.
- `Sr Srio de Guerra` (salutation) - read: `Sr Srio de Guerra`; checked: image; 600 dpi crop shows `Sr` and `Srio` with an abbreviation macron over `io`.
- `á las 1 h. [blank] m. de la tarde` (header) - read: `1 h. [blank] m.`; checked: image; the minute blank contains no ink digit (only a faint printing speck).

## Statistical controls

1. **Alphabetical order of the code numbers (`decode.py`, corrected key, no entry excluded, 10,000 shuffles, `seed=42`):**
   - **Confirmed entries (22):** concordance **0.9783**; shuffled mean 0.4997, SD 0.0767, max 0.7783; `z = 6.24`, `p = 0.00010`. No pair is out of order between initial letters; 5 pairs are out of order within one letter.
   - **All entries, with the probable ones (74; `83a` is left out because its third sign is unclear):** concordance **0.9473**; shuffled mean 0.5003, SD 0.0400, max 0.6433; `z = 11.17`, `p = 0.00010`.
   - **Three entries break the order of initial letters, all probable:** `131` = *Gefe* (p. 127), `380` = *para* (p. 57) and `932` = *de* (p. 12). `731`, `1380` and `532` would fit, and `532` = *de* is known from other pages, but the scans show the digits as entered, so they stay as written.
   - **Out of order only within a letter** (entries taken out until the rest is in order): `507` *Distrito*, `627` *est-*, `638` *est-*, `825` *hombre-*, `278` *caballo-*, `1852` *Ud.* (confirmed); `184`, `264`, `267`, `370`, `525`, `593`, `755`, `822`, `1079`, `1093`, `1378`, `1383`, `1446`, `1658`, `1705`, `1714` (probable). Much of this comes from the short words, names and numerals that the codebook puts in groups of their own. `decode.py` prints the full list.
   - `1368`, `1907` and `1190` of the first version broke the order; the corrected `1568`, `1807` and `1790` do not. The digits were decided on the scan, not from the order.
2. **`docs/_validate.py` (`validation.tsv`):** PDF p. 21 has only **28** cipher tokens (**23** confirmed), which is below `MIN_TOKENS = 40` in `docs/_validate.py`, so the token-level n-gram validator is expected to report **`too short`**. (Local run of `docs/_validate.py` could not complete because `lang/corpora.py` failed to fetch `pg2000.txt` over HTTPS due to a local SSL certificate error.)

## Historical context

On **9 February 1879**, Colonel **Jesús Garibay** (`J. Garibay`) telegraphed the Secretary of War from Morelia (PDF p. 20, folio 18 — the leaf immediately preceding p. 21): *"Ayer á las seis de la tarde regresé de los Distritos del Sur del Estado dejando inalterable la tranquilidad pública. Todo bien."* Four days later (13 February), General Abraham Plata sent this short telegram, which asks whether something sent by Colonel `[801]` was received and mentions the districts he toured. Garibay fits that context, and `801` lies between `779` = *Gobernador* and `822` = *hoy*, where a surname in G could stand. This is no proof: no slip gives `801`, Garibay has the code word `galon` on p. 100 (slip p. 101), and other names are possible. It stays bracketed.

## Remaining gaps

None of these four occurs in any other telegram of the folder; all 24 pairs were searched for them.

- `1706` (line 1) — **blocker: `no-key-material`**. Next to `1705` = *sin* (p. 133), before `1714` = *seis* (p. 120), so a word in *s-* is expected. No slip gives it.
- `1941` (line 1) — **blocker: `no-key-material`**. Between `1915` = *violent-* (p. 39) and `1975` = *Zitácuaro* (pp. 40, 57), so *v-*, *y-* or *z-*. No slip gives it.
- `aldama` (line 2) — **blocker: `no-key-material`**. By the habit of the other code words, a word in *a-*. No slip gives it.
- `801` (line 3) — **blocker: `no-key-material`**. Between `779` = *Gobernador* and `822` = *hoy*; probably a name after *Coronel*. No slip gives it.
- `1568` (line 1) has a value (*recib-*) but only one slip (pp. 121/122) supports it.
- Tolentino, 3 June 1879: `64`, `668`, `308`, `pavoroso` - **blocker: `workable`**. More telegrams of the three generals with clear copies (exp. 12076 and others) can give them.
- Tolentino: `joksgs`, `pljlxgc`, `Gsgav` - **blocker: `workable`**. By the contributor, Tolentino writes *braxqver* for *negocios* on 30 June 1879 (9924 p. 149); no single shift explains the pair.

## Escalation

1. Searched all 179 pages of `SEDENA_AH_XI_481_4_11959.pdf` via contact sheets and rendered all ~25 cipher telegrams and companion slips; compared all 24 pairs again on 24 December 2026.
2. Verified all other 1878–1879 Mexican War Ministry targets already in `cyphersolver/targets/` (`canales1878`, `diezgutierrez1878`, `diezgutierrez1878b`, `enriquez1879`, `mierteran1879`, `patino1878`, `trevino1878`, `trevino1879`); none share Abraham Plata's 1879 codebook.
3. Ran web searches for the code words (`deshacer`, `gabilan`, `aldama`, `cimbra`) and Narváez's publications on Mexican military cryptography; no published copy of this codebook was found.
4. Remaining recovery requires locating either the printed 1879 War Ministry codebook or additional Abraham Plata cipher telegrams with slips in another AHSEDENA file (e.g. `exp. XI/481.4/11958` or `11960`).

## Attribution and AI disclosure

- **Catalogue entry #11499 (`new cipher`):** Daniel Bourdeau (`bourdeau`), hunt of 21 December 2026.
- **Companion decipherments (`key or decipherment used`):** 1879 War Ministry clerks (`contemporary`), `exp. XI/481.4/11959`.
- **Transcription, key recovery, decoder, statistical controls, and write-up (`solution`):** Jakub Frąckiewicz (`kubafracek`) with AI assistance (Gemini, Antigravity agent session of 23 December 2026). Single AI-assisted pass over rendered PDF scans; no independent human check or blind second reader has reviewed the transcription or key yet.
- **Review (24 December 2026):** Daniel Bourdeau's repository review of the pull request found the `de hacer`, `1568` and `1807` corrections and several missing values (AI-assisted, as stated there).
- **Revision of 24 December 2026:** Claude (Anthropic) through Claude Code, directed by Jakub Frąckiewicz (KubaFracek): second pass over all pairs, corrected key, decoder and texts. No palaeographer has checked the scans.
- **The common book, the shifts, and the telegram of Tolentino (`solution`):** tox5tox5 with Claude (issue #4376, 26 December 2026, CC BY 4.0).
- **Image reuse:** No scans, PDFs, or crops are committed to git; source links point directly to Memórica México.

## Tolentino's telegrams of 1879-80, and three proposals (issue #5406, Tarruck Wheeler)

Seven telegrams of General Tolentino on this book, with clear copies, are in [tolentino1879](../tolentino1879/NOTES.md); one of Manuel González is in [gonzalez1880](../gonzalez1880/NOTES.md). They bear on the two entries of this folder:

- **#11499:** 1706 is *si*. Tolentino's 1702 is *si* in his telegram of 11 November 1879 (exp. 11793, PDF p. 35, clear copy p. 36: "si Ud. lo juzga conveniente"), and Plata is Tolentino + 4. With it 9 of the 12 cipher words have a value. 1941, *aldama* and 801 stay open.
- **#11503:** 64 with 12 centavos is *aprobaron* in his telegram of 13 November 1879 (exp. 11793, PDF p. 47), so 64 is *aprobar*. *pljlxgc* gives *Zeferin* in letters that run backwards through the alphabet (a = o, c = n, g = i, j = f, l = e, p = z, x = r). With these two, 4 of the 9 cipher words have a value. *Gsgav* may be *Rios* with a garbled start; it is not counted.
- **#11503, 31 December 2026 (issue #5571, tox5tox5):** *joksgs pljlxgc* is probably **cubrir vacante**, to fill a vacancy: `puede [308] Nuño cubrir vacante`. The letters come from Tolentino's telegram of 30 June 1879 (exp. 11996, PDF p. 84; clear copy p. 87, both seen by an AI agent): *Klxchldl* = *Bandala* gives k = b, l = a, x = n, ch = d; *lrijcairvr* = *ascensos* gives r = s, j = c, c = e, v = o. In *joksgs pljlxgc* these fix c, b, a, c, a, n and e; o = u, s = r, p = v and g = i or t rest on the two words themselves. This replaces *Zeferin* (line above), which uses other values. *Gsgav* = *Trigo* is a proposal only. The two words are probable and are not counted: they have no clear copy. The telegram of 30 June is in [tolentino1879](../tolentino1879/NOTES.md). *braxqver* = *negocios* still does not fit.
- **His letters are not all at +4.** That holds for *j* to *z*; the others stand elsewhere (tolentino1879/key.tsv).

Both entries stay decoded, not read. The counts at the head of this file, `decode.py` and profile.json are not changed: these are proposals from another folder's telegrams, checked in the review by script against tolentino1879/key.tsv, not on the scans of the two entries.
