# CEHM v154: the table headed "Clave N° 1" (DLI.3.573, 576, 595)

Written 27/12/2026 before any group of these records was typed or aligned, and before page 2 of DLI.3.576 or 595
was opened. Not blind for 573: both its pages had been seen on screen. Page 1 of 576 and 595 had been seen.

Records are Revueltas to Reyes, with a contemporary translation: key work, not a new reading.

## Train and test
- Training: DLI.3.573 and 576 only. Test: DLI.3.595, not used to build the key.
- derive.py: hard-EM alignment of each cipher with its translation; clear words are anchors; a group takes one
  letter, "ch" or "ll". Overlines on groups are ignored.
- Sure occurrence: the group is read without "?", takes one unit, and at least 4 of its 6 neighbours already agree
  with the key. "confirmed": at least 2 sure occurrences, all one value. Only confirmed values form the training key.
- Test on 595 (../siblings_1885/align.py, unchanged): PASS if agreement on sure occurrences >= 0.90 AND the key beats
  all 200 keys with letters permuted on the number of agreeing sure occurrences. Otherwise FAIL, and no value is
  proposed. Coverage of 595 by the training key is reported.
- After the test only, the same derivation on all three gives the listed table.
