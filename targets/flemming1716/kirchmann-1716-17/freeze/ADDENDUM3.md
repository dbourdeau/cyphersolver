# Addendum 3 (9 Dec 2026), item 3: Manteuffel's own January 1717 cipher; written before decoding any of it

Seen on the image before this addendum (no decoding): 695/05 0028L (Manteuffel to Flemming, Berlin, 2 Jan 1717) has a
period gloss "Mr d'Ilgen" over the code 202 and the codes 145, 238; 0080R "Pro memoria pour 126" has the gloss "Loss"
over 126, "du Czar" over 218, and a clear left column that is the same memorandum ("Pro Memoria pour Loss"). In R5075,
202 = Mr d'Ilgen, 126 = Mr de Loos, 218 = le Czaar, 145 = le Roi d'Angleterre. So R5075 is tested first; the other
DECODE tables (R4999, R5079, R5080, R5139, R7855) only if it fails.
Test: 0080R right column, transcription A (lead) and H6 (blind helper), merged by `scripts/merge2.py` (A first);
`scripts/gt_test.py clear/C0080L_col.txt 1000 1717 r2/settled/S_0080R.tsv:1,2` (runs 1-2 are the glossed single codes).
Pass >= 0.80 and above the null maximum. Key, decoder and scorer unchanged.
