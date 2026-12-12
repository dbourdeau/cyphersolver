# A candidate for the fifteen cells after Moritz

**P05, sample 65.** After the name sign and probable cursive *die*,
I suggest *[?Circumvallation]* (the enclosing siege works). The term
fits the episode. It also wins a search without word boundaries. **Four
cells disagree** with the proposal under the recorded key, including
two different outlines. I keep the transcription unchanged and count
the whole group as unresolved. The date and the next verb remain
important checks on the interpretation.

## What the two exposures show

Compare [S 995 frame 4](https://arcinsys.hessen.de/arcinsys/digitalMediaViewer.action?archivalDescriptionId=1413427&selectId=6783102)
at x=1644–1783, y=1434–1453 with
[frame 3](https://arcinsys.hessen.de/arcinsys/digitalMediaViewer.action?archivalDescriptionId=1413427&selectId=6783101)
at x=1640–1779, y=1421–1441. These are two pictures of the same
ink. The key is the lower grid of [C 667 frame 55](https://arcinsys.hessen.de/arcinsys/digitalMediaViewer.action?archivalDescriptionId=5511806&selectId=5860808).
The letter row uses v for both u and v.

    cell   01 02 03 04 05 06 07 08 09 10 11 12 13 14 15
    copy   └? ┘0 ┘? └? [0 └1 [? ┌? [? □? ┌? ┌? ┘0 □0 ∩?
    trial  └0 ┘0 ]1 └0 [2 └1 [2 ┌0 [1 [1 ┌0 ┌2 ┘0 □1 ∩1
    value   c  i  r  c  v  m  v  a  l  l  a  t  i  o  n

| Cell | Required change | Check on frame 4, with frame 3 alongside |
| --- | --- | --- |
| 3 | Lower-right corner to a right bracket with one point | x=1663–1670. Very faint shading left at the top, more apparent on frame 3, but no secure horizontal or separate point. |
| 5 | Bare b to two-point v | x=1681–1689. The open-right bracket is clear. I cannot count two points in it. |
| 10 | Box to an open-right bracket with one point | x=1730–1737. A narrow dark sloping stroke appears to close the right side. Cell 9 has a distinct internal mark and more open space on the right. The proposed pair of l signs is problematic. |
| 14 | Bare e to one-point o | x=1762–1770. The darkening meets the right upright. There is no detached point like the one in cell 6. |

## Lexical evidence and its limits

Run `python3 postscript_check.py` with NumPy. The project corpus loader
downloads the two DTA collections on first use. The program uses the
project's early normalisation, then maps u to the key's v. It charges
one per incompatible cell. A missing point count permits every value
for that outline. The second test also enforces each recorded count.
There are no insertions, deletions or changes to the key.

| Search in de-dta-1470-1610 | Positions or types | Minimum disagreements by outline | Minimum including counts |
| --- | ---: | ---: | ---: |
| Exactly 15 letters, whole words | 2,523 | 7 | 8 |
| First 15 letters of words at least that long | 4,271 | 2 | 4 |
| Every 15-letter window, spaces removed | 26,213,633 | 2 | 4 |

Both extended searches give the same single occurrence. The next
best costs are 6 and 8 among prefixes, 5 and 5 in the continuous
text. The match is the beginning of the Latin *Circumvallationem*
in [Wilhelm Dilich, Kriegsbuch (1607)](https://www.deutschestextarchiv.de/book/download_txt/dilich_kriegsbuch_1607),
under *Vom Vmbschantzen*. The exact proposed German form is absent
as a whole word. I thought of the term while looking at the group
and then tested it. The two searches share their source and the
comparison is exploratory.

- Dropping each cell in turn leaves the same unique prefix winner
  in all 15 cases under both tests.
- Among 1,000 permutations of the observed cells (seed 1606), the
  closest prefix costs at least 5 by outline and 6 including counts.
  This checks the effect of order on this prefix pool only.
- I added the known *meine reise meine* from samples 1–3 to the
  prefix pool as a length-matched control. It wins alone both intact
  and after applying the same unknown-dot mask, altering two outlines
  and changing two dot counts. This checks retrieval when the target
  is available. It cannot establish that the actual word is present.
- A separate 8,258,935 windows in de-dta-1630-1670 give minimum
  costs of 5 and 6. The later texts supply no second witness.

## Independent context

[Wagenaar, Vaderlandsche historie IX, pp. 219–220](https://www.dbnl.org/tekst/wage004vade09_01/wage004vade09_01_0060.php)
reports delay from rain and illness and describes Maurits starting
work on the camp defences too late. This places the proposed noun
in the same historical context as the following *[?kranckheit]*.
It does not establish the noun, the chronology of the postscript
or what Moritz could or could not do. Sample 67 remains unread.

See [the two possible calendar readings](dateline-replay.md#which-october-30) before aligning the postscript with the siege chronology.

## Reading the images against a second letter

The 15-cell group still favors *Circumvallation* when the search
uses the photographs directly, without taking the 1606 sign classes
from the transcription. **Cell 3 continues to disagree.** The word
remains a conjecture. The same test fails to recover a consistent
verb for sample 67.

Run `python sibling_shapes.py /path/to/s995` in this directory with
NumPy, Pillow and the project de-1500s corpus. Use the native S 995
JPEGs [00003.jpg](https://digitalisate-he.arcinsys.de/hhstaw/171/s_995/00003.jpg),
[00004.jpg](https://digitalisate-he.arcinsys.de/hhstaw/171/s_995/00004.jpg)
and [00007.jpg](https://digitalisate-he.arcinsys.de/hhstaw/171/s_995/00007.jpg).
The script checks their hashes. Compare the group numbers on frame 7
with the [1609 gloss list on frame 8](https://digitalisate-he.arcinsys.de/hhstaw/171/s_995/00008.jpg).
I used these working alignments to label 72 reference crops. The
spellings are fitted to the cipher cells, including v for u. They
are not diplomatic transcriptions of the glosses.

| Group | Alignment | Group | Alignment |
| --- | --- | --- | --- |
| 15 | vertrawen | 19 | eingelassen |
| 25 | generalschaft | 26 | vorgezogen |
| 27 | vorweis | 33, part | brvder rathe |
| 36 | vatterlandt | | |

The x boundaries and first and last center heights are manual. The
script interpolates the heights and trims each crop to the rectangle
enclosing pixels darker than 180 minus the threshold. It rescales the
ink to 9 × 9 pixels. Each proposed letter receives the highest cosine
similarity to any reference crop of its outline. This lets *i* and *s*
share a score. The word score sums the cell scores. The procedure
does not enforce point counts, though points can affect the pixels.

| Threshold | 1609 outline /72 | 1609 exact letter /72 | Lead over second prefix, frame 4 | Lead, frame 3 |
| ---: | ---: | ---: | ---: | ---: |
| 40 | 59 | 37 | 1.0157 | 0.4275 |
| 60 | 57 | 40 | 1.0222 | 0.7568 |
| 80 | 49 | 30 | 0.6304 | 0.3728 |
| 100 | 44 | 31 | 0.1531 | 0.1093 |

The first two counts compare each crop to its nearest example
outside its numbered group. They measure agreement with the working
labels. They cannot distinguish dots lost in reproduction from errors
in labeling, segmentation or classification. As a transfer check,
*meine* and *reise* each tie for first among 11,555 five-letter words
at the first three settings. Both miss at 100.

* *Circumvallation* wins alone among the same 4,271 period prefixes
  at all eight frame and threshold combinations. It also wins in all
  56 runs omitting one reference group. Shifting every crop one pixel
  left, right, up or down preserves the win in 28 of 32 runs. All
  four losses are on frame 3 shifted left.
* At cell 3 the best match to the copied lower-right corner exceeds
  the best match to the required right bracket in all eight runs.
  At cell 10 the proposed open bracket beats the box in five of
  eight. This leaves the two point-count conflicts at 5 and 14
  untested by the word ranking.
* For sample 67, even restricting the search to 4,512 nine-letter
  forms ending in *en*, the two exposures have no shared winner at
  any threshold. This pool includes nonverbs and may lack the word.

The images repeat the same ink and the candidate list reuses the
earlier corpus. These checks test the sensitivity to the transcription
and crop boundaries. They supply no independent occurrence of the
proposed term in a letter about Grol.
