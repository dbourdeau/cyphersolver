# Bü 710, dispatches 3, 4, 5 and 11: rule written before the key was applied to them
Written 24 Dec 2026. Key frozen: key.tsv of commit 9307f2ae. Cipher files copied by another agent without key or clear, hashed (chiffre2/SHA256SUMS).
Seen before writing: the four cipher files as text, not decoded. Nr 4, 5 and 11 look different from No 1 at sight (long rows of 2, 7, 20, 202 at the ends
of stretches; codes bat, cam, baz, qlz, zs). Period clears of Nr 4, 5 (incomplete) and 11 were copied blind by a third agent and hashed (clair2/SHA256SUMS); not opened yet.
1. Reading test, each dispatch apart (read_test.py). Only numbers count. The key's letters are scored as German or French by letter triples
   (word lists of the repository's lang/lexicons). Controls: 1000 keys with all values shuffled, 1000 with the letters shuffled and the nulls kept.
   Pass: above all 2000 controls and z >= 4 in both. Calibration: No 1 only (the key comes from it, so this is an easy case): passes.
2. One run. A dispatch that fails is said to fail: the key does not read it.
3. If a dispatch passes and has a clear: segments cut by hand, hashed, aligned by program. Test: first half of the segments completes the key,
   second half held out; letters agreeing >= 85 % and >= best of 200 permuted keys + 30 points. Then completion with everything, same grades as No 1.
4. If a dispatch fails and has a complete clear (Nr 4, Nr 11): another table is rebuilt from the pair with the method of No 1, same held-out test.
5. Nr 3 has no clear at hand (views 9-10 not captured): it is the blind test. What it reads is reported with its rate; the file is expected to hold a clear of the time,
   so it is called "already known in clear" unless shown otherwise.
6. Copies are not corrected after decoding; doubtful groups are listed.
