# Result of the held-out test of key v1 (ff. 297r-297v)
- `python3 scripts/heldout.py`: 464 of 484 groups (95.9%) on the lines where the blind number list and the decipherment have the same count.
- Two lines (297r l. 5 and l. 24) have one or two items fewer in the blind list (12 7 read as 127; 14 with one dot read as one sign). Counted by hand with every mismatch as a miss: 25 of 29. **Total 489 of 513, 95.3%. Pass mark 90%: passed.**
- Shuffled key, 1,000 times: mean 2.8%, best 22.3%.
- What the misses showed (found after the test, so not claimed by it): nearly all are one habit of the clerk. A dot over a digit means "count this digit twice". One dot joins two numbers that share a digit (2 2̇ 8 = 22 28 "to"; 2 1̇ 6 = 21 16 "se"; 2 2̇ 0 = 22 20 "ti"; 1 4̇ = 14 4 "ma"); dots over both digits repeat the whole number (2̇ 1̇ = 21 21 "ss"). This goes into key v2 and gets its own test on a second letter.
