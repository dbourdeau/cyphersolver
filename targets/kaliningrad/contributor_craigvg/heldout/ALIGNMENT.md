# #1402 — does the frozen key transfer when text positions can drift?

**Answer (claim level: candidate): Yes for S4 and S5; yes for S6 conditional on the previously filed missing-row placement.** The poor fixed-position scores mostly reflect displaced text, not a different key. With no edits to the published song or the key, S4 and S5 align end-to-end to consecutive parts of the second verse and the opening of the third. One extra invocation in S4 shifts subsequent positions, and S5 has another one-letter insertion. S6 cannot be read under the arbitrary primary missing-cell convention; using the already filed two-row mask, almost the whole observed stream aligns to the next part of verse 3. The latter is conditional because the mask was originally inferred with knowledge of the song. It does not constitute an independent recovery of the missing rows.

The reference is Anton Zaytsev's identified song (Herbert Keller / André Asriel). This is a retrospective alignment follow-up, not a preregistered or discovery-blind test. The original fixed-position numbers remain valid for their stated model: S4 66/169, S5 17/169, S6 11/143 (94/481 overall; previously filed S6 mask 5/143). What changes is the interpretation.

## Fixed key, unaltered text

- Apply the exact frozen S1–S3 fit permutation, with artifact checksum `c15955852f909ac2a00ade88b0069a475e7590d1cfa78c222a17f8079a396886`. No change to the 169-index array, no mask fitting, no substitution repair or reference-word edits. Same pinned v3.4 transcript and normalization as [the fixed-position test](RESULTS.md): lowercase letters only; accents remain as published, cipher ê becomes e.
- Search each square against all 1,208 normalized letters of the same [published text](https://lieder-aus-der-ddr.de/einheitslied/) including title. Do not restrict to its expected block or enforce verse order. Score Smith–Waterman with affine gaps: exact match +2, mismatch −2, a gap of length k costs 5+(k−1); local ends free. On ties choose the earliest ending query cell then reference cell; traceback prefers diagonal, then insertion, then deletion, and gap extension on a tie. Repetitions can admit other equally plausible gap boundaries.
- S6 has 26 absent cells. Use the original primary convention (missing row-major indexes 143–168) and separately the previously filed mask (indexes 26–51, zero-based). First remove absent positions from the decoded stream rather than fill them. The row masks are fixed, including in the nulls. A second S6 diagnostic retains the missing positions as unknowns; see below.
- The actual decoded streams (with question marks for missing cells, also compacted) and exact three-line aligned strings are in the ignored local readout (`_data/alignment_1402_private.txt`), generated directly from the cipher transcript and reference. They are not committed because they substantially overlap the copyrighted song. The coordinate spans and CIGARs below and in [alignment_scores.json](alignment_scores.json) make every best alignment checkable without copying the text.

## Best local alignments

Identity means exact matches divided by all alignment columns, including indels. Query coverage counts observed letters in the chosen local alignment. Reference positions are one-based and include the title; the source prints each verse as a single paragraph, so v/c/w means verse / punctuation-delimited clause / word within verse, not a claimed historical line break (clauses split at ! . , ; ?). I consumes decoded-only letters; D consumes reference-only letters. Gap runs and lengths are listed separately.

| Square | SW score | Identity | Substitutions | Query span/length (coverage) | Song span; v/c/w | I runs (lengths) | D runs (lengths) |
|---|---:|---:|---:|---|---|---|---|
| S4 | 293 | 157/169 (92.90%) | 5 | 1–169/169 (100.00%) | 508–669; v2/c4/w10–v2/c11/w39 | 1 (7) | 0 |
| S5 | 311 | 163/169 (96.45%) | 5 | 1–169/169 (100.00%) | 670–837; v2/c11/w39–v3/c1/w1 | 1 (1) | 0 |
| S6 (primary mask) | 12 | 6/6 (100.00%) | 0 | 1–6/143 (4.20%) | 25–30; v1/c2/w2–v1/c2/w3 | 0 | 0 |
| S6 (filed mask, conditional) | 140 | 121/164 (73.78%) | 19 | 1–141/143 (98.60%) | 838–1000; v3/c2/w2–v3/c8/w32 | 1 (1) | 9 (3, 2, 1, 6, 3, 3, 2, 2, 1) |

**Order:** S4 ends at reference 669 and S5 begins at 670; S5 ends at 837 and conditional S6 begins at 838. These are three adjacent passages in the published order, despite the independent whole-song search. S6's primary alignment is just six exact letters at the earliest tied occurrence, in verse 1; it covers 4.20% of S6 and gives no support for a continuous reading. The repeated opening also occurs in verse 3.

For exact traceback (= match, X substitution, I/D as defined):
- S4: `2=1X11=1X44=7I20=1X56=1X12=1X12=`.
- S5: `6=1I15=1X31=1X45=1X18=1X40=1X8=`.
- S6 (primary mask): `6=`.
- S6 (filed mask, conditional): `6=3D1X7=1X13=1X2=2D1X3=1D1X13=6D3=1X3=1X3=2X4=3D14=3D5=2X3=1I2X1=2X5=1X1=2D6=2D6=1D14=1X3=1X2=1X4=`.

## Same-score controls

Each of two sets contains 10,000 permutations applied to the entire grid of each square: uniform cell permutations (seed 1402) and independent row and column permutations of the frozen mapping (seed 1403), shared across squares per draw. Preserve observed cipher letters and each original mask. Every trial gets the same whole-song local optimization; no fixed-position null is reused for this statistic. Random-key empirical upper-tail p includes ties and the plus-one correction. A 0/10,000 exceedance has p=1/10,001, not zero.

For a wrong-song comparison use the public-domain German folk song [*Zwei Königskinder*, Erk 1856, variant 1](https://de.wikisource.org/wiki/Zwei_K%C3%B6nigskinder_%28Erk%2C_Variante_1%29), extracted identically to the previous experiment but in full (1,625 normalized letters). Score the frozen decode against the full song, then each of the 1,625 length-matched circular windows of 1,208 letters. Window zero is its first 1,208 letters. The latter maximizes over the same-sized search space and gives an exhaustive conditional fraction of windows reaching the real score. Those windows overlap; this is not a population p-value for all German songs.

Each null cell gives mean score; maximum score; trials at least observed / trials; empirical p. For the wrong text the two other numbers are full-song score and window-zero score.

| Square | Observed | Uniform perm. | Row/column | Wrong song full; window 0 | Wrong song windows |
|---|---:|---|---|---:|---|
| S4 | 293 | 8.36; max 16; 0/10000; 9.999e-05 | 8.33; max 16; 0/10000; 9.999e-05 | 12; 12 | 11.77; max 12; 0/1625; 0 |
| S5 | 311 | 8.46; max 16; 0/10000; 9.999e-05 | 8.50; max 16; 0/10000; 9.999e-05 | 14; 14 | 14.00; max 14; 0/1625; 0 |
| S6 (primary mask) | 12 | 8.51; max 16; 357/10000; 0.0357964 | 8.55; max 18; 388/10000; 0.0388961 | 8; 8 | 8.00; max 8; 0/1625; 0 |
| S6 (filed mask, conditional) | 140 | 8.52; max 18; 0/10000; 9.999e-05 | 8.54; max 18; 0/10000; 9.999e-05 | 12; 12 | 12.00; max 12; 0/1625; 0 |

The two complete held-out squares exceed all random keys by large margins and have near-full literal agreement once indels are allowed. S6 primary is only marginally above the permutation nulls (uncorrected for examining several cases) and the match is too short to establish an intelligible reading. Its best score beats the one wrong song, which is not sufficient evidence of transfer. The conditional S6 alignment exceeds all sampled permutations and wrong-song windows even with its many gaps.

## S6 damage versus differences in the wording

Removing the 26 unknown cells before alignment collapses damage and spelling differences into the same indels. To diagnose the structure, I also ran both pre-existing masks with all missing cells retained as literal question-mark placeholders. An unknown/reference diagonal scores zero, never an exact match; other scoring and control search identical. No letter is imputed and no missing location is optimized. This is a post-hoc diagnostic, not the primary alignment result.

| Mask | SW score | Matches / columns (all columns, incl. unknowns) | Observed coverage | Unknown diagonal columns | Substitutions | I runs (lengths) | D runs (lengths) |
|---|---:|---:|---:|---:|---:|---|---|
| Primary | 12 | 6/6 (100.00%) | 4.20% | 0 | 0 | 0 | 0 |
| Filed (conditional) | 184 | 120/171 (70.18%) | 98.60% | 23 | 16 | 2 (7, 1) | 1 (4) |

| Square | Observed | Uniform perm. | Row/column | Wrong song full; window 0 | Wrong song windows |
|---|---:|---|---|---:|---|
| S6 (primary) | 12 | 8.62; max 18; 410/10000; 0.0410959 | 8.65; max 16; 431/10000; 0.0431957 | 8; 8 | 8.00; max 8; 0/1625; 0 |
| S6 (filed, conditional) | 184 | 8.62; max 16; 0/10000; 9.999e-05 | 8.64; max 16; 0/10000; 9.999e-05 | 12; 12 | 12.00; max 12; 0/1625; 0 |

Conditional S6, slots 1–167/169: 120 literal matches among 141 aligned observed letters (including five observed insertions); 23 unknowns align neutrally and three more occupy insertions. The same song span, 838–1000, is recovered. Traceback (U = neutral unknown diagonal): `6=3U1X7=1X13=1X1=3U1=1X1=3X13=4D2U3=1X3=1X3=2X4=3U14=3U5=7I1U4=1X2=3U4=1X1=1I2U6=2U6=1U14=1X3=1X2=1X4=`.

## Specific displaced passages

- **S4 (verse 2):** The only indel is an extra seven-letter invocation of *Einheit*, between the introductory call and the following phrase (the repeated word has a transcription discrepancy). The traceback places it after normalized reference position 566; because the word repeats, the position within the run is ambiguous. The rest of the square is in order. Five aligned substitutions remain; an imperfect letter inside the insertion is not counted as an aligned substitution. The next block begins seven letters earlier in the published reference than expected by fixed positioning.
- **S5 (end of verse 2 into verse 3):** The start continues mid-word from S4; one extra letter expands *unsrer* to *unserer* (I after reference position 675). No dropped line or reordering; five substitutions remain. The following block begins eight letters earlier than the fixed-position expectation.
- **S6 (filed mask only):** The compact alignment under the filed mask has nine deletions totaling 23 letters and one one-letter insertion, confounded by damage; the mask-aware diagnostic separates these. It skips four reference letters after position 892 (the omitted word *alle*), then adds a seven-slot repeat in the verse-3 *Frieden* invocation after position 940. Only five of those seven inserted slots are observed, with letter discrepancies, so the exact third invocation is inferred rather than wholly legible. The remaining single-slot insertion after reference position 957 is itself unknown; its letter and whether that extra slot is really a textual insertion are not determined. No reorder is needed. With the primary mask the decode does not support these differences.
- These findings reproduce the structure of the earlier edited-reference reconstruction without editing the reference. The gaps explain positional drift; residual substitutions may be copying or transcription errors. They do not uniquely identify which source the bottle writer used.

## Variant search and limits

Our catalogue search identifies printings from 1951 (p. 38 of *Reicht euch die Hände*), 1953 (p. 86 of *Hundert Lieder*), 1955 (p. 24 of *Neues Volksliederbuch für gemischten Chor*), and later songbooks. The available scans/catalogues are contents or selected pages not including the relevant lyrics; no independent inspected edition verifies the extra calls, longer possessive, or omitted word. These are differences from the specific web version, not established historical variants. No outside request was submitted.

**Conclusion:** The fixed-position comparison understated transfer. S4 and S5 give strong direct evidence that the same frozen key reads the published song at shifted positions. S6 supports the same route only under the historically informed damage mask, not independently under the preregistered arbitrary convention. Neither this analysis nor its nulls selects the key prospectively, recovers S6's missing cell positions blind, proves a historical edition, or proves the physical key-sheet/error mechanism. An independent early text and independently supported damage layout would be the next decisive check. If that evidence contradicted the mask or the proposed wording, reject that part of the historical reconstruction; the two complete-square alignments would remain evidence of the shared mapping.

## Reproduction

See README.md.
