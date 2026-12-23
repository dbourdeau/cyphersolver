# Abraham Plata, Morelia, 13 February 1879 (AHSEDENA exp. XI/481.4/11959, PDF p. 21)

Catalogue entry **#11499**. Telegram from General Abraham Plata (Morelia) to the Secretary of War (Manuel González, Mexico City), dated **13 February 1879**, received at Palacio Nacional **14 February 1879** at 1 p.m., marked *Duplicado*. Shelfmark: Archivo Histórico de la Secretaría de la Defensa Nacional (AHSEDENA), Fondo Operaciones Militares, exp. XI/481.4/11959, PDF p. 21 (red pencil folio 19).

- **Source scan:** <https://memoricamexico.gob.mx/proveedores/direccion_general_de_archivo_e_historia/objetos/SEDENA_AH_XI_481_4_11959.pdf#page=21>
- **Result:** Partially decoded (`outcome.class`: `not read`, `texts[].state`: `decoded, not read`), `outcome.method`: **key recovered based on adjacent plaintext**, `outcome.key`: **partial**.
- **Read share (measured by `decode.py`):** **20 of 27 cipher tokens (74.1%)** firmly decoded (22/27 = 81.5% including the tentative inflection marker `15 centavos`); **6 of 11 cipher words (54.5%)** firmly read (*que*, *remitió*, *Coronel*, *los*, *Distritos*, *recorrió*), leaving 5 unattested codebook items (`1706`, `1941`, `1568` + `15 centavos`, `aldama`, `801`).

## System and key recovery

The 179-page folder contains ~25 cipher telegrams sent by Abraham Plata from Morelia between February and October 1879, nearly all accompanied by contemporary War Ministry decipherment slips. Comparing the cipher telegrams against their companion slips (PDF pp. 12/13, 40/41, 50–51/52, 53/55, 57/58, 64/66, 68–69/70, 71/72, 77/78, 94–95/96, 100/101, 102/104, 117/118, 120–121/122, 124/125, 127–128/129, 131/132, 133/135, 140/142, 143–144/145, 152/153) reveals a **three-layer mixed system** distinct from the other 1878–1879 AHSEDENA ciphers already in this repository (`canales1878`, `diezgutierrez1878`, `diezgutierrez1878b`, `enriquez1879`, `mierteran1879`, `patino1878`, `trevino1878`, `trevino1879`):

1. **Number-for-letter substitution (`132–160`):** Spanish alphabet shifted into `132–160`, with `c=132, ch=133, a=134, b=135, f=136, g=137, h=138, i=139, j=140` (also used for *g* before *e/i*, e.g. *refujiar* on p. 50), `l=142, ll=143, m=144, n=145, ñ=146, o=147, p=148, q=149, r=150, s=151, t=152, u=153, v=154, y=157, z=158, d=159, e=160`. Fully recovered (26 entries in `key.tsv`).
2. **Reversed letter-for-letter substitution (`a–z`, `ch`, `ll`, `ñ`):** A reversed Spanish alphabet table with `d↔d, e↔ch, f↔c, g↔b, h↔a, i↔v, l↔s, m↔q, n↔o, o↔ñ, p↔n, q↔m, r↔ll, s↔l, t↔k, u↔j, v↔i, x↔g, z↔e`, plus `a↔w, b↔z, c↔y, ch↔x`. In `p. 21`, `ll. ch. y,` decodes to `r e c`, completing `147. 150. 150. 139. 147.` (`o r r i o`) as **recorrió**. Verified across `p. 53` (*sale el cabo*, *francisco roxos*, *dicha*), `p. 131` (*que sigue*), `p. 144` (*eficaz*), and `p. 152` (*redoblar mi vigilancia*). (23 entries in `key.tsv`, including probable variant `u=i`.)
3. **Alphabetical codebook (~170–~1,950) + Spanish code words + grammatical markers:**
   - **Code numbers (`code_num`):** Strictly grouped by initial letter in Spanish alphabetical order (e.g., `201=batido`, `310=Coronel`, `347=cuerpo`, `507=Distrito`, `593=Estado`, `769=gavilla`, `779=Gobernador`, `822=hoy`, `825=hombres`, `826=haber`, `1141=me`, `1211=novedad`, `1282=ordeno`, `1368=reciban`, `1640=salió`, `1658=Señor`, `1719=2ª`, `1720=6º`, `1852=Ud.`). Within letter blocks *D*, *E*, and *H*, short high-frequency words cluster at the tail (`531=despues, 532=de`; `633/636=el, 637=en, 638=esta`; `822=hoy, 825=hombres, 826=haber`).
   - **Code words (`code_word`):** 47 confirmed/probable words recovered from the slips, including three occurring on `p. 21`: `quintar` = *que* (pp. 77, 127, 131, 140), `cimbra` = *Coronel* (pp. 68, 95, 100, 117, 144), and `linage`/`linaje` = *los* (pp. 77, 94, 102, 131, 152).
   - **Unit/grammatical markers:** `arrobas` follows feminine/ordinal entries (`1719=2ª`, `638/641=esta`, `urraca=una`); `quintales` follows plural nouns (`badana`, `825=hombres`, `507=Distritos`); and `<n> centavos` follows verbs across 8 occurrences in the folder: `3 centavos` after 3rd-sg-present verbs (`cimentar` = *comunica*, p. 143; `83a` = *halla*, p. 144), `15 centavos` after 3rd-sg-preterite verbs (`370` = *comunicó*, p. 120; `1640` = *salió*, p. 127; and `1568` on p. 21), `6 centavos` after 3rd-pl-subjunctive (`1368` = *reciban*, p. 121), `81 centavos` after `1907` = *tomó* (p. 127), `82 centavos` after `826` = *habiendo* (p. 120), and `86 centavos` after `201` = *batido* (p. 127). **Caveat:** the clear slip on p. 122 also supplies *ayer* (after *comunicó*, p. 120) and *aquellos* (after *reciban*, p. 121) with no separate cipher token, so `15 centavos` is kept marked tentative rather than counted firmly read.

