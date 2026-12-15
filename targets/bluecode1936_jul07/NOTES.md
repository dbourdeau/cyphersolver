# Imperial Japanese Navy reciphered Dot Code, 7 July 1936 (catalogue 4698)

**Decoded, not read.** The daily column order is `[1, 7, 4, 10, 6, 9, 2, 5, 8, 11, 3]` (one-based). This recovers four-kana code groups. No connected Japanese text or word score is claimed.

The Dutch intercepts come from the Nuboer papers, NIMH collection 070, inv. 4.18. The complete input here is [Joost Rijneveld’s transcription](https://github.com/joostrijneveld/blue-code-permutations), with the published gaps retained. The page images have not been collated.

- [4698](https://raw.githubusercontent.com/joostrijneveld/blue-code-permutations/master/telegrams/26%20001007153), 66 positions

## Recovery and checks

Rijneveld published the July grid and kana ordering. Fill the available cells by rows, including the six nulls, restarting after 90 signs. The key lists columns in transmission order. For each quartet with one-based indices, the fourth index equals the sum of the first three minus one modulo 44, with residue zero written 44.

The search considers all 11! orders, pruning only branches with too many failed checks. Compile `cc -O3 bluecode_solver.c -o solve` and run `./solve "telegrams/26 001007153" 0 0 66 0 8` with the linked corpus in the current directory. The arguments give the error limit, offset, block length and inclusive group bounds. The solver reproduces the published orders for 1, 2, 3, 5, 8 and 9 July on individual messages.

Search on groups 0–8 of 001007153 gave a unique best score of 9/9. The split and input hashes were committed locally before the key, and the key before scoring. These are withheld output equations on the same ciphertext. Candidate orders can move an input symbol between the search and test groups. As a further internal check, refitting all columns on each of 99 shuffled transcripts, preserving the positions of missing signs, never equalled the full-message score.

Three of four complete reserved groups (9–14) pass. Two more are incomplete. Of 100,000 random orders, 18 scored at least three. No intact reserved group occurs in the companion corpus. Across the whole message 12 of 13 complete groups pass and six occur in the corpus. The comparison draws uniform random column orders on the same data. It measures chance performance of fixed orders. The search uses no vocabulary. The reference list comprises 901 distinct checksum-valid quartets in Rijneveld’s 64 companion files. Their label `plaintext` refers to base-code groups.

## Transcription doubts

The checksum implies Mi [I] Chi Me at group 9 and Me Ma [Yu] Ru at group 11 if the remaining symbols are correct. The former occurs eight times in the corpus and the latter is absent. Neither repair earns a checksum or corpus hit. Group 13 fails. The table preserves gaps as `..` and marks failed checks as `ERR`. Replay compares the mechanical output, including suspect symbols, to the stored groups.

## Remaining gaps

- `no-key-material`. A complete contemporary mapping to Japanese words has not been located. Individual glosses give no running reading.
- `needs-physical-access`. Check the doubtful groups against the NIMH intercept sheets before attributing any discrepancy to transmission or transcription.

## Escalation

Checked [Rijneveld’s tables](https://www.cs.ru.nl/bachelors-theses/2013/Joost_Rijneveld___4048911___How_the_Dutch_broke_the_Japanese_Blue_Code_in_the_late_1930s.pdf#page=41), [Appendix E](https://www.cs.ru.nl/bachelors-theses/2013/Joost_Rijneveld___4048911___How_the_Dutch_broke_the_Japanese_Blue_Code_in_the_late_1930s.pdf#page=61), the accompanying corpus and the [catalogue survey](https://github.com/dbourdeau/cyphersolver/tree/7d83c3214b7833f59e6dd3f7237374002c978249/research/sweep_2026-12-07_500_japan_dotcode). The survey tests the published orders in both directions. The NIMH originals and US records remain unchecked. Rijneveld treats identification with the US Blue Book as a hypothesis.

AI disclosure: Craig Vander Galien used Google Gemini for the search and OpenAI Codex for internal checks and edits. Credit for the transcripts, July grid, kana ordering and comparison material belongs to Joost Rijneveld and the Nuboer sources he cites.
