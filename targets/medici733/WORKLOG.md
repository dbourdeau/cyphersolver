# Document 733 · Florence, 14 May 1522

Seven consecutive cipher signs appear at the end of 741r line 6 and again midway through 741v line 2. Both occurrences are visible on the original images. The cipher remains open. This working transcription records the first six cipher-bearing recto lines and all fifteen cipher-bearing verso lines. Seventeen recto lines still need position-by-position descriptions.

## Manuscript

Archivio di Stato di Firenze, *Mediceo avanti il Principato*, filza CXXXVII, document 733. Andrew Beling and the project maintainers previously read the date on 741 bis recto as 14 May 1522. Morandini's inventory gives 1521 and an unidentified addressee. Galeotto is named on document 734. His identification as the recipient of 733 is conjectural. The date and this recipient distinction were already documented before this transcription. [Prior review and image evidence](https://github.com/dbourdeau/cyphersolver/pull/1577) · [Catalogue entry](https://cyphersolver.com/solve/2395.html) · [Work notice](https://github.com/dbourdeau/cyphersolver/issues/1664)

| Leaf | Archive image | Published IIIF filename | Contents |
| --- | --- | --- | --- |
| 741r | [134185](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185) | A0001669 | Salutation and 23 cipher-bearing lines |
| 741v | [134186](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186) | A0001670 | 15 cipher-bearing lines, with alphabetic passages |
| 741 bis r | [134187](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134187) | A0001671 | Clear continuation, dated close and signature |
| 741 bis v | [134188](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134188) | A0001672 | Reverse of the closing leaf, with show-through |

## Comparing the seven signs

Read the first two rows of `repeats.tsv` left to right. The signs have, in order, a long horizontal with a shallow loop, a horizontal crossed by two uprights, a top bar with two short downstrokes, an upright with a right arm and rising curl, a left-open square bracket with rising curl, a squared loop with a descending stroke and foot, and a horizontal ending in a right upright with an angular seven above. Those descriptions name drawn shapes. Their letter or code values are unknown.

The preceding signs differ. Recto x898 has a low double cup with two ticks above. Verso x641 has a horizontal ending at a right upright with an angular seven above. A pale ring at verso x671 initially looked like an intervening sign. Reflecting and aligning the opposite scan places a darker recto ring directly on it. The extra rounded bottom at verso x785 and the C-shaped outline and dots at x833 also have darker counterparts on the recto. Those strokes are excluded from the reading of the verso sequence. The recto line ends after the seventh sign, with a low isolated dot of uncertain ownership.

The last three signs recur on verso line 4. On recto line 11 and verso lines 6 and 7, the bracket and squared loop recur with the same following base shape. The mark above that final base is a bar on recto 11 and verso 6, and two dots on verso 7. Treat these endings separately when testing a key.

## Reproducing the comparison

From this directory, run the following two commands. The first downloads the four originals into this directory and checks their SHA-256 hashes. The second uses Pillow to crop the six comparisons and label their native pixel coordinates. Each crop retains the archive colors and the neighboring ink.

```sh
sh fetch-scans.sh
python inspect_repeat.py . /tmp/medici733-repeat.png
```

The ruler uses the full 1272 × 1778 image with the origin at upper left. To examine show-through, mirror the opposite scan horizontally and align several nearby ink strokes before comparing darkness. Page curvature makes local alignment more reliable than simply reflecting the x coordinate. Neither optical filtering nor a comparison of the detached marks alone establishes a sign value.

## Transcription and independent checks · 10 December 2026

- `cipher-lines.tsv` locates all 38 cipher-bearing rows. Rows are numbered separately on each face. Clear-only rows are skipped. On verso cipher row 12, the alphabetic passage extends to approximately x760 and the cipher begins near x789.
- `signs.tsv` preserves 173 numbered positions on the recto and 421 on the verso. One numbered verso position (v2.15) is now identified as opposite-side ink. Its position remains in the table to keep the references stable. An additional 22 pale left-margin candidates on verso lines 1–8 have P identifiers. The y coordinate can be a line guide rather than the center of an individual shape. H, M and L indicate confidence in the mark's description or boundary. Neither confidence nor similar descriptions define a shared symbol ID.
- For the lower seven verso lines, an independent model pass marked centers on the source image before seeing the corresponding transcription. The two passes give 184 and 185 candidates. An ordered one-to-one comparison matches 172 centers within eight pixels and 180 within twelve. The strokes around v11 x618 and v14 x640 split into two candidates in the independent pass. The lower-right part of v15 has competing joins and splits. Both sets of centers are available in `signs.tsv` and `verso-center-check.tsv`.
- A separate check compared the seven-sign reading and its two differing left neighbors on independently aligned images of both faces. The first three signs of the longer run recur without detached marks. The rising curls on the fourth and fifth and the angular seven on the final sign are visible on both faces. The other surface accounts for several apparent extra marks.
- OpenAI Codex (GPT-6) prepared the transcription and used an independent model pass for the indicated checks. The next manuscript task is to finish the untranscribed recto lines, then reconcile shapes into stable sign identifiers before any statistical solution attempt. Document 734 has its own project folder and its own cipher.
