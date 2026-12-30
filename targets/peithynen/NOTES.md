# Three 19th-Century Welsh *Coelbren y Beirdd* Wooden *Peithynen* Frames

**Not a cipher.** *Coelbren y Beirdd* ("the bards' wood-alphabet") was published in print by Edward Davies in **1804** (*Celtic Researches*, plate 1, p. 272) and by Taliesin Williams (*Ab Iolo*) in **1840** (*Traethawd ar Hynafiaeth ac Awdurdodaeth Coelbren y Beirdd*, pp. 26, 28–29). The texts carved on these three 19th-century Welsh museum objects are **plain Welsh poems, a bardic prayer, mottos, and an alphabet specimen in a published alphabet, not a cipher**. No key was recovered. The new contribution here is **transcribing the carved staves** from three museum photographs and **identifying the Welsh poems and texts**, none of which are named or transcribed in the museum catalogue records.

## Summary of the three objects

Each count below is the single count of the **reconciled later transcription** (`transcription_*.tsv`, re-checked against enlarged crops after poem identification — not of the initial pre-identification blind passes in `frozen/blind_*.txt`). Every remaining carver slip and unresolved glyph doubt counts as a hole:

| Object | Museum & *People's Collection Wales* item | Alphabet variant | Texts identified | Reconciled transcription count |
|---|---|---|---|---|
| **1876 Wrexham Eisteddfod peithynen** (`peithynen-1876`) | Carmarthenshire County Museum, item `1862` (17 oak staves) | Published *Dosparth Iolo Morganwg* (`coelbren_1876.tsv`) | Lewis Glyn Cothi, *Cywydd i Hywel ab Dafydd ab Goronwy, o Wernan* (*Gwaith*, Oxford 1837, Dosparth III, Poem XV, lines 1–65), bottom to top | **87 of 91 words (95.6%)** across 17 front-facing staves (343 of 347 glyphs; 4 holes) |
| **Meirionnydd peithynen** (`peithynen-meirionnydd`) | Amgueddfa Cymru – Museum Wales, item `24328` (9 wooden staves) | 19th-century variant with forward `N`, two-prong `Y`, hooked `g` (`coelbren_meirionnydd.tsv`) | Lewis Morris, *Caniad y Gog i Feirionydd* (*Morwynion Glan Meirionydd*), title plus 8 stanza staves, bottom to top | **49 of 53 words (92.5%)** across 10 legible faces (179 of 184 glyphs; 4 holes) |
| **Twelve-stave peithynen** (`peithynen-talhaiarn`) | Amgueddfa Cymru – Museum Wales, Frederic Evans Collection acc. `67.304.86`, item `576972` (12 wooden staves) | Hybrid *Dosparth Llawdden* / *Dosparth Iolo Morganwg*, confirmed by carved alphabet stick S12 (`coelbren_talhaiarn.tsv`) | Walter Davies (*Gwallter Mechain*), *Cyfnos* line 1 (S05); bardic mottos *Awen telyn a chân* (S07), *Calon wrth galon* (S08), *Heb Dduw heb ddim* (S11); *Gweddi Talhaiarn* title & lines 2–3 (S09–S10); alphabet tail `t th u w y ·` (S12) | **30 of 31 carved entries (96.8%)** across 8 legible faces on 7 staves (102 of 103 glyphs; 1 hole; 5 darkened or oblique staves unread) |

All three photographs are open-viewer images on *People's Collection Wales* (not copied into this repository; see `sources.tsv`). Running `python3 transliterate.py --check` deterministically maps each `transcription_*.tsv` file through its `coelbren_*.tsv` table and confirms an exact byte-for-byte match to `literal_*.txt`.

## The script: *Coelbren y Beirdd*

*Coelbren y Beirdd* was invented by the Welsh antiquary and poet Edward Williams, known as Iolo Morganwg (1747–1826), and presented as an ancient druidic alphabet designed to be cut with a knife onto four-sided wooden rods (*ebillion*) set in a turning frame (*peithynen*). Every letter is built from straight vertical and diagonal strokes so the knife does not split the wood grain. Words are separated by clear carved spaces.

The three museum frames illustrate the printed 1804/1840 tables and their documented 19th-century carver variants:

