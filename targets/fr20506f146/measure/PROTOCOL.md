# Protocol (translated from the French notes, written and hashed before each step on 31 Dec 2026)
1. The page has 36 lines and 1,091 signs. `transcription.txt` has one token per sign. Two passes by the same agent, the second on other enlargements in shuffled line order; one difference (17.34, ^ to a), settled on the image.
2. The key is sought on lines 1-26 only. Lines 27-36 (the last ten) are kept aside. d2 = d is allowed in advance. Homophones and nulls are allowed. Languages named in advance: Italian, French, Spanish, Latin.
3. One measurement on lines 27-36: mean 4-gram log-probability per letter without spaces, signs without a value left out, against 200 random permutations of the key's values (seed 20506). Pass: the key beats all 200 and continuous words read.

**Departure, written before lines 27-36 were deciphered or measured.** The four languages gave no sense on lines 1-26. English was then added and gave running Scots at once. The model is modern and early modern English (Gutenberg 10, 1112, 3420, 1404, 45700, 18080), not Scots. The frozen key includes values adjusted by sense on lines 1-26.

Result: key -2.660, controls mean -6.488, best control -5.009, sd 0.532, z 7.2, 200 of 200 beaten (278 signs).

SHA-256 at the freeze: transcription 49e16f3bcd805f8580983b31b6e4d9a912e5243bd69f989d5975b3e958cd8e73; key (French notes) fe88f9454e1bf5a125549d20c4caee3249c464eff79935f7bc21e9c93e33ce5e. `key.tsv` has the same values with English notes. No value was changed after the measurement. The readings of word signs N, P and 5 were proposed after it.

# Second count, after the measurement
Rule, written and hashed before recounting, but after we had looked at the letter in Français 2988, f. 1 (SHA-256 of the French text 1d26ebb65b3572a478739b3ab02f02715a9a090b2bcfdf0237be96ff9ed9a90c):
1. A letter value is established by the sister letter if it reads in at least two different words on the image, fails nowhere, and had been noted by Andersson or Tomokiyo.
2. A word becomes sure through it (`*` in reading_words.txt) only if no other correction is needed.
3. A word sign stays probable where the sister letter shows its function but not the word. Values we alone draw from the sense (quhilk, with) stay probable.
4. Any word that still needs a corrected letter is restored, even if it had been counted probable.
5. The frozen key and the measurement do not change.

Result: 225 sure, 28 probable, 11 restored, 13 unread (before: 222, 35, 7, 13).

# Third count, after the blind copy
Rule and review in `blind/`. Result: 223 sure, 30 probable, 11 restored, 13 unread. The transcription, the frozen key and the measurement did not change.
