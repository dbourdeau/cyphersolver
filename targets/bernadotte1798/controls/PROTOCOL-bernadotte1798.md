# Protocol, Bernadotte to Ruffin 1798 (written before the table 166PO/B/42 was opened by this session)

Frozen beforehand: ciphertext, score_key.py, language corpus (hashes in SHA256SUMS-pre.txt).

Candidates: (a) the table of 166PO/B/42 (1806-1808; nothing shows that it was in use in 1798); (b) any French numeric key
of 1775-1815 already in the cyphersolver repository. Each is tested once, as copied, with no value adjusted.

Known before the test: for 166PO/B/42, only the sift's note (a cipher table followed by clear letters; views 1, 18, 33, 36
seen by another agent). The table is copied without looking at which groups the letter uses.

Test: groups marked ? or ??? are excluded. Score = mean character-trigram log-probability per letter over runs of
covered groups. Controls = 2,000 random permutations of the key's values among the key's numbers.

Pass, all three needed: score above every control; z >= 5; coverage >= 50 % of the readable groups.
Between: score above every control but coverage < 50 % = "partial match", reported as such.
Otherwise the key is rejected for this letter, and that is reported. With several keys tested, the number tested is given.

If it passes: decode, then reading sheet (sure / probable / supplied / unresolved), second blind copy of the figures.
No claim of priority in any case.