1. **1876 Wrexham frame (`coelbren_1876.tsv`):** Follows Iolo Morganwg's printed *Dosparth Iolo Morganwg* table (Davies 1804, pl. 1; Taliesin Williams 1840, pp. 28–29), including distinct symbols for Welsh digraphs (`ch`, `dd`, `ff`, `ll`, `nh`, `rh`, `th`), circumflex long vowels (`â`, `ŵ`, `ŷ`), and Iolo's etymological mutated-*b* form of `m` (`M_MUT`, used in `chweugeinmlwydd` from *blwydd*).
2. **Meirionnydd frame (`coelbren_meirionnydd.tsv`):** Uses a 19th-century variant carving forward `N` (`FWDN`, matching *Dosparth Llawdden* in Williams 1840, p. 26) for `n`, a two-prong fork (`YFORK`) for `y`/`u`, and a hooked `7`-like stroke (`G7HOOK`, comparable to the c. 1840 Dewi Wyn o Eifion portrait) for `g`.
3. **Twelve-stave frame (`coelbren_talhaiarn.tsv`):** Combines *Dosparth Llawdden* (Williams 1840, p. 26: full-height forward `N` for `n`, and mid-left-diagonal `LL_MIDN` for `ll`) with *Dosparth Iolo Morganwg* (`LCHEV_T` = `g`, `YRIGHT` = `s`, `WSHAPE` = `m`, `LHOOK` = `e`, `ARROW_A` = `â`). The bottom stave S12 itself carries the tail of the *Coelbren* alphabet (`t th u w y ·`), directly attesting `UFORK` = `u` and `YSLANT` = `y` on the wood alongside trident `TRID` = `y`. Right-hand tenon ends carry dice-like drilled pips (`1` on S05, `2` on S07/S08/S10A, `4` on S11, `5` on S12, `6` on S09).

## The three objects in detail

### 1. 1876 Wrexham Eisteddfod peithynen (`peithynen-1876`, PCW item 1862)

Preserved at Carmarthenshire County Museum, this prize-winning oak *peithynen* from the August 1876 Wrexham National Eisteddfod (*Eisteddfod Fawr Wrecsam*) holds 17 four-sided sticks. The museum description notes only that "the lines of a poem are carved on the four sides of each stick" in *Coelbren y Beirdd*.

Transcribing the 17 front-facing staves from bottom to top (`frozen/blind_1876.txt`, `transcription_1876.tsv`) and transliterating with `coelbren_1876.tsv` identifies Lewis Glyn Cothi's 15th-century *Cywydd i Hywel ab Dafydd ab Goronwy, o Wernan* (*Gwaith Lewis Glyn Cothi*, ed. John Jones and Walter Davies, Oxford 1837, Vol. 1, Dosparth III, Poem XV, pp. 214–217). The 17 visible lines match lines 1, 6, 11, 16, 18, 23, 26, 29, 35, 39, 42, 46, 52, 56, 57, 64, and 65 (66 poem lines plus two title/colophon lines = 68 lines across 17 four-sided sticks). Three partially rotated adjacent faces (`S13B` line 19, `S10B` line 30, `S01B` line 66) agree with consecutive lines on the same sticks and are noted in `reading_1876.md` outside the 17-line count.

Example line (Stick 1, bottom stave S17, Poem XV line 1):
- Carved glyphs: `TRID` | `LCHEV_T VEE RHOOK` | `UPARR LHOOK LCHEV_T` | `ARROW_A RHOOK` | `LCHEV_T VEE LHOOK TRID VEE TRID RHOOK` | `UPARR ARROW_A REVN`
- Transliteration: `y gwr teg âr gweywyr tân` ("The fair man with the spears of fire.")

### 2. Amgueddfa Cymru Meirionnydd peithynen (`peithynen-meirionnydd`, PCW item 24328)

