# Protocol (written 28 December 2026, before any script was run)

**What had been seen.** All pages with numbers in NA 3.01.17 inv. 1556 (scans 3-4, 16, 20-21) had been looked at in full, with the words of
the time beside or above the numbers on scans 16, 20 and 21. While copying we had already worked out by eye that the table is a fixed one with
several numbers per letter, set out in alphabetical blocks, and had read most of the June passage in our heads. So test 1 and test 2 below are
mechanical checks of a key we already believed in, not blind tests. Test 3 is on pages nobody had opened.

**Copies.** pairs.tsv (words of the time against numbers, scans 16, 20, 21) and june.tsv (scans 3-4) are frozen by SHA-256 before the run.

**Test 1, across letters.** A script learns the table from the letter of 13/23 July only (scans 20-21): words whose numbers and letters are equal
in count give direct pairs; the others are then aligned by edit distance with that first table and give the rest; majority per number.
The table is applied unchanged to the marginal words of 2/12 July (scan 16). Score: share of numbers known to the table whose letter equals the
aligned letter of the words of the time (u=v=w, i=j=y, c=k; the spelling otherwise as written). Numbers unknown to the table are counted and given
separately. Pass: at least 0.85 and at least 0.30 above the best of 200 tables with the letters shuffled among the numbers.
The same run is made the other way round (learn on scan 16, test on scans 20-21) for information only.

**Test 2, the June passage.** Table from all pairs of scans 16, 20 and 21, nothing added from June. The June numbers known to that table are
turned into letters and scored by a letter-trigram model trained on the machine text of the 1723 print (vol. VI), numbers unknown to the table
breaking the stream. Compared with 200 tables in which the 24 letter labels are permuted among the homophone groups. Pass: above all 200.

**Test 3, fresh pages (if any exist).** Inv. 1555 scans 1-29 and 79-108, and then inv. 1557, had been downloaded or listed but not opened when this
was written. If they hold numbers in this table with words of the time over them, those words are copied, frozen, and scored once with the table
of test 2 by the rule of test 1. If there are none, we say so.

Any later correction of a copy is given apart, with the score on the frozen copy kept.
