# Rule for the second copy of the name list, sheet 149 (Rigsarkivet unit 260610, image 149)

Written 23 December 2026 19:57:30 UTC, before the second copy exists.

Already known to the author: the first blind copy (`../sheet149_blind.tsv`), and that it fits the 13 legible glossed codes of 1645 and names the six
codes of register p. 5. The author has not looked at the image. So the result is expected; this checks the copy and is not a discovery.

1. A new AI agent gets only the image and one mixed, sorted list of 39 numbers: the six codes of p. 5, the 13 glossed codes and 20 others drawn by
   seed 149 (`python3 -I -B compare_names.py draw`). It is not told that some matter more, or that another copy exists. It returns only the hash.
2. First comparison, apart from the six: the 13 glossed codes against this copy, by the word forms written in `compare_names.py`. Pass: at least 12 of 13.
   Control: 5000 shuffles of the copied names, seed 1645.
3. Only if 2 passes: a code of p. 5 is applied if both copies name the same person or place and neither marks the name as doubtful; spelling is free.
   A code that fails this stays open. Each code is decided alone, from the two copies, not from the sense of the letter.
4. Differences among the 20 others are reported, and change nothing.
5. An applied code is marked "read with the list of sheet 149". It counts as read, as 86 and 208 on p. 6 do, and the count without the list is always given
   beside it. This is not proof for 1647: Juel's letters of 1648 use another list. No letter value, hole or repair on p. 5 is changed.