Note: `patino1878` (Bruno Patiño, Morelia, April 1878) also uses an alphabetically ordered numerical codebook, but with a different range (`400–6,400` for words, `30–319` for syllables) and without Plata's `132–160` letter shift or reversed alphabet.

## Unedited decode and reading

`python targets/plata1879/decode.py --write` produces (`decryption.txt`):

```text
Sr Srio de Guerra
Dignese U decirme [1706] [1941] [1568] [15 centavos:(-ó_3sg_pret?)]
[aldama] {que} r e m i t i o
{Coronel} [801] de hacer {los} {Distrito} s que r
e c o r r i o
Abraham Plata
```

See [reading.md](reading.md) and [translation_en.md](translation_en.md) for the formatted Spanish and English texts.

## Transcription doubts

Checked at 250–700 dpi renders of PDF p. 21 (`p021_line1..4.png`, `p021_nums_700.png`, `p021_remitio_700.png`, `p021_cimbra_700.png`, `p021_salutation_600.png`):

- `139.` (6th token of `150. 160. 144. 139. 152. 139. 147.`, line 2) - read: `139`; checked: image, decode; the second loop of `3` is slightly open on the left and superficially resembles `2` (`129`), whereas the 4th token is clearly `139` and the decode unambiguously requires `139=i` (*remitió*, not *remit?o*).
- `1941.` (line 1) - read: `1941`; checked: image; 700 dpi crop shows a closed loop and descending stem for `9` (distinct from the barred `7` in `1706`, `507`, and `147`), crossed `4`, and clear `1`.
- `15` (before `centavos`, line 1) - read: `15`; checked: image, decode; the `5` carries a long rightward top bar extending over the `c` of `centavos`, matching 19th-century cursive `5` in `1568` and `151`.
- `Sr Srio de Guerra` (salutation) - read: `Sr Srio de Guerra`; checked: image; 600 dpi crop shows `Sr` and `Srio` with an abbreviation macron over `io`.
- `á las 1 h. [blank] m. de la tarde` (header) - read: `1 h. [blank] m.`; checked: image; the minute blank contains no ink digit (only a faint printing speck).

## Statistical controls

