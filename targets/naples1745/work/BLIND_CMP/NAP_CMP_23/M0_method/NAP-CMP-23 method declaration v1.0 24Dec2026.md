# NAP-CMP-23 method declaration v1.0, 24 Dec 2026 (written and stamped BEFORE any comparison or decode is run)

Project P-CIPHER. Target: Naples letters, BL Add MS 20620, DECODE R8108 to R8145.
Task: compare the blind second transcriptions with our frozen first transcriptions; decode the blind transcription once with the frozen keys; controls.

## 1. Inputs (read only), with SHA-256

1. out/BLIND_N2/blind_figures_v1.0.txt (R8108 to R8125, 18 records): 97eca7d1766a1394ec6d70b1b2e88f267c67b142124d12b0ce44c103e873204e. Matches its own stamp manifest (4 of 4 RFC 3161 verified at its stamp).
2. out/BLIND_N3/blind_figures_v1.0.txt (R8126 to R8145 less R8130, R8137, R8140; 17 records): c511906eadfaba6023213a292f7ca8d87773ca673ca2826915e5614dec7b9a60. Matches its own stamp manifest.
3. pkg/naples1745, stamp manifest ea3a6732aaab03a1ec98546bcd732870f2b9eb98d7f63dd5dae511ff42536ede (817 files). Checked before use: `sha256sum -c` on all 817 files passes (no file changed since the stamp); the four RFC 3161 tokens verify; the three key JSON hashes equal the hash commitment in KEY_WITHHELD.md s.2 (A v1.0 a7ba600e..., A v1.1 24779a62..., B/C v1.0 552b06a6...).
4. BLIND_N1 (R8090 to R8107) is still running and is left out. R8130, R8137, R8140 were compared in S2_BLINDCMP and are not in BLIND_N3.

## 2. Our side ("ours") per record: the frozen FIRST transcription

1. Figures for the alignment: the glyph-level raw files in the stage that made the figure of record (`work/<stage>/T*/raw/<rec>.txt`): R8108 to R8111 S2_03b; R8113 to R8118, R8120, R8122 to R8124 S2_03c T1; R8128 S2_03c T2; R8119, R8125, R8127, R8129, R8131, R8135 S2_02; R8132 to R8134, R8136, R8138, R8139 S2_03a; R8112, R8121, R8126, R8141 S2_BC T1. R8142 to R8145 have no raw file: their figures are rebuilt from the frozen S2_01 training transcription by the inverse of the notation ("/" = 2, "." = 6, ":" = 8, "d!" = d, a two-digit group = its digits, a bare "?" = two unreadable figures).
2. The S2_04 re-read of R8111 (T2_reread_v1.1) is NOT used: it is not the first transcription.
3. Our "?" after a digit = doubtful, kept as the digit. Our "x" = unreadable figure. Clear text in braces and notes are dropped.

## 3. Blind side

1. N2: figure lines are "<n>: ..." inside "=== R... ===" and "-- page P.. --"; H and D lines and {braces} are dropped. N3: figure lines are "Lnn ..." inside "=== R... ===" and "--- P.. ---"; {braces}, (round-bracket notes), NOTES lines, TOTAL lines and the high-zoom list at the end are dropped (the body lines are the frozen reading).
2. Symbols: a digit; d[?] = doubtful digit (kept as d, flagged); x[?] = unreadable; [a|b] = either/or (one figure with two options); in N3 R8138 and R8139 the letter a = the hand's open a-shaped sign. Punctuation , . ' - and spaces are not figures.
3. Parser check: the figure count of every line must equal the reader's own <n=..> or [n=..]; any mismatch is reported, not fixed.

## 4. Alignment (step 1)

