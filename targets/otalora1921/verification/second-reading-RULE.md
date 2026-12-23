# Second reading: comparison rule (written before opening any image)

Reader 2 is the same model as reader 1. Seen before this rule: the frozen key.tsv of each target
(for srslips1907 its notes quote about 15 plain words), folder listings, and the first 30 columns of
eight lines of otalora1921/decode.py. Not seen: PR body, transcription, worksheet, decryption, reading,
translation, NOTES, profile, HANDOFF.

1. Unit: one enciphered word (cipher group as spaced on the page). otalora1921: every word of the telegram.
   srslips1907: sample. The 28 images in name order are shuffled with random.Random(20261222) and read in
   that order, whole images, until at least 100 enciphered words are read.
2. Reader 2 writes for each word the cipher as seen, the plain word from the frozen key, and a grade:
   sure / probable / corrected / unread. File is frozen with SHA-256 before the first reading is opened.
3. Alignment by image and order. Normalisation: lower case, no accents, no nulls, no word-final hard sign.
   Nothing else is normalised.
4. Strict agreement = both readings sure AND plain word identical. Probable, corrected and unread words
   of either reader are gaps: they stay in the denominator and never count as agreement.
   Words seen by one reader only count as disagreement.
5. Strict rate = agreements / all enciphered words in scope. Threshold 95 %. Also reported: agreement on the
   cipher signs, and agreement among words both call sure.
6. Divergences are listed and arbitrated by going back to the image; arbitration is reported separately and
   never raises the strict rate.
7. otalora1921 is "read" only if the strict rate is at least 95 %.
