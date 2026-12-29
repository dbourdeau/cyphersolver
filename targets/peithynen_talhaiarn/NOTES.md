# The Amgueddfa Cymru Twelve-Stave Peithynen ("Gweddi Talhaiarn")

## Summary

A twelve-stave wooden *peithynen* held by Amgueddfa Cymru – Museum Wales and preserved in the Frederic Evans Photographic Collection (accession `67.304.86`, digitized on *People's Collection Wales*, item 576972, 1920 × 1903 px). The museum description gives only a general explanation of *Coelbren y Beirdd* and *peithynen* frames, without naming or transcribing any text on the sticks.

Transcribing all eight clearly legible faces across seven staves (S05, S07, S08, S09, S10 upper and lower faces, S11, and S12) strictly from zoomed crops of the photograph and decoding them with a hybrid *Dosparth Iolo Morganwg* / *Dosparth Llawdden* key recovers 103 carved glyphs across 25 distinct symbol types (26 Welsh words plus 5 final alphabet letters on the specimen stick S12). Rather than a single long poem, this twelve-stave *peithynen* is a Gorsedd and Welsh bardic anthology combining Walter Davies's (*Gwallter Mechain*'s) celebrated *englyn* *Cyfnos* ("Nightfall", Stave S05), traditional bardic chair and triad mottos (*Awen, telyn a chân*; *Calon wrth galon*; *Heb Dduw, heb ddim*, Staves S07, S08, S11), *Gweddi Talhaiarn* (the Gorsedd Prayer, Staves S09–S10), and an on-wood *Coelbren* alphabet key stick ending `t th u w y ·` (Stave S12).

- **Measured count on the eight legible faces (image alone):** 30 of 31 words/entries exact (96.8%); 102 of 103 glyphs exact (99.0%). Counting only the 26 Welsh words on the seven text faces (excluding the 5 single-letter alphabet entries on S12): 25 of 26 words exact (96.2%).
- **With context rule (settling one shadowed-edge glyph `RCHEV` -> `gwybo[d]` on Face 6 / S10B):** 31 of 31 words/entries (100.0%; 26 of 26 Welsh words = 100.0%).
- **Target status (`read in part`):** Although the eight legible faces are read completely, five of the twelve staves visible in the single 1900s silver-gelatin photograph (S01, S02, S03, S04, S06) are heavily shadowed or turned obliquely (~45°), and 40 back/side faces of the four-sided sticks face away from the camera. The target therefore stays conservatively classed `read in part`.
- **Statistical control (`control.py`):** On the seven Welsh text faces (26 words, 98 glyphs, 25 distinct symbols), the hybrid *Coelbren* key ranks 1 / 1,001 against 1,000 shuffled permutations scored on the disjoint 1840 Welsh prose model (`score = -10.1158` vs shuffled `mean = -14.0062`, `std = 0.4923`, `max = -12.3274`, `z = 7.90`, `p < 0.001`; top-250 Welsh word hits `9/26 = 34.6%` vs shuffled max `6/26`). Including the five single-letter alphabet entries on S12 (31 entries, 103 glyphs): rank 1 / 1,001 (`score = -10.1465` vs `mean = -13.6151`, `std = 0.4708`, `z = 7.37`, `p < 0.001`). A blind ciphertext-only hill-climber with no key sheet recovers only 29/98 (29.6%) tokens because 98 glyphs spread across 25 distinct symbol types are under-determined without the published alphabet.

## How the cipher works

This *peithynen* uses a distinct 19th-century hybrid of the two *Coelbren y Beirdd* tables printed in Taliesin Williams (*Ab Iolo*), *Traethawd ar Hynafiaeth ac Awdurdodaeth Coelbren y Beirdd* (Llandovery, 1840, pp. 26, 28–29) — warranting its own key folder separate from [peithynen1876](../peithynen1876/NOTES.md) and [peithynen_meirionnydd](../peithynen_meirionnydd/NOTES.md):