1. **Alphabetical ordering of the confirmed code numbers (`decode.py`):** Across the **23** confirmed word entries in `key.tsv` (excluding `1719=2ª`, `1720=6º`, `1852=Ud.` to avoid abbreviation-sorting assumptions), the pairwise Spanish alphabetical concordance is **0.9444**. Against **10,000 random permutations** of the same word list (`seed=42`), the null gave mean **0.5002**, SD **0.0751**, max **0.7698**, yielding **`z = 5.92`, `p = 0.00010`**. All 14 inversions occur *within* the same initial letter block (*D*: `507=distrito, 531=despues, 532=de`; *E*: `593=estado, 627=estar, 633/636=el, 637=en, 638=esta`; *H*: `822=hoy, 825=hombres, 826=haber`), i.e. **zero cross-letter inversions**.
2. **`docs/_validate.py` (`validation.tsv`):** PDF p. 21 has only **27** cipher tokens total (**20** firmly read), which is below `MIN_TOKENS = 40` in `docs/_validate.py`, so the token-level n-gram validator is expected to report **`too short`**. (Local run of `docs/_validate.py` could not complete because `lang/corpora.py` failed to fetch `pg2000.txt` over HTTPS due to a local SSL certificate error.)

## Historical context

On **9 February 1879**, Colonel **Jesús Garibay** (`J. Garibay`) telegraphed the Secretary of War from Morelia (PDF p. 20, folio 18 — the leaf immediately preceding p. 21): *"Ayer á las seis de la tarde regresé de los Distritos del Sur del Estado dejando inalterable la tranquilidad pública. Todo bien."* Four days later (13 February), General Abraham Plata sent this short mixed-cipher duplicate asking the Ministry about something remitted by Colonel `[801]` regarding the districts he had toured. The numerical position of `801` (between `779=Gobernador` and `822=hoy`) aligns closely with *Garibay*, and Garibay also appears in clear text on p. 31 (5 March 1879) and via the code word `galon` on p. 100/101 (August 1879). No slip confirms `801` directly, so it remains bracketed.

## Remaining gaps

- `1706`, `1941`, `1568` (line 1) — **blocker: `no-key-material`**. Unattested in any deciphered companion telegram in `exp. XI/481.4/11959`; the printed codebook itself is absent from the folder.
- `15 centavos` (line 1) — **blocker: `open-codes`**. Tentatively identified as a 3rd-sg-preterite (`-ó`) marker from pp. 120 and 127, but p. 122 adds *ayer* after *comunicó* without a separate cipher token, so the exact rule remains uncertain.
- `aldama` (line 2) — **blocker: `no-key-material`**. Unattested code word (initial letter *a-*).
- `801` (line 3) — **blocker: `no-key-material`**. Unattested code number in the *G–H* block; contextually consistent with *Garibay* (PDF p. 20) but unconfirmed by any slip.

## Escalation

1. Searched all 179 pages of `SEDENA_AH_XI_481_4_11959.pdf` via contact sheets and rendered all ~25 cipher telegrams and companion slips.
2. Verified all other 1878–1879 Mexican War Ministry targets already in `cyphersolver/targets/` (`canales1878`, `diezgutierrez1878`, `diezgutierrez1878b`, `enriquez1879`, `mierteran1879`, `patino1878`, `trevino1878`, `trevino1879`); none share Abraham Plata's 1879 codebook.
3. Ran web searches for the code words (`deshacer`, `gabilan`, `aldama`, `cimbra`) and Narváez's publications on Mexican military cryptography; no published copy of this codebook was found.
4. Remaining recovery requires locating either the printed 1879 War Ministry codebook or additional Abraham Plata cipher telegrams with slips in another AHSEDENA file (e.g. `exp. XI/481.4/11958` or `11960`).

## Attribution and AI disclosure

- **Catalogue entry #11499 (`new cipher`):** Daniel Bourdeau (`bourdeau`), hunt of 21 December 2026.
- **Companion decipherments (`key or decipherment used`):** 1879 War Ministry clerks (`contemporary`), `exp. XI/481.4/11959`.
- **Transcription, key recovery, decoder, statistical controls, and write-up (`solution`):** Jakub Frąckiewicz (`kubafracek`) with AI assistance (Gemini, Antigravity agent session of 23 December 2026). Single AI-assisted pass over rendered PDF scans; no independent human check or blind second reader has reviewed the transcription or key yet.
- **Image reuse:** No scans, PDFs, or crops are committed to git; source links point directly to Memórica México.
