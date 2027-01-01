# Rules for dispatches No 9 and No 10 and the French enclosure of view 40 (30 Dec 2026)

Written before any clear of these texts was opened by the author of the rules. The author has seen the cipher copies, with the German and French written in clear on the ciphered sheets. The copyist of the cipher had neither key nor clear; the copyist of the clear had not seen the cipher. Both copies were hashed on 30 Dec 2026.

**Fixed inputs**
- Key: `key.tsv` of commit 1807623a (518 entries), unchanged, SHA-256 32a4b4c250ab7c1ef5e1ceb22177b40c8a71a13acf45f02e2edf402dbd8b3cdd. No value of it comes from these texts: they had never been copied.
- Cipher: `frozen/cipher_no9.txt` (views 35 right, 36 left), `frozen/cipher_piece40.txt` (view 40 right), `frozen/cipher_no10.txt` (views 44 right, 45).
- Clear: `clair_no9.txt` (its page 39D is the clear of the enclosure) and `clair_no10.txt`, not opened.
- Decoded text, unedited, made before the clears were opened: `frozen/decoded_*.txt`.
- Hashes: `frozen/SHA256SUMS`.

**Measure.** `november1801/no3_test/measure3.py` (SHA-256 9a227b4f5510ca671d68a44619d732af03f76527bff42582ac6848a7e0086f95), 1000 shuffled keys, seed 1801, thresholds of `PROTOCOL3.md`:
- A (letters from numbers): pass if at least 80 % agree and at least 20 points above the best control.
- B (letters of code words): pass if at least 70 % agree and above the best control.
The verdict is taken once, on the three texts together (No 9, enclosure, No 10, in this order). Each text alone is given for information: the enclosure is short and in French, so its German code words cannot agree letter by letter. The copies pass through `prepare_cipher.py` and `prepare_clear.py`, which are purely mechanical and were hashed with this file. If the format of the clears makes the preparation fail, the change is stated.

**If the test fails** the figures are published as they are, the key is not changed to improve them, and no text is presented as read because of this key alone.

**Count of words**, after the measure. Unit: every word with at least one ciphered letter or code word, words partly in clear included, once each time it occurs.
1. By the key: every ciphered letter is given by `key.tsv`, nothing corrected (u/v/w and i/j/y apart; for a code word the key gives the word, endings supplied; in French the French word). If the clear shows that the key's word is another word, it is a hole. A writer's slip is a hole.
2. By the clear of the time: a hole counts if the clear of the same message has the word at the same place, between the same neighbours on both sides. A guess from the sense never counts.
3. A group without a value is a hole, except the null classes ba. bb. ca. ql. rs. (rule used for No 6), which are listed.
4. Three counts side by side: key with the frozen copy, key with version 2, version 2 with the clear. Holes listed one by one. Bar: 95 % of the words; under 40 words, at most 2 holes. A text under 40 words is said to be so.
5. Version 2 of the cipher: only after the measure. A group changes only if the image shows another one; if the image shows the old group, or is not certain, the old group stays, even against the sense. Every change goes in `corrections.tsv`.
6. New key values go in `key_additions.tsv` (two agreeing uses at two places, or marked as seen once), never in `key.tsv` nor in the counts.