- From ***Dosparth Llawdden*** (Williams 1840, p. 26): `n` is carved as a **full-height forward `N`** (`FWDN`, diagonal from top-left to bottom-right), while `ll` is carved as **`LBAR` joined to a right vertical stem** (`LL_MIDN`, diagonal starting mid-way down the left vertical to bottom-right, clearly distinguished from `FWDN` in `nos`/`yn` vs `dywyll` on S05 and `nerth` vs `pwyll` on S10A).
- From ***Dosparth Iolo Morganwg*** (Davies 1804 pl. 1; Williams 1840 pp. 28–29): `g` uses the footed chevron (`LCHEV_T`), `s` uses `YRIGHT`, `m` uses `WSHAPE`, `e` uses `LHOOK`, `h` uses `HBAR`, and long `â` uses `ARROW_A`.
- **Internal alphabet key on Stave S12:** The bottom stave itself displays the tail of the Welsh *Coelbren* alphabet (`t th u w y ·`), directly confirming on the wood that plain two-prong `UFORK` = `u` (used in `caddug` and `dduw`) and lower-slanted `YSLANT` = `y` (clear `y`, used in `dywyll` and `yn`), alongside trident `TRID` = `y` (obscure/central `y`, used in `dywyll`, `telyn`, `pwyll`, `bwyll`, `gwybod`).
- **Layout and drilled pip marks:** The right-hand tenon ends of the four-sided staves carry dice-like drilled pips (`1` on S05, `2` on S07/S08/S10A, `4` on S11, `5` on S12, `6` on S09) to mark stick or face order. Consecutive lines of *Gweddi Talhaiarn* appear on adjacent faces of S10 (`S10A` upper face = line 2, `S10B` lower face = line 3), beneath the title stick `S09` (`Gweddi Talhaiarn`), showing top-to-bottom stave arrangement.

### Worked line (Face 1, Stave S05, 1 pip — Gwallter Mechain, *Cyfnos*, line 1)

| Word | Carved Coelbren glyphs | Key values | Welsh word | Gloss |
|---|---|---|---|---|
| 1 | `FWDN DIAM YRIGHT` | `n o s` | `Nos` | Night |
| 2 | `RCHEV YSLANT VEE TRID LL_MIDN` | `d y w y ll` | `dywyll` | dark |
| 3 | `YSLANT FWDN` | `y n` | `yn` | [is] |
| 4 | `RCHEV BAR YRIGHT UPARR LHOOK VEE BAR` | `d i s t e w i` | `distewi` | growing silent |
| *(stop)* | `•` *(carved mid-dot)* | `·` | `—` | *(englyn caesura)* |
| 5 | `LCHEV CARET RTRI UFORK LCHEV_T` | `c a dd u g` | `caddug` | mist / gloom |

Literal key output: `nos dywyll yn distewi caddug` — *"Dark night growing silent — mist (gloom)."*

## What was happening

The photograph belongs to the **Frederic Evans Photographic Collection** at Amgueddfa Cymru – Museum Wales (accession `67.304.86`). Frederic Evans (son of the Llangynwyd scholar and antiquary Thomas Christopher Evans, bardic name *Cadrawd*, 1846–1918) photographed Welsh cultural heritage and artifacts around the 1900s.

The twelve carved sticks preserve a compact anthology of 19th-century Welsh Gorsedd and Eisteddfod culture shaped by Iolo Morganwg (Edward Williams, 1747–1826) and his circle:

1. ***Cyfnos* ("Nightfall", Stave S05):** A celebrated *englyn unodl union* composed by Walter Davies (*Gwallter Mechain*, 1761–1849), antiquary and collaborator of Iolo Morganwg (*Gwaith y Parch. Walter Davies*, ed. D. Silvan Evans, Vol. III, Carmarthen 1868, Letter CIV, p. 549: *"Y nos dywell yn dystewi,—caddug / Yn cuddio Eryri; / A'r haul yng ngwely'r heli, / A'r lloer yn arianu'r lli"*). Its four lines fit the four faces of a single *peithynen* stick.
2. ***Gweddi Talhaiarn* ("Talhaiarn's Prayer" / the Gorsedd Prayer, Staves S09–S10):** Attributed by Iolo Morganwg to the 6th-century bard Talhaearn Tad Awen and printed in *Iolo Manuscripts* (ed. Taliesin Williams, Llandovery 1848, p. 79): *"Dyw rho nerth; / Ag o nerth, pwyll; / Ag o bwyll, Gwybod..."* Stave S09 carries the title, and two visible faces of Stave S10 carry lines 2 and 3 (`Ac o nerth pwyll` / `Ac o bwyll gwybod`).
3. **Bardic chair mottos and Welsh proverbs (Staves S07, S08, S11):** *Awen, telyn a chân* ("Inspiration, harp, and song"), *Calon wrth galon* ("Heart to heart", motto of the Bardic Chair of Deheubarth), and *Heb Dduw, heb ddim* ("Without God, without anything", first half of the traditional maxim *Heb Dduw, heb ddim; Duw a digon*).
4. **Alphabet reference stick (Stave S12):** Carves the *Coelbren y Beirdd* letters separated by dots along its faces, terminating on the front face with the final five Welsh letters `t th u w y ·`.

