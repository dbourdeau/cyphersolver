# AHE 0001/027942 f. 111 / f. 112: the transposition key of a Bayonne radiogram, 26 January 1937

**What this is.** A key rebuilt from a clear text and its ciphertext that lie side by side in the file. The clear was given by the archive (f. 111, headed "Para Cifrar"), so nothing here is a new reading. What is added is the transposition key, which can be tried on other pieces.

Archivo Histórico de Euskadi (AHE), 0001/027942 (Badator 3431673): f. 111 is the clear, f. 112 the enciphered radiogram, 21 groups of 10 letters, "Para Nicolás", deposited 26-1 at 11.20. Its number of origin is read 55 by one copyist and 55 or 53 by the other; an earlier note of ours has 53.

## The key

Single columnar transposition, 7 columns, 30 rows. Write the clear in rows of 7 and read down the columns in the order **5 7 1 3 2 6 4**. The same key written as column numbers is **3 5 4 7 1 6 2** ([key.tsv](key.tsv)). The keyword, if there was one, is not known.

Before writing, the clerk (facts seen in the deciphered text):
- left out accents, spaces and punctuation, and wrote the figure 11 as *once*;
- left out the second *ayer* of the draft (4 letters);
- wrote STOP as letters both times;
- filled the last row with *rellen*, the start of *relleno*, "padding".

This accounts for the length: 208 letters of the draft with *once*, less 4, plus 6 of padding, makes 210.

`python3 apply_key.py undo FILE` deciphers a typed copy of the groups.

## Tests

The copies were frozen, and the protocol hashed (SHA-256, on our machine only, not posted beforehand), before any count.

| Test | Result |
|---|---|
| Set beforehand: widths 2-40, three kinds of transposition, best column matches | width 7, 152 of 210 (0.724); best of 200 shuffled ciphertexts 112 of 210 (0.533) |
| Set beforehand: the key gives at least 0.85 exact agreement, place by place, with the draft | **not met**: 152 of 210 at best (0.724) |
| Added afterwards: free alignment (longest common subsequence) with the 208-letter draft, all 5,040 orders | 191 of 208 (0.918); next order 169; best of 200 shuffled ciphertexts 97 |
| Added afterwards: draft without the second *ayer*, place by place | 191 of 204 (0.936) |
| Added afterwards: key from rows 1-15 only, scored on rows 16-29 | same key, 90 of 98 |
| Added afterwards: key from rows 16-29 only, scored on rows 1-15 | same key, 100 of 105 |

The place-by-place mark was missed because the protocol did not foresee a word left out in the middle, which moves everything after it. The last four lines were chosen after seeing the alignment and are exploratory.

SHA-256 of the protocol: `14f6ebec540445c45623c32a2318cebd36b1f95aace0d4265f1ca06cf112c36b`; of the frozen ciphertext copy: `b8eef9678545534c6c5eae88e7c489f953ca851fdcf6ad4c9287fc6310078e83`.

## The 13 letters that differ

[differences.tsv](differences.tsv) lists them. Four become right with the other reading noted before the test (195 of 204). Three times the sheet has *z* for *e*. These keys are neighbours on a French typewriter, so a typing slip is possible; this is a guess. The others may be slips of the clerk or errors of our copies: we had only a small screen capture, about 6 pixels to a letter, on which *c*/*o* and *a*/*s* are hard to tell apart.

## Not done

- f. 51 / f. 52 (no. 62, 12 January 1937) is, by our notes and those of PR #5426, another clear and transposed pair. We have no image of it and have not tried the key there. Whether the key stayed the same from 12 to 26 January is unknown.
- No other transposed Bayonne piece was tried.

## Prior work

- Craig Vander Galien, [bayonne1937](../../NOTES.md) (PR #5426): two telegrams of the same months. He lists f. 51-52 as a transposition and does not treat it. The repository had nothing on f. 111-112.
- Mikel García Larragan published the *Clave Bayon* (post CDXXXVI, 18 November 2026). That is a two-figure substitution, another system; it is not used here.
- His blog was not searched again for f. 111-112 in this work (no network was used). An earlier publication of this key is therefore possible.

## Texts and images

The archive allows its images for private use only. No image is included. The full clear and the full ciphertext are left out too, since the ciphertext with the key gives the clear. The groups can be read in the archive's viewer.

## Who read it

Claude models: one blind copy of the clear, checked by a second look that was not blind; two blind copies of the ciphertext, and a blind arbiter for the letters where they differed. No person has checked the copies or the figures.
