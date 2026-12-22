# Protocol, trial 1: register p. 41 "H: Stadtholder Hannibal Sehesteds Ziffer" (260610, view 181) on juel1647 p. 6 (catalogue 2553)
Written before the key is applied to the numbers.

Inputs, frozen: sheets/v181_table_blind.tsv and v182_lists_blind.tsv (a fresh agent that had not seen the target; it knew neither
target nor purpose), target_transcription.txt (copy of targets/juel1647/transcription_hsehested.txt, cyphersolver 21f22ce1,
two passes, agree on all 30 numbers). The author of this protocol has seen both the sheet and the numbers, and has seen that
27, 31, 32, 26, 30 are index numbers of the sheet; no letter had been decoded.

Rule, no freedom: a number 24-32 is an index and names the row used from there on; a number 1-23 is the letter of that row
under which it stands; 86 and 208 are looked up in the list. "bo|60" is left as the repository has it. No cell is changed.

Measure (one): mean log-probability of the decoded letters under an add-0.1 letter trigram model, runs joined, of
17th-century Danish (targets/sehested1657/reading.md, targets/vibejuel1649 and juel1647 readings) plus the da lexicon word list.
Letters folded: j=i, v=w=u, å=aa, æ=e, ø=o. The passage is short, so there is no held-out part.
Controls: (N1) 5000 tables with the letters shuffled independently in each row, index numbers kept, seed 260610;
(N2) all 23^3 tables in which each row's alphabet is rotated (same construction as the register's own sheets).
Pass = above every N1 table AND in the top 0.1 % of N2.
Then a blind sheet: the decode among five N2 rotations with the best scores, order shuffled, given to a fresh reader who is told only
"one or none may be Danish". Pass = the reader picks the decode and splits it into words.
Wording if it passes: key recovered from the archive; class at most "read in part" or "decoded, not read".