## Blind transcription and verification

1. **Frozen blind pass (`frozen/blind_pass1.txt`):** All twelve staves were inspected and transcribed strictly from zoomed crops before consulting any printed Welsh poems or *Iolo Manuscripts*. The crisp front faces immediately decoded to `awen telyn a chân`, `calon wrth galon`, `gweddi talhaiarn`, `heb dduw heb ddim`, `t th u w y ·`, and `nos dywyll yn di...wi • caddug` (with `S10` upper face giving `ac/ag o nerth pwyll`).
2. **4× raw-pixel inspection of S05 word 4 and `N` vs `LL`:** In blind pass 1 at 2× zoom, a small wood nick on the lower stem of `YRIGHT` (`s`) and the proximity of `UPARR` (`t`) to `LHOOK` (`e`) in `distewi` briefly appeared as `KBAR` + an unknown stroke + `FWDN`. Zooming 4× on the raw pixels cleanly resolved all three glyphs on the wood itself as `YRIGHT UPARR LHOOK` (`s t e`), with a clear gap separating the right barb of `UPARR` from the lower tick of `LHOOK`. A 3× side-by-side comparison of `n` (`nos`, `yn`, `awen`, `calon`, `nerth`) against `ll` (`dywyll`, `pwyll`) likewise revealed the clean *Dosparth Llawdden* geometric distinction between full-height `FWDN` (`n`) and mid-left `LL_MIDN` (`ll`).
3. **Disjoint statistical control (`control.py`):** Scoring the decoded text on the disjoint 1840 Welsh prose model (`welsh_model.json`, trained strictly on Taliesin Williams's *Traethawd* prose) places the hybrid *Coelbren* key at rank 1 / 1,001 (`z = 7.90` on the 7 Welsh text faces; `z = 7.37` across all 8 faces including S12).

## Transcription doubts

- `LCHEV|LCHEV_T` (Face 5 / S10A, word 1, glyph 2) - read: `ac` (printed 1848 *Iolo Manuscripts* `Ag`); checked: image, decode, transcription; the lower point of `<` grazes the bevel ridge, showing clean `<` (`LCHEV`, standard Welsh `ac` before vowel `o`, matching `ac` on Face 6 / S10B); counted as exact from the image and noted here because a clipped foot for `LCHEV_T` (`ag`) cannot be ruled out physically without a front-on view.
- `RCHEV` (Face 6 / S10B, word 4, glyph 6) - read: `gwybo[d]`; checked: image, decode, transcription; the final right-pointing chevron `>` sits in deep shadow at the lower-right edge of the tilted face and is faint on the 1900s photograph; settled to `RCHEV` (`d`) by the independent key and *Gweddi Talhaiarn* context (*Iolo Manuscripts* 1848, p. 79) (counted as a hole in the strict image-only count 30/31 = 96.8%, read under the context rule 31/31 = 100.0%).

## Escalation

- [x] siblings: checked all digitized *peithynen* photographs in the People's Collection Wales and Amgueddfa Cymru Frederic Evans Photographic Collection listings; only this single front view of accession `67.304.86` is published online.
- [x] clear-pages: transcribed all eight clearly legible faces across seven staves (S05, S07, S08, S09, S10A, S10B, S11, S12) at full 1920 × 1903 px resolution with illumination flattening and 2.5×–4× close-ups.
- [x] known-keys: checked Edward Davies (1804, pl. 1) and Taliesin Williams (1840, pp. 26, 28–29) *Coelbren y Beirdd* tables, confirming the hybrid *Dosparth Iolo Morganwg* / *Dosparth Llawdden* alphabet and verifying `u`/`y` directly against the carved alphabet stick S12.
- [x] print: corroborated S05 against *Gwaith y Parch. Walter Davies* Vol. III (1868, p. 549), S09–S10 against *Iolo Manuscripts* (1848, p. 79), and S07/S08/S11 against standard Welsh bardic mottos.
- [x] key-rebuild: verified all 25 attested symbol types directly on the carved wood and validated the 25-glyph mapping with a disjoint 1840 Welsh prose shuffled-key control (`z = 7.90`, rank 1/1,001).
- [x] retry: applied row-wise illumination flattening and both 0° and 180° rotations to shadowed staves S01–S04 and S06; pixel values on S02–S03 are clipped to near-black shadow and upper strokes on S01/S04 are clipped by highlight overexposure, confirming an optical limit of the 1900s silver-gelatin print.
- [x] physical: reading the five darkened/oblique front staves (S01, S02, S03, S04, S06) and the 40 unphotographed back/side faces of the twelve four-sided rods requires modern multi-angle photography of the physical artifact at Amgueddfa Cymru – Museum Wales.

## Remaining gaps

- **Five darkened or obliquely turned staves in the 1900s photograph (S01, S02, S03, S04, S06)** (blocker: needs-physical-access;): S02 and S03 are crushed to black shadow at a ~45° tilt, S06 meets obliquely across two foreshortened bevels, and S01 and S04 suffer from deep face shadow with overexposed upper edges; modern well-lit front-on photographs of each stick at Amgueddfa Cymru – Museum Wales are required to transcribe them reliably.
- **40 concealed faces on the unphotographed sides of the twelve four-sided sticks** (blocker: needs-physical-access;): the single archival photograph exposes at most one or two oblique faces per stick; reading the remaining three lines of *Cyfnos* (S05), the remaining lines of *Gweddi Talhaiarn* (S09–S10), the rest of the alphabet stick (S12), and the hidden motto/verse faces requires rotating and photographing all four sides at Amgueddfa Cymru.
- **Final `d` of `gwybo[d]` on the shadowed lower face S10B** (blocker: illegible;): faint in the lower-right shadow of the 1900s print; preserved as `RCHEV` in `transcription.tsv`, bracketed in `reading.md`, and settled by context against *Iolo Manuscripts* (1848, p. 79).

## Sources and credits

- **Artifact and photograph:** Amgueddfa Cymru – Museum Wales, *Peithynen* (Frederic Evans Photographic Collection, accession `67.304.86`), digitized on *People's Collection Wales*, item 576972 (`https://www.peoplescollection.wales/items/576972`, open viewer; image not redistributed here).
- **Published alphabet references:** Edward Davies, *Celtic Researches* (London, 1804), plate 1, p. 272; Taliesin Williams (*Ab Iolo*), *Traethawd ar Hynafiaeth ac Awdurdodaeth Coelbren y Beirdd* (Llandovery, 1840), pp. 26, 28–29 (`archive.org/details/traethawdarhynaf00will`).
- **Text corroboration:** Taliesin Williams (ed.), *Iolo Manuscripts* (Llandovery, 1848), p. 79 (`archive.org/details/iolomanuscriptss00will`, *Gweddi Talhaiarn*); D. Silvan Evans (ed.), *Gwaith y Parch. Walter Davies (Gwallter Mechain)*, Vol. III (Carmarthen, 1868), Letter CIV, p. 549 (`archive.org/details/gwaithyparchwal01evangoog`, *Cyfnos*).
- **Related targets:** [peithynen1876](../peithynen1876/NOTES.md) (standard *Dosparth Iolo Morganwg* key) and [peithynen_meirionnydd](../peithynen_meirionnydd/NOTES.md) (variant *Coelbren* key with `G7HOOK` and `YFORK`).
- **Contributors:** Andrew Beling (`ajbeling`), with AI agents.
