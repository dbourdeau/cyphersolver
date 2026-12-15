# Two Ottonelli cipher letters

Part of Cyphersolver catalogue 1567. Both manuscripts are held by the Biblioteca Estense Universitaria in the Autografoteca Campori, Francesco I, duca di Modena.

| Date and folio | Source image at 25% | SHA-256 |
| --- | --- | --- |
| 25 October 1642, c. 4r | [IIIF image](https://edl-jarvis.cultura.gov.it/images/iiif/db/d109f298-c783-4b6d-9776-afc7bfddf626/full/pct:25/0/default.jpg) | `b3c19e49392c62d33af34d728a23361181d0aa398b8a5e508e34da42c53735d2` |
| 25 May 1647, c. 5r | [IIIF image](https://edl-jarvis.cultura.gov.it/images/iiif/db/77911c77-ca92-4010-b24c-239df1aa9145/full/pct:25/0/default.jpg) | `302763c6d0d93bb393bd6fc9ee41a20c7fee9e7167a1c0cfc8d3bed9d54b08ab` |

The [1642 dateline](https://edl-jarvis.cultura.gov.it/images/iiif/db/6771b285-7fa2-4e26-a71e-666d13651f31/full/pct:25/0/default.jpg) is on c. 4v. The 1647 dateline on c. 5r reads *Magᵒ*. The [docket on c. 6v](https://edl-jarvis.cultura.gov.it/images/iiif/db/37e91059-d676-40c1-9228-3e87e8d9c433/full/pct:25/0/default.jpg) supports May, correcting October in the earlier table. No images are redistributed.

## What can be read

* [1642 Italian](reading-1642.md) · [English](translation-1642.md) · [literal](decryption-1642.txt). The clergy and an agreement with Parma appear in the first passage. A second negotiation seems troubled. Of 123 cipher groups, 79 belong to 19 secure words, 34 to six trial words and ten are unresolved.
* [1647 Italian](reading-1647.md) · [English](translation-1647.md) · [literal](decryption-1647.txt). The two letters of the 15th and 23rd went by special messenger. Of 55 groups, 44 belong to nine secure words, seven to one trial word and four are unresolved.

Counting each opaque group as one word gives estimates of 19/35 and 9/14. Some could be stops or stand for several words. Surrounding plain writing supplies context, including the 20,000 scudi and 5,000 zecchini. Neither sum comes from the key.

## Reconstruction

A and B denote the images above in order. The first passes record shapes and dots. In digits.tsv both oval types are flattened to zero. In the grouped copies u marks an open oval with an extra stroke. It is a shape label. Pair from the start of each run, allowing the underlined 176 and provisionally 600 as triples. Reading the open forms as 01 disrupts the pairing. Keep 3u separate from 30.

The clear dates and *due altre nostre* invite a feminine plural participle in B2. Compare 22 11 27 2u 15 26 20 (*mandate*) with 2u 25 (*di*) and B3 12 10 19 (*per*). That last sequence recurs across A5–6 and in A7. A2 and A4 repeat 23 14 27 (*con*), and A4 ends in 12 11 19 22 15 (*Parma*) before 51. These are mutually supporting cribs used to reconstruct [the key](key.tsv). They are not independent tests.

* A2 gives *lela poco*. Reading *de la* requires changing the first 24 to 2u, and *ne la* would require 27. The agreement *poca* conflicts with 35 as o. A3 needs a tentative 1u for e in the second *che*.
* A6 gives *diifarii*. For *disfarsi*, positions 5 and 9 would need s despite looking like the other 25s. A7–8 gives *ineaminamento*, with 20 where *incaminamento* needs c. After the proposed 600, *fani* lacks 26 for *fanti*. Do not infer troop numbers.
* In B1, 30, 32 and 33 depend on *negotio*. Nothing identifies 176. The three 37s might delimit phrases. Likewise leave 3u, 40, 4u, 39 and 51 visible.

## Reproduction

Run `python replay.py` here. It checks the digit streams, [word divisions](words.txt), group counts and literal outputs. A leading ? flags a doubtful group in the transcription or a whole trial word in the alignment. Hyphens continue words across rows. Square brackets retain open groups. Use `--write` to regenerate literal files.

Optional `python ovals.py` uses the repository's it-cinquecento unspaced order-four model (13,824,688 training characters). With the other values fixed, 20=e and 2u=d rank first among 576 assignments in each letter and pooled. Only continuous literal runs of at least four letters count. At fixed d counts, one of 35 placements in A scores higher, none of 15 in B and one of 1,716 pooled. Swapping A6 position 3 and A7 position 18 gives *eiifarii* and *indaminamento*. The score cannot resolve either word. This retrospective comparison uses an already explored key.