Held by Amgueddfa Cymru – Museum Wales, this nine-stave wooden frame is catalogued only as "the wooden frame with the false bardic alphabet 'Coelbren y Beirdd'". Transcribing the 10 fully legible faces bottom to top (`frozen/blind_meirionnydd.txt`, `transcription_meirionnydd.tsv`) and transliterating with `coelbren_meirionnydd.tsv` identifies Lewis Morris's (*Llewelyn Ddu o Fôn*, 1701–1765) 18th-century song *Caniad y Gog i Feirionydd* (*Morwynion Glan Meirionydd*), laid out with the title on the bottom stick and the eight six-line stanzas across the remaining eight sticks. One carved line (`mwyn y can o dann [y] tan`, Face 9) preserves a phrase variant where the 1870s ballad text prints `Mwyn y cân oddeutu'r tân`. Five clipped tilted edges are noted in `reading_meirionnydd.md` outside the 10-face count.

Example line (Face 1, bottom stave S09, Title):
- Carved glyphs: `LCHEV CARET FWDN BAR CARET RCHEV` | `YFORK` | `G7HOOK DIAM G7HOOK` | `BAR` | `WSHAPE LHOOK BAR RHOOK BAR DIAM FWDN YFORK RTRI`
- Transliteration: `caniad y gog i meirionydd` ("The Song of the Cuckoo to Meirionnydd.")

### 3. Amgueddfa Cymru twelve-stave peithynen (`peithynen-talhaiarn`, PCW item 576972)

Photographed around the 1900s by Frederic Evans (Amgueddfa Cymru – Museum Wales, Frederic Evans Photographic Collection, accession `67.304.86`), this twelve-stave frame has no text identification or transcription in the museum catalogue. Transcribing the eight clearly legible faces across seven staves (`frozen/blind_talhaiarn.txt`, `transcription_talhaiarn.tsv`) and transliterating with `coelbren_talhaiarn.tsv` shows a compact Gorsedd and bardic anthology:

- **S05 (1 pip):** Line 1 of Walter Davies's (*Gwallter Mechain*, 1761–1849) *englyn* *Cyfnos* (*Gwaith y Parch. Walter Davies*, Vol. III, Carmarthen 1868, Letter CIV, p. 549): `Nos dywyll yn distewi · caddug` ("Dark night growing silent, mist").
- **S07, S08, S11:** Traditional Welsh bardic mottos and proverbs: *Awen telyn a chân* ("Poetic inspiration, harp, and song"), *Calon wrth galon* ("Heart to heart", motto of the Bardic Chair of Deheubarth), and *Heb Dduw heb ddim* ("Without God, without anything").
- **S09, S10A, S10B:** *Gweddi Talhaiarn* ("Talhaiarn's Prayer", printed in *Iolo Manuscripts*, Llandovery 1848, p. 79): title on S09 and consecutive lines 2–3 (`Ac o nerth pwyll` / `Ac o bwyll gwybo[d]`) on adjacent faces of S10.
- **S12 (5 pips):** On-wood *Coelbren* alphabet specimen ending `t th u w y ·`.

## Blind transcription workflow and reconciliation

For each object, initial pre-identification geometric glyph drafts were recorded from crops of the museum photograph (`frozen/blind_1876.txt`, `frozen/blind_meirionnydd.txt`, `frozen/blind_talhaiarn.txt`) before consulting printed Welsh verse, and were then reconciled and re-checked on enlarged crops into the final `transcription_*.tsv` tables.

The headline counts above (**87/91**, **49/53**, **30/31**) are counts of the **reconciled later transcription (`transcription_*.tsv`)**, not of the initial frozen blind passes (`frozen/blind_*.txt`), which contained omitted faces, unresolved `X|Y` shape shortlists, and first-pass misreads settled during reconciliation:

- **`peithynen-1876` (`frozen/blind_1876.txt`):** contained 6 words with `X|Y` shortlists (only 1 of which, `[h]ael`, remained a hole after reconciliation) plus 10 first-pass words revised on zoomed re-inspection, giving **73 of 91 (80.2%)** strictly unchanged and unshortlisted in the blind pass (excluding the 2 carver slips among the unchanged words; 82 of 91 = 90.1% if only the 5 extra shortlisted words are penalized alongside the 4 final holes).
- **`peithynen-meirionnydd` (`frozen/blind_meirionnydd.txt`):** omitted face `S02A` (*heb son am bwrs y cybydd*, 6 words), had 7 words with `X|Y` shortlists (3 of which remained holes), and had 2 first-pass words revised, giving **38 of 53 (71.7%)** strictly unchanged and unshortlisted in the blind pass (45 of 53 = 84.9% if only shortlists are penalized).
- **`peithynen-talhaiarn` (`frozen/blind_talhaiarn.txt`):** omitted face `S10B` (*ac o bwyll gwybod*, 4 words), had 3 words with shortlists on `S10A`, and had 3 words revised/shortlisted on `S05` (where 4x raw-pixel crops later resolved the wood nick in `distewi` and distinguished full-height `FWDN` `n` from mid-left `LL_MIDN` `ll`), giving **21 of 31 (67.7%)** strictly unchanged and unshortlisted in the blind pass.

No person has checked the photographs or the Welsh texts; all transcription, transliteration, and identification steps were carried out by AI agents.

## Transcription doubts and carver slips

All nine words counted as holes in the reconciled transcription counts (`transcription_*.tsv`) are preserved literally in `transcription_*.tsv` and `literal_*.txt` and marked in brackets in `reading_*.md`:

- **1876 frame (4 holes in 91 words -> 87 of 91 = 95.6%):**
  - Stick 2 / S16, word 4 (`HBAR`): carved `hal` where the 1837 edition prints `val` (*fal*, "like"); carver slip on the oak, bracketed `[v]al`.
  - Stick 8 / S10A, word 3 (omitted `LBAR`): carved `meistroir` for 1837 `meistroli'r`; letter `l` absent on the oak, bracketed `meistro[l]i'r`.
  - Stick 9 / S09, word 5 (`LCHEV`): carved `penacur` for 1837 `penadur`; carver mirrored `<` (`c`) for `>` (`d`), bracketed `pena[d]ur`.
  - Stick 17 / S01A, word 3 (`REVN|HBAR`): tilted upper face shortlisted `n` or `h` from the image alone; bracketed `[h]ael` and counted as a hole.
  - *(Not holes: Stick 3 `gwnaith` for 1837 `gwnaeth` and Stick 11 `ei` for 1837 `eu` are attested Welsh spellings.)*
- **Meirionnydd frame (4 holes in 53 words -> 49 of 53 = 92.5%):**
  - Face 4 / S06B, word 1: carved `gory` for printed `goreu` (*gorau*, "best"); bracketed `Gor[eu]`.
  - Face 7 / S03B, word 1 (`UPARR` prefix): carved `tanwyl` for printed `anwyl` ("dear"); bracketed `[t]anwyl`.
  - Face 9 / S02B, word 6 (`RHOOK|FBAR|YFORK`): worn single-letter glyph on the lower ridge; bracketed `[y]` and counted as a hole.
  - Face 10 / S01A, word 2 (`LCHEV`): carved `acre` for printed `adre` ("home"); carver mirrored `<` for `>`, bracketed `a[d]re`.
- **Twelve-stave frame (1 hole in 31 carved entries -> 30 of 31 = 96.8%):**
  - Face 6 / S10B, word 4, glyph 6 (`RCHEV`): final `d` in `gwybo[d]` sits faint in deep lower-right shadow on the tilted face; bracketed `gwybo[d]` and counted as a hole.
  - *(Not a hole: Face 5 / S10A, word 1 shows clean `<` = `LCHEV`, standard Welsh `ac` before vowel `o`, where 1848 *Iolo Manuscripts* prints `Ag`; noted because the lower edge grazes the bevel ridge.)*

## Remaining gaps

- **Concealed faces on all three frames** (blocker: `needs-physical-access`): each *People's Collection Wales* record provides a single front photograph, leaving 48 lines on the other three faces of the 1876 sticks (Carmarthenshire County Museum), the hidden faces of the nine Meirionnydd sticks (Amgueddfa Cymru), and 40 unphotographed faces of the twelve-stave frame (Amgueddfa Cymru) turned away from the camera.
- **Five darkened or obliquely tilted staves on item 576972 (S01, S02, S03, S04, S06)** (blocker: `needs-physical-access`): in Frederic Evans's 1900s silver-gelatin photograph, S02 and S03 fall into black shadow at ~45°, S06 meets obliquely across two foreshortened bevels, and S01 and S04 suffer from deep face shadow with overexposed upper edges; modern multi-angle photography at Amgueddfa Cymru is needed.
- **Carver slips and image-doubt glyphs** (blocker: `illegible`): the nine words listed above (four on item 1862, four on item 24328, one on item 576972) remain bracketed in the readings.

## Escalation

- [x] siblings: checked *People's Collection Wales*, Carmarthenshire County Museum, and Amgueddfa Cymru online records for additional views of items 1862, 24328, and 576972; only a single front photograph is published online for each object.
- [x] clear-pages: transcribed every clearly legible front face across all three photographs (17 staves on 1862, 10 faces on 24328, 8 faces on 576972).
- [x] known-keys: checked Edward Davies (1804, pl. 1) and Taliesin Williams (1840, pp. 26, 28–29) printed *Coelbren y Beirdd* tables, plus the carved alphabet specimen on S12 of item 576972.
- [x] print: corroborated the transliterated Welsh texts against *Gwaith Lewis Glyn Cothi* (1837), Lewis Morris's *Morwynion Glan Meirionydd*, *Iolo Manuscripts* (1848), and *Gwaith y Parch. Walter Davies* Vol. III (1868).
- [x] retry: inspected 2.5x–4x crops and illumination-flattened views of the doubtful and shadowed faces; S01–S04 and S06 of item 576972 hit the optical ceiling of the 1900s photograph.
- [x] physical: hidden faces of all three four-sided stave frames and the five darkened staves of item 576972 require new museum photography.

## Sources and credits

Full bibliographic references and URLs are listed in `sources.tsv`. No museum photographs are redistributed in this repository.

- **Contributors:** Andrew Beling (`ajbeling`), with AI agents (glyph transcription and poem identification).
