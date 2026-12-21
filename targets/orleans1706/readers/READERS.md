# Number readers, AD Isère 1 J 1300

Two model readers each transcribed the 17 lines of numbers from the images, blind to each other (`readerA_numbers.txt`, `readerB_numbers.txt`; the French lines in square brackets are each reader's own location marks, with a few words of the clear text noted to find the line). Both found 17 lines and 230 numbers. Consensus: `scripts/consensus_nombres.py` (the original, published unchanged; it reads fixed paths of the local working folder, so the adapted copy `scripts/consensus_nombres_args.py`, not hashed in the protocol, takes the paths on the command line and was re-run for this folder: output identical to `../alignment/frozen/consensus-strict.txt`, `disagreements.tsv` and `consensus_stats.json`): 212 agreed numbers, 14 disagreements, 3 shared doubts.

**Independence.** Reader A's second pass (right to left) was a visual re-check of the same crops, not a separate reading of every line. Reader B read bottom to top and in both directions on crops. Both are model instances, not persons. No person has checked the numbers against the images.

Points the readers noted: the "3" of this hand has an open top and can look like 8 or 9 (read 3 unless marked); a long stroke often ends a line of numbers (filler, not a number); "26" is underlined at the start of L5; "223 222" (L16) and "263 417" (L8) lack a colon between the two numbers (counted as two); small strokes over 375, 424, 414, 394 are not read as marks. No letter, cross or tilde stands among the numbers.

Both reader files are published byte for byte as in the local working folder (the first line of reader A's file names the image files, which are not published).
