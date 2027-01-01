# Second pass on larger scans: folios 2790 and 3887

This completes the folder above (PR #5680), whose files are not changed. Larger scans (about 1280 x 1700 pixels, against 487 x 649) were used for the two sheets with pencil words. The points to settle and the count to make were hashed before the scans were opened ([ADDENDUM.md](ADDENDUM.md), in French). The criterion of #5680 stays as it was, and stays **not met**.

## What the scans settle
| point | #5680 | larger scan |
|---|---|---|
| 3887, number under the pencil *z* | 2157, or 2137 | **2157**, settled |
| 3887, last number of the line of 1917 | 2002 | 2002 (probable; 2003 less good) |
| 3887, sign after 49 and after 3 | copied as a peso sign | probably ***cs***, as in the 1886 papers |
| 3887, mark after 7578 | 49 | **49**, settled |
| 2790, pencil under 3428 | paired with *estado* | *esta* (probable) |

## What stays open
- **2790, 4559 or 4659.** 4559 is more probable. The pencil word crosses the second digit.
- **2790, 115 and a last digit.** The digit is lost in the dark margin on this scan too. The pencil word begins with *d*; the next letter is *e* or *o*. If the steps of #5680 hold, *do* would be 1158 and would complete *esta-do*. That is a guess from the table, not a reading, and it is not in the values.
- **3887, the pencil word under 7578.** Two letters stand one on the other: *tendré* or *tendrá*. An ending in *-ía* is not supported. So the clerk of 1910 took it for a future, while mark 49 is a conditional in the 1886 table. The suggestion *tendría* in #5680 rests on the table alone.
- **2790, bottom edge.** The tops of one more line are visible, cut by the edge and not legible. No signature is seen.
- **4976** was not among the scans. The hypothesis that the UDLAP text has two wrong words (*creer*, *conmueve*) is neither stronger nor weaker.

## Effect on the counts (one run, [result_hd.txt](result_hd.txt))
- **T2: every figure is the same**, 10 of 11 held-out numbers with a value, best control 0.80. The held-out sheets are 4976 and 5087, which were not read again. The constants found are still 961 and 1706.
- **Steps (exploratory): 29 of 30** San Luis Potosí pairs instead of 28, best of 200 shuffles 6. Guerrero stays at 16 of 19. The added pair comes from taking the pencil word *esta* in place of *estado*. No number changed, so this is not new evidence.

## Copies
Two new agents copied both sheets in full, without the earlier copies, the key or the UDLAP text, and without being told which places were doubtful. They agree on every digit that can be read, and with #5680. A third agent looked only at the doubtful places, on the scans, without the copies. The pencil words were visible to all three. The author of the addendum knew what the table would lead one to expect. No person has checked the readings.

The scans are not included.

## Run again
From this folder, with the files of #5680 in the folder above:

    python3 -I -B ../mesure.py ../../../KEY_FROZEN.tsv groups_hd.txt ../clear_runs.txt
    python3 -I -B ../steps.py pairs_hd.tsv ../../../KEY_FROZEN.tsv ../../../second_pass_2026-12-25/values.tsv

Prepared with Claude agents, for Brice Dudout.
