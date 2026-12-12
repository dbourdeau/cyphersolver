# Independent reading of Castillo’s verso

A reader working from the published image alone counted 241 substantive groups across fourteen lines, with the same count as the editorial transcription on every line. On the seven lines set aside for comparison, 97 of 120 signs agreed after mapping the reader’s labels. The same 97 positions also gave the same letter under the working key. The comparison exposes three specific graphic disagreements and twenty places where the first seven lines supplied no unique mapping. It measures agreement between two readings of one manuscript. [Manuscript plate](https://journals.openedition.org/caravelle/docannexe/image/672/img-2.png) · [Protocol posted before receiving the transcription](https://github.com/dbourdeau/cyphersolver/issues/1764).

## What readers can check

| Position | Independent reading | Editorial reading | Consequence |
|---|---|---|---|
| v.8.2 | Single barred stem, also seen at v.6.10 | A short variant of that stem | The working key gives the short form *e* in *León*. The ordinary single stem has no assigned letter. The fresh reading did not distinguish these two signs. |
| v.12.18 | Same label as the 8 at v.12.13 | Two closed loops, distinguished from the ordinary 8 | The distinction supplies *c* in the second *causa* and also matters to the proposed landing day *cinco*. The new transcription grouped this verso example with ordinary 8. It did not include the recto date. |
| v.14.4 | 45 | 15 | These groups give *t* and *r*, respectively, at the third letter of the second *Hernandes*. A separate reader of nine shuffled crops found this form borderline. Its left stroke turns right at the foot, below the crossbar of the clear 45 examples. |

The reader independently grouped the joined writing at v.6.4, v.6.14 and v.10.10 into single entries and marked v.6.13 as overwritten. The group at v.14.1 was also kept together, with a possible internal division. This supports the position counts. The expansions of the handwriting remain conjectural. In the town passage the mapped signs give *pue·los* at v.10.11–17. The dot represents an abstention on 22, a group absent from the training lines. The written slash after v.13.16 accounts for the sole difference in the raw line counts.

## Reproduce the comparison

Run `python targets/castillo1527/verso_collation/compare.py` from the repository root. It prints the length of every line, both distances, the abstentions and the learned graphic mapping. The comparison uses the reviewed labels in `decipherment.tsv` and their values in `key.tsv` at revision `ebfd1a969e5c3f8aeeb974c254a2179e8f2a1b70`. Later changes to those two files can change the results.

The independent reader received the 530 × 735 publisher’s plate and instructions to transcribe all cipher lines with its own sign labels. It received no prior transcriptions, inventory, expected words or key. The reader's original files are [the lines](reader.tsv) and [the sign inventory and reservations](reader-notes.txt). SHA-256 of the PNG is `f17fff48f34d47faf243b5491949ea8f38dd623cdf6b8f0bb9766ba1cc45c567`, and of the original reader TSV is `25d444fdc7ddd9a5d198e1e7abb1cd362cc3540e3e05734b60fad3399eeb85c9`.

The rule recorded on issue #1764 builds the map on the first seven lines. In training, identical digit-group strings anchor a minimum-edit alignment. Each reader label maps to the most frequent reference label paired with it. Ties and unseen labels abstain. On the last seven lines, exact graphic labels and working-key values are compared separately, in each case with unit edit costs. Unknown letters cannot match. The denominator sums the greater of the two lengths on each line. Here the 120 scored positions also align one for one, so the individual differences can be located directly.

| Held-out line | Groups | Abstentions | Sign edits | Key-value edits |
|---|---:|---:|---:|---:|
| 8 | 19 | 4 | 5 | 5 |
| 9 | 17 | 1 | 1 | 1 |
| 10 | 18 | 3 | 3 | 3 |
| 11 | 17 | 4 | 4 | 4 |
| 12 | 18 | 3 | 4 | 4 |
| 13 | 16 | 3 | 3 | 3 |
| 14 | 15 | 2 | 3 | 3 |
| Total | 120 | 20 | 23 | 23 |

Seventeen held-out groups used a reader label absent from training. Three used a label tied between reference classes. A second implementation, written from the public protocol before receiving the reader file, reproduced the seven pairs of distances and all abstention counts.

For the follow-up on v.14.4, crop the source PNG around the following centres in pixels from the upper left. Each box runs from (x−10, y−12) to (x+11, y+11), with the right and bottom edges excluded. The crop reader saw only the shuffled letters A–I and the nine images, and sorted them by appearance.

| Panel | A | B | C | D | E | F | G | H | I |
|---|---|---|---|---|---|---|---|---|---|
| Line.position | 9.9 | 5.9 | **14.4** | 11.2 | 9.8 | 11.13 | 2.5 | 1.7 | 3.6 |
| (x,y) | 247,224 | 247,140 | 118,338 | 69,277 | 225,226 | 356,263 | 140,77 | 171,58 | 171,98 |

The reader grouped A/B/D/G (editorial 45), E/F/I and tentatively H (editorial 15). C was the clearest borderline case. The original independent transcription and test results include the initial 45 reading. The 116/142 word count is the editorial count accepted in round 34. This collation gives no new plaintext or archival key.

A subsequent [four-plate comparison of all twenty 8-shaped signs](eight_forms.md) tests the landing-day sign and the second *causa* directly against examples read as *a*.

## The governor in the report about León and Granada

Castillo reports that the towns were left “sin” someone. The nine cipher signs immediately following it give *gobrnador*. To read the modern Spanish word *gobernador* one must supply an *e* between positions 552 and 553. An independent comparison found the same missing vowel in the printed text of testimony about a different governor, Rodrigo de Contreras, taken in León in proceedings opened on 13 December 1537. In Diego Martín de Lepe’s answer to question XIV the edition prints *govrnador*. In answer XV on the very same page it prints *governador*. The earlier cipher uses *b* at this position and the edition of the testimony uses *v*. The omission is visible on the printed page. Lepe swore on 15 December. The edition marks f. 14r during answer XII and f. 14v during XVI, placing the passage in XIV and its comparison in XV on f. 14r. The [PARES inventory for Guatemala 110](https://pares.cultura.gob.es/ParesBusquedas20/catalogo/contiene/351465) identifies the bundle. The spelling in the underlying manuscript has yet to be checked. [Witness oath, PDF p. 6](https://sajurin.enriquebolanos.org/docs/AVB-CS-T5-DOCUMENTO%20381.pdf#page=6) · [Start of f. 14r, PDF p. 27](https://sajurin.enriquebolanos.org/docs/AVB-CS-T5-DOCUMENTO%20381.pdf#page=27). [1537 proceedings, date and archival reference](https://sajurin.enriquebolanos.org/docs/AVB-CS-T5-DOCUMENTO%20381.pdf#page=1) · [Testimony, PDF p. 28, f. 14r](https://sajurin.enriquebolanos.org/docs/AVB-CS-T5-DOCUMENTO%20381.pdf#page=28).

Withhold both office titles together, at r.22.5–14 and v.11.10–12.1. Take each sign value only from uniquely agreeing letters in other words marked read. The recto yields *?ouernador* (unknown initial, normalized v/u). All nine letters of the verso *gobrnador* are supplied elsewhere. Its *g* has one witness in *Granada*, and its *b* one in *poblados*. In the project’s 30,440 normalized Spanish word forms, *gobernador* alone lies within one edit of *gobrnador*. Removing both one-witness words weakens the verso to *?o?rnador*. The same search then returns four equally close forms, *bernador*, *borrador*, *cobrador* and *gobernador*. These are entries in the comparison vocabulary. The edition keeps its supplied vowel and the status of the word as probable. [Cipher verso](https://journals.openedition.org/caravelle/docannexe/image/672/img-2.png) · [Sign-to-word alignment](../word_alignment.tsv).

Run `python targets/castillo1527/town_check.py` from the repository root. With `--corpus` set to the [corrected regional text](../regional_trial.md#reproduce), the 9,016 normalized forms again give *gobernador* alone within one edit of the nine resolved letters. This vocabulary comes from text layers of printed editions and includes transcription noise. The comparisons test spelling and internal agreement. They cannot determine why the vowel is missing.

## Native PDF comparison of v.14.4

The native bitonal plate preserves the hooked lower stroke
of v.14.4. In the nine-crop comparison above,
the clear 45 forms A, B, D and G have a bar projecting
distinctly to the left through the body of the sign. The
contested form C has a low returning stroke, and its central
junction is much less clearly barred. Its upper stroke is
less tidy than those of the accepted 15 forms E, F, H and I.
The higher sampling favors the existing 15 assignment,
while the ink immediately around the junction prevents a
definitive graphic identification. This leaves the
independent reader's 45 as a recorded alternative.
[Mena García, printed p. 252, PDF p. 34](https://carmenmena.es/wp-content/uploads/2024/11/ARTICULO-CARTAS-PRIVADAS-DE-CONQUISTADORES.pdf#page=34)

Use the extraction described in the
[main notes](../NOTES.md#native-image-extraction-for-the-two-barred-stems).
For each center below, crop from (x−19, y−25) to
(x+19, y+21) on the 1100 × 1700 upright image.
These coordinates refer to the PDF image, not the HTML plate.

| Panel | A | B | C | D | E | F | G | H | I |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Center | 612,581 | 612,445 | 406,766 | 327,667 | 577,584 | 787,644 | 441,343 | 491,312 | 491,377 |

## Cross-face test of 15 and 45 in the founder's surname, 12 December 2026

The two readings at **v.14.4** predict *Hernandes* (15) and *Hentandes*
(45) with the other assignments held constant. The image-only reader
chose 45. A pixel comparison against the **recto alone** favors 15.
This supports retaining the editorial *r*. The first surname's different
vowel at 474 is a separate question.

Use the publisher's [recto](https://journals.openedition.org/caravelle/docannexe/image/672/img-1.png)
and [verso](https://journals.openedition.org/caravelle/docannexe/image/672/img-2.png).
Run `python3 verso_collation/fifteen.py img-1.png img-2.png` from the target
folder with NumPy and Pillow installed. The script checks the PNG hashes
and lists the pixel centres in reading order. It takes every 15 and 45
in the reviewed groups, including the 15 at v.12.10 in *recaudo* outside
the earlier nine panels. There are 13 recto and 10 verso groups. The
disputed sign never serves as a reference.

For each crop, subtract the grayscale pixels from 235 and set negative
results to zero. Compare the central square to each opposite-face crop,
taking the highest cosine similarity over whole-pixel shifts in both
directions. Average within each reference class. A positive difference
(mean for 15 minus mean for 45) favors 15. This uses labels and centres
chosen with the edition available. It measures graphic agreement and
cannot independently establish the letter values.

| Square width in pixels | Maximum shift per axis | Other groups matching editorial class | Difference at v.14.4 | Lowest difference dropping one recto example |
|---:|---:|---:|---:|---:|
| 17 | 2 | 21/22 | +0.129 | +0.115 |
| 15 | 2 | 21/22 | +0.105 | +0.091 |
| 19 | 2 | 21/22 | +0.132 | +0.114 |
| 17 | 1 | 19/22 | +0.146 | +0.108 |
| 17 | 3 | 21/22 | +0.125 | +0.111 |

With width 17 and shift 2, moving the target centre by up to one pixel
per axis gives +0.114 to +0.149. The 15 at r.2.4 in conjectural *hazer*
falls on the 45 side in every setting. At shift 1 the 15s at r.5.6 and
r.14.11 also fall there. The comparisons overlap and are exploratory.

A second measurement checks the horizontal bar directly. In the central
17 by 9 pixels take the longest continuous horizontal run strictly below
each grayscale cutoff from 100 to 220 in steps of ten. The reference
classes separate completely at 150 and at 170 through 220. At six of
those seven cutoffs v.14.4 falls within the upper bound for 15. At 190
it falls between the two classes (maximum 15 length 8, disputed length
9, minimum 45 length 10). The other six cutoffs do not separate the
controls. At 160, for instance, the longest 15 and shortest 45 both
measure 7. The short bar agrees with the crop comparison, with the
original disagreement retained for checking against a clearer scan.
