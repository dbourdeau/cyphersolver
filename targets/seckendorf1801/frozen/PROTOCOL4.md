# Protocol 4: Bü 713, view 31 right (report No 94, 22 July 1801), which table?

Written on 24 December 2026 before the author opened the image or its copy. Known beforehand: 52 groups on four lines, with the seven doubtful groups named by the copyist.
Fixed tables: `key_batz.tsv` (Bü 402, used by Normann in January and April-May 1801), `key_ligny_517.tsv` (Normann, October-November 1801), `key_abel.tsv` (Abel, 1797-1799; 100 and above taken as nulls).
Cipher: `v31-chiffre.txt`, copied by a new agent who saw no key.
Test: `test_short.py`, 10000 shuffled tables. PASS: score above every control, 10 triples or more, 90 % of the groups in the table. Verdict per table; no value of any table may be changed for the test.
Calibration on Bü 707 (`calibration.txt`): the right table passes 3 times of 3, the two others fail 6 times of 6.
If a table passes, the passage is read with it: groups marked doubtful by the copyist may take the other reading he gives, and this is stated. If none passes, no reading is given.
