# Chomentowski to Teodor Wessel · Biała, early April 1771

**Status: in progress · decoded, not read.** The Piasecki grille projects both pages of catalogue 4680 and yields excerpts. The original scan 19 test missed its six-word continuous-reading criterion. Later image checks lengthened excerpts on both pages. The local audit gave grade N (excerpts only). The 800 groups are physical grid positions. Word boundaries remain unsettled across much of the text, so there is no measured word share.

[Literal decryption](decryption_4680.txt) · [Polish excerpts](reading.md) · [English excerpts](translation.md) · [Coordinates and source groups](readings.tsv)

The [four further Wessel letters](../piasecki1771/NOTES.md#wessel) include [5 February, #4679](../piasecki1771/reading_4679.md) and [27 March, #4681](../piasecki1771/reading_4681.md). They use the later Stage 24 grille. To replay #4680 here, use the [earlier tree](https://github.com/dbourdeau/cyphersolver/tree/1d0ed0dfa31aa314d57d61db0b7a77d195520db2) matching the frozen inputs below.

## Sources and prior work

Archiwum Państwowe w Łodzi, Archiwum rodziny Bartoszewiczów, *Teki Wessla*, 39/592/0/1.4/144, scans 18–19, pencilled pp. 17–18. The heading places the dispatch at Biała in April 1771. The day is probably 2. Scan 19 has a further twenty rows of letter groups and ends with a short clear valediction. The visual pass checked its pencil page number, corner marks, grid and closing. The separate 5 February letter is /144 scans 11–12. The Preszów comparison is /162 scans 2–4, dated 27 March. Antoni Morzkowski and Wessel are the probable parties to that letter. [Archive unit](https://www.szukajwarchiwach.gov.pl/en/jednostka/-/jednostka/6537291) · [Scan 18](https://photos.szukajwarchiwach.gov.pl/b3cabe485197264b6203c7eec54e4be0dd92266f3f6a928c77ec54a1b76ea666_max) · [Scan 19](https://photos.szukajwarchiwach.gov.pl/b6b74a85c67f05dea9e9bcfb195bafa2d61cd14f8f80a75ce972dadbd0cda5a1_max) · [Preszów unit](https://www.szukajwarchiwach.gov.pl/en/jednostka/-/jednostka/6537311)

Daniel Bourdeau with AI agents catalogued the separate witnesses and identified the positional layout on 7 December. The earlier local inventory transcribed the first six rows of each opening and tried fourteen routes without a usable reading. Kazimierz Pułaski printed Chomentowski extracts dated **8 February** and **17 April** 1771. The 7/8 February packet remains outside this dossier. The checked editions and repository material did not disclose a reading of the exact Biała dispatch. [December survey](https://github.com/dbourdeau/cyphersolver/tree/38aa14a56e518a0501160fff90044ae2aa6cbfe7/research/sweep_2026-12-07_500_wessel) · [Pułaski, pp. 291, 296–297](https://bc.radom.pl/Content/44376/PU-352.pdf#page=297)

Credit **impossiblebearclaw** for the four-position, 20×20 Piasecki stencil, published for 4980 and 4938 in #1842 and clarified in #2021. The signed Piasecki v1 test used an earlier three-pass key, with score −3.03159, best control −3.10726 and verdict **NOT VALIDATED** under its frozen margin. The later published C4 stencil is the key applied here. Brice Dudout’s #1643 and subsequent integration concern catalogue 4981, a pigpen substitution in /142. The Lasocki work in #1934 concerns a separate numerical system. [Piasecki #1842](https://github.com/dbourdeau/cyphersolver/pull/1842) · [Stage 22 #2021](https://github.com/dbourdeau/cyphersolver/pull/2021) · [Piasecki verification](https://github.com/dbourdeau/cyphersolver/tree/main/targets/piasecki1771/verification) · [Dudout #1643](https://github.com/dbourdeau/cyphersolver/pull/1643) · [Lasocki #1934](https://github.com/dbourdeau/cyphersolver/pull/1934)

## Transfer

Six training rows of 4679 chose the published orientation, unmirrored, and merged the first row’s ink groups 3 and 4. The order across the four passes is **3, 0, 2, 1**. The six opening rows of scan 18 were tested after freezing the orientation. Later tranches used that same orientation and pass order. The single-reader scan 19 first transcription was locally hashed before opening its replay. All 400 cells were projected with the same stencil, no alignment search. Separately, 4681 chose an alignment among 22 possibilities with the same orientation. No common correspondent or full reading of 4681 is established.

| Sample | Cells | Polish log score | Highest row shuffle | Highest alternative stencil |
| --- | ---: | ---: | ---: | ---: |
| Planted positive | 120 | −10.16929 | −11.35345 | −11.02939 |
| 4679 /144 scan 11 rows 1–6, calibration | 121 → 120 | −11.45143 | −11.65741 | −11.61630 |
| 4680 /144 scan 18 rows 1–6 | 120 | −10.99443 | −11.47395 | −11.47689 |
| 4680 scan 18 rows 7–14 | 160 | −11.04713 | −11.31574 | −11.27926 |
| 4680 scan 18 rows 15–20 | 120 | −10.71500 | −11.19032 | −10.96866 |
| 4679 scan 11 rows 7–13 | 140 | −11.39292 | −11.76903 | −11.71341 |
| 4681 /162 scan 2 rows 1–6, comparator | 121 → 120 | −10.82966 | −10.90317 | −10.98844 |
| 4680 scan 18, independent transcription, full page | 400 | −11.06151 | −11.61237 | −11.48340 |
| 4680 scan 19 rows 1–20 | 400 | −11.03125 | −11.57750 | −11.40445 |

Each row beat all 999 within-row shuffles and 199 alternate physical stencils. Higher scores favor Polish in the Deboli four-letter model. The controls for the six February training rows repeat the orientation and alignment searches. The February continuation uses the fixed choice. The Preszów controls repeat that witness’s alignment search, and the smaller margin makes it a weaker comparison. The literal decryption preserves four 100-group passes for each page in the published order. It omits the clear closing, which is outside the grille, and retains the primary transcriptions even where later image checks favor a different reading. The clear valediction was excluded from all measurements. [Frozen inputs and plans](verification/local-freezes/) · [All score and projection outputs](verification/results/)

The independent scan 18 reader froze 400 groups and marked 65 uncertain. The first replay used the published three-pass Piasecki v1 model and did not yield a running reading. The subsequent C4 comparison followed consultation of the earlier Biała report. All C4 pass assignments agreed. The 400 cell readings break down into 278 literal agreements after stripping uncertainty flags, 18 case/accent/mark differences and 104 residual differences. Twelve of thirteen cells in the six-word Sunday-night clause agreed on the first pass. Reinspection confirmed `wn` at r16c11 and supports the preceding `lecz` at r15c10, where the first reader had `łez`. The earlier replay and the independent grid are preserved in their original form. [First replay](verification/cold/cold_reading.txt) · [Cell collation](verification/cold/cell_comparison.tsv) · [Image adjudications](verification/cold/image_review.tsv) · [Independent C4 scores](verification/cold/cold_c4_scores.tsv)

Andrew Beling, with AI agents, transcribed both pages and applied the published stencil to this dispatch. Sol at high effort independently transcribed each page on 12 December. The second scan 19 reader worked from the image before seeing the earlier reading and then applied the same stencil. Recipient decipherment or a clear copy of the dispatch has yet to be identified. The archive facsimiles are linked above.

## Additional comparisons

In scan 18 pass 2, positions 61–65 yield `mie lis my za stac` and `mie liś my za stac` in the two readings. They immediately precede the Sunday-night clause. Pass 1 positions 48–54 agree exactly on `mu wy per swa do wa li`. These are editorial joins after the original test. [Both readings by cell](verification/cold/cell_comparison.tsv)

For scan 19 the [independent grid](verification/cold19/BLIND.tsv) was hashed locally before comparison. Of 400 groups, 267 agree literally, 24 more after case folding, three after accent folding, and ten more as previously recorded alternatives. The remaining 96 differ. The independent projection scored −11.07934 against maxima of −11.60078 for 999 row shuffles and −11.50304 for 199 alternative stencils. The score supports the alignment. The first scan 19 replay did **not** establish the planned six-word continuous passage. The later comparisons below do not change that result. [Collation](verification/cold19/COLLATION.tsv) · [Scores](verification/cold19/s19-score.json)

- Pass 0, r2c7. The second reader initially saw `mo`. Comparison with `pro` at r3c7 supports the first reading `pro`. The other seven groups of `odprowadzi nazad woysko` agree after folding case.
- Pass 2, r8c16/18/20 and r9c5/7. The two readings have `pod kra kaw idz ie` and `pod kra kow idz ie`. The second reader favors the closed vowel in `kow` after inspection. At r17c7/10/13/19 both give `do ska ui ny`. Modern Polish reads *do Skawiny*.
- Pass 2, r18c11/14/17/20, r19c1/3/5/7/10/13/16/19 and r20c4. Twelve of thirteen groups agree apart from case. They give `gd y się mo sk ale co […] li do kra ko wa`. The group at r19c7 was read as `sze` and `pre|pne`. A possible *cofnęli* (“withdrew”) would require a further reading of the initial stroke. We leave the verb open.
- Keep the pass 1 phrases provisional. In particular, the letters in `rę`, `zu` and `pet` remain doubtful. The second reader independently confirmed the closing below the grid.

The evidence records use local hashes without an external timestamp. Original path lists in the freeze records refer to the research workspace. The package manifest covers the files supplied here.

## Later image checks

Targeted examinations used the same grille positions after comparison of the transcriptions. On scan 18, pass 0, `wz` at r11c17 and `cp` at r15c8 support the join from `to z pszyczyny` through `pod`. The place ending is open. Separately, the two scan 19 transcriptions agree on `Ła nd sk or ony` in pass 3, supporting Lanckorona there. In scan 19 pass 1, the enlargement supports `my` and `trze`, the latter before an already deposited `ba`. The connected clause still has doubtful internal letters. In scan 19 pass 2, the faint leading `s` at r17c5 supports `szli`, giving `poszli do Skauiny`. An exploratory restoration about help from the nation is retained in the comparison log as a language hypothesis. [Image observations by cell](verification/extended-image-readings.tsv) · [Earlier and later projections by excerpt](verification/extended-phrase-replay.txt)

## Transcription doubts

The two full collation files retain disagreements across both grids. These examples are the disputed glyphs that bear on the printed excerpts. The later look at the images followed the first replay.

- Scan 18 r11c17 and r15c8 - read: `wz`, `cp`; checked: image, decode, transcription; the first matches the independent deposition, and the enlarged second group has an open c and descending p against both depositions’ `ep`.
- Scan 18 r15c10, r16c11 and r18c14 - read: `lecz`, `wn`, `si[…]`; checked: image, decode, transcription; the first two hold on reinspection and the last ending stays doubtful.
- Scan 18 r15c13,16,18,20 - read: `[Łan…]`; checked: image, decode, transcription; the middle groups differ and scan 19 supplies a separate place-name occurrence.
- Scan 18 r17c8, r17c16, r19c8 and r20c7 - read: `trzy`, `mał`, `[mę]`, `[cę]`; checked: image, decode, transcription; the first two forms are supported, and the endings are weaker.
- Scan 19 r2c7, r5c20 and r8c20 - read: `pro`, `[bą]`, `k[o]w`; checked: image, decode, transcription; the image supports `pro` over `mo`, the second deposition has `bg`, and `kow` remains qualified beside `kaw`.
- Scan 19 r11c8, r11c13, r13c4, r13c14 and r14c3 - read: `[Ł]a`, `my`, `zyp|zys`, `u[ł]o`, `trze`; checked: image, decode, transcription; the image supports `my` and `trze`, the crossbars remain uncertain, and the `[t]` before `ko` is contextual.
- Scan 19 r16c15 and r17c12 - read: `[otr…wa]`; checked: image, decode, transcription; the second reading gives `str|ctr` and `wac`, leaving the whole word provisional.
- Scan 19 r17c5, r18c9 and r19c7 - read: `szli`, open, open; checked: image, decode, transcription; the first is confirmed by the faint initial s, and the groups around `zt am byd` and the one inside `co[…]li` stay open.
- Scan 19 r18c15 and r19c9,12 - read: `[rę]`, `[zu]`, `pet|peł`; checked: image, decode, transcription; the first two groups are weak and the second reader favors `pet`. The printed `[peł]` is a contextual proposal.

## Remaining gaps

- Continuous text of scan 18 · blocker: workable. Unresolved cell forms, word boundaries and joins between passes.
- Continuous text of scan 19 · blocker: workable. Unresolved cell forms, verb and place-name context, and joins between passes.

## Escalation

- [x] siblings. Compared the 5 February Chomentowski letter, the Preszów letter and the published Piasecki cases. The distinct 7/8 February packet remains outside this dossier.
- [x] clear-pages. Inspected the closing on scan 19. It is a separate valediction. No clear copy of this dispatch was located in the material consulted.
- [x] known-keys. Tested the published four-pass stencil and retained the earlier three-pass failure and fourteen-route inventory.
- [x] print. Checked the earlier survey’s references to Pułaski. His reported extracts are dated 8 February and 17 April.
- [ ] key-rebuild. Physical mask reuse is supported. A continuous sequencing of the passes remains open.
- [ ] retry. Targeted rereading recovered the listed excerpts. Doubtful word boundaries and unadjudicated cells remain across both grids.

## Replay

Run `python3 -IB replay.py /path/to/read-only-db-tree` from this folder. It checks the original local freeze inputs, reproduces the chosen orientation and the deposited score, null and projection files, and checks every group in the literal decryption against its physical cell. Temporary files are discarded. The database tree supplies the published Piasecki mask and the Deboli language corpus. The exact masks and transcripts used for each comparison are identified by the preserved hashes.
