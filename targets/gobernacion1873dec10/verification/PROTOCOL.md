# 2845, protocol (22 Dec 2026, before any attack on the new transcription)
Known failure: 4-gram annealing, 20 starts, on a transcription with two wrong groups (top100-moyens-b-2212/2845). This is a new attempt with a corrected transcription and a stronger solver.
1. Held out: the last run, after "hasta" (L12 end and L13, 20 groups). Never decoded before the key is frozen.
2. Model: each two-figure group stands for one letter, several groups per letter, no order assumed. Interpolated 5-gram letter model of Spanish (lm-es1900). Clear words are used as context at the run boundaries.
3. Stages: (a) no crib; (b) cribs for the first run (11 letters between "Por el" and "a V.S. una"), each tried separately and reported, including the failures.
4. Calibration: same solver on Spanish texts of the same length, enciphered with 4 groups a letter.
5. A key is retained if the best solution recurs in at least 5 independent starts and beats 40 refits on shuffled groups.
6. Single measure after freezing the key: mean 5-gram log-probability of the held-out run against 2000 permuted keys, and at least 60 % of its words read strictly (groups without a value are holes). Both needed; otherwise "test failed".
7. Words counted strictly: sure / probable (= hole) / unread. No "read" without a second blind reading.
