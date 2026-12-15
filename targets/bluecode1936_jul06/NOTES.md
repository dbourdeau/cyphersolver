# Imperial Japanese Navy reciphered Dot Code, 6 July 1936 (catalogue 4693, 4694, 4695, 4696, 4697)

**Decoded, not read.** The daily column order is `[5, 10, 1, 8, 3, 6, 9, 11, 4, 7, 2]` (one-based). This recovers four-kana code groups. No connected Japanese text or word score is claimed.

The Dutch intercepts come from the Nuboer papers, NIMH collection 070, inv. 4.18. The complete input here is [Joost Rijneveld’s transcription](https://github.com/joostrijneveld/blue-code-permutations), with the published gaps retained. The page images have not been collated.

- [4693](https://raw.githubusercontent.com/joostrijneveld/blue-code-permutations/master/telegrams/21%20247006175), 120 positions
- [4694](https://raw.githubusercontent.com/joostrijneveld/blue-code-permutations/master/telegrams/22%20366006174), 38 positions
- [4695](https://raw.githubusercontent.com/joostrijneveld/blue-code-permutations/master/telegrams/23%20074006200), 57 positions
- [4696](https://raw.githubusercontent.com/joostrijneveld/blue-code-permutations/master/telegrams/24%20018006141), 54 positions
- [4697](https://raw.githubusercontent.com/joostrijneveld/blue-code-permutations/master/telegrams/25%20002006252), 42 positions

## Recovery and checks

Rijneveld published the July grid and kana ordering. Fill the available cells by rows, including the six nulls, restarting after 90 signs. The key lists columns in transmission order. For each quartet with one-based indices, the fourth index equals the sum of the first three minus one modulo 44, with residue zero written 44.

The search considers all 11! orders, pruning only branches with too many failed checks. Compile `cc -O3 bluecode_solver.c -o solve` and run `./solve "telegrams/21 247006175" 3 0 90 0 20` with the linked corpus in the current directory. The arguments give the error limit, offset, block length and inclusive group bounds. The solver reproduces the published orders for 1, 2, 3, 5, 8 and 9 July on individual messages.

Search on the first 90 symbols of 247006175 alone gave a unique best score of 18/21. The split and input hashes were committed locally before the key, and the key before scoring. The continuation and three other messages use distinct input from the fitting block. The fourth additional message has an anomalous length and is reported separately.

The remaining 30 symbols of 247006175 give 3/6. Serials 366006174, 018006141 and 002006252 give 8/8, 9/12 and 8/9. Together these segments give 28/35 and 11 corpus matches. None of 100,000 random orders applied across all four segments matched either score. Including training and the separate gap analysis gives 58 passing groups, ten failures and one incomplete group. There are 22 corpus matches. The comparison draws uniform random column orders on the same data. It measures chance performance of fixed orders. The search uses no vocabulary. The reference list comprises 901 distinct checksum-valid quartets in Rijneveld’s 64 companion files. Their label `plaintext` refers to base-code groups.

## Transcription doubts

Serial 074006200 has 57 symbols. None of its 12 complete groups passes as transmitted and three payload symbols remain. Trying a blank at each of 58 positions gives one best location, index 40 counting from zero. That layout has 12 valid groups and one incomplete group (13 slots). Five occur in the corpus. The checksum implies Te in O [Te] E Me if only that one symbol is missing. This gap search was exploratory and contributes nothing to the 28/35 test. The reason for the gap is unknown. Appendix E glosses A Yu To To as 40 here and To He So Ru as Takao in 002006252. The table preserves gaps as `..` and marks failed checks as `ERR`. Replay compares the mechanical output, including suspect symbols, to the stored groups.

## Remaining gaps

- `no-key-material`. A complete contemporary mapping to Japanese words has not been located. Individual glosses give no running reading.
- `needs-physical-access`. Check the doubtful groups against the NIMH intercept sheets before attributing any discrepancy to transmission or transcription.

## Escalation

Checked [Rijneveld’s tables](https://www.cs.ru.nl/bachelors-theses/2013/Joost_Rijneveld___4048911___How_the_Dutch_broke_the_Japanese_Blue_Code_in_the_late_1930s.pdf#page=41), [Appendix E](https://www.cs.ru.nl/bachelors-theses/2013/Joost_Rijneveld___4048911___How_the_Dutch_broke_the_Japanese_Blue_Code_in_the_late_1930s.pdf#page=61), the accompanying corpus and the [catalogue survey](https://github.com/dbourdeau/cyphersolver/tree/7d83c3214b7833f59e6dd3f7237374002c978249/research/sweep_2026-12-07_500_japan_dotcode). The survey tests the published orders in both directions. The NIMH originals and US records remain unchecked. Rijneveld treats identification with the US Blue Book as a hypothesis.

AI disclosure: Craig Vander Galien used Google Gemini for the search and OpenAI Codex for internal checks and edits. Credit for the transcripts, July grid, kana ordering and comparison material belongs to Joost Rijneveld and the Nuboer sources he cites.
