# Guy de Cointet, A Few Drawings (1975) · catalogue 10782

Status: attempted, open.

**Not solved.** No key or reading. The strongest observation is that the
letter blocks avoid immediate repeats. The grid does not yield a reading
under the particular turning grille tested below.

## Document and sources

[MoMA 1642.2012](https://www.moma.org/collection/works/163394) is an artist's
book published by Sure Company, Venice, California, in 1,000 copies.
[Schmeh's EBL 00113](https://klausschmeh.net/encrypted-book-list/) lists it
as unsolved. Searches by title, artist, year and accession, including indexed
Cryptiana and DECODE pages, found no key or full reading. This was a public
search. No private DECODE attachments were examined or matching record found.

The [Vimeo player](https://vimeo.com/310600001) reported the video unavailable.
I compared [the grid image](https://scienceblogs.de/klausis-krypto-kolumne/files/2022/01/Cointet-Few-Drawings-2.png)
from [Schmeh's 2022 post](https://scienceblogs.de/klausis-krypto-kolumne/2022/01/18/ein-verschluesseltes-buch-von-guy-de-cointet/)
with [Yefim Shifrin's transcripts and source identifications](https://www.reddit.com/r/codes/comments/s8k5rv/a_few_drawings_an_encrypted_book_by_guy_de_cointet/).
The visible English sentence under the grid asks where the speaker has
seen a similar photograph. There is no visible marginal key or interlinear reading.

## Transcription doubts

- None in grid.txt. All 169 letters agree with the reproduction and published transcript.
  Labels 02.01–02.13 count nonblank lines in Shifrin block 02, not printed folios.
- All other blocks are secondary evidence. Lineation, grouping and individual signs
  need page checks, particularly the lone 1 in 13.05 and the long runs in 20.
  The extraction retains them as given. Block 09 includes short word-like fragments
  as candidate cipher. No inference about their language is required.

## System and control

All 26 letters occur in 02. Its index of coincidence is 0.04544. The centre E
is set aside for one experiment only. Of the other cells, each orbit of four
supplies one aperture. Each of four passes reads 42 cells in row order from
the upper left. Both directions are tried. The initial mask is free.

Run `python run.py` here with NumPy, g++ and the repository language package.
The shared en-modern model (12,486,371 letters in this build, no spaces,
order four) is a literary proxy for English. The first build may need network
access. The solver changes one aperture per step, with 60 starts of 16,000
steps per direction. Larger mean log scores are better.

| Input | Best score per four-letter window | Result |
| --- | ---: | --- |
| Synthetic English, same square and fixed centre | -1.65936 | 168/168 exactly recovered |
| Printed grid | -4.17362 | No coherent sentence |
| Three shuffles of all 169 cells | -4.50071, -4.16695, -4.18105 | One exceeded the grid |

These are search results, not a proof against grilles. One exclusion is
independent of the optimisation. The entire printed sentence below 02 cannot
be contiguous in this reading. At each possible starting offset, split it at
the pass boundaries. Every piece must occur as an ordered subsequence of the
square without the centre. No offset satisfies even this necessary condition.

## Other blocks

Across the secondary transcripts, 21 of 3,467 within-line neighbouring letter
pairs are equal. Keeping each line's inventory and shuffling its letters gives
an expectation of 121.62. A line of length n with counts f contributes
sum(f × (f − 1)) / n. None of 10,000 simulations gave 21 or fewer. The digit
effect is smaller (111 of 1,898 vs 140.27 expected, 32 of 10,000 at or below).
These exploratory comparisons measure ordering within lines. They cannot
distinguish deliberate construction, cipher design and transcription effects.

Shifrin traced printed passages in 03, 13 and 21 to *Venus in Furs*.
The passages occur close together in [Gutenberg 6852](https://www.gutenberg.org/cache/epub/6852/pg6852.txt).
For each letter block I joined only the candidate cipher portions and scanned
every equal-length A–Z window of that edition. None has the same letter counts.
Even after allowing a fixed alphabet permutation, only the 18-letter fragment
09 matches, with 7,687 possibilities. Reversed control windows match at each
length. No window fits 13 under one fixed letter per group, allowing homophones.
A synthetic consistent assignment passes. These tests assume continuous source
text despite interruptions. Omissions, other translations and code words remain open.

For 10 (Mishima, *Forbidden Colors*) and 19 (Durrell–Miller letters), the
printed quotations identified by Shifrin fit the letter inventories, but
neither repeats under a simple one-to-one substitution at any offset in its
block. Only the quoted words were tested, not the full editions.

## Reproduction and extent

Save the two linked TRANSCRIPTS comments as plain text from 01 through the
end of 21, retaining headings 01, 02, etc. on separate lines and removing
comment metadata and part titles. Blank lines are ignored. Run
`python blocks.py /path/to/transcripts.txt /path/to/pg6852.txt` here.
The saved Shifrin transcript used had 8,047 bytes, 378 lines and SHA-256
`4243cd2ff5953af4f5697409bb9c8f800d91f2f2fb2d188a4762897665c10524`.
The Gutenberg file used had SHA-256
`226da9da18b4d0990fd867431a443bd78a46d99200e2517c3bc29197236039ea`.
Compare stdout with stats.txt. L counts letters, N counts intact groups,
digits counts their components separately. Lag counts concatenate each
block by type. Only the shuffle experiment respects line boundaries.

The script writes local-blocks.txt, one unresolved sign or number group per
token with block.line labels. The full third-party transcript stays local.
No proposed values, code words or nulls. Each grid.txt line remains unchanged,
0/169 read. Across the secondary extraction including 02, 0/4,358 candidate
tokens read (3,662 letters and 696 groups). Printed English contributes no
credit. There is no deciphered prose for a word-based grade.

## Remaining gaps

Every block remains open. Neither the system nor the language behind the
signs is established. A different traversal, a different use of the centre
or ornamental writing could all give different results.

## Escalation

- Check page breaks and signs against MoMA or [the Iowa copy](https://aspace.lib.uiowa.edu/repositories/5/archival_objects/872764).
- Seek page images from [the 2005 facsimile reissue](https://www.lespressesdureel.com/EN/ouvrage.php?id=4663&menu=0),
  edited by Sylvie Boulanger, 60 pages, ISBN 978-2-91248-342-3; Cipherbrain
  reports a second edition of 1,000 copies. The publisher's [400 × 300 interior
  preview](https://www.lespressesdureel.com/EN/img/ouvrage/4663/a-few-drawings_1.jpg)
  shows a numerical page, not 08 or 18, and is too small to verify its digits.
- Seek working notes or a dated sibling key in the artist's papers. The
  Cipherbrain discussion mentions notebooks but identifies no matching key.
- Compare the exact editions surrounding the printed quotations, especially
  the untested context of 10 and 19.
