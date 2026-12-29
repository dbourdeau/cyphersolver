# The 1876 Wrexham Eisteddfod Peithynen (Carmarthenshire County Museum)

## Summary

A wooden *peithynen* (rotating-stave frame) preserved at Carmarthenshire County Museum and digitized on *People's Collection Wales* (item 1862; Wrexham National Eisteddfod prize-winner, 1876). The museum record notes only that "the lines of a poem are carved on the four sides of each stick" in *Coelbren y Beirdd* without naming the poem or transcribing any text.

Transcribing all 17 front-facing oak staves strictly from the photograph and decoding them with the independently published 1804/1840 *Coelbren y Beirdd* alphabet recovers 91 Welsh words (347 carved symbols across 31 distinct glyph types). Reading from bottom to top in traditional bardic *peithynen* order identifies the carved text as Lewis Glyn Cothi's 15th-century praise poem *Cywydd i Hywel ab Dafydd ab Goronwy, o Wernan* (*Gwaith Lewis Glyn Cothi*, Dosparth III, Poem XV, Oxford 1837, pp. 214–217).

- **Measured count (image alone + published key):** 87 of 91 carved words exact (95.6%); 343 of 347 glyphs exact (98.8%).
- **With context rule (settling one tilted-face image doubt `n/h` -> `hael` on Stick 17):** 88 of 91 words (96.7%); 344 of 347 glyphs (99.1%).
- **Statistical control (`control.py`):** Ranked 1 / 1,001 against 1,000 shuffled permutations of the glyph-to-letter mapping scored on a disjoint 1840 Welsh prose model (`score = -10.2468` vs shuffled `mean = -14.3889`, `std = 0.4554`, `max = -12.6148`, `z = 9.09`, `p < 0.001`; top-250 Welsh word hits `33/91 = 36.3%` vs shuffled max `16/91`). A blind ciphertext-only Welsh hill-climber with no key sheet recovers `215/347` (62.0%) of carved tokens on the same disjoint 1840 model.

## How the cipher works

*Coelbren y Beirdd* ("the bards' wood-alphabet") is an invented straight-stroke script created by the Welsh antiquary and poet Edward Williams, known as Iolo Morganwg (1747–1826), and presented as an ancient druidic system designed to be cut with a knife onto four-sided wooden rods (*ebillion*) mounted in a turning frame (*peithynen*). Every letter is built from vertical and diagonal cuts so it will not split the wood grain.

The 1876 carver follows Iolo's published *Dosparth Iolo Morganwg* table (printed in Edward Davies, *Celtic Researches*, London 1804, plate 1, p. 272; and Taliesin Williams, *Traethawd ar Hynafiaeth ac Awdurdodaeth Coelbren y Beirdd*, Llandovery 1840, pp. 28–29), including distinct symbols for Welsh digraphs (`ch`, `dd`, `ff`, `ll`, `nh`, `rh`, `th`), long circumflex vowels (`â`, `ŵ`, `ŷ`), and Iolo's etymological mutated-*b* form of `m` (`M_MUT`, used here in `chweugeinmlwydd` from *blwydd*). Words are separated by clear carved spaces, and staves are ordered from bottom to top.

### Worked line (Stick 1, bottom stave S17, Poem XV line 1)

| Word | Carved Coelbren glyphs | Key values | Welsh word | Gloss |
|---|---|---|---|---|
| 1 | `TRID` | `y` | `y` | the |
| 2 | `LCHEV_T VEE RHOOK` | `g w r` | `gwr` | man |
| 3 | `UPARR LHOOK LCHEV_T` | `t e g` | `teg` | fair |
| 4 | `ARROW_A RHOOK` | `â r` | `â'r` | with the |
| 5 | `LCHEV_T VEE LHOOK TRID VEE TRID RHOOK` | `g w e y w y r` | `gweywyr` | spears |
| 6 | `UPARR ARROW_A REVN` | `t â n` | `tân` | fire |

Literal key output: `y gwr teg âr gweywyr tân` — *"The fair man with the spears of fire."*

## What was happening

The poem carved on the sticks was composed in the mid-to-late 15th century by Lewis Glyn Cothi (c. 1420–1490), a prominent Carmarthenshire bard active during the Wars of the Roses. In Dosparth III, Poem XV (*Gwaith Lewis Glyn Cothi*, edited by John Jones and Walter Davies, Oxford 1837, pp. 214–217), he praises his patron Hywel ab Dafydd ab Goronwy of Gwernant (modern Alderbrook Hall, parish of Troed-yr-Aur, Cardiganshire), celebrating his martial prowess, hospitality ("every one drinks every kind of wine"), lineage from Elystan Glodrydd (Earl of Hereford), and comparison to legendary Welsh heroes (Derfel Gadarn, St. George, Priam).

In 1876, an unnamed Welsh craftsperson carved the entire 66-line *cywydd* (plus two title or colophon lines, 68 lines across 17 four-sided sticks = 4 lines per stick) onto this oak *peithynen* for the Wrexham National Eisteddfod (*Eisteddfod Fawr Wrecsam*, August 1876), where it won a prize. The artifact is now held by Carmarthenshire County Museum.

