# Nassau #566, 1606 letter, first cipher words

The right-hand page of frame 4 of HHStAW Abt. 171 S 995 carries a
marginal 1606 date and alternates German writing and grid signs. The
first five-sign cipher word repeats one line below. Read the boxes in
the lower grid of C 667, frame 55, from the number of dots. The opening
sample gives *meine reise* and the following line repeats *meine*.

| Word | Signs in order, with dot counts | Lower grid |
| --- | --- | --- |
| First run | └1 □0 ┘0 ∩1 □0 | meine |
| Second run | ]1 □0 ┘0 ┘1 □0 | reise |
| Repeated run | └1 □0 ┘0 ∩1 □0 | meine |

The upper 1620 grid gives `meare neake` for the same signs. A second Codex reader independently recopied the opening shapes and obtained *meine reise* and the repetition of *meine*. This checks the opening sample only.
Use the right-hand page of S 995 frame 4 and look for the first
cipher signs after a block of continuous German script. In the public
frame, the crop spans approximately x=51–79% and y=38–50% for the first
two lines containing cipher. The bottom grid on the right of C 667
frame 55 gives the mapping.

- [S 995 manuscript](https://www.archivportal-d.de/item/6M42QMVA7AP46EKNOC55AYVXHT52BL6O)
- [C 667 key book](https://www.archivportal-d.de/item/G7D7PPSX33DFBUFNLIR5RU55RK27ATXR)
- [Earlier work and the already printed 1609 letter](https://cyphersolver.com/nassau1620.html)
- [Contribution claim](https://github.com/dbourdeau/cyphersolver/issues/1839)

## Closing sample and docket

The same grid gives a provisional reading near the close, where plain
script supplies *E. L. meine* before the cipher and *Schreiben möge*
after it. The two runs read `meinvnge zv` using the alphabet as written,
i.e. *meinunge zu* with consonant and vowel u/v distinguished by context.
The dots on the two u/v signs and the short word's first sign are faint.

| Run | Shape and proposed dots | Literal replay |
| --- | --- | --- |
| Long run after clear *meine* | └1 □0 ┘0 ∩1 [2 ∩1 ┐0 □0 | meinvnge |
| Before clear *Schreiben* | ∪2 [2 | zv |

The rotated docket gives **November 1606**, with an uncertain day. A
separate note beneath the cipher date reads *30. Octob.* The body dates
the letter at Grol on 30 October 1606. See [the dateline replay](dateline-replay.md).

[Archive viewer for frame 4](https://arcinsys.hessen.de/arcinsys/digitalMediaViewer.action?archivalDescriptionId=1413427&selectId=6783102)
[Direct cipher frame](https://digitalisate-he.arcinsys.de/hhstaw/171/s_995/00004.jpg)
· [Direct key frame](https://digitalisate-he.arcinsys.de/hhstaw/171/c_667/00055.jpg)
· [Archive viewer for the key](https://arcinsys.hessen.de/arcinsys/digitalMediaViewer.action?archivalDescriptionId=5511806&selectId=5860808)

The independent reader also transcribed *mir* on the next cipher line,
at approximately x=1801–1834, y=785–799 in the native frame. The first
*meine* is approximately x=1354–1401 and *reise* x=1413–1453,
both at y=755–765. Interior dots are faint in some of the longer runs.

The following line has clear *allein*, then the cipher runs
`[0 □0 ∩0 ┌0 └0 ]0 ┌?` and `[0 ┘0 ∩?`. The outlines support
*bedach{akt} bi{dnx}*. The German phrase suggests *bedacht bin*,
but the last sign of each word has faint internal detail. The braces
list the letters available for that outline when the dot count is
uncertain.

Run `python replay_frame04.py` in this directory to replay the
sample runs against `lower-grid.tsv`. The transcription preserves
the distinction between visible shapes and recovered letters. Its
sample status is scoped to those runs.

A second reader independently obtained *meinunge zu* in the closing
sample. The two-point counts needed for the short word are supplied by
context and are not individually clear in the microfilm. The replay
continues to show the possible letters at those positions.
