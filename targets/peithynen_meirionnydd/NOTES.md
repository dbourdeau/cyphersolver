# The Amgueddfa Cymru Peithynen ("Caniad y Gog i Meirionydd")

## Summary

A nine-stave wooden *peithynen* held by Amgueddfa Cymru – Museum Wales and digitized on *People's Collection Wales* (item 24328). The catalogue describes it only as "the wooden frame with the false bardic alphabet 'Coelbren y Beirdd'" without naming or transcribing the carved Welsh text.

Transcribing all ten fully legible carved faces across the nine sticks strictly from the photograph and decoding them with a variant *Coelbren y Beirdd* key recovers 53 Welsh words (184 carved glyphs across 18 distinct symbol types) and identifies the poem as Lewis Morris's 18th-century song *Caniad y Gog i Feirionydd* (*Morwynion Glan Meirionydd*), laid out bottom to top across one title stave plus eight stanza staves.

- **Measured count (strict image alone, marking `gory/goreu`, `tanwyl`, `acre`, and worn `y` as holes):** 49 of 53 words (92.5%); 179 of 184 glyphs (97.3%).
- **With context rule (settling the worn single-letter word `[r/f/y]` -> `y` on Face 9) and noting `gory` for *goreu*:** 50 of 53 words (94.3%) treating `gory` as a hole, or 51 of 53 words (96.2%) if dialectal `gory/goru` is accepted.
- **Statistical control (`control.py`):** Ranked 1 / 1,001 against 1,000 shuffled permutations of the glyph-to-letter mapping scored on a disjoint 1840 Welsh prose model (`score = -9.2235` vs shuffled `mean = -13.8948`, `std = 0.6070`, `max = -11.6222`, `z = 7.70`, `p < 0.001`; top-250 Welsh word hits `23/53 = 43.4%` vs shuffled max `15/53`). A blind ciphertext-only Welsh hill-climber with no key sheet recovers `149/184` (81.0%) of carved tokens on the same disjoint 1840 model.

## How the cipher works

This *peithynen* uses a distinct 19th-century variant of Iolo Morganwg's *Coelbren y Beirdd* (separate key folder from [peithynen1876](../peithynen1876/NOTES.md) under the one-folder-per-key rule). Compared to Taliesin Williams's 1840 *Dosparth Iolo Morganwg* table:

- `n` is carved as a **forward N** (`FWDN`, matching *Dosparth Llawdden* in Taliesin Williams 1840, p. 26) rather than reversed `И`.
- `y` (and `u`) uses the **two-prong fork** (`YFORK`) rather than the three-prong trident (`Ψ`).
- `g` uses a **hooked `7`/Z-like stroke** (`G7HOOK`, comparable to the variant `g` in the c. 1840 Dewi Wyn o Eifion portrait) rather than the footed `<`.
- Words are separated by wide carved spaces, and the nine sticks are ordered bottom to top.

### Worked line (Face 1, bottom stave S09, Title)

| Word | Carved glyphs | Key values | Welsh word | Gloss |
|---|---|---|---|---|
| 1 | `LCHEV CARET FWDN BAR CARET RCHEV` | `c a n i a d` | `Caniad` | Song |
| 2 | `YFORK` | `y` | `y` | of the |
| 3 | `G7HOOK DIAM G7HOOK` | `g o g` | `gog` | cuckoo |
| 4 | `BAR` | `i` | `i` | to |
| 5 | `WSHAPE LHOOK BAR RHOOK BAR DIAM FWDN YFORK RTRI` | `m e i r i o n y dd` | `Meirionydd` | Merioneth |

Literal key output: `caniad y gog i meirionydd` — *"The Song of the Cuckoo to Meirionnydd."*

## What was happening

Lewis Morris (*Llewelyn Ddu o Fôn*, 1701–1765) composed *Caniad y Gog i Feirionydd* (commonly titled *Morwynion Glan Meirionydd* in 19th-century ballad broadsides) in praise of the landscape, hospitality, and maidens of Merionethshire. The ballad comprises eight six-line stanzas set to the traditional air *Pen Rhaw*. Whoever carved this 19th-century *peithynen* dedicated the bottom stick to the title and the eight remaining sticks to the eight stanzas of the song.

## Blind transcription and verification