## Blind transcription and verification

1. **Frozen blind pass (`frozen/blind_pass1.txt`):** All 17 front-facing staves were transcribed strictly from zoomed crops of the People's Collection Wales photograph (`peithynen_1862.jpg`, 750 × 729 px) using purely geometric glyph codes before consulting any printed Welsh poetry. Decoding that frozen pass with the 1804/1840 *Coelbren* table immediately yielded coherent Welsh *cywydd* lines (`nid teg ydyw nid cadarn`, `priaf tomas ab dafydd`, `saint gynt a wisgynt yn iawn`, `arall unffyrf iarll henffordd`, `y gwr teg âr gweywyr tân`), which identified Lewis Glyn Cothi's Poem XV.
2. **External corroboration:** Every one of the 17 visible front lines matches the 1837 Oxford edition of *Gwaith Lewis Glyn Cothi* (lines 1, 6, 11, 16, 18, 23, 26, 29, 35, 39, 42, 46, 52, 56, 57, 64, 65), confirming strict bottom-to-top stick ordering (4 lines per stick). Three partially rotated adjacent faces (S13B = line 19, S10B = line 30, S01B = line 66) also match the consecutive lines of the same sticks.
3. **Disjoint Welsh statistical control (`control.py`):** Scoring the 347-glyph decode on a Welsh character trigram, bigram, and top-250 word model trained exclusively on Welsh-only prose paragraphs from Taliesin Williams's 1840 *Traethawd* (181 paragraphs, 10,542 words, completely disjoint from Lewis Glyn Cothi) places the 1804/1840 *Coelbren* key at rank 1 / 1,001 against 1,000 random key permutations.

## Transcription doubts

Four words depart from a clean image-only match to the 1837 printed text; every one is preserved literally in `transcription.tsv` and `literal.txt` and marked in brackets in `reading.md`:

- `HBAR` (Stick 2 / S16, word 4) - read: `hal` (printed 1837 `val`, *fal*, "like"); checked: image, decode, transcription; carver anomaly carved directly on the oak, kept as a hole.
- omitted `LBAR` (Stick 8 / S10A, word 3) - read: `meistroir` (printed 1837 `meistroli'r`); checked: image, decode, transcription; letter `l` between `o` (`DIAM`) and `i` (`BAR`) is absent on the wood, kept as a hole.
- `LCHEV` (Stick 9 / S09, word 5) - read: `penacur` (printed 1837 `penadur`); checked: image, decode, transcription; carver mirror slip pointing left (`c`) instead of right (`d`), kept as a hole.
- `REVN|HBAR` (Stick 17 / S01A, word 3) - read: `hael`; checked: image, decode, transcription; tilted upper face shortlisted `n` or `h` in blind pass 1, and only `HBAR` yields Welsh `hael` ("generous") fitting the line (counted as read under the context rule; image-only count 87/91, with context 88/91).

Two spelling variants are authentic Welsh orthography rather than errors and are not bracketed: Stick 3 `gwnaith` (1837 `gwnaeth`) and Stick 11 `ei` (1837 `eu`).

## Remaining gaps

- **48 concealed lines on the other three faces of the 17 sticks** (blocker: needs-physical-access;): the single front museum photograph on *People's Collection Wales* shows one face per four-sided stick (plus clipped edges of three adjacent faces). Reading the remaining 48 lines requires turning each stick and photographing the other three faces at Carmarthenshire County Museum.
- **Three carver slips** (`hal`, `meistroir`, `penacur`; blocker: illegible;): faithfully reproduced from the carved oak; no further image can alter them.

## Sources and credits

- **Artifact and photograph:** Carmarthenshire County Museum, *Peithynen or wooden book, 1876*, digitized on *People's Collection Wales*, item 1862 (`https://www.peoplescollection.wales/items/1862`, open viewer; image not redistributed here).
- **Published alphabet key:** Edward Davies, *Celtic Researches, On The Origin, Traditions & Language, of the Ancient Britons* (London, 1804), plate 1, p. 272; Taliesin Williams (*Ab Iolo*), *Traethawd ar Hynafiaeth ac Awdurdodaeth Coelbren y Beirdd* (Llandovery, 1840), pp. 28–29 (`archive.org/details/traethawdarhynaf00will`).
- **Poem corroboration:** Lewis Glyn Cothi, *Gwaith: The Poetical Works of Lewis Glyn Cothi*, ed. John Jones and Walter Davies (Oxford, 1837), Vol. 1, Dosparth III, Poem XV, pp. 214–217 (`archive.org/details/gwaithpoeticalwo01lewi`).
- **Related target:** [peithynen_meirionnydd](../peithynen_meirionnydd/NOTES.md) (a separate *peithynen* at Amgueddfa Cymru using a variant *Coelbren* alphabet).
- **Contributors:** Andrew Beling (`ajbeling`), with AI agents.
