# Protocol 2, NA 3.01.18 inv. 368, full-size images (5,000 px), fixed 25 Dec 2026 before the second copies

Seen before this text: everything of pass 1 (PROTOCOL.md, copies A and B at 900 px) and one row of tiles of v.20 at full size (v20b-r1),
where the glosses agree by eye with K1. The full-size tiles of v.24, 10, 13, 17, 3 and 33 have not been opened by the key maker.

1. Copies. Two new blind readers, C and D, from the same tiles, no key, no contact, files per view. Agreement by aligned groups: >= 0.90 on
   a view: usable for test and reading; 0.75-0.90: test only; < 0.75: dropped. Copies are hashed before any key is applied to them.
2. Settled text. Where C and D differ the image is looked at again; settled BEFORE the key is applied for v.24, 10, 13, 17. Changes
   made after the key are listed one by one.
3. Keys. K1 (frozen in FREEZE-1) is tested as it is. K2 = K1 corrected and extended from the glosses of v.20 only, hashed before v.24.
4. Truth test, once, on v.24: letters of the period glosses against the letters of the key, glosses copied by C and D, only glosses both
   copies give alike or that the image settles; spelling j=i, v=u=w kept apart only if the key does, ij=y. Score = 1 - edit distance / length
   of the gloss, over words written in letter numbers; groups without a value count as wrong. Controls: 200 keys with the values shuffled among the
   codes. Pass: >= 0.85 and >= best control + 0.30. Reported for K1 and K2; K2 decides.
5. Passages without gloss, once each, v.10, 13, 17: 4-gram score of K2 against 2,000 shuffled keys. Pass: above all 2,000.
6. After that: K3 = K2 + values from the glosses of v.24, 13, 3; reading with K3. Values found from context in v.10/13/17 are marked
   as such and make a word probable, not sure.
7. Words: sure / probable / open, counted. >= 95 % sure + probable for a full reading of a passage, otherwise partial.
8. v.33: runs of #3244, 24 offsets, chosen on the 4-gram score; second best reported.
