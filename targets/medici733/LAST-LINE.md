# A three-sign sequence on both faces of folio 741

The first three cipher signs on the last line of the verso occur together twice on the recto. The first sign is an upright at the right, with a short foot extending left and two dots to its left. Next comes a horizontal with two descending strokes, one oblique. The third is a horizontal ending in a right upright with a separate short bar above. All three include the same marks in the same places. Their values are unknown. [741r](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134185) · [741v](https://archiviodistatofirenze.cultura.gov.it/map/riproduzione/?id=134186)

| Passage | First sign | Second sign | Third sign |
| --- | --- | --- | --- |
| Recto, cipher line 8 | r8.26 | r8.27 | r8.28 |
| Recto, cipher line 16 | r16.19 | r16.20 | r16.21 |
| Verso, cipher line 15 | v15.1 | v15.2 | v15.3 |

A bar between recto lines 15 and 16 could be counted on either line. At r15.17 it sits 32 pixels below the top of a corner, at y1116–17 in the native image. Compare the same underlined corner at r12.13, where the gap is 30–32 pixels. The two examples support assigning the bar to r15.17. The corner below it at r16.19 carries two dots on the left. A possible fourth dotted corner at r17.21 has a clear upper dot, but reverse writing obscures the lower one. It is still marked uncertain.

## Where the ink changes the count

On the last verso line, four more signs can be paired with existing exemplars. The right-terminal horizontal at v15.11 and the double cup at v15.12 match r16.21 and r6.20 respectively. The arm at v15.16 matches r4.2. At v15.24 the foreground cup and overbar match r1.18. The apparent second cup and two low uprights align with r16.3 on the reverse.

The putative sign v15.17 aligns with strokes of r16.12–13. Removing it leaves 26 candidate positions on this line. The ring at v15.18 is centered at x712 and the curled outline at v15.19 at x739. This preserves all subsequent position numbers. At v15.19 the curl, top, right side and part of the lower edge can be traced. One reader favored a bracket open on the left. Another could not distinguish that from a closed rectangle because the recto cup coincides with the left edge. Withdrawing this pairing also leaves the clearly closed rectangle at v10.23 without a confirmed second example. Other open questions, including the crossing at v15.20, are recorded against their coordinates. [Position-by-position decisions](last-line-review.tsv)

## Reproduce the comparison

In this directory, export the revised transcription and inspect the image coordinates with the existing scan tools. The first command needs only Python. For the image checks, fetch the scans with the local fetch-scans.sh script and pass their directory in place of SCANS.

```sh
python last_line.py > transcription-revised.tsv
python inspect_signs.py SCANS sequence.png r8.26 r8.27 r8.28 r16.19 r16.20 r16.21 v15.1 v15.2 v15.3
python inspect_signs.py SCANS bars.png --context r12.13 r15.17 r16.19 r16.21
python inspect_signs.py SCANS outlines.png --context v15.17 v15.18 v15.19 v10.23 v2.20
```

The export contains 1,107 candidate positions over 38 cipher-bearing lines. Of these, 820 have been assigned to 92 repeated full shapes and 287 have a question mark. Some question marks mark clearly visible singletons. The original observations and confidence are preserved in their own columns so that readers can compare them with each later decision. OpenAI Codex (GPT-6) compared native crops, opposite-face images registered by reflection and two independent model readings of the disputed outline.