1. **Frozen blind pass (`frozen/blind_pass1.txt`):** All nine primary faces were transcribed strictly from zoomed crops of the People's Collection Wales item 24328 photograph (500 × 402 px) before consulting any printed edition of Lewis Morris.
2. **External corroboration:** Every legible face matches the printed Welsh text of *Morwynion Glan Meirionydd* (1870s ballad text on Welsh Wikisource), with one oral/carved phrase variant on Face 9 (`mwyn y can o dann y tan` where the ballad prints `Mwyn y cân oddeutu'r tân`).

## Transcription doubts

- `G7HOOK DIAM RHOOK YFORK` (Face 4, word 1) - read: `gory` (printed `goreu`, *gorau*, "best"); checked: image, decode, transcription; four glyphs carved on the wood, marked `gor[eu]` in `reading.md` and conservatively counted as a hole.
- `UPARR` prefix (Face 7, word 1) - read: `tanwyl` (printed `anwyl`, "dear"); checked: image, decode, transcription; `t` carved immediately before `anwyl`, marked `[t]anwyl` in `reading.md` and counted as a hole.
- `RHOOK|FBAR|YFORK` (Face 9, word 6) - read: `y`; checked: image, decode, transcription; worn single-letter glyph on the lower ridge shortlisted to three shapes in blind pass 1, settled to `y` (*o dann y tan*) under the context rule (image-only count 49/53, with context 50/53).
- `LCHEV` (Face 10, word 2) - read: `acre` (printed `adre`, "home"); checked: image, decode, transcription; carver mirrored `<` (`c`) for `>` (`d`), marked `a[d]re` in `reading.md` and counted as a hole.

## Escalation

- [x] siblings: searched People's Collection Wales and Amgueddfa Cymru catalogue records for additional photographs of item 24328; only this single front view is published online.
- [x] clear-pages: all ten front-facing legible faces of the single available photograph are transcribed; the remaining faces are turned away from the camera.
- [x] known-keys: checked Edward Davies (1804) and Taliesin Williams (1840) *Coelbren y Beirdd* tables (including *Dosparth Llawdden* forward `N` and 19th-century variant `g`/`y`).
- [x] print: corroborated every legible line against printed Welsh editions of Lewis Morris's *Morwynion Glan Meirionydd*.
- [x] key-rebuild: verified the 18-symbol variant key directly against the carved strokes and a disjoint 1840 Welsh prose shuffled-key control (`z = 7.70`, rank 1/1,001).
- [x] retry: re-examined zoomed crops of Faces 4, 7, 9, and 10; `gory`, `tanwyl`, and `acre` are genuinely carved on the wood, and only new multi-angle museum photography can expose the hidden faces.
- [x] physical: hidden faces of the four-sided staves require photographing the rotated sticks at Amgueddfa Cymru – Museum Wales.

## Remaining gaps

- **Hidden faces on the nine wooden staves** (blocker: needs-physical-access;): the single museum photograph captures ten full faces and parts of five tilted faces; the remaining lines of the eight six-line stanzas face away from the camera at Amgueddfa Cymru.
- **Carver slips** (`gory`, `tanwyl`, `acre`; blocker: illegible;): carved directly on the wood and preserved literally in `transcription.tsv`.

## Sources and credits

- **Artifact and photograph:** Amgueddfa Cymru – Museum Wales, *'Peithynen' - the wooden frame with the false bardic alphabet 'Coelbren y Beirdd'*, digitized on *People's Collection Wales*, item 24328 (`https://www.peoplescollection.wales/items/24328`, open viewer; image not redistributed here).
- **Alphabet reference:** Edward Davies, *Celtic Researches* (London, 1804), p. 272; Taliesin Williams, *Traethawd ar Hynafiaeth ac Awdurdodaeth Coelbren y Beirdd* (Llandovery, 1840), pp. 26, 28–29 (`archive.org/details/traethawdarhynaf00will`).
- **Poem corroboration:** Lewis Morris (*Llewelyn Ddu o Fôn*), *Morwynion Glan Meirionydd* (`cy.wikisource.org/wiki/Morwynion_Glan_Meirionydd`).
- **Related target:** [peithynen1876](../peithynen1876/NOTES.md) (1876 Wrexham Eisteddfod *peithynen* using the standard *Dosparth Iolo Morganwg* key).
- **Contributors:** Andrew Beling (`ajbeling`), with AI agents.
