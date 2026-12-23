# Erratum, 23 December 2026: N10 does decode with key v5

Brice Dudout, with Claude Opus 5.6. `NOTE.md` says that N10 (Madrid, 14 June 1606) stays at 0.286 because its clear leaf covers only the first two cipher lines and the other two do not decode. **That is wrong. Our copy of the cipher had left out its first two lines**, the ones that begin at the end of the clear text of f. 907.

`copies/N10_cipher_corrected.txt` puts them back. Key v5, with two signs it did not have, then gives the whole clear leaf in order:

> si-n me-te-r ma-no a | la e-s-pa-da [Jar] que yo o-r-de-ni o-t-ra [511] | si bien e-s-to ha de e-s-ta-r re-se-r-ua-do para | uo-s so-lo si-n fi-a-r-lo de na-di-e

Clear leaf: *sin meter mano a la espada hasta que yo ordene otra cossa si bien esto ha de estar reseruado para vos solo sin fiarlo de nadie*.

- **Two new values**, one place each: **Jar** = *hasta*, **511** = *cosa*. They are added to `key_v5.tsv` (now 348 values); `build_key_v5.py` still writes the 346.
- 62 is *ni* in the key and stands here for the *ne* of *ordene*: a slip of the cipher clerk or a wrong row; not settled.
- **What follows has no counterpart in the clear leaf:** 30 signs, from *237 97* to the end, between two words in Latin letters, *sono* and *crana*. With the key they give no sense (*para s gi o lo ui hi ...*). They are probably filler to hide the length of the message. That is a hypothesis; nothing here proves it.

This is not a test. The two lines were read with the clear leaf known, by one reader, and N10 had been used for v5. Key v5 as a whole still has no held-out test: every letter in this cipher that we found in the volume has now been used.
