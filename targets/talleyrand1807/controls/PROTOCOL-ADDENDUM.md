# Addendum, written after the training alignment and before the held-out part was measured

1. align.c failed on the training part (numerical underflow with a free end). align2.c gives each letter read a constant weight, so
   that letters left unread cost as much as letters read. Nothing else was changed. No result had been obtained with align.c.
2. Three of the 24 training runs (3, 6, 9) reached the same solution; the best score (run 3) was kept and corrected by hand in
   build_key.py, on views 22-30 only.
3. 28.10: the doubtful group read 130 is taken as 190, as its shape allows; the training text ("mort") asks for it.
4. The held-out measure is one run on views 31 and 32 joined (179 groups), against the clear text from "saxe en duche" to the end of the
   postscript, start free within 12 letters. Decisive key: key_confirmed.txt. Reported beside it: key_all.txt.
5. The builder of the key had read the held-out clear text and figures while copying them. No held-out group was used for a value.
   For 3072, 1561 and 2613 the values were left open, because a glimpse of the held-out page could have influenced them.
