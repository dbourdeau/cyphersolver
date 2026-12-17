# Medici 733: Giulio de' Medici's cipher letter, Florence, 14 May 1522 (MAP filza 137, doc. 733, c. 741; catalogue 2395)

Status: in progress (maintainer review of PR #1688, 10 Dec 2026). Transcription and statistical tests by minimumnz with
OpenAI Codex (issue #1664, PR #1688); no reading, no key. The last-line comparison is recorded under claim #1795 (PR #1796). Catalogue 2395 stays open (claims #1664 and #1795; the second released on 11 Dec 2026).

The [working transcription and scan guide](WORKLOG.md) records the extent of the text, the repeated passages and the checks against the opposite surface. The cipher remains open.

## Transcription doubts

- The [last verso line](LAST-LINE.md) begins with three signs also found on recto lines 8 and 16. The [review table](last-line-review.tsv) records the omitted reverse ink at v15.17, the unresolved left edge at v15.19, and the other disputed positions. Run `python last_line.py` for the revised coordinate transcription.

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

- the whole cipher of 741r-v (1,104 positions, 241 unclassified; PR #1796, PR #1809) - blocker: not-attempted; no key and no reading yet; the transcription is the first step
- the Galeotto letters of 15 May 1522 with contemporary decipherments (Otto di Pratica, Responsive, filza 25, items 45-46; PR #1755 pairs them with decipherments on cc. 102 and 94, and items 43 and 31 with cc. 66 and 103) - blocker: not-attempted; their keys have not been tried on doc. 733
- the two Florentine key sheets dated 1522 in Gabbrielli's volume II of cipher alphabets (ASFi, DECODE R5899 = ASFi_SIVol2_15 and R5900 = ASFi_SIVol2_16; name and date checked on the live record pages at review, 10 Dec 2026) - blocker: not-attempted; the public previews are too small to read and the full images need a DECODE login, which can still be asked for, so this is not an outside blocker yet
- open items of PR #1827 (minimumnz, branch `contribute/medici733-schiner-may`, closed unmerged under the four-day rule on 16 Dec 2026; its work is not in main; reopen at any time) - blocker: not-attempted; nothing of it was taken in:
  1. merge `origin/main` into that branch and resolve LAST-LINE.md, LETTER-TESTS.md, NOTES.md, WORKLOG.md and last-line-review.tsv (after a plain merge `last_line.py` stops with "Previous family at r8.24 is v12.9, expected ?", so no script runs);
  2. keep one record per sign where the branch and #1809 (merged) disagree: **r8.24** (omitted on main as part of the r8.25 horizontal; the crossed bar v12.9 on the branch, which the author later withdrew in favour of a join at r8.24-25), **r14.10** and **r14.11** (classified on main; the branch keeps a single cup at r14.10 and leaves r14.11 open because the dots coincide with reverse ink), **r14.18** (open on main; the right terminal on the branch), and **r11.17**, **r12.5**, **v3.25** (assigned in both files; the branch keeps one assignment each). The two exports (main: 854 of 1,105 positions in 95 families, 251 open; branch: 886 of 1,104 in 98 families, 218 open, after its own merge) are not comparable until this is done and have not been checked here;
  3. rerun the scripts and the counts on the merged files (`last_line.py`, `gap_repeat_control.py`, `repeat_control.py`, `cycle_test.py --coordinate-export --triples`; the branch states gap-test alignments 26, 13, 4 for 733 and 3, 0, 0 for 734, a review of an earlier head found 22, 11, 4; not reproduced here);
  4. add solution steps to this folder's profile.json for the work that is taken in (none added: nothing was taken in).
  The branch also carries a documentary note on Cardinal Schiner's loan of 1,000 ducats (Büchi vol. II nos. 832-833, pp. 489-490), a spacing test and two trials of rising curls and dotted terminals; none is checked or adopted here.

## Escalation

- [x] siblings: doc. 734 (Galeotto, known key) used as a control; the 741 bis leaves (clear continuation and dateline) read
- [x] clear-pages: the clear Italian around the last block transcribed (CLEAR-PASSAGES.md)
- [ ] known-keys: the Galeotto keys of 15 May 1522 (filza 25) and other Medici keys of 1521-22 not yet tried
- [ ] print: not searched beyond the inventory and Beling's dating
- [ ] key-rebuild: open
- [ ] retry: open

## Finding contemporary cipher and cleartext pairs

The letter is dated Florence, 14 May 1522. Galeotto is named on the neighboring document 734. The recipient of 733 remains unidentified. The following dispatches from Galeotto in Rome provide comparison material. The 2025 inventory pairs the ciphertext with the contemporary decipherment for each dispatch, sometimes several folios away. [Dating and adjacent document](CLEAR-PASSAGES.md) · [Otto di Pratica, Responsive, filza 25, printed pp. 398–399](https://dgagaeta.cultura.gov.it/public/uploads/documents/Strumenti/69206049580e4.pdf#page=456)

| Item | From Rome | Cipher folios | Decipherment folio | Inventory note |
|---|---|---|---|---|
| 43 | 13 May 1522 | 96–97 | 66 | p. 399, n. 16 |
| 45 | 15 May 1522 | 100–101, partly in cipher | 102 | p. 399, n. 18 |
| 46 | 15 May 1522 | 106–107 | 94 | p. 399, n. 19 |
| 31 | 16 May 1522 | 68–69 | 103 | p. 398, n. 11 |

In particular, folios 102 and 103 give decipherments for two different *days*. For the two dispatches singled out in the maintainer review, the folios to obtain are 94, 100–102 and 106–107. These identifications are from the inventory. Images of those leaves and a key shared with 733 remain to be established. [Inventory entries and notes 18–19](https://dgagaeta.cultura.gov.it/public/uploads/documents/Strumenti/69206049580e4.pdf#page=457)

Vincent Ilardi identifies the second volume of Pietro Domenico Gabbrielli's cipher alphabets at the Archivio di Stato di Firenze as covering the Otto di Pratica correspondence from 1482 to 1530. Yale's public scans of reel 58 cover part of volume I, for the Dieci di Balia. Volume II can be searched through the public DECODE2LOD metadata. [Ilardi, p. 374, n. 1](https://dgagaeta.cultura.gov.it/public/uploads/documents/Rassegna/665d5211994db.pdf#page=46) · [Yale Dataverse, reel 58](https://doi.org/10.60600/YU/XKVOWE)

Of the 111 records named `ASFi_SIVol2_` followed by a number in Palma and Megyesi's public export, two have a start year of 1522. Each describes a one-page Italian key. The neighboring entries, nos. 14 and 17, begin in 1518 and 1523. Earlier keys could have continued in use. The two live record pages give no correspondent. Their public 200 × 266 pixel previews show the alphabet and three columns of entries below. The headings and individual signs are too small to transcribe securely. DECODE's image viewer requires sign-in. The connection to Galeotto and the use of either alphabet on 733 are both open. [No. 15, DECODE R5899](https://de-crypt.org/decrypt-web/RecordsView/5899) · [No. 16, DECODE R5900](https://de-crypt.org/decrypt-web/RecordsView/5900) · [Public metadata, pinned version](https://github.com/Glottocrisio/Decode2LOD/blob/1ab5dac5da1fbb65b3b851b31e21f2257f715c6d/populated_decryptontology.ttl)

The catalogue links can be checked against a known case. Entry 23 in the same series, R5907, is the key Andrew Aymeloglu identified for Domenico Canigiani in issue #1103. The state inventory independently cites Canigiani's key as *Cifrari, 2, n. 23 (c. 51rv)*. This supports the volume and entry numbering. Canigiani's identification applies to entry 23 alone. [Cyphersolver's Canigiani brief](https://cyphersolver.com/solve/3798.html) · [Inventory, filza 37, n. 47](https://dgagaeta.cultura.gov.it/public/uploads/documents/Strumenti/6920605475308.pdf#page=116)

A possible alphabet has two checks here. First reconstruct its values from one paired dispatch, then use the other dispatch and its filed decipherment to check each proposed value where the signs recur. Only matching distinctive forms and a coherent new reading on 741r or 741v would support transferring it to Giulio's letter. The [twelve-sign alignment](BASE-PASSAGES.md#a-twelve-sign-passage-across-the-first-line-break) gives an additional test for a proposed key on 733 itself.

## Sign boundaries and a recurring sequence (11 December 2026)

Comparing the two faces resolves two double-counted positions. A separate comparison at r11.4–7 and v2.20–23 finds four matching base shapes with a change in the upper mark of the third sign. The updated export assigns 834 positions to repeated shapes. The letter remains unread. [Positions, image comparisons and replay](LAST-LINE.md#two-sign-boundaries-and-a-four-sign-comparison)

## Checking both ends of repeated passages (11 December 2026)

Two repeats stop at visibly different signs. After the seven-sign match on recto line 6 and verso line 2, the recto continues with a looped upright and the verso with a barred arch. Before a five-sign match on recto line 10 and verso line 5, only the verso bowl has a descending stroke. Checking both faces added 20 sign assignments. The fixed-letter trial can now score 304 held-out verso positions and still yields no coherent passage. [Manuscript comparisons and coordinates](LAST-LINE.md#where-two-repeated-passages-end-11-december-2026) · [Solver and controls](LETTER-TESTS.md#rerun-with-the-folio-741-coordinate-transcription-11-december-2026)
