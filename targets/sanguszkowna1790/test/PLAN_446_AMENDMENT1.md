# Plan amendment 1: second registered round for catalogue 446 (written 11 Dec 2026 after round 1 missed)

Round 1 (PLAN_446_SOLVE.md) MISSED: D(real) 0.331 against shuffled controls 0.32-0.35 and held-out D(P3) 0.286
against control max 0.333. Two faults were seen: (a) the solver collapsed the key onto a few letters (the best real
key used only 12 distinct letters for 28 signs: "n-gram spaghetti"); (b) the measure D let short junk words count
(shuffled texts reach 0.33). The real text did score far better than every shuffled control under the same solver
(-9,512 against about -11,600 to -11,800), which shows structure but is not a reading.
Nothing below is seeded with the round-1 key or with the agent's informal guesses (disclosed in PLAN_446_SOLVE.md).

## Changes (fixed now, before any round-2 run on the letter)
1. Score = 4-gram log-probability - BETA x chi-square of the decoded letter counts against the corpus letter shares
   (BETA = 2), and no letter may be given to more than 3 signs. Same moves, 200 restarts x 30,000 steps.
2. Strict measure D3 = share of cipher words of 3 or more signs whose decode is a corpus word seen >= 5 times
   (Polish word list only; French words do not count). Denominator printed.
3. Positive control: the same 3 plants as round 1 must give >= 90% letters with the new score, before the real run.
4. Negative control: 20 shuffled texts as in round 1 (50 restarts each), measured with D3.
5. Pass (main): D3(real) >= 0.60 and >= max D3(controls) + 0.25.
   Pass (held-out): page-1 key applied unchanged to the double page: D3(P3) >= 0.50 and >= max over 1,000
   permuted-key controls + 0.20.
6. Reading rule unchanged: sentences that make sense; strict count of sure words; post-test changes reported apart.
A miss here is reported as a miss; no third registered round today.
