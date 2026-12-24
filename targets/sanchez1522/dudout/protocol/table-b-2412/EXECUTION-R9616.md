# Execution notes for the pre-registered test on R9616
Written 2026-12-24 04:03:05 CET, after checking that PREREG-TABLE-B.md still has SHA-256 fc2d1c258074f1a06c51ad30c2b72b84f2577a5f77c4d5aceb31443687657415 and the 24 listed files theirs, after looking at reduced images for layout, and before any copy. Nothing here changes a value, a script or a threshold.
- Pages in reading order of the folios: 224r, 224v, 225r, 225v, 226r, 226v, 227r, 227v, 228r. The leaves are bound out of order (the letter opens on f. 226r); the order does not matter to the test, as each page is copied whole.
- Excluded lines (step 0 of the protocol): 224r.01, 226r.01, 226r.02, 226r.03, 226r.04, for the measure, the masked places and the counts. Lines wholly in clear hold no cipher and count nowhere.
- Criterion 3 uses compte_lot_v8.py, the strict count of the earlier letters, table B column, names included.
- Criterion 4 counts a cipher word when either reader marks it corrected ({...†}). If that total passes 5 %, words whose changed letter comes from a code group, not from a sign of table B, are taken off and listed; no other word is.
- gq and xc are decided by depouille.py alone. R9617 is opened for the masked places only if fewer than 5 gq (or xc) places are judged alike.
