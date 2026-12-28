# Protocol, written before any of the four texts below was put through a table

Seen before writing: the headings, the digit groups, the internal indicators (3rd digits of groups 2-11, two groups before the last), and, for 545 and 809 only, the first 150 letters and the quoted extracts already printed in `research/hunt_2026-12-22/wbh_a/` on main.

Table: `targets/swet1921/key.tsv` (Russian) and `targets/swet1921_latin/key.tsv` (German, French), unchanged. Orders: every column order on main in a 1921 SWET folder on 27 December 2026 (`orders.json`), read as "wire block to grid column".
Framing: drop the opener, the counters 00025, 00050 ..., the 3rd digit of the next ten groups, the two groups before the last; then 0-4 final digits as filling.

Score: per pair, log of (pair frequency / product of digit frequencies) + log ratio of 4-gram letter probability to 1/30 (Russian) or 1/26 (Latin), clipped to -4..+3.5; pairs without a value or digit -2.5. Mean over all pairs.

M1. 545, order 005, length 630; 809, order 033, length 886. One measurement each. Nulls: 1,999 random orders of the same width, 1,999 copies with the digits shuffled. Kept if above every null.
M2. 749: all orders, both tables, fill 0-4. Null: 200 copies with the groups shuffled, same search. Kept only if above all 200 AND the text has at least 6 words of 4 or more letters standing whole.
M3. 188: the repeated run of 18 groups is taken once (second copy; a digit that differs between the copies is unknown); the counters demand 25 groups between 00075 and 00100, 27 stand there, so the dotted "09..." and "....." are left out in the main variant. Variants searched: with or without the two dotted groups; last group 66691 or 29300; one group (five unknown digits) lost anywhere after 00100, or none; all orders, both tables, fill 0-4. Null: 100 copies with the groups shuffled, same search. Kept as for M2, with 10 words.
M4. Only if M3 fails: search for an order not in the list, widths 14-32, annealing, best of the framings compatible with length 668. Null: 10 shuffled copies, same effort. Positive control: 605 (known order 031) with the same number of unknown digits. Kept if above all nulls and at least 10 words of 4 or more letters stand whole.

Share read: words of the plaintext; "sure" = stands letter for letter in the unedited decryption and is a known word or a name attested elsewhere; anything corrected, restored or doubtful counts against. No status is raised by us.
