# Second held-out test of `key.tsv`: images 90-94 and 103-105

Written on 24 December 2026, before any of these eight images was opened by the person (a Claude agent) who writes this protocol and runs the measure, and before any copy of them existed. Known beforehand, from the task only: the images hold numbers with clear text of the time between the lines, and date from March and April 1757. No number and no word of them was known. Whether they are in the code of the January letters was not known either: the test asks that too.

**Key.** `targets/munich1757/key.tsv` of commit 4a19a57be457, unchanged (hash in `FREEZE.sha256`): 362 values of grades A and B. The 10 values of grade C are not used. It was made on images 13-15 and 22-28 only.

**Passage.** All lines with numbers on images 90, 91, 92, 93, 94 (group I) and 103, 104, 105 (group II). Nothing is taken out afterwards. If a page has no numbers, that is said.

**Copies.**
1. One agent (the cutter) finds the lines of numbers and cuts each one out alone, the clear text above it painted white (`tools/mask.py`). It copies nothing and reports no content.
2. Two agents copy the **numbers** from these cut lines only, separately. They see neither the page, nor the clear text between the lines, nor the key. If a word of the clear text between the lines can still be read on a cut line, they give the label of that line, and the count is published.
3. Two other agents copy the **clear text** from the pages, separately, without copying the numbers and without the key. They put ^ before each word of the name of a person or a place, with its title (M., Comte) when it is joined to the name; the Elector, the King and the Court are not names.
4. Where two copies differ, one more agent, who sees neither key nor measure, settles the figure or the word on the image: for the numbers on the cut line only, for the clear text on the page. What stays doubtful is `?` for a figure and `[...]` for a word.
5. Raw copies and settled copies are hashed before the measure.

**Measure.** `tools/measure2.py`, one run, on the settled copies. For each number with a value, the value must be found in the clear text of the same half page, in order and without overlap, on its own line, the line before or the line after (the clear text runs ahead of the numbers).
- *letters* (decides): letters of the values found / letters of all values of the numbers that have one. An unfound value counts as a miss with all its letters. Numbers with no clear text near them are left out and counted apart.
- *values*: the same, each number counting for one; with and without the numbers that stand for persons and places (list in the program).
- *words*: words of the clear text whose every letter is covered by values found; all words that could be read are counted, also those whose numbers are not in the key; **with and without names**.
- Also in the same run, without weight: each group alone with its own verdict, each half page.

**Controls.** 3 x 200 keys with the same values shuffled among the same numbers (seeds 1757, 2412, 90105).

**Rule, fixed now.** PASS if letters >= 0.85 **and** letters >= the best of the 600 shuffled keys + 0.30. Otherwise FAIL. Fewer than 60 numbers with a value: TOO SHORT, no verdict. The verdict on the key is that of ALL; the verdicts of the two groups are given whatever they are. No change of threshold, no second run, no correction of copies after the measure.

**After the measure**, the same program may be run on the raw copies (copy 1 with copy 1, copy 2 with copy 2) to show what settling changed; this has no weight.

**What the program gives on the ten pages the key was cut from** (not a test, but the ceiling to expect): letters 0.962, values 0.946, words 0.846; best shuffled key 0.099.

**Known limits.** Hashes are local: nothing has left the machine before the measure, so the order of events rests on our word and on the dates of local commits. All copyists are Claude agents, of the same model; their errors are not independent. The cutter sees the clear text while it places the cuts. The cutting removes the clear text between the lines, not the clear words that stand on the line itself.
