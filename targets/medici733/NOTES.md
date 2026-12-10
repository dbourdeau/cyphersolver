# Medici 733: Giulio de' Medici's cipher letter, Florence, 14 May 1522 (MAP filza 137, doc. 733, c. 741; catalogue 2395)

Status: in progress (maintainer review of PR #1688, 10 Dec 2026). Transcription and statistical tests by minimumnz with
OpenAI Codex (issue #1664, PR #1688); no reading, no key. Catalogue 2395 stays open (claimed by minimumnz, issue #1664).

The [working transcription and scan guide](WORKLOG.md) records the extent of the text, the repeated passages and the checks against the opposite surface. The cipher remains open.

## Transcription doubts

- The full [sign ledger](signs.tsv) identifies positions using face, cipher-bearing line, sequence number and native scan coordinates. Every M or L row carries its own description of a tentative shape or boundary. P labels preserve pale marks at the left edge of verso lines 1–8. The independent observer's additional pale or uncertain centers on lines 9–15 appear in [the second pass](verso-center-check.tsv).
- v2.15, x671. The apparent ring belongs to the recto. Checked both scans after reflection and local alignment. Its ledger row is flagged as opposite-side ink.
- v2.18–19, x785 and x833. A rounded lower outline, a C shape and two dots show through from the recto. Checked both scans and the repeat at the end of recto line 6. The amended descriptions retain the foreground strokes.
- r6, immediately after x1178. The low isolated dot's association with the last sign remains uncertain.
- r11, near x264. The dots beside the squared loop match darker dots on the verso. The terminal sign at x284 carries an overbar.
- v11 around x618, v14 around x640 and v15 around x670–918. Two independent passes give different boundaries in these regions. Both sets of centers are retained. No key or plaintext is available to adjudicate them.

- r15–23. [A second independent segmentation](recto-center-check.tsv) gives 280 positions against 266 in the accompanying detailed reading. Differences include the broad sign around r20 x727 and the exposed sliver near the paper edge on r22 x1148. The last candidate on r17 x1224 has weak ink and limited reverse-side coverage.
- r7.28. The C-shaped base is open to the right. Its two lower dots persist when compared with the opposite face. It recurs at r11.25.
- r1.14 and v5.6. The first lower dot of the corner at r1 x939 is faint. Two high dots near v5 x320 sit closer to the previous line's bracket. These affect the degree of confidence in the first part of the eight-base comparison.
- v5.8 and v6.17. The apparent overbar on the former and low dots on the latter align with darker marks on the reverse. The common foreground base is a crossed lower corner.
- r19.31. The fourth sign of the group is faded where it approaches the paper edge. Its match with v3.18 is probable.

- v8.8–9 and v8.11. Two other copies of the passage confirm the corner and foot belong to a single sign. Both the apparent cup at x470 and both upper ticks belong to the recto. The adjacent v8.12 curl remains a separate foreground sign.
- r9.28, r19.11 and v8.17. Overbars are visible on all three. Reverse-side writing still obscures the base on r19.11. The extra ticks on r19.12 are genuine although the accompanying body is poorly resolved. [Three-way alignment](three-way.tsv)
- The [independent shape check](shape-check.tsv) retains probable and held-out entries alongside the strong matches for rings, threes and zigzags. Only repeated shapes with accepted assignments enter the sign concordance. R7.12, for example, remains unassigned.

The [base-and-mark trial](mark_trial/README.md) records two distinct bases with a full series of five detached marks. A frequency test recovered the known five-vowel permutation on Pandolfini 307. The Medici faces did not yield a consistent permutation.

The [extended transcription and five-base comparison](BASE-PASSAGES.md) identify 800 foreground positions and correct four earlier classifications. Recto lines 15 and 23 have five consecutive bases in common with three changes of mark.

The [line-by-line reading of the surrounding Italian](CLEAR-PASSAGES.md) identifies a request by the cardinal of Sion for a 1,000-ducat loan and an offer of goods to pledge. The text abbreviates the proposed intermediary as “don Gio.” Contemporary correspondence suggests Juan Manuel.

The [folio checks](FOLIO-CHECK.md) identify 815 foreground positions. They document the exception to the usual corner before a loop with two ticks below, two copies of a square with a curl, and the upper mark that disqualifies v8.25 from the underline-only bracket family.

The [doublet and null comparison](DOUBLETS.md) corrects the two joins on r12, giving 815 classified positions out of 1,108. The sign stream has no immediate repeats in the 613 fully classified adjacent pairs within a line. Two four-sign passages return to the same form after three steps.


## Maintainer review (10 Dec 2026, round 33, PR #1688 / issue #1664)

- Cherry-picked minimumnz's ten commits. What is claimed: a 38-line position-level transcription of 741r (23 cipher lines)
  and 741v (15), 815 of 1,108 positions classified in 92 shape families, 293 open; a seven-sign repeat across the faces;
  a fixed-letter Italian trial and a base-and-mark trial, both with controls, neither giving plaintext; the clear Italian
  around the last block (the cardinal of Sion's request for 1,000 ducats). No reading is claimed, and none is adopted.
- Not checked in review: the scans (archiviodistatofirenze.cultura.gov.it) and the sign classifications; the scripts were
  not rerun (several read the scans). `source-images.sha256` names four scans that are not in git; the hash check reports
  no new mismatch.
- The dating evidence (14 May 1522) is Andrew Beling's, reviewed in #1577.

## Remaining gaps

- the whole cipher of 741r-v (1,108 positions, 293 unclassified) - blocker: not-attempted; no key and no reading yet; the transcription is the first step
- the Galeotto letters of 15 May 1522 with contemporary decipherments (Otto di Pratica, Responsive, filza 25, items 45-46) - blocker: not-attempted; their keys have not been tried on doc. 733

## Escalation

- [x] siblings: doc. 734 (Galeotto, known key) used as a control; the 741 bis leaves (clear continuation and dateline) read
- [x] clear-pages: the clear Italian around the last block transcribed (CLEAR-PASSAGES.md)
- [ ] known-keys: the Galeotto keys of 15 May 1522 (filza 25) and other Medici keys of 1521-22 not yet tried
- [ ] print: not searched beyond the inventory and Beling's dating
- [ ] key-rebuild: open
- [ ] retry: open