1. Unit of alignment: a page where both sides mark pages and the page names match (our pages are taken from the IMG name in each header, e.g. _P2; pages are put in file-name order on both sides). Where our file marks no page split (one header naming several images), the whole record is aligned as one stream in each side's own order.
2. Global alignment (Needleman-Wunsch, edit distance) of the figure streams; line breaks are ignored, so line splits cannot cause a miscount. Costs: match 0; [a|b] with our figure among the options 0; x on either side against a figure 0.5; blind a against our 2 0.5; any other substitution 1; gap 1.
3. Column classes: AGREE (same figure); AGREE_AB (blind [a|b], one option matches ours; counted as agreement AND reported separately); DIFFER (substitution, including an [a|b] where neither option matches); ONLY_OURS, ONLY_BLIND (gap on the other side); UNREAD (x on one or both sides; not agreement, not disagreement); A_SIGN (blind a against our 2: not counted as agreement, reported separately).
4. Per record: columns compared (all aligned columns), AGREE, AGREE_AB, DIFFER, ONLY_OURS, ONLY_BLIND, UNREAD, A_SIGN; agreement % = (AGREE + AGREE_AB) / columns compared. Every record is given, then the total; the total is never the headline. A per-line table (by the blind reader's page and line) is also written.
5. Doubled run: a run of 3 or more consecutive ONLY_<side> columns whose figures repeat the figures just before or just after it on that side is labelled "doubled run".

## 5. Disagreements (step 2)

1. TSV, one row per DIFFER, ONLY_OURS or ONLY_BLIND column: record, blind page, blind line, blind position in line (1-based figure index), our page, our line, our position in line, ours, blind, class, blind doubt flag, our doubt flag, verdict, basis.
2. Verdict, in this order (no image is opened):
   1. Inside a doubled run: the side with the extra run slipped ("blind slip" or "our slip"; basis: doubled run).
   2. Otherwise, by decode with the frozen key of the figure of record: the word holding the figure on each side is called "reads" when every group is in the key and the decoded word (lower case, u/v and j/i folded, "?" removed) is in the Italian vocabulary used by vocab_help.py (it-nunziature + it-renaissance corpora). If one side's word reads and the other's does not: the other side slipped (basis: "decode, probable"). For the training letters (R8112, R8142 to R8145) this test is biased towards ours (the key was built on our reading) and the basis says so.
   3. Otherwise "can't tell".
3. No decoded word is written to the TSV, only the verdict.

## 6. Decode of the blind transcription (step 3), ONCE

1. Key and decoder per record = those of the figure of record in ledger_per_letter_v1.0.tsv: A v1.0 with the stage's own decode_v1.0.py (S2_02, S2_03a, S2_03b; S2_01 for R8142 to R8145, training); A v1.1 with S2_03c/D1_decode_v1.1/decode_v1.1.py (R8113 to R8124 except R8119, R8121, R8125; and R8128); B/C v1.0 with S2_BC/D2_decode common2.parse (R8112 training, R8121, R8126, R8141).
2. The blind figures are written in our raw notation (digit; "?" after a doubtful digit; x = unreadable; [a|b] = the FIRST option, flagged doubtful; a = 2) and tokenised by the frozen tok.py (system A) or common2.parse (system B/C), then decoded once. No emendation, no second pass.
3. Read figures, mechanical, computed the same way on ours and on the blind decode: (a) in-key % = groups in the frozen key / groups; (b) vocab-word % = groups in words that are wholly in key and in the vocabulary / groups. Next to them, our first-pass figure of record from the ledger (per-unit S, hand-judged). The hand-judged S/E/N cannot be re-run on new text without new judgments, which are not made here. A check: the groups count of ours from my code must equal the ledger's units for each held-out record; any mismatch is reported.
4. Controls on the blind decode, per record: metric = mean log-probability per character of the decoded words under lang model it-cinquecento (as in every stage); 5,000 class-preserving key shuffles (values permuted among 2-digit groups and among 4-digit groups separately) at seed 20261112 and at seed 7; rank of the true key reported. Also the same metric on our decode for comparison.
5. The blind decode text stays in out/NAP_CMP_23/PRIVATE_KEY/; no key value and no decoded text goes into the RESULT or any other file outside it.

## 7. Flags (step 4)

Every record with agreement under 90.0% is flagged for a person's look, with its count of disagreements and the lines that hold most of them.

## 8. Rules

python3 -I; nothing sent; scratch under $TMPDIR deleted; each step folder stamped with stamps/stamp.sh (need 2 of 4 RFC 3161) as it is finished.

AI-checked; no person has checked this by hand.
