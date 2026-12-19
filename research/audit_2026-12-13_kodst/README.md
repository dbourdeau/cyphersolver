# Polish outgoing telegrams held for codebook review

The 263 proposed calendar records in [holds.tsv](holds.tsv) are withdrawn from the open count. IDs refer to ac45950398b9aad4279bff3f4fbc269e8d8f899f. The sweep files preserve discovery notes. This audit supersedes their status claims. Source links point to the scans. The original review overlooked the possibility of reading further messages with the [project codebook](https://github.com/dbourdeau/cyphersolver/tree/f1173c676d75578f9ee41e5f005dec73ae737672/targets/kodst1920).

## Screening

[fits.tsv](fits.tsv) records 234 page tests covering 129 IDs in the first 221 records mentioning Kod St. Among these, 107 IDs have at least one best-to-second margin of 12 or more, a triage threshold only. For example 9434 on I.301.8.640 part 3 p. 117 appears to discuss assistance to a colonel and charging expenses to the military ministry. The 22 other IDs tested remain inconclusive. A further 134 need transcription or regrouping, including 42 found by widening the search to both file numbers.

For each page use the first 85 isolated four-digit groups from OCR, including possible dates, headers and indicators, after mapping oO to 0, Il to 1 and Ss to 5. Skip pages with fewer than ten. The input column preserves the actual groups. For each permutation tau mapping cipher digits 0123456789 to frame digits in order, sum the natural log of 10000 times (frame count + 0.05) divided by (total counts + 500) over mapped groups. Counts come from frame_counts.tsv at the linked revision. Report the maximum and the margin over the next permutation. Look up each mapped group in key.tsv, using ? for absent or empty entries. Keep speculative values and stem markers unchanged.

The frame derives from file 640 itself, so the margins cannot establish independent recovery. OCR can omit groups or combine different messages. Before restoring any item, inspect the entire original, separate indicator and key changes, regroup five-digit transmissions where applicable, check for matching plaintext and compare copies. Mechanical output is tentative and can be meaningless.

## Additional sheets outside the count

[followups.tsv](followups.tsv) uses manual transcriptions from [file 652 part 1](https://web.archive.org/web/20200703165229id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_652_1.pdf), SHA-256 174f1272d3a4695f664cddb3e1335bebcf3137cba0beb0afa81d127c7e9d6dd3. Exclude the indicator. Repeat the fit on ten controls per page, resetting Python random.Random(1920) per page and calling sample(group, 4) in order for every group on every pass. Record the largest control score.

* Pages 19 and 20, Helsinki and Riga, 25 January 1920, 62/II. The two 56-group bodies give nearly identical sequences under different permutations, mentioning Bolshevik transfers from the Estonian to the Latvian front. Treat as one message. Distinguish the earlier 15 January material at 6727.
* Page 105, Paris, 10 February 1920, 2671/II. The 40 visible groups omit clipped material between 3667 and 8851. The end refers back to 30 January, consistent with a follow-up to pp. 103–104 (withdrawn ID 9285). Those two pages also give matching partial readings with tau 0316749528.

These are partial readings. No priority claim is intended.
