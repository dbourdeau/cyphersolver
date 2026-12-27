# santacruz1630/aytona1629: Philip IV to the Marquis of Aytona, Madrid, 26 July 1629, two letters in key A (catalogue 11985)

Status: in progress. Letter 2 is read (145 of 147 words) with its decipherment of the time; letter 1 is decoded with the known key, 147 of 210 words, in fragments. Letter 1 has workable gaps.

Contributed by coforfe (Carlos Ortega), issue #4441, CC BY 4.0; scripts of the contributor under MIT:
https://github.com/coforfe/cartas-aytona-1629. The key is K6A of the parent folder (Brice Dudout).

## Documents

Madrid, Biblioteca Nacional de España, Mss/2361, "Sucesos del año 1629": copies of the time.
Images: https://bnedigital.bne.es/bd/es/viewer?id=ddce2228-9fe4-4238-9398-25c73195426c&page=389 (public domain, CC BY 4.0).

| Letter | Leaves | Cipher | Content |
|---|---|---|---|
| 1 | ff. 378r-379r, images 389-390 | 36 lines, 474 groups | Italy, France and the Palatinate; no decipherment |
| 2 | f. 384r-v, images 395-396 | 18 lines, 248 groups | thanks to the Emperor for the relief of Bois-le-Duc; "Descifrado" on the same leaves |

The catalogue entry (item x, fol. 384) is letter 2. Letter 1 is not in the entry.

## Key

`../key_K6A.tsv` and its two addition files, plus `key_additions.tsv`: names that the contributor gave to signs, letters
read wrongly in the copy, and four values that rest on the sense (F, Z, T; X also on letter 2). In this copy Q = *en*,
X = *f* and T (theta) = *p* are other signs than Q, X and T of K6A. `decode.py` gives the two decryptions.

## Tests (by the contributor)

- The prediction was committed before the copy of letter 1. Of the groups that K6A can value, 0.894 have a value in letter 1
  and 0.936 in letter 2 (threshold 0.60). Letter score above the best of 200 shuffled keys in both.
- Letter 2 against its decipherment: 0.813 of the letters agree, at most 0.329 for shuffled keys. This comparison was not
  announced before.
- In the review the two decryptions were made again from the copy: the same lines as the contributor's.

## Transcription doubts

- Second look at the image by the contributor (27 December 2026): `51` is SL (= c) in v02 and v05, `180` is 188 (= gente), v06 ends in 73 (= ri), v07 has `ed` and a 3 with a tail (ʒ), which fits r in *inferior*. New sure words: *gente*, *plaças*, *inferior*. 23 groups have no value (28 in the first copy by the contributor's count, 27 by `decode.py`).
- G is now only the g with a loop (r4, v02, v17, v24 and letter 2). No sure value.
- Groups with "?" are the contributor's doubts. The signs were not compared with the images in the review (the library
  refused the request).
- Letter 2 after *Cesarea*: the cipher has "ia sus p‹rud› mi tia os lo ‹Jol›re", which the decipherment leaves out.

## Remaining gaps

- Letter 1, groups without a value (201, 130, glo, M, 7, N, 54, 15, bur, bor, fic, fex, 152 and others) - blocker: workable; some are probably misread signs, others names. 152 is read *Alemania* in the parent folder.
- Letter 1, sign G - blocker: workable; the shape of v07 is now apart (= r); the g with a loop has no sure value.
- Letter 2, two groups (T rud, Jol) - blocker: open-codes.

## Escalation

- [x] siblings: letter 2, with its decipherment, was used for the names of the signs.
- [x] known-keys: K6A reads both letters.
- [ ] clear-pages: the clear parts of letter 1 are summarised, not copied in full.
- [ ] print: no printed copy found by the contributor; no full search of the correspondence of Aytona.
- [x] retry: the doubtful groups of letter 1 looked at again on the image (contributor, 27 December 2026).
- [ ] retry: a full second copy of letter 1 by another reader, with the shapes of Q, T and o kept apart.
