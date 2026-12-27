# Protocol, Talleyrand No 42, Tilsit, 9 July 1807: key rebuilt from the decipherment of the time

Written and hashed before any alignment was run. Both texts had been copied by the same reader, so their contents were known;
no group had been matched with a word, except that a passage written twice (26.04-26.06, marked with tildes by the clerk) had been noticed.

Frozen: ciphertext.txt, clear_normalised.txt, align.c (hashes in SHA256SUMS-pre.txt).

Left out of the input: catchwords, and the first of the two copies of the passage "936 930 219 375 512 1221 1560 155 463 2441 2613 675".
Groups marked ? are used as read; no key value may rest on them alone.

Training part: views 22 to 30, aligned with the main letter from its first word, free end.
Held-out part: view 31 (end of the main letter, down to "grand nom") and view 32 (the postscript). It is not aligned, and no value is
taken from it, before the key is frozen and hashed.

Method: the program cuts the clear text, in order, into one string (0 to 14 letters) per group, by sampling, rewarding the same string for the
same number. Best of 24 runs by the program's own score. The program's settings may be changed on the training part only; any change is
reported. The key may then be corrected by hand on the training part only (limits between neighbours, values that are clearly words).

Test 1 (training, consistency): occurrences of repeated numbers that carry the majority value of their number, against 200 random
orders of the same groups, with the same number of sweeps and one run each (the real order is measured on the median of its runs).
Test 2 (held out, once): the frozen key, values with two agreeing uses or more in training. The program places the held-out groups in the
held-out clear text; agreement = letters of the key values found in place (common beginning) / letters of the longer of the two strings.
2,000 controls: same values dealt out at random among the same numbers.
Pass: agreement >= 0.85 AND >= best control + 0.30. The same figure with single-use values is reported, not decisive.

Grades: confirmed = two agreeing uses or more; probable = one use, or a limit with the neighbour that is our choice; open = no value.
The clear text is a decipherment of the time: nothing here is a first reading.

Bernadotte to Ruffin, 1798 (numbers 11 to 1183): the frozen key is tried on it only as a check, with the scorer and the pass mark already
written for that letter. A match is not expected.
